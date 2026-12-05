# voidful/barbet-1b-base-agent-sft-tw-fullft

## Resumen

Barbet 1B Agent SFT TW Full Fine-Tune es un ajuste fino supervisado de pesos completos sobre el modelo base OpenFormosa/barbet-1b-base, desarrollado por el usuario voidful. El objetivo es dotar a un modelo pequeno de 1.264 millones de parametros de capacidades de agente y uso de herramientas (tool use) orientadas al chino tradicional de Taiwan (zh-Hant) y al ingles. Se trata de un artefacto de exploracion reproducible, no de un modelo de produccion.

El modelo parte de la familia Barbet de OpenFormosa, con codigo de modelado propio (custom code) y el tokenizador PangolinTokenizer. El entrenamiento se realizo sobre el dataset voidful/agent-sft con ajuste fino de parametros completos (no LoRA ni QLoRA) usando Axolotl, Transformers y FSDP sobre un nodo de 8 GPU H200.

Su relevancia es limitada pero concreta: documenta de forma transparente un pipeline completo de ajuste de agente en un modelo de 1B para una lengua de bajos recursos como el chino tradicional de Taiwan, incluyendo configuraciones, manifiestos de filtrado y resultados de evaluacion en bruto. La mejora medida en el benchmark objetivo es marginal, lo que el propio autor reconoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Barbet, codigo de modelado propio) |
| Parametros totales | 1.264.678.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se menciona una pasada de continuacion seq2048) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | zh (zh-Hant), en |
| Licencia | other |
| Formato de pesos | safetensors |
| Tamano del repo | 2.5 GB |
| Modelo base | OpenFormosa/barbet-1b-base |
| Tokenizador | OpenFormosa/PangolinTokenizer |
| Dataset de entrenamiento | voidful/agent-sft |
| Metodo de entrenamiento | Full-parameter SFT (Axolotl + Transformers + FSDP) |

## Arquitectura y entrenamiento

El modelo es un transformer de 1.264 millones de parametros con codigo de modelado propio de la familia Barbet, lo que obliga a cargarlo con `trust_remote_code=True`. El tokenizador procede de OpenFormosa/PangolinTokenizer. No se detalla en la informacion disponible la composicion exacta de capas, atencion ni el numero de tokens de entrenamiento.

El ajuste fino se realizo sobre el dataset voidful/agent-sft con entrenamiento supervisado de parametros completos, usando Axolotl sobre Transformers con FSDP en un nodo Slurm de 8 GPU H200. El conjunto de datos se filtro para conservar ejemplos con al menos un turno de asistente entrenable, un turno final de asistente y una longitud de conversacion acotada, evitando conversaciones atipicas muy largas que bloqueaban el preprocesamiento. El checkpoint final seleccionado es el checkpoint-100 de la ola wave003a, limpiado del artefacto FSDP para carga de inferencia normal. Se realizaron olas de continuacion con contexto mas largo (wave003a) y con mayor utilizacion de GPU (wave003b). El modelo juez usado para la evaluacion principal fue google/gemma-4-31B-it.

## Capacidades

- Generacion de texto conversacional en chino tradicional de Taiwan e ingles.
- Uso de herramientas y function calling, segun el dataset de entrenamiento agent-sft.
- Razonamiento multi-paso orientado a tareas de agente.
- Soporte de plantilla de chat mediante chat_template.jinja.
- Capacidad multilingue limitada a zh-Hant y en.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Prototipado de agentes en chino tradicional: sirve como banco de pruebas de bajo coste para validar flujos de tool calling antes de escalar a modelos mayores.
- Investigacion sobre ajuste fino de agentes en lenguas de bajos recursos: el repositorio incluye configuraciones de Axolotl, manifiestos de filtrado y resultados de evaluacion en bruto, utiles para reproducir el pipeline.
- Asistente conversacional ligero en entornos con recursos limitados: con 1.264 millones de parametros puede desplegarse en hardware modesto para tareas de dialogo acotadas.
- Evaluacion comparativa de tecnicas de entrenamiento: las olas wave002a, wave003a y wave003b permiten estudiar el efecto de contexto mas largo y mayor utilizacion de GPU sobre el rendimiento.
- Generacion de respuestas de soporte en zh-Hant: adecuado para experimentos de atencion automatizada donde la precision no sea critica.
- Base para posteriores ajustes: al ser un full fine-tune publico, puede servir como punto de partida para especializaciones adicionales en dominios concretos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la suite voidful/claw-eval-zh con `--language tw`, expresados como suma de `grading.mean` por tarea.

