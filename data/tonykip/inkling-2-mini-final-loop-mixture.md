# Tonykip/inkling-2-mini-final-loop-mixture

## Resumen

`Tonykip/inkling-2-mini-final-loop-mixture` es un adaptador de investigación publicado por el usuario Tonykip que implementa, sobre el modelo base `thinkingmachines/Inkling-2-Mini-Base` (un MoE disperso con bucle de 27B parámetros), la técnica de "Final-Loop Mixture" descrita en el paper `arXiv:2612.04683` de la Universidad de Princeton. La idea es dividir la última pasada del bucle en dos ramas paralelas en lugar de añadir una pasada secuencial adicional, reclutando expertos nuevos del router sin duplicar pesos del backbone.

El adaptador es extremadamente ligero: 15,93 millones de parámetros entrenables (30,4 MB en bf16), con el 100% del backbone de 27B congelado. Se entrenó sobre 614K tokens de FineWeb-Edu en unos 29 minutos en una NVIDIA DGX Spark (GB10), y reporta mejoras de perplejidad de -2,65% en held-out respecto al baseline de 3 bucles, con -10,65% en el 10% de tokens más difíciles.

Es relevante porque demuestra que la técnica de branching del bucle final escala a modelos MoE de 27B (54 veces más grandes que los 150M-500M densos del paper original) y que en un MoE disperso la rama paralela activa 16,1 expertos nuevos por token sin coste adicional de memoria de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped sparse MoE (transformer con bucle), 128 expertos enrutados por capa, top-8 activos, 12 capas intermedias repetidas 3 veces; adaptador Final-Loop Mixture con gate pre-loop y offset de 15,9M parámetros |
| Parametros totales | 15.932.162 (solo el adaptador; el backbone base tiene 27B) |
| Parametros activos | top-8 de 128 expertos por capa (backbone); adaptador denso de 15,9M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`adapters/final_loop_mixture_base27b.pt`) y safetensors en el repo |

## Arquitectura y entrenamiento

El backbone `Inkling-2-Mini-Base` es un MoE disperso con bucle: 128 expertos enrutados por capa, top-8 activos por token, y 12 capas intermedias que se ejecutan 3 veces (L=3). El adaptador añade un offset aprendido y un gate pre-loop que, antes de la tercera pasada, decide si bifurcar el estado oculto hacia una segunda rama paralela (K=2) o mantener la ruta única. Solo se entrenan los 15,93M parámetros del adaptador y el gate; el backbone permanece congelado al 100%.

El entrenamiento se realizó sobre 614K tokens de FineWeb-Edu durante aproximadamente 29 minutos en una NVIDIA DGX Spark (GB10). Se comparó contra controles: offset aleatorio congelado (L=3, K=2), adaptador secuencial de cuarta pasada con parámetros emparejados (L=4), y un readout-only MoS sin reejecución del bucle. La innovación destacable es que la rama paralela, al desplazar el estado oculto antes de la pasada 3, provoca que el router reclute 16,1 activaciones de expertos nuevos por token en las 12 capas del bucle final (divergencia Jaccard top-8 del 26,8%) sin duplicar pesos. También se implementa un gate dinámico que solo activa la rama B en el 30% de tokens más inciertos, reteniendo el 90,8% de la ganancia de perplejidad con un 15,6% de decodificación más rápida por token que un cuarto bucle secuencial.

## Capacidades

- Modelado de lenguaje y reducción de perplejidad en dominios de texto (FineWeb-Edu, WikiText-103).
- Razonamiento sobre código Python y demostraciones matemáticas (evaluado en los corpora OOD del autor).
- Gate dinámico de incertidumbre por token (pre-loop gating) para activación selectiva de la rama paralela.
- Medición de divergencia de router MoE por capa (Jaccard top-8).
- Inferencia con caché KV en batch-1 (latencia medida por el autor).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Investigación sobre arquitecturas con bucle (looped language models): el adaptador sirve como reproducción escalada del paper `arXiv:2612.04683` sobre un MoE de 27B, permitiendo validar la hipótesis "branch wider > loop deeper" en un régimen 54 veces mayor que el original.
- Experimentos de enrutamiento MoE: medir cuántos expertos nuevos se activan al perturbar el estado oculto antes de la última pasada del bucle, útil para estudiar la capacidad ociosa de routers en MoE dispersos.
- Reducción de perplejidad en dominios de texto de alta dificultad: aplicar el gate selectivo sobre el 10% de tokens más inciertos para obtener -10,65% de PPL en esos tokens con un coste de cómputo acotado.
- Aceleración de decodificación en modelos con bucle: usar el gate pre-loop para activar la rama B solo en el 30% de tokens, logrando un 15,6% de velocidad extra por token frente a un cuarto bucle secuencial.
- Estudio de eficiencia de adaptadores post-hoc: el caso muestra que un adaptador de 30,4 MB (0,06% del tamaño del backbone) puede mejorar el rendimiento sin reentrenar el modelo base, útil como metodología para fine-tuning ligero en producción.
- Benchmarking de controles experimentales: los scripts incluidos (`01_stage_corpora_and_probe_inkling27b.py`, `02_train_and_eval_base27b_mixture.py`) permiten reproducir barridos L=1..4 y comparar contra offset aleatorio, readout-only y adaptador secuencial emparejado.

