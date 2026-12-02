#!/usr/bin/env python3
"""Display the decision rules of a trained decision tree."""

from sklearn import tree


def draw(clf, feature_names, class_names):
    """Print the decision tree with its feature and class names."""
    feature_names = list(feature_names)
    class_names = list(class_names)

    try:
        rules = tree.export_text(clf, feature_names=feature_names,
                                 class_names=class_names)
    except TypeError:
        # Older sklearn versions do not accept class_names.
        rules = tree.export_text(clf, feature_names=feature_names)
        labels = dict(zip(map(str, clf.classes_), class_names))
        lines = []
        for line in rules.splitlines():
            prefix, separator, label = line.rpartition("class: ")
            if separator and label in labels:
                line = prefix + separator + labels[label]
            lines.append(line)
        rules = "\n".join(lines) + "\n"

    print(rules)