| Candidato | Suite de evaluacion | Puntuacion |
|---|---|---:|
| OpenFormosa/barbet-1b-base | automated TW quick eval | 2.755 / 25 |
| wave002a checkpoint-100 | automated TW quick eval | 2.790 / 25 |
| wave003a checkpoint-50 | automated TW quick eval | 2.790 / 25 |
| wave003a checkpoint-100 | automated TW quick eval | 2.790 / 25 |
| wave003a checkpoint-150 | automated TW quick eval | 2.790 / 25 |
| wave003a checkpoint-200 | automated TW quick eval | 2.790 / 25 |
| wave003b checkpoint-50 | automated TW quick eval | 2.790 / 25 |
| wave003b checkpoint-100 | automated TW quick eval | 2.790 / 25 |
| wave003b checkpoint-150 | automated TW quick eval | 2.790 / 25 |
| wave002a checkpoint-100 | all/core TW judge eval | 1.267 / 20 |
| wave003a checkpoint-100 | all/core TW judge eval | 1.267 / 20 |

El rendimiento se estanca tras la primera mejora de wave002a. Las continuaciones con contexto mas largo y mayor utilizacion de GPU no mejoran la puntuacion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.5 a 3 GB en fp16 para los 1.264 millones de parametros, mas overhead de activaciones y cache KV.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090).
- GPU recomendadas para entrenamiento: el autor uso un nodo de 8 GPU H200 con FSDP; para inferencia basta una sola GPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` es el metodo documentado. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el codigo de modelado es personalizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| voidful/barbet-1b-base-agent-sft-tw-fullft | 1.264 M | no disponible | zh-Hant, en | other | Agente SFT zh-TW |
| OpenFormosa/barbet-1b-base | no disponible | no disponible | zh-Hant, en | other | Base general zh-TW |
| Qwen2.5-1.5B-Instruct | 1.500 M aprox. | 32K aprox. | multilingue | Apache 2.0 | Instruccion general |
| Llama-3.2-1B-Instruct | 1.200 M aprox. | 128K aprox. | multilingue | Llama 3.2 Community | Instruccion general |

Los datos de los modelos comparables no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards. La principal diferencia de este modelo es su especializacion en zh-Hant y su naturaleza de artefacto reproducible de investigacion, frente a alternativas de proposito general con licencias mas permisivas.

## Limitaciones y advertencias

- La ganancia en el benchmark es marginal (de 2.755 a 2.790 sobre 25) y las puntuaciones absolutas siguen siendo bajas; el autor lo califica explicitamente como no listo para produccion.
- Riesgo elevado de alucinacion y de respuestas incorrectas en tareas de agente complejas dado el tamano reducido y las puntuaciones obtenidas.
- Requiere `trust_remote_code=True` por el codigo de modelado personalizado, lo que implica ejecutar codigo del repositorio y anade superficie de riesgo.
- Licencia "other" heredada del modelo base, tokenizador y dataset; es necesario revisar los terminos upstream antes de redistribuir o usar comercialmente.
- Soporte limitado a zh-Hant e ingles; no se garantiza calidad en otras lenguas.
- Longitud de contexto no documentada con claridad; solo se menciona una pasada de continuacion seq2048.
- Sesgos conocidos: no documentados en la informacion disponible.
- No hay soporte confirmado en runtimes de inferencia optimizados (vLLM, llama.cpp, Ollama), lo que limita su despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/voidful/barbet-1b-base-agent-sft-tw-fullft
- Modelo base: https://huggingface.co/OpenFormosa/barbet-1b-base
- Tokenizador: https://huggingface.co/OpenFormosa/PangolinTokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/voidful/agent-sft
- Suite de evaluacion: https://huggingface.co/datasets/voidful/claw-eval-zh
- Modelo juez: https://huggingface.co/google/gemma-4-31B-it
- Web de OpenFormosa: https://openformosa.com/community/#thanks
