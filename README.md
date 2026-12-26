# GitHub User Activity

Read a GitHub user's recent public activity in your terminal. The CLI groups consecutive events by repository, event type and action, so a burst of pushes takes up one line.

```console
$ github-activity alex
alex pushed 3 times to alex/notes
alex opened an issue in alex/reader
alex starred example/tools
```

The output above is illustrative. A push can contain several commits, so the count refers to pushes. Opening and closing an issue remain separate events.

## Try it locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run the module with Python 3.12 or newer.

```sh
git clone https://github.com/lishav123/BackendSeries-GitHub-User-Activity.git
cd BackendSeries-GitHub-User-Activity
uv sync --frozen
uv run python -m github_activity.main lishav123
```

To use the command from other directories, run `uv tool install .` from the repository. If your shell cannot find the executable, run `uv tool update-shell` and reopen the terminal.

```sh
github-activity --help
github-activity lishav123
```

## How it works

[HTTPX](https://www.python-httpx.org/) requests the first page of [GitHub's events feed](https://docs.github.com/en/rest/activity/events), and [Rich](https://rich.readthedocs.io/) renders the grouped results. The request uses no token. GitHub can delay events or limit unauthenticated requests, so the output is a snapshot of recent public activity.

Run `uv run python -m unittest` for offline tests using simulated API responses.

Built for the [roadmap.sh GitHub User Activity challenge](https://roadmap.sh/projects/github-user-activity).
