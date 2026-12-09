# File Structure

To better organize our files, we restructured our folders as follows:

### Before December 7, 2026

```bash
root
├── app
├── data
│   ├── cuad
│   └── risk
├── docs
│   └── coach
│       ├── events
│       └── september-execution
└── notebooks
    ├── frozen-split_data
    ├── handoffs
    ├── november_task11_outputs
    ├── october_task11_outputs
    ├── october_task1_outputs
    ├── october_task3_outputs_11_2
    ├── october_task4_outputs
    │   ├── full_unweighted
    │   └── full_weighted
    ├── october_task5_outputs_11_3
    ├── october_task6_outputs
    ├── october_task7_outputs
    ├── october_task8_outputs
    ├── split_data
    ├── task10_outputs
    ├── task11_outputs
    ├── task12b_outputs
    ├── task13_outputs
    │   ├── chunks
    │   ├── embeddings
    │   ├── metrics
    │   ├── official_test_normalized
    │   └── predictions
    ├── task3_outputs
    ├── task6_outputs
    ├── task9_outputs
    ├── verify-reproducibility
    │   └── task4_outputs
    ├── task#_task_title.ipynb
    └── ...
```

### As of December 7, 2026

```bash
├── data
│   ├── processed
│   │   ├── november
│   │   │   └── task11_outputs
│   │   ├── october
│   │   │   ├── october_task11_outputs
│   │   │   ├── october_task1_outputs
│   │   │   ├── october_task3_outputs_11_2
│   │   │   ├── october_task4_outputs
│   │   │   │   ├── full_unweighted
│   │   │   │   └── full_weighted
│   │   │   ├── october_task5_outputs_11_3
│   │   │   ├── october_task6_outputs
│   │   │   ├── october_task7_outputs
│   │   │   └── october_task8_outputs
│   │   └── september
│   │       ├── task10_outputs
│   │       ├── task11_outputs
│   │       ├── task12b_outputs
│   │       ├── task13_outputs
│   │       │   ├── chunks
│   │       │   ├── embeddings
│   │       │   ├── metrics
│   │       │   ├── official_test_normalized
│   │       │   └── predictions
│   │       ├── task3_outputs
│   │       ├── task6_outputs
│   │       └── task9_outputs
│   ├── raw
│   │   └── cuad
│   └── risk
├── docs
│   └── coach
│       ├── events
│       └── september-execution
├── notebooks
│   ├── frozen-split_data
│   ├── november
│   ├── october
│   ├── september
│   ├── shared
│   ├── split_data
│   └── verify-reproducibility
│       └── task4_outputs
├── reports
│   ├── november
│   ├── october
│   └── september
└── scripts
```