# princeton-halo/ministral-3-3b-libero-command-flow-sft

## Resumen

Ministral 3B command-flow policy es un modelo de politica robotica (vision-lenguaje-accion) obtenido tras un ajuste supervisado (SFT) sobre el backbone Ministral 3B. Lo desarrolla el equipo princeton-halo en el marco de la competicion White Circle Halo, y esta disenado para resolver tareas de manipulacion en el benchmark LIBERO, en concreto las suites LIBERO-Spatial y LIBERO-Object. El modelo combina un backbone de lenguaje de 3.000 millones de parametros con un "action expert" que genera comandos y predice acciones continuas mediante flow matching.

El problema que resuelve es el control de un agente robotico a partir de instrucciones en lenguaje natural y observaciones visuales: el modelo produce tanto comandos simbolicos como trayectorias de accion continuas, lo que lo hace util como politica de extremo a extremo en entornos simulados. Es relevante ahora porque sirve como politica base (parent policy) para experimentos posteriores de aprendizaje por refuerzo (GRPO) sobre el mismo backbone, y porque publica de forma transparente los resultados de una evaluacion pareada de diez semillas.

El modelo se distribuye en formato safetensors con pesos FP32, tiene licencia Apache 2.0 y un tamano de repositorio de 15,7 GB. No se dispone de informacion sobre longitud de contexto ni sobre idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Ministral 3B) + action expert con flow matching |
| Parametros totales | 3.000 millones (backbone); parametros del action expert no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (export en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo es una politica vision-lenguaje-accion construida sobre el backbone Ministral 3B, al que se anade un action expert entrenado con flow matching. La politica genera comandos y predice acciones continuas; el action expert recibe ademas caracteristicas numericas de los comandos. El entrenamiento se realizo con el framework Halo (run 19451763), ajustando conjuntamente el backbone y el action expert durante una epoca sobre las suites LIBERO-Spatial y LIBERO-Object. El conjunto de entrenamiento contenia 29.222 ventanas, incluyendo 533 ventanas de recuperacion y 2.751 ventanas de primitivas de movimiento y pinza.

El ajuste partio del checkpoint de recuperacion en el paso 75 y de un action expert de flow preexistente. Se uso FP32, tamano de lote 4, ocho pasos de acumulacion de gradiente y 914 actualizaciones del optimizador. El schedule inicial aplico un 3 % de warmup seguido de decaimiento coseno, con tasas de aprendizaje maximas de 1e-5 para el backbone y 1e-4 para el experto. El modelo exporta el backbone entrenado en FP32, los ficheros del procesador, la cabeza de accion y los limites de normalizacion; no incluye el estado del optimizador.

## Capacidades

- Generacion de comandos simbolicos a partir de instrucciones en lenguaje natural y observaciones visuales.
- Prediccion de acciones continuas mediante flow matching para control robotico.
- Integracion de caracteristicas numericas de comando en el action expert.
- Ejecucion de tareas de manipulacion en las suites LIBERO-Spatial y LIBERO-Object.
- Soporte de evaluacion en bucle cerrado con muestreo estocastico de politica (multiples semillas).
- Compatibilidad con el ecosistema Halo (`halo-vlm-command-flow/1` y `halo-libero-command-features/1`).
- Soporte de aprendizaje por refuerzo posterior (variantes GRPO publicadas como revisiones).
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni thinking mode.

## Casos de uso

- Investigacion en politicas roboticas de extremo a extremo: el modelo sirve como punto de partida para experimentos de SFT y RL en manipulacion simulada, con recetas y registros de evaluacion publicados en el fork de Halo del equipo.
- Reproduccion de resultados en LIBERO: permite replicar la evaluacion pareada de diez semillas sobre las suites Spatial y Object, usando el script `collect_rollouts.py` con `--policy command_flow_expert`.
- Linea base para GRPO: las revisiones `grpo-2e-6` y `grpo-5e-7` permiten comparar el efecto del ajuste por refuerzo frente a los pesos SFT de `main`.
- Estudio de flow matching en control: el action expert con sampler Flow-SDE (10 pasos de denoising, schedule `sqrt_tau` a escala 0.4) es un caso concreto para analizar la calidad de generacion de acciones.
- Desarrollo de pipelines de evaluacion cerrada: el modelo encaja en infraestructuras que ejecutan episodios en bucle cerrado con horizonte de 220 pasos y 8 acciones por decision.
- Formacion y docencia en robotica con IA: por su tamano de 3B y licencia Apache 2.0, puede usarse como ejemplo didactico de politica vision-lenguaje-accion sobre benchmarks estandar.
- Reutilizacion del backbone: el backbone Ministral 3B puede aprovecharse para otras tareas de lenguaje dentro del mismo ecosistema Halo.

## Benchmarks y rendimiento

| Suite | `main` (SFT) | `grpo-5e-7` | Ganancias / perdidas |
|---|---:|---:|---:|
| LIBERO-Spatial | 75/200 | 74/200 | 8 / 9 |
| LIBERO-Object (sin RL sobre Object) | 116/200 | 116/200 | 4 / 4 |

La evaluacion pareada uso 20 arranques (estados iniciales 0 y 1 de las diez tareas) bajo diez semillas de muestreo de politica (11, 23, 31, 41, 53, 61, 71, 83, 97, 109), un episodio en bucle cerrado por combinacion y ruido emparejado por decision. En la inicializacion, la politica SFT resolvio 8 de 20 episodios Spatial en los estados iniciales 0 y 1. El autor senala que una ganancia de un exito sobre estas 20 inicializaciones es evidencia insuficiente para establecer una mejora fiable. No se publican resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el export es FP32 con un repositorio de 15,7 GB, por lo que la inferencia en FP32 requiere del orden de 16 GB o mas de VRAM; no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponibles en la documentacion; por tamano, una GPU con 24 GB o mas (RTX 4090, A100, H100) es un punto de partida razonable, aunque no esta confirmado por el autor.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en FP32 segun el tamano del export, si bien no hay confirmacion oficial.
- Opciones de despliegue: el modelo se carga mediante Halo (`resolve_libero_flow_family(...).load(directory, device="cpu")`) y se ejecuta con `collect_rollouts.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| princeton-halo/ministral-3-3b-libero-command-flow-sft | 3B (backbone) | no disponible | Politica robotica LIBERO | Apache 2.0 | Hugging Face (repo publico, requiere token) |
| princeton-halo/ministral_3b_checkpoint_250_recovery_checkpoint_75 | 3B | no disponible | Checkpoint base de recuperacion | no disponible | Hugging Face (repo privado) |
| Variantes GRPO del mismo modelo (`grpo-2e-6`, `grpo-5e-7`) | 3B (backbone) | no disponible | Politica robotica LIBERO | Apache 2.0 | Hugging Face (revisiones del mismo repo) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que la mejora de GRPO (9/20 frente a 8/20 en Spatial) es demasiado pequena para considerarse una mejora fiable.
- El modelo esta entrenado y evaluado exclusivamente en entornos simulados LIBERO; no hay evidencia de transferencia a robot real.
- La carga requiere autenticacion con Hugging Face y acceso al repositorio privado del checkpoint base para verificar el procesador fijado.
- El export omite el estado del optimizador, por lo que no permite reanudar el entrenamiento exactamente donde se dejo.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; al ser una politica robotica, estos riesgos se manifiestan como fallos de ejecucion mas que como texto incorrecto.
- La licencia Apache 2.0 permite uso comercial, pero la licencia original del backbone se incluye en `backbone/LICENSE` y debe revisarse por separado.
- El numero de descargas (2) y de likes (0) indica que el modelo es muy reciente y apenas validado por la comunidad.
- No se dispone de informacion sobre cuantizaciones, contexto o idiomas, lo que limita su evaluacion fuera del pipeline Halo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/princeton-halo/ministral-3-3b-libero-command-flow-sft
- Revision GRPO 2e-6: https://huggingface.co/princeton-halo/ministral-3-3b-libero-command-flow-sft/tree/grpo-2e-6
- Revision GRPO 5e-7: https://huggingface.co/princeton-halo/ministral-3-3b-libero-command-flow-sft/tree/grpo-5e-7
- Checkpoint base (repo privado): https://huggingface.co/princeton-halo/ministral_3b_checkpoint_250_recovery_checkpoint_75
- Release fijada del procesador: https://huggingface.co/princeton-halo/ministral_3b_checkpoint_250_recovery_checkpoint_75/tree/27222d0cd7ae7aece552d91ec1099fbf71f7fe10
- Framework Halo: https://github.com/whitecircle/halo