## Benchmarks y rendimiento

Resultados reportados por el autor en held-out FineWeb-Edu (81.920 tokens disjuntos), con el backbone de 27B congelado al 100%:

| Configuracion | Parametros entrenables | PPL held-out | ΔPPL vs. L=3 plano |
|---|---|---|---|
| Plain L=3 (baseline stock) | 0 | 9,0680 | 0,00% |
| Plain L=4 (cuarto bucle zero-shot) | 0 | 10,6366 | +17,30% (peor) |
| Control: offset aleatorio congelado (L=3, K=2) | 0 | 9,0707 | +0,03% |
| Control: readout-only MoS (sin reejecutar bucle) | 15,9M (30,4 MB) | 8,9511 | -1,29% |
| Control: L=4 secuencial entrenado | 15,9M (30,4 MB) | 8,9492 | -1,31% |
| Final-Loop Mixture (L=3, K=2, gate 50/50) | 15,9M (30,4 MB) | 8,8725 | -2,15% |
| Final-Loop Mixture (L=3, K=2, gate aprendido) | 15,9M (30,4 MB) | 8,8278 | -2,65% |

El autor indica que la configuración con gate aprendido gana en 4 de 4 dominios ID y OOD, con -10,65% en el 10% de tokens más difíciles y una reducción de entropía de -0,020 nats en tokens difíciles. Los resultados crudos por dominio (FineWeb-Edu, WikiText-103, Python Code, Math Proofs) están en `results_01_base27b_loop_sweep.json` y `results_02_base27b_final_loop_mixture.json`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el backbone de 27B en bf16 requiere aproximadamente 54 GB de VRAM; el adaptador añade solo 30,4 MB. El autor indica un requisito de GPU única con >= 64 GB unificados o VRAM.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el hardware usado por el autor; también cabría en A100 80GB, H100 80GB o GPUs con >= 64 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16 sin cuantización del backbone; no se documentan opciones de cuantización del backbone en la información disponible.
- Opciones de despliegue: el autor usa PyTorch con `transformers`, `datasets`, `safetensors` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta que el gate selectivo decodifica un 15,6% más rápido por token que un cuarto bucle secuencial en batch-1 con caché KV. No se dan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonykip/inkling-2-mini-final-loop-mixture (adaptador) | 15,9M sobre backbone de 27B | no disponible | PPL 8,8278 en FineWeb-Edu held-out (-2,65% vs. L=3) | MIT | Hugging Face |
| thinkingmachines/Inkling-2-Mini-Base | 27B (MoE disperso, top-8/128, bucle L=3) | no disponible | PPL 9,0680 en FineWeb-Edu held-out (baseline) | no disponible | Hugging Face |
| Inkling-2-Mini L=4 secuencial (control del autor) | 27B + 15,9M adaptador | no disponible | PPL 8,9492 (-1,31% vs. L=3) | MIT (adaptador) | Reproducible con scripts del repo |
| Inkling-2-Mini con gate 50/50 (variante del autor) | 27B + 15,9M adaptador | no disponible | PPL 8,8725 (-2,15% vs. L=3) | MIT (adaptador) | Reproducible con scripts del repo |

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar el backbone `thinkingmachines/Inkling-2-Mini-Base` de 27B (aproximadamente 54 GB en bf16), lo que limita su uso a hardware con >= 64 GB de VRAM o memoria unificada.
- Las evaluaciones se limitan a perplejidad en FineWeb-Edu, WikiText-103, Python Code y Math Proofs; no hay benchmarks de tareas (MMLU, HumanEval, GSM8K) ni evaluación de instrucciones o alineación.
- El modelo base es un modelo de lenguaje preentrenado (no un modelo instruct), por lo que no se documenta comportamiento en diálogo, tool calling ni agentes.
- No se documentan idiomas soportados ni sesgos conocidos; el entrenamiento del adaptador se hizo solo con FineWeb-Edu en inglés.
- La licencia MIT cubre el adaptador, pero la licencia del backbone `Inkling-2-Mini-Base` no está disponible en la información proporcionada y debe verificarse antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 21 de diciembre de 2026; es un artefacto de investigación no validado por terceros.
- No se documentan opciones de cuantización del backbone ni despliegue en vLLM, llama.cpp u Ollama, por lo que la ruta de producción no está cubierta.
- El gate selectivo solo se evaluó en batch-1 con caché KV; no hay datos de throughput en batch mayor ni de latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonykip/inkling-2-mini-final-loop-mixture
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Paper de referencia: https://arxiv.org/abs/2612.04683
- Serie de experimentos (1. Loop Dynamics & Period-3 Clock Audit): https://huggingface.co/datasets/Tonykip/inkling-2-mini-loop-dynamics-audit
- Serie de experimentos (2. Gate-Only Variable-Loop Adapter): https://huggingface.co/Tonykip/inkling-2-mini-base-varloop-gate-adapter
