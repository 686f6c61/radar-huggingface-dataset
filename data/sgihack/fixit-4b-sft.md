# SGIHACK/fixit-4b-sft

## Resumen

FixIt-4B SFT es un ajuste fino supervisado (SFT) de Qwen3-4B-Instruct-2507, desarrollado por SGIHACK como parte de su participacion en la White Circle Halo Competition (track `ft-hf`, partner track `white-circle`). El modelo esta especializado en una tarea concreta: corregir bugs en funciones Python individuales, un escenario de "bug-fixing" de un solo paso sobre episodios sinteticos generados a partir de mas de 150 modulos Python escritos por LLMs. Con 4.022.468.096 parametros y licencia Apache-2.0, hereda la arquitectura transformer densa de Qwen3-4B y su ventana de contexto, aunque la model card no documenta explicitamente esta ultima.

El modelo se entrena con Halo 1.3.0 sobre un dataset sintetico (SGIHACK/fixit-0.5b-data) y se publica como checkpoint intermedio: el modelo enviado a la competicion es la etapa GRPO construida sobre este SFT (SGIHACK/fixit-4b-grpo-halo). Segun las mediciones del autor en el split de desarrollo (150 tareas de modulos no vistos en entrenamiento, best-of-3 con tests ocultos, 4 semillas), el SFT alcanza una media de 0.838 frente a 0.738 del modelo base, mientras que la etapa GRPO obtiene 0.833, estadisticamente equivalente.

Su relevancia es acotada y practica: sirve como referencia reproducible de un pipeline SFT para correccion de bugs y como punto de partida para quien quiera replicar o extender el trabajo. No es un modelo de proposito general ni compite en benchmarks amplios; su valor esta en el dominio especifico y en la trazabilidad del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplica un ajuste fino supervisado (SFT) con Halo 1.3.0. El dataset de entrenamiento es sintetico: episodios de correccion de bugs construidos a partir de mas de 150 modulos Python escritos por LLMs. El split se hace por modulo fuente, de forma que ninguna tarea de desarrollo comparte modulo con una tarea de entrenamiento, lo que reduce la fuga de informacion entre splits.

La innovacion metodologica destacable no esta en la arquitectura (que se mantiene intacta respecto al base) sino en el diseno del dataset y en la evaluacion: best-of-3 con tests ocultos y cuatro semillas para medir estabilidad. La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO en esta etapa; la etapa posterior (GRPO) se publica por separado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen3-4B-Instruct-2507.
- Correccion de bugs en funciones Python individuales: localizacion y reparacion de errores en el cuerpo de una funcion.
- Razonamiento de un solo paso sobre codigo: el modelo esta entrenado para episodios de bug-fix acotados, no para tareas multi-archivo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el alcance documentado es de una sola funcion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Correccion automatizada de funciones Python en pipelines de CI: dado un fallo en una funcion concreta y su test, el modelo propone un parche candidato que se valida contra tests ocultos, replicando el protocolo best-of-3 del autor.
- Asistente de revision de codigo en pull requests: integrado como paso previo a la revision humana, detecta y sugiere arreglos en funciones modificadas, reduciendo el ruido de errores triviales.
- Generacion de parches en herramientas de desarrollo tipo IDE: el modelo puede recibir el cuerpo de una funcion y su traza de error y devolver una version corregida, aprovechando su entrenamiento especifico en este formato.
- Dataset augmentation para entrenamiento de modelos de codigo: sirve como generador de pares bug-fix sinteticos que alimenten otros pipelines de SFT o evaluacion.
- Evaluacion de pipelines de bug-fixing: al ser reproducible con el comando documentado (`fixit/eval.py`), se puede usar como baseline controlado para comparar metodos de entrenamiento o de decodificacion.
- Investigacion en ajuste fino con Halo: el checkpoint y el dataset permiten estudiar el efecto del SFT frente a la etapa GRPO posterior, dado que el autor reporta resultados de ambas etapas.
- Formacion y demos: util para mostrar en un entorno docente como un modelo pequeno (4B) puede especializarse en una tarea acotada con datos sinteticos.

## Benchmarks y rendimiento

| Modelo | Split | Metrica | Resultado |
|---|---|---|---|
| FixIt-4B SFT | dev (150 tareas, modulos no vistos) | best-of-3 con tests ocultos, media de 4 semillas | 0.838 (0.853, 0.800, 0.853, 0.847) |
| Qwen3-4B-Instruct-2507 (base) | dev (mismo protocolo) | best-of-3 con tests ocultos | 0.738 |
| FixIt-4B GRPO | dev (mismo protocolo) | best-of-3 con tests ocultos | 0.833 |

Los datos son mediciones del propio autor; no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB en funcion de la longitud de contexto.
- En cuantizacion de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia comoda en BF16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FixIt-4B SFT | 4,02B | no disponible | Bug-fixing Python (SFT) | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Proposito general, instruct | Apache-2.0 | Hugging Face |
| FixIt-4B GRPO | ~4B | no disponible | Bug-fixing Python (GRPO) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos especializados en bug-fixing en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: solo corrige bugs en funciones Python individuales; no maneja tareas multi-archivo, refactorizaciones ni lenguajes distintos de Python.
- Entrenamiento sobre tareas sinteticas generadas por LLMs: el rendimiento en repositorios reales puede degradarse respecto a las cifras del split de desarrollo.
- Evaluacion limitada a modulos no vistos del propio dataset sintetico; no hay validacion en codigo de produccion ni en benchmarks publicos.
- Idioma: solo ingles segun la model card, lo que limita su uso en contextos en castellano.
- Riesgo de alucinacion: como todo modelo generativo, puede proponer parches sintacticamente validos pero semanticamente incorrectos; es imprescindible validar contra tests.
- Sesgos: no documentados por el autor; al derivar de Qwen3-4B hereda los sesgos del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset sintetico.
- El checkpoint publicado es intermedio (SFT); para el modelo de competicion debe usarse la etapa GRPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SGIHACK/fixit-4b-sft
- Modelo GRPO (etapa final): https://huggingface.co/SGIHACK/fixit-4b-grpo-halo
- Writeup de la competicion: https://huggingface.co/spaces/SGIHACK/fixit-4b-writeup
- Dataset: https://huggingface.co/datasets/SGIHACK/fixit-0.5b-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
