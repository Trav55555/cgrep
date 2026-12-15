/* CLI cases grouped to fit the per-harness Cerberus time limit. */
int cgrep_native_cli_suite(void);
#define main cgrep_native_cli_suite
#include "../tests/test_cgrep.c"
#undef main

int main(void)
{
    init_dir();
    test_usage();
    test_version();
    test_new_options();
    printf("sem_options: PASS\n");
    return 0;
}
