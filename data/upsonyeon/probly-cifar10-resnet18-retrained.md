# upsonyeon/probly-cifar10-resnet18-retrained

## Resumen

`upsonyeon/probly-cifar10-resnet18-retrained` es un conjunto de checkpoints de clasificación de imágenes basados en ResNet-18 para CIFAR-10, orientados a cuantificación de incertidumbre epistémica. Lo publica el usuario `upsonyeon` como reproducción independiente del pool de checkpoints empleado en el artículo "Evaluating Epistemic Uncertainty: Beyond OOD Detection and Active Learning" (arXiv 2607.14817v2, Tabla 10), cuyo pool original en W&B (`probly/cifar10-benchmark`) devuelve HTTP 403.

El repositorio contiene 14 métodos de incertidumbre (ResNet-18 base, MC-Dropout, DropConnect, MFVI-BNN, SNGP, DDU, Evidential, PostNet, NatPN, Deep Ensemble, BatchEnsemble, SubEnsemble, Laplace y SWAG) entrenados con semillas 1 a 3, además de checkpoints de diagnóstico adicionales. Cada archivo `.pt` incluye el estado del modelo, la configuración, las métricas y el tiempo de entrenamiento, y se reconstruye con las utilidades del paquete `probly`.

Su relevancia es de reproducibilidad: permite volver a evaluar comparativas de incertidumbre epistémica sobre CIFAR-10 y CIFAR-10-C sin depender del pool original. El tamaño del repositorio es de 7,2 GB, con licencia MIT y librería PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN) con cabezas y métodos de incertidumbre variables (MC-Dropout, DropConnect, MFVI-BNN, SNGP, DDU, Evidential, PostNet, NatPN, Deep Ensemble, BatchEnsemble, SubEnsemble, Laplace, SWAG) |
| Parámetros totales | no disponible (ResNet-18 estándar para CIFAR-10, sin cifra publicada en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 32×32×3) |
| Tipos de cuantización | no disponible (checkpoints en precisión de entrenamiento, AMP durante el entrenamiento) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch `state_dict` con claves `model_state_dict`, `config`, `metrics`, `train_wall_s`) |

## Arquitectura y entrenamiento

La arquitectura base es ResNet-18 para CIFAR-10, con una red convolucional estándar y una cabeza de clasificación de 10 clases. Sobre esa base se aplican 14 variantes de cuantificación de incertidumbre: métodos de inferencia aproximada (MC-Dropout p=0.5, DropConnect p=0.5), bayesianos (MFVI-BNN, SNGP, Laplace en última capa con aproximación KRON, SWAG con posterior de rango 20), de densidad (DDU con cabeza GMM), evidenciales (Evidential con α = clip(exp(z)) + 1), de posterior (PostNet, NatPN) y de ensembles (Deep Ensemble de 10 miembros, BatchEnsemble de 10 miembros, SubEnsemble de 10 cabezas `mlp_small`).

El entrenamiento sigue la receta `recipe=resnet18_cifar10` de `probly` (commit `fb5e06ec`): SGD con lr 0.1, momentum 0.9, weight decay 5e-4, schedule coseno, 200 épocas, batch 128, AMP, gradient clipping 1.0 y selección de pesos por mejor pérdida de validación. El split es 45k entrenamiento / 5k validación (`get_data_train("cifar10", seed, val_split=0.1)`), con aumentos aplicados en GPU. SWAG se continúa 40 épocas a lr 0.05 desde la base. Los entrenamientos se ejecutaron en A100-80GB (semilla 1) y A100-40GB (semillas 2 y 3) entre el 8 y el 9 de diciembre de 2026.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (32×32 píxeles).
- Cuantificación de incertidumbre epistémica mediante 14 métodos distintos, con métricas de detección fuera de distribución (OOD) y predicción selectiva.
- Evaluación de robustez ante corrupciones de imagen con CIFAR-10-C (15 corrupciones × severidades 1 a 5, 1.000 imágenes por bloque).
- Diagnósticos de estabilidad entre semillas y comparación de paridad con las tablas del artículo de referencia.
- No soporta generación de texto, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para clasificación.

## Casos de uso

