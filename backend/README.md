# procergs.sitebase

Site Plone backend image

## Features

TODO: List our awesome features

## Installation

Install procergs.sitebase with uv.

```shell
uv add procergs.sitebase
```

Create the Plone site.

```shell
make create-site
```

## Contribute

- [Issue tracker](https://github.com/procergs/sitebase/issues)
- [Source code](https://github.com/procergs/sitebase/)

### Prerequisites ✅

-   An [operating system](https://6.docs.plone.org/install/create-project-cookieplone.html#prerequisites-for-installation) that runs all the requirements mentioned.
-   [uv](https://6.docs.plone.org/install/create-project-cookieplone.html#uv)
-   [Make](https://6.docs.plone.org/install/create-project-cookieplone.html#make)
-   [Git](https://6.docs.plone.org/install/create-project-cookieplone.html#git)
-   [Docker](https://docs.docker.com/get-started/get-docker/) (optional)

### Installation 🔧

1.  Clone this repository.

    ```shell
    git clone git@github.com:procergs/sitebase.git
    cd sitebase/backend
    ```

2.  Install this code base.

    ```shell
    make install
    ```

The Plone version in `pyproject.toml` and `version.txt` must match.
`version.txt` selects the local release constraints; Docker builds use the
`PLONE_VERSION` build argument. When upgrading, also check the Docker image
defaults, `.env` overrides, and version overrides in `mx.ini`.

### Optional Datadog tracing

The backend includes an opt-in WSGI integration for Datadog. Tracing is disabled
unless `DD_TRACE_ENABLED` is explicitly set to `true`, `1`, `yes`, or `on`.
Sites that do not define this variable continue to run without Datadog
instrumentation.

To enable tracing, configure the Datadog environment variables outside this
public repository, for example through the deployment environment:

```shell
DD_TRACE_ENABLED=true
DD_SERVICE=sitebase-backend
DD_ENV=development
DD_VERSION=your-image-version
DD_AGENT_HOST=datadog-agent
```

The generated Zope Paste configuration always contains the optional filter.
The filter returns the original WSGI application while tracing is disabled, so
the same backend image can be used by sites with or without Datadog
instrumentation. Logging injection is configured so the formatter remains
valid even when no `DD_*` variables are present; in that case, logs outside a
trace use empty service/environment values and zero trace/span IDs.


### Add features using `plonecli` or `bobtemplates.plone`

This package provides markers as strings (`<!-- extra stuff goes here -->`) that are compatible with [`plonecli`](https://github.com/plone/plonecli) and [`bobtemplates.plone`](https://github.com/plone/bobtemplates.plone).
These markers act as hooks to add all kinds of features through subtemplates, including behaviors, control panels, upgrade steps, or other subtemplates from `bobtemplates.plone`.
`plonecli` is a command line client for `bobtemplates.plone`, adding autocompletion and other features.

To add a feature as a subtemplate to your package, use the following command pattern.

```shell
make add <template_name>
```

For example, you can add a content type to your package with the following command.

```shell
make add content_type
```

You can add a behavior with the following command.

```shell
make add behavior
```

```{seealso}
You can check the list of available subtemplates in the [`bobtemplates.plone` `README.md` file](https://github.com/plone/bobtemplates.plone/?tab=readme-ov-file#provided-subtemplates).
See also the documentation of [Mockup and Patternslib](https://6.docs.plone.org/classic-ui/mockup.html) for how to build the UI toolkit for Classic UI.
```

## License

The project is licensed under GPLv2.

## Credits and acknowledgements 🙏

Generated from the [`cookieplone-templates`  template](https://github.com/plone/cookieplone-templates/tree/main/) on 2025-05-08 13:01:41.. A special thanks to all contributors and supporters!
