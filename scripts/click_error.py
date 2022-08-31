
from click.testing import CliRunner
from neurodocker.cli.cli import generate


# runner = CliRunner()
# result = runner.invoke(
#     generate,
#     [
#         "docker",
#         "--pkg-manager",
#         "apt",
#         "--base-image",
#         "debian",
#         # arg
#         "--arg",
#         "ARG=VAL",
#         # copy
#         "--copy",
#         "file1",
#         "file2",
#         "file3",
#         # env
#         "--env",
#         "VAR1=CAT",
#         "VAR2=DOG",
#         # install
#         "--install",
#         "python3",
#         "curl",
#         # run
#         "--run",
#         "echo foobar",
#         # run bash
#         "--run-bash",
#         "source activate",
#         # user
#         "--user",
#         "nonroot",
#         # workdir
#         "--workdir",
#         "/data",
#     ],
# )


runner = CliRunner()
result = runner.invoke(
    generate,
    [
        'docker',
        "--json",
        "--base-image",
        "debian:buster-slim",
        "--pkg-manager",
        "apt",
        "--install",
        "git",
        "--env",
        "CAT=FOO",
        "DOG=BAR",
    ],
)