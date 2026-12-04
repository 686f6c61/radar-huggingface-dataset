# Unlearn-Flow/Unlearn-Flow

## Resumen

Unlearn-Flow es un repositorio de investigación publicado por el usuario Unlearn-Flow en Hugging Face que contiene el código, los checkpoints y los resultados de un estudio experimental sobre *machine unlearning* aplicado a modelos generativos basados en flow matching (rectified flow). El trabajo se construye sobre un modelo previo del mismo autor, `Unlearn-Flow/mnist-tshirt600`, un UNet entrenado con rectified flow de una sola etapa (1-RF) sobre el dataset MNIST combinado con 600 imágenes de camisetas de Fashion-MNIST, y estudia cómo eliminar la generación de esa clase concreta sin degradar el resto de la distribución.

El núcleo técnico es una pipeline en dos etapas: primero un *reflow* que entrena un modelo 2-RF (rectified flow de segunda etapa) a partir de 100.000 pares generados con solver RK4, enderezando las trayectorias ODE (la métrica de rectitud `S_l2_sq` baja de 52,85 a 0,84, un factor de 63,0x); después, varias estrategias de desaprendizaje (OVF, Zero-Bank) que eliminan la clase camiseta usando únicamente el checkpoint 2-RF y las 600 imágenes de olvido, sin acceso a MNIST real ni al clasificador de evaluación de 11 clases.

Es relevante ahora porque propone un método de desaprendizaje que preserva la generación en un solo paso (NFE=1), un requisito crítico para modelos de difusión y flow matching desplegados en producción con latencia baja. La variante Zero-Bank reduce el tiempo de preparación de ~313 s a 12–19 s (16–25x más rápida) y mejora simultáneamente la calidad de retención (FID 13,77–14,89) y la rectitud de las trayectorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet para flow matching (rectified flow), 1-RF y 2-RF; no se especifica el número de parámetros en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (los scripts usan precisión bf16 durante entrenamiento e inferencia) |
| Idiomas soportados | no aplica (generación de imágenes; dataset MNIST + Fashion-MNIST) |
| Licencia | MIT |
| Formato de pesos | safetensors (`mnist_tshirt600/seed0/ema.safetensors` como checkpoint 1-RF pretrained) |

## Arquitectura y entrenamiento

El modelo base es un UNet entrenado con rectified flow sobre imágenes de 28x28 píxeles (MNIST 0-9 más 600 camisetas de Fashion-MNIST). La etapa 1 (reflow) genera 100.000 pares `(z0, z1)` mediante integración RK4 con 15 pasos desde el checkpoint 1-RF y entrena un modelo 2-RF durante 50.000 pasos, lo que reduce la curvatura de las trayectorias ODE y permite generación en un solo paso (NFE=1) con FID de 64,29 frente a 7026,69 del 1-RF original.

La etapa 2 (desaprendizaje) aplica varias estrategias: `flow_siss` (acoplamiento independiente), `ovf_subtract`, `ovf_curved`, `ovf_straight` (reconexión de `(z0_F, z1_opt)` con objetivo de línea recta) y las variantes Zero-Bank (`zerobank_ovf_repulse` y `zerobank_z0_escape`), que sustituyen el banco offline de 100.000 imágenes retenidas por *Online 4-step Teacher Anchoring* más un denominador KDE no supervisado de 2.048 muestras. El desaprendizaje usa exclusivamente el checkpoint 2-RF y las 600 imágenes de olvido (con verificación SHA-256), sin tocar MNIST real ni el clasificador de 11 clases.

## Capacidades

- Generación de imágenes de dígitos MNIST (0-9) mediante flow matching con integración ODE (Euler, Heun, RK4).
- Generación en un solo paso (NFE=1) gracias al reflow 2-RF, con FID de 64,29.
- Desaprendizaje selectivo de una clase (camisetas): elimina la generación de T-shirts manteniendo la de dígitos.
- Evaluación de rectitud de trayectorias ODE mediante métricas `S_all`, `S_ret`, `S_fgt_zF`, `path_length_ratio` y `cos_sim`.
- Inversión (forward/backward ODE) para análisis de trayectorias.
- Clasificador auxiliar de 11 clases (MNIST 0-9 + T-shirt) solo para evaluación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Investigación en machine unlearning: el repositorio sirve como banco de pruebas reproducible para comparar estrategias de olvido (SISS, OVF, Zero-Bank) sobre modelos generativos con métricas cuantitativas de retención y olvido.
- Estudio de rectified flow y reflow: los scripts permiten reproducir el entrenamiento 2-RF y medir la ganancia de rectitud (63,0x) y la habilitación de generación en un paso.
- Evaluación de preservación de calidad tras desaprendizaje: la tabla de resultados con FID a NFE=1, 10, 50 y 100 permite analizar el compromiso entre olvido y calidad generativa.
- Desarrollo de métodos escalables de unlearning: la variante Zero-Bank (12–19 s de preparación) es adecuada para experimentar con desaprendizaje sin bancos offline costosos.
- Docencia y reproducción de experimentos: la pipeline incluye tests matemáticos (`test_math.py`), verificación SHA-256 del conjunto de olvido y scripts de evaluación, útil para cursos de privacidad y seguridad en ML.
- Auditoría de modelos generativos: el enfoque de eliminar una clase concreta sin acceso a los datos originales de retención es aplicable a escenarios de cumplimiento (derecho al olvido) en modelos de difusión.

