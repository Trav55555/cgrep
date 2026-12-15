/* CLI cases grouped to fit the per-harness Cerberus time limit. */
int cgrep_native_cli_suite(void);
#define main cgrep_native_cli_suite
#include "../tests/test_cgrep.c"
#undef main

int main(void)
{
    init_dir();
    test_boundaries_and_explicit_stdin();
    test_literal_shapes();
    test_output_error();
    printf("sem_edges: PASS\n");
    return 0;
}