- Reproducción de resultados de investigación: volver a evaluar la Tabla 9 y la Tabla 10 de arXiv 2607.14817v2 con los checkpoints retrenados, usando `results/reproduce.py` y las utilidades de `probly` para reconstruir los modelos.
- Estudio de métodos de incertidumbre: comparar directamente MC-Dropout, Deep Ensemble, Laplace, SWAG, Evidential o NatPN sobre la misma base ResNet-18 y el mismo split, con métricas de AUROC OOD y regret.
- Evaluación de predicción selectiva: usar los métodos para decidir cuándo abstenerse en clasificación de imágenes, aprovechando las métricas de selective prediction reportadas en la model card.
- Análisis de robustez ante corrupciones: emplear los checkpoints con CIFAR-10-C para medir cómo se degradan accuracy y regret a severidades 1 a 5 y si el ranking de métodos se mantiene.
- Diagnóstico de fallos conocidos: reproducir la inversión de la puntuación epistémica de NatPN (AUROC 0,24–0,27 en OOD cercano con accuracy 0,948) y los valores atípicos de Evidential (AuReC bruto 0,82–0,88 frente a 0,814 del artículo).
- Docencia y formación: usar el pool como ejemplo práctico de implementación de 14 métodos de incertidumbre en PyTorch sobre un benchmark pequeño y bien definido.
- Línea base para nuevos métodos: servir de referencia congelada para comparar una técnica nueva de cuantificación de incertidumbre contra métodos ya establecidos en CIFAR-10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas cualitativas y algunos valores concretos en los diagnósticos (por ejemplo, accuracy 0,948 de NatPN, AUROC 0,24–0,27 en OOD cercano, AuReC bruto 0,82–0,88 de Evidential frente a 0,814 del artículo, accuracy 0,80 de la semilla 2 de Evidential y 0,904 en la semilla 4 de diagnóstico, Spearman 0,93–0,97 en severidades 2–5 de CIFAR-10-C, regret 0,02 / −0,08 frente a OOD cercano/lejano y 0,97 frente a SP), pero no se presenta una tabla completa de benchmarks por método y semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para una ResNet-18 de CIFAR-10 en inferencia cabría en GPUs consumer de gama media, pero el repositorio de 7,2 GB incluye 14 métodos × 3 semillas y ensembles de 10 miembros, por lo que el consumo depende del método cargado.
- GPU recomendadas: los entrenamientos se realizaron en A100-80GB (semilla 1) y A100-40GB (semillas 2 y 3); para inferencia de un único checkpoint no se especifica GPU mínima.
- Cabe en GPU consumer: no confirmado en la información disponible; por el tamaño de ResNet-18 es plausible, pero no se documenta.
- Opciones de despliegue: PyTorch con el paquete `probly` (commit `fb5e06ec`; SubEnsemble requiere además los commits `9b35ae48`, `1913590` y `fda32b5`); reconstrucción vía `probly_benchmark.utils._build_uncalibrated_model_from_checkpoint`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros modelos de clasificación de imágenes ni con otros repositorios de incertidumbre; la única referencia es el propio artículo arXiv 2607.14817v2 y su pool original en W&B (`probly/cifar10-benchmark`), que devuelve HTTP 403.

## Limitaciones y advertencias

- El pool original de W&B no está accesible (HTTP 403), por lo que estos checkpoints son una reproducción independiente y pueden diferir del original en detalles de entrenamiento.
- Evidential presenta valores atípicos en AuReC bruto (0,82–0,88 frente a 0,814 del artículo) y la accuracy de la semilla 2 (0,80) es específica de esa semilla; la semilla 4 de diagnóstico alcanza 0,904.
- NatPN invierte la puntuación epistémica: asigna mayor α₀ a entradas OOD y a sus propios errores, con AUROC 0,24–0,27 en OOD cercano pese a mantener accuracy 0,948.
- SubEnsemble requiere versiones concretas de `probly` (commits `9b35ae48`, `1913590` y `fda32b5`), lo que puede complicar la reproducibilidad si no se fijan esas dependencias.
- SWAG requiere muestrear con `experiments/cifar10h/swag.py` del repositorio del autor y continuar 40 épocas a lr 0.05 desde la base.
- El modelo es exclusivamente de visión y clasificación de 10 clases; no sirve para texto, código ni tareas generativas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre los checkpoints ni sobre su idoneidad en producción.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica a un clasificador), pero al ser un benchmark de investigación sobre CIFAR-10 no está pensado para despliegue en producción real.

## Enlaces

- Hugging Face: https://huggingface.co/upsonyeon/probly-cifar10-resnet18-retrained
- Artículo de referencia: arXiv 2607.14817v2, "Evaluating Epistemic Uncertainty: Beyond OOD Detection and Active Learning" (Tabla 10 y Tabla 9)
- Pool original en W&B: `probly/cifar10-benchmark` (devuelve HTTP 403)
- Paquete `probly`: commit `fb5e06ec` (receta `resnet18_cifar10`); SubEnsemble requiere commits `9b35ae48`, `1913590` y `fda32b5`
- Scripts en el repositorio: `results/reproduce.py`, `code/train_one.py`, `code/gpu_data.py`, `code/setup_env.sh`, `code/run_pipeline.sh`, `code/modal_app.py`, `results/extensions_summary.md`, `results/extensions.json`, `experiments/cifar10h/swag.py` (repositorio del autor)
- Figuras de diagnóstico: `results/figures/parity_paper_vs_v2.png`, `results/figures/correlation_regret_ood_sp.png`, `results/figures/evidential_seed_stability.png`, `results/figures/natpn_ood_inversion.png`, `results/figures/cifar10c_shift.png`
