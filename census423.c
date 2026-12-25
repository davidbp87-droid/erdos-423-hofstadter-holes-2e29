/* Erdős #423: Hofstadter consecutive-sum sequence A005243.
   Exact census of terms/holes up to X = 2^E.
   A = {1,2} u {sums of blocks of >=2 consecutive terms} (greedy characterisation).
   Scan v=2..X; when v is a term, mark all block sums ending at v:
   v + a_{j-1}, v + a_{j-1}+a_{j-2}, ... while <= X.
   Previous terms are recovered by scanning set bits of the term bitset
   downward from v-1, so memory is X/8 bytes.
   Usage: census423 E holes_out.csv table_out.csv
*/
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

static uint8_t *bits;
static inline int is_term(uint32_t v){ return (bits[v>>3] >> (v&7)) & 1; }
static inline void set_term(uint32_t v){ bits[v>>3] |= (uint8_t)(1u << (v&7)); }

int main(int argc, char **argv){
    if(argc!=4){ fprintf(stderr,"usage: %s E holes.csv table.csv\n",argv[0]); return 2; }
    int E = atoi(argv[1]);
    uint32_t X = 1u<<E;
    bits = calloc(((size_t)X+8)/8, 1);
    if(!bits){ perror("calloc"); return 1; }
    set_term(1); set_term(2);
    struct timespec t0,t1; clock_gettime(CLOCK_MONOTONIC,&t0);
    uint64_t marks=0;
    for(uint32_t v=2; v<=X; v++){
        if(!is_term(v)) continue;
        uint64_t block = v;
        /* scan previous terms downward from v-1 via 64-bit words */
        uint32_t pos = v-1;
        while(pos>=1){
            uint32_t widx = pos>>6;
            uint64_t w;
            memcpy(&w, bits + (size_t)widx*8, 8);
            /* mask off bits above pos */
            int off = pos & 63;
            if(off<63) w &= ((1ull<<(off+1))-1);
            while(w){
                int b = 63 - __builtin_clzll(w);
                uint32_t prev = (widx<<6) + (uint32_t)b;
                w &= ~(1ull<<b);
                if(prev==0) continue;
                block += prev;
                if(block > X) goto next_v;
                set_term((uint32_t)block);
                marks++;
            }
            if(widx==0) break;
            pos = (widx<<6)-1;
        }
        next_v: ;
    }
    clock_gettime(CLOCK_MONOTONIC,&t1);
    double secs = (t1.tv_sec-t0.tv_sec) + (t1.tv_nsec-t0.tv_nsec)/1e9;
    /* collect holes, checkpoints */
    FILE *fh = fopen(argv[2],"w");
    FILE *ft = fopen(argv[3],"w");
    if(!fh||!ft){ perror("fopen"); return 1; }
    fprintf(ft,"X,H_X,terms_X,H_over_X\n");
    uint64_t H=0; uint32_t next_cp = 1u<<10; int cp_exp=10;
    uint64_t odd_holes=0; uint32_t last_odd=0, prev_hole=0, max_spacing=0, ms_a=0, ms_b=0;
    uint32_t run_start=0, run_len=0;
    fprintf(fh,"hole\n");
    /* runs printed to stdout */
    printf("runs_of_holes_len>=2:");
    for(uint32_t v=1; v<=X; v++){
        if(!is_term(v)){
            H++;
            fprintf(fh,"%u\n",v);
            if(v&1){ odd_holes++; last_odd=v; }
            if(prev_hole && v-prev_hole>max_spacing){ max_spacing=v-prev_hole; ms_a=prev_hole; ms_b=v; }
            prev_hole=v;
            if(run_len && v==run_start+run_len){ run_len++; }
            else {
                if(run_len>=2) printf(" [%u..%u]",run_start,run_start+run_len-1);
                run_start=v; run_len=1;
            }
        }
        if(v==next_cp){
            fprintf(ft,"%u,%llu,%llu,%.10f\n",v,(unsigned long long)H,
                    (unsigned long long)(v-H),(double)H/v);
            printf("\ncheckpoint 2^%d X=%u H=%llu terms=%llu\n",cp_exp,v,
                   (unsigned long long)H,(unsigned long long)(v-H));
            cp_exp++; if(cp_exp<=E) next_cp = 1u<<cp_exp;
        }
    }
    if(run_len>=2) printf(" [%u..%u]",run_start,run_start+run_len-1);
    printf("\nX=2^%d=%u H=%llu terms=%llu marks=%llu odd_holes=%llu last_odd=%u\n",
           E,X,(unsigned long long)H,(unsigned long long)(X-H),
           (unsigned long long)marks,(unsigned long long)odd_holes,last_odd);
    printf("max_hole_spacing=%u between %u and %u\n",max_spacing,ms_a,ms_b);
    printf("power_of_two_holes:");
    for(int e=0;e<=E;e++){ uint32_t p=1u<<e; if(!is_term(p)) printf(" %u",p); }
    printf("\nX_is_term=%d wall_seconds=%.3f\n",is_term(X),secs);
    fclose(fh); fclose(ft);
    free(bits);
    return 0;
}
