# ProjectAfterday/PollikAI-1.1

## Resumen

PollikAI 1.1 es un modelo de lenguaje conversacional en ingles de 97.536.768 parametros, desarrollado por ProjectAfterday (el autor se identifica en la model card como Sylbobek). Se trata de un transformer decoder-only de 12 capas y 12 cabezas de atencion, con anchura oculta de 768 y capa feed-forward de 3.072, entrenado desde inicializacion aleatoria en una unica NVIDIA GeForce RTX 5060. La version 1.1 parte del checkpoint congelado RC5 Solo (H40) e interpola los pesos de RC4 (60%) con una variante C ajustada adicional (40%), generando todas las respuestas con una sola red sin routing, adaptadores ni respuestas programadas.

El modelo esta pensado para experimentos locales de conversacion en ingles, instrucciones cortas y completado de texto, con una ventana de contexto de 1.024 tokens y vocabulario BPE de 16.384 tokens. Su relevancia es la de un caso de entrenamiento de bajo presupuesto en hardware de consumo, no la de un modelo competitivo en tareas de razonamiento: en la evaluacion local zero-shot obtiene un macro de 47,48 frente a 52,70 de SmolLM2-135M-Instruct y 41,30 de Pythia-70M. Se distribuye bajo licencia MIT en safetensors FP32 con una clase de modelo personalizada de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 12 capas, 12 cabezas de atencion |
| Parametros totales | 97.536.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | FP32 en safetensors; existen archivos GGUF en el repositorio ProjectAfterday/PollikAI-1.1-GGUF (no se detallan los tipos en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP32), con clase de modelo custom de Transformers |

## Arquitectura y entrenamiento

Transformer decoder-only de 12 capas y 12 cabezas de atencion, con anchura oculta de 768 y anchura intermedia de 3.072. La red feed-forward usa dos proyecciones lineales con activacion GELU; la normalizacion es RMSNorm y la codificacion posicional RoPE. El vocabulario es de 16.384 tokens BPE con los pesos de entrada y salida atados (tied embeddings). La plantilla de chat sigue el formato `<user>mensaje<assistant>respuesta<eos>`, sin token BOS inicial, y no incluye modo de razonamiento separado en estos pesos.

El pipeline de entrenamiento combino texto natural y sintetico, ajuste supervisado, destilacion y optimizacion de preferencias (las etiquetas del Hub indican DPO). El autor advierte de que no se ha realizado una auditoria completa de las licencias de los datos de origen ni de su solapamiento con los conjuntos de evaluacion. La version 1.1 corresponde al checkpoint congelado RC5 Solo (H40), con interpolacion de pesos entre RC4 (60%) y una variante C ajustada (40%).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con plantilla de chat que alterna turnos de usuario y asistente.
- Instrucciones cortas y completado de texto dentro de la ventana de 1.024 tokens.
- Recuerdo de detalles recientes dentro de la conversacion (el ejemplo de la model card muestra recuperacion correcta de un nombre dado previamente).
- Sin soporte de tool calling ni de function calling.
- Sin soporte de agentes ni de razonamiento multi-paso estructurado.
- Sin capacidades de vision, audio ni acceso web.
- Sin memoria persistente entre sesiones.
- Un unico idioma: ingles.

## Casos de uso

- Prototipado de chatbots locales en ingles: el modelo carga en una GPU de consumo en FP32 y permite iterar sobre plantillas de chat y prompts sin coste de API, aunque las respuestas deben filtrarse por la tendencia a inventar datos.
- Investigacion sobre entrenamiento de bajo presupuesto: sirve como referencia reproducible de un modelo de ~97M entrenado desde cero en una RTX 5060, con pipeline de SFT, destilacion y DPO documentado.
- Evaluacion de tecnicas de ajuste fino: su tamano pequeno permite probar LoRA, DPO o destilacion en hardware modesto y comparar frente a los resultados zero-shot publicados.
- Completado de texto en aplicaciones de demo: la ventana de 1.024 tokens es suficiente para prompts cortos y generacion de continuaciones de parrafos en ingles.
- Docencia y laboratorios: el repositorio incluye `example.py` y `start.bat` para ejecutar chat interactivo sin conexion tras la instalacion, lo que facilita su uso en aulas.
- Integracion con runners GGUF: el repositorio hermano de GGUF y su runner personalizado permiten ejecutar el modelo fuera de Transformers en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados zero-shot locales en FP32 (porcentaje de acierto; macro con igual peso por tarea):

