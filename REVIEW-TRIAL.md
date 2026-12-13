# Review checks on a disposable pull request

This fixture tests whether GitHub requires separate code and security reviews on the current commit. The workflow reports the pull request event. It does not run the proposed code.

After a new commit, both checks must run again. The prior human approval must also be renewed.
