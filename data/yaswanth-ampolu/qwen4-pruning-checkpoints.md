# Yaswanth-ampolu/qwen4-pruning-checkpoints

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un conjunto de checkpoints experimentales de investigación resultado de aplicar poda de expertos (pruning) sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Lo publica el usuario Yaswanth-ampolu bajo una licencia Apache 2.0 y su propósito es servir como hitos reanudables (resumable checkpoints) de un pipeline de poda MoE basado en la técnica REAP, con calibración secuencial capa por capa.

El checkpoint principal documentado, `m2-task192-v1`, reduce el número de expertos enrutados de 256 a 192 por capa, lo que rebaja los parámetros del modelo de lenguaje de 35,04B a 26,98B, manteniendo intactos los shards no modificados (que deben recuperarse del modelo padre según el manifiesto `cale_manifest.json`). El autor marca explícitamente los artefactos como experimentales y no aptos para producción.

El interés de esta ficha radica en que documenta con detalle el impacto medible de la poda sobre las capacidades del modelo: se incluyen perplejidades, divergencia KL, acuerdo top-1 frente al padre y una tarjeta de puntuaciones en benchmarks (GSM8K, HumanEval, MBPP, IFEval, SQuAD2, TriviaQA, GPQA). El formato de pesos es safetensors en FP8, y el tamaño del repositorio es de 65,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) podado mediante REAP; detalles de capas y cabezas no disponibles |
| Parametros totales | 26,98B (modelo de lenguaje) en el checkpoint `m2-task192-v1`; el padre tiene 35,04B |
| Parametros activos | No disponible (el modelo base se denomina A3B, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (herencia del modelo base `Qwen/Qwen4-35B-A3B-FP8`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 65,9 GB; shards sin cambios no se almacenan aqui) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) publicado por Qwen con nombre `Qwen4-35B-A3B-FP8`, en precisión FP8. Sobre él se ha aplicado REAP (REAP expert pruning), un método de poda de expertos enrutados que reduce el número de expertos de 256 a 192 por capa mediante calibración secuencial capa por capa. El resultado es un checkpoint derivado con 26,98B parámetros de lenguaje, es decir, un 23% menos que el padre.

No se mencionan en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni procesos de RLHF/DPO. El proceso documentado es exclusivamente de poda y calibración sobre un modelo preexistente, no de reentrenamiento. Los checkpoints son reanudables: cada tag constituye un hito y el repositorio almacena solo los shards modificados, mientras que los restantes se recuperan del modelo padre (commit `96ea0a8503cae69ab63ba4710bce595e50d2998e`) mediante el script `restore_checkpoint.py`, con verificación SHA-256. La provenance incluye además claves de poda, calibración y referencia.

El autor declara el artefacto como experimental y no destinado a producción, y describe el contenido como checkpoints privados de investigación.

## Capacidades

- Generación de texto y razonamiento general, segun las pruebas de perplejidad, SQuAD2 y TriviaQA recogidas en el model card.
- Razonamiento matemático: GSM8K 96,4 en el checkpoint `task192` (96,6 en el padre).
- Generación de código: HumanEval 91,5 y MBPP 82,5 en `task192`.
- Seguimiento de instrucciones: IFEval strict 73,6 en `task192` (79,7 en el padre).
- Lectura de contexto y recuperación de información: probes `context_reading: Maple` y `recall: Tokyo` antes de la poda intermedia, y SQuAD2 answerable 93,6 / abstain 84,0 en `task192`.
- Razonamiento científico: GPQA-high 42,4 en `task192` (77,8 en el padre), con un notable deterioro.
- Capacidades multilingües: no disponibles.
- Tool calling, modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en poda de MoE: el caso de uso principal es reproducir y extender el pipeline REAP sobre Qwen4-35B-A3B-FP8 para estudiar el equilibrio entre reducción de parámetros y pérdida de capacidad en distintos tags (`m2-task192-v1`, etc.).
- Evaluación de trade-offs de compresión: comparar perplejidad y benchmarks (GSM8K, HumanEval, GPQA) frente al padre para decidir si un nivel de poda es aceptable antes de desplegar.
- Experimentos de calibración por capas: usar los checkpoints resumibles para validar estrategias de calibración secuencial con subsets de held-out y medir divergencia KL y acuerdo top-1.
- Reproducción de benchmarks con vLLM en modo greedy: el model card aporta la configuración exacta (vLLM, greedy) y los JSON de scorecards, útil para auditorías de reproducibilidad.
- Estudio de degradación de razonamiento científico: GPQA-high cae de 77,8 a 42,4 en `task192`, lo que convierte este checkpoint en un caso de estudio de cómo la poda afecta desproporcionadamente a tareas de razonamiento profundo frente a tareas de código o matemáticas.
- Documentación de pipelines de restauración: el script `restore_checkpoint.py` y `cale_manifest.json` sirven como ejemplo de gestión reproducible de checkpoints derivados con verificación SHA-256.