| Tarea | Metrica | N | PollikAI 1 | PollikAI 1.1 | Pythia 70M | SmolLM2 135M Instruct |
|---|---|---:|---:|---:|---:|---:|
| HellaSwag | acc_norm | 10042 | 32,20 | 32,12 | 27,38 | 42,90 |
| PIQA | acc | 1838 | 62,84 | 61,92 | 59,85 | 66,59 |
| ARC-Easy | acc | 2376 | 44,87 | 47,69 | 37,54 | 54,00 |
| ARC-Challenge | acc_norm | 1172 | 25,60 | 24,74 | 21,84 | 27,73 |
| SciQ | acc | 1000 | 74,70 | 77,90 | 64,00 | 81,80 |
| Social IQa | acc | 1954 | 38,54 | 38,64 | 35,47 | 37,77 |
| SWAG | acc_norm | 20006 | 49,77 | 49,36 | 43,02 | 58,10 |
| Macro | | 38388 | 46,93 | 47,48 | 41,30 | 52,70 |

PollikAI 1.1 mejora a PollikAI 1 sobre todo en SciQ y ARC-Easy, y baja en PIQA, ARC-Challenge, SWAG y HellaSwag. SmolLM2-135M-Instruct lidera en seis de las siete tareas. La evaluacion usa prompts en texto plano sin demostraciones, cada modelo con su propio tokenizador, y limite comun de 1.024 tokens sin truncamiento.

## Requisitos de hardware

- VRAM estimada: unos 0,4 GB para los pesos en FP32; en inferencia con cache KV y activaciones, el consumo es inferior a 1 GB para contextos de 1.024 tokens.
- GPU recomendada: cualquier GPU consumer moderna; el autor lo entreno en una RTX 5060 y la model card no especifica un minimo distinto.
- Cabe en GPU consumer y en CPU: al ser un modelo de ~97M, la inferencia en CPU es viable.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (clase custom `modeling_pollik.py`), script `example.py` incluido, y runner personalizado con archivos GGUF del repositorio ProjectAfterday/PollikAI-1.1-GGUF. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro zero-shot local | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PollikAI 1.1 | 97,5M | 1.024 | 47,48 | MIT | Hugging Face, safetensors FP32 + GGUF |
| PollikAI 1 | no disponible | 1.024 | 46,93 | MIT (mismo autor) | Hugging Face |
| Pythia 70M | ~70M | 1.024 (en la evaluacion) | 41,30 | no disponible en la informacion | Hugging Face (EleutherAI) |
| SmolLM2-135M-Instruct | ~135M | 1.024 (en la evaluacion) | 52,70 | no disponible en la informacion | Hugging Face (HuggingFaceTB) |

SmolLM2-135M-Instruct supera a PollikAI 1.1 en seis de siete tareas y Pythia-70M queda por debajo en el macro; PollikAI 1.1 solo destaca ligeramente en Social IQa frente a SmolLM2 (38,64 frente a 37,77, diferencia que el autor pide interpretar con cautela).

## Limitaciones y advertencias

- Alucinacion factual y aritmetica: el autor advierte de respuestas seguras pero incorrectas y de confusion de personas.
- Ejemplo documentado de invencion: ante "What is my dogs name?" sin nombre previo, el modelo respondio "My dogs name is Max.".
- Olvido de detalles anteriores y repeticiones dentro de la conversacion.
- Ventana de contexto muy corta (1.024 tokens, incluyendo la respuesta), lo que limita conversaciones largas y documentos.
- Solo ingles; no hay soporte multilingue.
- Sin auditoria completa de licencias de datos de entrenamiento ni de solapamiento con conjuntos de evaluacion.
- Requiere `trust_remote_code=True`: hay que revisar `modeling_pollik.py` antes de cargarlo, como indica el propio autor.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para decisiones importantes segun la model card.
- Los resultados de benchmarks son de un protocolo local de opcion multiple con prompts en texto plano; otros formatos o plantillas de chat pueden dar resultados distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProjectAfterday/PollikAI-1.1
- Demo en navegador (Space): https://huggingface.co/spaces/ProjectAfterday/PollikAI-1.1-Chat
- Archivos GGUF y runner personalizado: https://huggingface.co/ProjectAfterday/PollikAI-1.1-GGUF
- Modelo base: https://huggingface.co/ProjectAfterday/PollikAI-1
- Datos de benchmarks (counts, revisions y hashes): benchmarks.json en el repositorio del modelo
