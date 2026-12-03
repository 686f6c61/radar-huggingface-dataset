# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.2500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.2500.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a actuar como agente en el entorno ALFWorld, un benchmark de tareas de manipulacion de texto en el que el agente debe completar objetivos mediante comandos en lenguaje natural. Lo publica el usuario `patrickamadeus` en Hugging Face y sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), combinando filas de expertos con reflexiones generadas por un modelo mayor (Qwen3.8-27B) a partir de resultados reales de acciones alternativas del modelo base.

El checkpoint liberado corresponde a la actualizacion 2.500 de un plan de 5.308 actualizaciones, es decir, 0,94 epocas sobre 42.457 filas de entrenamiento. El autor reporta una tasa de exito del 82,0% en 128 episodios del split `valid_seen` de ALFWorld. Es un modelo de investigacion sobre aprendizaje de agentes, no un modelo de proposito general: su interes esta en la receta de datos (reflexiones filtradas por resultado real) y en el hecho de que se publican los pesos intermedios, no solo el checkpoint final.

Arquitectura transformer decoder-only de 3.606.752.256 parametros, contexto de entrenamiento de 4.096 tokens y licencia Llama 3.2. El repositorio ocupa 7,2 GB e incluye unicamente pesos, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo del modelo base no indicado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bf16; no se listan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta varios idiomas, pero la model card no lo detalla) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Framework de entrenamiento | LlamaFactory (SFT, parametros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine, 3% warmup, seed 0 |
| Batch | 16 filas por actualizacion (4 por GPU) |
| Checkpoint | actualizacion 2.500 de 5.308 (0,94 epocas) |
| Filas de entrenamiento | 42.457 (21.335 de expertos + 21.122 de reflexion) |
| Descargas / likes | 34 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,6 mil millones de parametros, y se somete a un ajuste fino supervisado de parametros completos con LlamaFactory en bf16, usando gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 A100 de 40 GB. La perdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que todas las respuestas del agente son objetivos de entrenamiento, no solo la ultima. La longitud maxima de secuencia es de 4.096 tokens y el batch efectivo es de 16 filas por actualizacion.

El dataset combina dos fuentes. Por un lado, 21.335 filas de expertos extraidas de los walkthroughs dorados incluidos en los juegos de entrenamiento de ALFWorld (osunlp/early-experience, subdirectorio `alfworld/`). Por otro, 21.122 filas de reflexion generadas por Qwen3.8-27B (con el modo de razonamiento desactivado) siguiendo el prompt de la seccion 4.3 del paper: para cada estado experto, el modelo base propone acciones alternativas, cada una se ejecuta en el entorno y el modelo mayor escribe tres reflexiones a partir del resultado real. Una reflexion se conserva solo si esta completa, evita las palabras prohibidas del entorno y consigue que el modelo base llegue a la accion experta; se usa la primera que cumple los criterios y se descarta el estado si ninguna lo hace. Esta es la innovacion central de la receta: las reflexiones se filtran por su efecto medido en el entorno, no por juicio de un modelo.

El checkpoint publicado es el de la actualizacion 2.500 de un plan de 5.308, es decir, el entrenamiento no ha terminado (0,94 epocas). El autor indica que se guardaron checkpoints cada 500 actualizaciones y el ultimo, y que todos se evaluaron con el mismo protocolo. No hay conjunto de validacion separado del de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Capacidades

- Razonamiento secuencial y planificacion dentro de entornos textuales tipo ALFWorld: interpretar observaciones, elegir comandos y encadenar acciones hasta completar un objetivo.
- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Aprendizaje por experiencia temprana: el modelo ha visto reflexiones sobre consecuencias reales de acciones alternativas, lo que refuerza la correccion de acciones a un paso.
- Manejo de conversaciones multiturno con historial de acciones y observaciones, con perdida supervisada en todos los turnos.
- No hay evidencia en la informacion disponible de soporte especifico de tool calling, function calling, vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues: no documentadas en la model card.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir o extender la receta de "early experience" comparando este checkpoint con el modelo base y con el checkpoint final del mismo plan de entrenamiento.
- Evaluacion de agentes en ALFWorld: usar el modelo como politica de referencia con una tasa de exito reportada del 82,0% en `valid_seen` para calibrar nuevos entornos o variantes del benchmark.
- Generacion de datos sinteticos de trayectorias: el modelo puede producir rollouts etiquetados que sirvan para destilar un modelo menor o para aumentar el dataset de entrenamiento de otro agente.
- Estudio de filtrado de reflexiones: analizar el impacto del filtro por resultado real (completitud, palabras prohibidas, consecucion de la accion experta) frente a reflexiones generadas sin verificar.
- Prototipado de asistentes de tareas domesticas simuladas: entornos de texto donde el agente debe localizar objetos, transformarlos y colocarlos, como base para un sistema de planificacion mas amplio.
- Analisis de robustez y alucinacion en agentes: al ser un modelo de 3B ajustado sobre un unico benchmark, es util para medir como se degrada la politica fuera de distribucion.
- Fine-tuning posterior: al publicarse pesos completos en safetensors y con licencia Llama 3.2, sirve como punto de partida para otros entornos de agentes con el mismo formato de datos.

## Benchmarks y rendimiento

| Benchmark | Split | Episodios | Metrica | Resultado |
|---|---|---|---|---|
| ALFWorld | valid_seen | 128 | Tasa de exito | 82,0% |

Protocolo de evaluacion segun el autor: 128 episodios del split `valid_seen`, muestreados como hace la validacion de verl-agent (semillas de worker 1000+), maximo 50 pasos, temperatura 0,4 y top-p 1,0. Los juegos de test provienen del split de validacion de ALFWorld, separado de los juegos de entrenamiento. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; con 4.096 tokens de contexto y batch 1 es razonable planificar 10-12 GB.
- Cuantizacion a 8 bits: aproximadamente 3,6-4 GB de pesos; a 4 bits, alrededor de 2 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluacion con lotes grandes; para inferencia basta una RTX 4090 (24 GB) o incluso una RTX 3090/4080 en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM o TGI para servir el modelo en safetensors; llama.cpp u Ollama requieren conversion previa a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.2500.5308 | 3,6B | 4.096 (entrenamiento) | 82,0% (128 episodios) | llama3.2 | Pesos en HF, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo) | no disponible | llama3.2 | Publico en HF |
| Checkpoint final del mismo plan (5.308 actualizaciones) | 3,6B | 4.096 (entrenamiento) | no disponible | llama3.2 | No publicado en la informacion disponible |

