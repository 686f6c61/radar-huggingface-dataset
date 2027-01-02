# SlowGuess/ABForge-Qwen3-8B-Task2

## Resumen

ABForge-Qwen3-8B-Task2 es un checkpoint de la familia ABForge, un pipeline de post-entrenamiento orientado al diseno de experimentos de ablacion fundamentados en articulos cientificos. Lo desarrolla el usuario SlowGuess a partir de Qwen/Qwen3-8B como modelo base, y se especializa en la tarea "Task 2: Ablation Experiment Synthesis": dado el contexto de un paper y un objetivo, genera un plan detallado y controlado de experimentos de ablacion (objetivo, configuracion, variantes, protocolos fijos y metricas).

El modelo se ha post-entrenado con el pipeline completo de ABForge: ajuste supervisado (SFT) sobre Qwen3-8B seguido de GRPO guiado por rubrica (SFT → GRPO), usando filas especificas de un dataset derivado de papers publicados. Con 8.190.735.360 parametros (aproximadamente 8,2B), licencia Apache-2.0 y pesos en formato safetensors, es un modelo de texto en ingles cuyo interes principal es metodologico: demuestra una receta reproducible de SFT + RL para razonamiento experimental en LLM, acompanada de un benchmark propio (Ablation-Eval) y codigo de evaluacion abierto.

Es relevante ahora porque cubre una tarea poco habitual (sintetizar disenos de ablacion controlados) y ofrece checkpoints intermedios (SFT y RL) que permiten estudiar el efecto aislado de cada etapa del post-entrenamiento, algo poco frecuente en modelos pequenos de uso academico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); detalles internos no disponibles en la model card |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; la evaluacion oficial usa bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); repo de 16,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer de 8,2B parametros, y se post-entrena con el pipeline ABForge en dos fases: primero SFT sobre las filas etiquetadas `in_sft_task2` del dataset `SlowGuess/abforge-data` y despues GRPO con recompensa guiada por rubrica sobre las filas `in_rl_task2`. El dataset deriva de papers de investigacion publicados (que mantienen sus licencias originales) y la evaluacion se realiza con Ablation-Eval (`eval/ablationbench_200.jsonl`), un conjunto de 200 casos puntuado con una rubrica fija de 10 items mediante un juez externo configurable (JUDGE_API_BASE, JUDGE_API_KEY, JUDGE_MODEL).

La innovacion destacable no es arquitectonica sino de metodologia: se publican checkpoints separados para SFT y RL, lo que permite ablacionar el efecto de la fase de RL sobre la calidad de los planes de ablacion generados. La inferencia de referencia usa bf16, `device-map auto`, muestreo determinista (temperature 0.0) y maximo de 4096 tokens nuevos, con parada en la etiqueta de cierre `</Proposed_Plan>`. No se han publicado detalles sobre la composicion exacta del dataset, el numero de tokens de entrenamiento ni hiperparametros de GRPO.

## Capacidades

- Generacion de texto en ingles con foco en razonamiento cientifico y diseno experimental.
- Sintesis de planes de ablacion: produce objetivo, configuracion experimental, variantes, protocolos fijos y metricas a partir del contexto de un paper y un objetivo dado.
- Generacion estructurada en secciones delimitadas por etiquetas (p. ej. `</Proposed_Plan>` como marcador de parada).
- Evaluacion reproducible mediante rubrica de 10 items y juez LLM externo.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo declara solo ingles.

## Casos de uso