## Benchmarks y rendimiento

Datos del model card para el checkpoint `m2-task192-v1` (vLLM, greedy), comparados con el padre `Qwen/Qwen4-35B-A3B-FP8` y con la poda intermedia `reap192`:

| Metrica | Parent | reap192 | task192 |
|---|---:|---:|---:|
| GSM8K | 96,6 | 96,2 | 96,4 |
| HumanEval | 93,3 | 68,9 | 91,5 |
| MBPP | 79,8 | 70,0 | 82,5 |
| IFEval strict | 79,7 | 71,7 | 73,6 |
| SQuAD2 answerable | 94,6 | 93,4 | 93,6 |
| SQuAD2 abstain | 83,0 | 83,2 | 84,0 |
| TriviaQA | 74,2 | 57,2 | 68,4 |
| TriviaQA confident-wrong | 21,2 | 27,7 | 25,9 |
| GPQA-high | 77,8 | 23,2 | 42,4 |
| GPQA cut-offs | 30 | 111 | 75 |

Evaluación de calidad frente al padre (64 secuencias held-out):

| Metrica | Parent | task192 |
|---|---:|---:|
| PPL all | 9,5286 | 10,2355 |
| PPL WikiText-2 | 7,4063 | 8,1633 |
| PPL C4 | 12,2658 | 13,4923 |
| PPL held-out chat | 9,5208 | 9,4955 |
| KL to parent | 0 | 0,295241 |
| Top-1 agreement | 1 | 0,809528 |

Probes reportados: aritmética `230`, lectura de contexto `Maple`, recall `Tokyo`.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. A modo de referencia, el repo ocupa 65,9 GB en FP8, aunque parte de esos shards corresponden a checkpoints intermedios y no solo al modelo final restaurado.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (usado para los benchmarks que reporta el autor). El script de restauración se ejecuta en Modal con 0,5 horas de GPU, 4 CPU y 16 GB de memoria, según el ejemplo del model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Comparación interna del propio checkpoint:

| Modelo | Parametros LM | PPL all | HumanEval | GPQA-high | Licencia |
|---|---:|---:|---:|---:|---|
| Parent (Qwen4-35B-A3B-FP8) | 35,04B | 9,5286 | 93,3 | 77,8 | Apache 2.0 |
| reap192 (intermedio) | no disponible | no disponible | 68,9 | 23,2 | Apache 2.0 |
| task192 (este repo) | 26,98B | 10,2355 | 91,5 | 42,4 | Apache 2.0 |

## Limitaciones y advertencias

- El autor declara explícitamente el modelo como experimental y no apto para producción.
- El repositorio no contiene el modelo completo: los shards sin cambios deben recuperarse del modelo padre `Qwen/Qwen4-35B-A3B-FP8` mediante el script de restauración, con verificación SHA-256.
- Pérdida notable de capacidad razonamiento científico: GPQA-high cae de 77,8 a 42,4 y los cut-offs aumentan de 30 a 111.
- Caída en seguimiento de instrucciones (IFEval strict 79,7 → 73,6) y en TriviaQA (74,2 → 68,4), con aumento de respuestas "confident-wrong" (21,2 → 25,9).
- El acuerdo top-1 con el padre baja al 80,95% y la divergencia KL es de 0,295, lo que indica desviaciones no triviales en la distribución de salida.
- No hay datos de idiomas soportados, sesgos ni riesgos de alucinación específicos en la información proporcionada.
- Licencia Apache 2.0: se permite uso comercial del código y pesos bajo las condiciones de dicha licencia, aunque el autor lo desaconseja para producción por su carácter experimental.
- Metadatos en Hugging Face sin pipeline declarado, 0 descargas y 0 likes; el repositorio debe considerarse de uso interno de investigación.
- El model card menciona etiquetas internas de contexto ("private", "cale-checkpoint", "region:us") que no constituyen garantías de soporte o mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Yaswanth-ampolu/qwen4-pruning-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit del padre citado: `96ea0a8503cae69ab63ba4710bce595e50d2998e`
- Script de restauración (ruta citada en el model card): `labs/qwen4/ops/run.py labs/qwen4/pipeline/restore_checkpoint.py`
- Manifiesto de checkpoints (ruta citada): `cale_manifest.json`
- Scorecards (ruta citada): `scorecards/`
