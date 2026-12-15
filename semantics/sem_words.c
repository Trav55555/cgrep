/* CLI cases grouped to fit the per-harness Cerberus time limit. */
int cgrep_native_cli_suite(void);
#define main cgrep_native_cli_suite
#include "../tests/test_cgrep.c"
#undef main

int main(void)
{
    init_dir();
    test_staged_output();
    test_case_and_words();
    printf("sem_words: PASS\n");
    return 0;
}