La comparacion con otros agentes especificos para ALFWorld no esta disponible en la informacion proporcionada. El dato del contexto nativo del modelo base (128K tokens) procede de la documentacion de Llama 3.2 y no de la model card de este ajuste.

## Limitaciones y advertencias

- El checkpoint esta a mitad de entrenamiento (2.500 de 5.308 actualizaciones, 0,94 epocas); el autor no publica el resultado del checkpoint final, por lo que no se sabe si mejora o empeora el 82,0%.
- No existe conjunto de validacion separado del de test: los checkpoints se compararon sobre los mismos 128 episodios, de modo que la puntuacion del mejor checkpoint es optimista.
- El modelo esta especializado en ALFWorld; su rendimiento en tareas generales de texto o en otros entornos de agentes no esta documentado y probablemente se degrade.
- Riesgo de alucinacion y de comandos invalidos fuera de la distribucion de estados vistos durante el entrenamiento.
- Sesgos: no se documenta ninguna evaluacion de sesgos, toxicidad ni comportamiento en idiomas distintos del ingles del benchmark.
- La licencia llama3.2 impone las condiciones de la licencia comunitaria de Llama 3.2, incluida la politica de uso aceptable; conviene revisarla antes de cualquier uso comercial.
- Las reflexiones de entrenamiento fueron generadas por Qwen3.8-27B, un modelo de terceros, lo que puede introducir sesgos o errores sistematicos en la politica aprendida.
- El repositorio solo contiene pesos, sin estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde este punto.
- No se incluyen versiones cuantizadas, plantillas de chat ni scripts de evaluacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.2500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de datos de early experience: https://huggingface.co/datasets/osunlp/early-experience
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