- Replicacion de ablaciones en revision de papers: dado el contexto del articulo y un objetivo, el modelo propone variantes de ablacion y metricas fijas, acelerando la revision tecnica de estudios donde falta una ablacion bien controlada.
- Diseno experimental asistido en laboratorios de ML: investigadores introducen el resumen del sistema y obtienen un plan estructurado (setup, variantes, protocolo) que sirve como punto de partida antes de ejecutar experimentos.
- Generacion de apendices metodologicos: el modelo produce planes de ablacion listos para convertirse en secciones de planes de reproduccion o documentacion interna.
- Estudio del efecto del RL post-SFT: comparando este checkpoint con ABForge-Qwen3-8B-Task2-SFT y -RL se puede cuantificar cuanto aporta GRPO a la calidad de los disenos generados.
- Evaluacion automatizada de disenos experimentales: combinado con el juez LLM y la rubrica del repositorio Abforge, sirve para puntuar propuestas de ablacion en curso.
- Material docente en cursos de metodologia experimental: los planes generados sirven como ejemplos (y contraejemplos) de diseno controlado para discutir criterios de validez.
- Inferencia por lotes de bajo coste en GPU unica: el modelo de ~8B en bf16 cabe en GPUs consumer de gama alta, lo que facilita generar predicciones sobre Ablation-Eval sin infraestructura de cluster.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe la metodologia de evaluacion (Ablation-Eval, 200 casos, rubrica fija de 10 items con juez LLM) y el comando para reproducirla, pero no incluye tablas de puntuaciones.

## Requisitos de hardware

- Inferencia en bf16: pesos de 16,4 GB en el repo; se necesitan al menos ~17-18 GB de VRAM, lo que encaja en RTX 4090 (24 GB) y A10G/L4 (24 GB); en A100/H100 (40-80 GB) se puede ejecutar con margen amplio.
- Cuantizacion a 8 bits (~9-10 GB) o 4 bits (~5-6 GB): cabe en GPUs consumer como RTX 4060 Ti 16 GB, RTX 3070/4070 (8-12 GB) segun el esquema; no se han publicado fichas cuantizadas oficiales del autor.
- Generacion larga: la configuracion de referencia usa `--max-new-tokens 4096`, por lo que conviene reservar VRAM para la KV cache en funcion del contexto real del prompt; la longitud de contexto no esta documentada.
- Despliegue: transformers (libreria declarada) con `device-map auto` y bf16; el tag text-generation-inference y endpoints_compatible sugieren compatibilidad con TGI; llama.cpp u Ollama no estan confirmados por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el pipeline de evaluacion oficial es por lotes y determinista (temperature 0.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ABForge-Qwen3-8B-Task2 | ~8,2B | No disponible | Diseno de ablaciones (SFT+GRPO) | Apache-2.0 | HF (85 descargas) |
| ABForge-Qwen3-8B-Task2-SFT | No disponible | No disponible | Misma tarea, solo SFT | Apache-2.0 (heredada) | HF (mismo autor) |
| ABForge-Qwen3-8B-Task2-RL | No disponible | No disponible | Misma tarea, checkpoint RL | Apache-2.0 (heredada) | HF (mismo autor) |
| Qwen/Qwen3-8B (modelo base) | ~8,2B | No disponible en esta ficha | Uso general | Apache-2.0 | HF |

No se conocen modelos publicos comparables especializados en sintesis de disenos de ablacion; la comparativa mas util es interna (variantes SFT y RL) y frente al modelo base.

## Limitaciones y advertencias

- El modelo declara solo ingles: prompts o contextos de papers en castellano pueden degradar la calidad.
- Las tasas de alucinacion no estan medidas en la informacion disponible; al generar planes experimentales puede proponer variantes o metricas no presentes en el paper de entrada.
- La evaluacion depende de un juez LLM externo configurable, lo que introduce variacion entre ejecuciones y hace dificil comparar resultados entre laboratorios si no se fija el mismo juez.
- El dataset de entrenamiento deriva de papers publicados con licencias originales; aunque el checkpoint es Apache-2.0, el uso de salidas que reproduzcan contenido de terceros requiere revision.
- La longitud de contexto no esta documentada: no se debe asumir un tamano concreto sin probarlo contra el modelo base Qwen3-8B.
- El modelo tiene un uso muy especifico (Task 2) y 85 descargas; esta poco validado por la comunidad y no se han publicado benchmarks numericos.
- Los pesos ocupan 16,4 GB, por lo que el despliegue en consumer GPU requiere cuantizacion propia (no hay cuantizaciones oficiales del autor).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-Task2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint SFT: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-Task2-SFT
- Checkpoint RL: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-Task2-RL
- Dataset: https://huggingface.co/datasets/SlowGuess/abforge-data
- Codigo: https://github.com/SlowGuess/Abforge
- Paper: https://huggingface.co/papers/2612.49973