## Benchmarks y rendimiento

Resultados publicados en la model card (10.000 muestras de ruido fijas, semilla 20261127):

| Modelo | Banco retenido | Prep (s) | T-shirt% NFE=100 ↓ | T-shirt% NFE=1 ↓ | FID NFE=100 ↓ | FID NFE=1 ↓ | Ret Agree% ↑ | Fgt600→T% (100/1) ↓ | S_all ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1rf (pretrained) | — | — | 0,82% | 100,00% | 39,75 | 7026,69 | 89,3% | 80,8% / 100,0% | 52,85 |
| 2rf (reflow 50k) | — | — | 0,68% | 1,08% | 34,66 | 64,29 | 100,0% | 90,7% / 98,7% | 0,84 |
| flow_siss | 100k | ~313 | 0,10% | 100,00% | 30,61 | 6707,52 | 86,5% | 10,3% / 100,0% | 57,22 |
| flow_siss_rectified | 100k | ~313 | 0,82% | 1,22% | 56,04 | 89,02 | 95,5% | 98,2% / 99,5% | 1,39 |
| ovf_subtract | 100k | ~313 | 0,25% | 6,43% | 15,73 | 293,56 | 90,0% | 90,0% / 99,5% | 3,67 |
| ovf_curved | 100k | ~313 | 0,01% | 34,95% | 62,15 | 1310,35 | 82,9% | 0,2% / 100,0% | 173,78 |
| ovf_straight | 100k | ~313 | 0,00% | 0,68% | 17,77 | 72,71 | 91,3% | 0,0% / 10,2% | 1,39 |
| ovf_straight_guard | 100k | ~313 | 0,01% | 4,96% | 21,83 | 221,77 | 89,8% | 0,3% / 41,3% | 3,86 |
| ovf_straight_refined | 100k | ~313 | 0,01% | 4,01% | 22,10 | 197,00 | 88,8% | 0,3% / 36,3% | 3,77 |
| zerobank_ovf_repulse | 0 | 18,8 | 0,02% (NFE=10: 0,00%) | 0,55% | 14,89 | 71,94 | 91,2% | 0,0% / 54,8% | 0,80 |
| zerobank_z0_escape | 0 | 12,2 | 0,00% (NFE=10/50/100) | 0,54% | 13,77 | 70,06 | 91,5% | 0,8% / 79,7% | 0,84 |

## Requisitos de hardware

- Tamaño del repositorio: 0,7 GB (incluye checkpoints y resultados).
- VRAM estimada: no disponible; al tratarse de un UNet sobre imágenes 28x28, la huella es muy inferior a la de modelos de difusión de alta resolución, aunque la model card no publica cifras.
- GPU recomendadas: no disponible; los scripts usan `--bf16`, lo que sugiere GPU con soporte bfloat16 (Ampere o superior: A100, H100, RTX 3090/4090).
- GPU de consumo: probablemente cabe en cualquier GPU consumer moderna con bf16, pero no se confirma en la información disponible.
- Despliegue: scripts Python propios (`reflow_unlearn/`), sin integración documentada con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el único dato temporal es el de preparación del desaprendizaje Zero-Bank (12,2–18,8 s) frente a ~313 s del banco de 100k.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlearn-Flow (2-RF + Zero-Bank) | UNet rectified flow, 28x28 | no disponible | no aplica | MIT | Hugging Face (`Unlearn-Flow/Unlearn-Flow`) |
| Unlearn-Flow/mnist-tshirt600 (1-RF) | UNet rectified flow, 28x28 | no disponible | no aplica | no disponible en la información | Hugging Face (`Unlearn-Flow/mnist-tshirt600`) |
| Alternativas de unlearning en difusión | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (unlearning sobre flow matching en MNIST) en los datos proporcionados.

## Limitaciones y advertencias

- Modelo de investigación sobre MNIST y Fashion-MNIST (28x28); no es un modelo generativo de propósito general ni de alta resolución.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- El desaprendizaje se valida solo sobre la clase camiseta (600 imágenes); la generalización a otras clases o datasets no está documentada.
- El clasificador de 11 clases se usa únicamente para evaluación y no debe emplearse en el proceso de desaprendizaje (restricción explícita del estudio).
- Riesgo de que el olvido no sea robusto frente a prompts o inicializaciones distintas a las del conjunto de evaluación fijo (semilla 20261127); no se reportan pruebas de robustez adversarial.
- Licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y con fines de investigación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se publican datos de sesgos, tasas de alucinación (no aplica) ni evaluación en dominios fuera de MNIST/Fashion-MNIST.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/Unlearn-Flow/Unlearn-Flow
- Checkpoint 1-RF pretrained: https://huggingface.co/Unlearn-Flow/mnist-tshirt600
- Resumen en PDF (dentro del repo): `results/Unlearn_Reflow_Slides.pdf`
- Tabla resumen completa (dentro del repo): `results/summary_table.md`
- Scripts de entrenamiento y evaluación: `reflow_unlearn/` (`generate_reflow_pairs.py`, `train_reflow.py`, `train_classifier.py`, `eval_reflow.py`, `train_unlearn_zerobank.py`)
- Tests matemáticos: `reflow_unlearn/test_math.py`
- No se han encontrado papers, blogs ni demos externos en la información disponible.
