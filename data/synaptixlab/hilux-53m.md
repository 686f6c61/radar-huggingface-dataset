# SynaptixLab/Hilux-53M

## Resumen

Hilux-53M es un modelo de lenguaje causal decoder-only de 52,6 millones de parametros (52.641.280 exactos) desarrollado por SynaptixLab y entrenado desde cero sobre 6.000 millones de tokens. Se trata de un modelo base (no instruido) orientado a generacion de texto en ingles, con una longitud de contexto de 1.024 tokens y un vocabulario de 16.384 entradas. Su relevancia radica en que es un ejemplo de modelo pequeno de codigo abierto (SLM) que entra en la categoria de modelos desplegables en CPU, moviles y GPUs de gama baja, y que ademas publica evaluaciones zero-shot con `lm_eval` frente a su predecesor Hilux-10M, lo que permite medir el efecto del escalado de parametros y tokens de entrenamiento en una arquitectura propia.

Aunque el repositorio se llama Hilux-53M, el autor aclara en la model card que el recuento real de parametros es 52,6M. La desviacion respecto a un transformer de 512 de dimension oculta se debe a que `head_dim` se fija en 128 de forma independiente a `hidden_size // num_attention_heads = 64`, lo que duplica el ancho de las proyecciones de atencion. El modelo se publica bajo licencia Apache 2.0 y con pesos en `safetensors` (precision `float32`, ~211 MB), dentro de un repositorio cuyo tamano total es de 8,6 GB.

Para casos de chat o respuesta basada en contexto, el autor remite a la variante instruida SynaptixLab/Hilux-53M-Chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (atención con GQA) |
| Parametros totales | 52.641.280 (~52,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (precision `float32`, ~211 MB; subcarpeta `final`) |

Detalles adicionales de arquitectura recogidos en la model card:

| Parametro | Valor |
|---|---|
| Hidden size | 512 |
| Capas | 12 |
| Cabezas de atencion (Q) | 8 |
| Cabezas clave/valor (GQA) | 4 |
| `head_dim` | 128 |
| Vocabulario | 16.384 |
| Embeddings | Compartidos (`lm_head` tied a `embed_tokens`) |
| Tokens especiales | `unk` = 0, `pad` = 1, `bos` = 2, `eos` = 3 |

## Arquitectura y entrenamiento

Hilux-53M es un transformer causal decoder-only completamente estandar en su topologia (12 capas, hidden size 512, embeddings compartidos con el `lm_head`), con dos decisiones tecnicas destacables: el uso de GQA con 8 cabezas de consulta y 4 cabezas clave/valor (ratio 2:1), que reduce el coste de memoria de la caché KV, y un `head_dim` de 128 desacoplado del cociente `hidden_size // num_heads` (64), lo que ensancha al doble las proyecciones de atencion respecto a un transformer de 512 de dimension oculta convencional. Esto explica que el modelo tenga 52,6M de parametros aunque el nombre del repositorio sugiera 53M exactos.

El entrenamiento se realizo desde cero (pretraining, no derivado de un modelo mayor) sobre 6.000 millones de tokens, con una longitud de contexto de 1.024 tokens y un vocabulario BPE de 16.384 entradas. No se documenta en la informacion disponible la composicion del dataset, el uso de RLHF/DPO ni otros procesos de alineacion: es un modelo base, por lo que no incorpora filtros de seguridad conversacionales ni plantillas de chat propias. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal; la unica modificacion explicita respecto a un transformer estandar es la ya mencionada configuracion de GQA y `head_dim`.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste de instrucciones).
- Razonamiento basico de sentido comun y respuesta zero-shot a preguntas de opcion multiple, segun las evaluaciones publicadas (`lm_eval` sobre ARC-Easy, SciQ, PIQA, HellaSwag y LAMBADA).
- Continuacion de texto y completado de frases con prompts libres (como el ejemplo de la model card: "The history of computing began").
- Ventana de contexto de 1.024 tokens para mantener coherencia en documentos y pasajes cortos.
- No dispone de soporte documentado de tool calling / function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso estructurado.
- Multilingue: limitado al ingles (`en`).
- Sin capacidades multimodales (no se documenta vision ni audio).
- Sin modo de razonamiento ni etiquetas think documentadas.
- Variante de chat/QA separada en `SynaptixLab/Hilux-53M-Chat` para uso conversacional o respuesta basada en contexto.

## Casos de uso

- Prototipado de LLMs y educacion: por su tamano (52,6M parametros, ~211 MB en float32), es util para estudiar el pipeline completo de preentrenamiento, evaluacion con `lm_eval` y generacion con `transformers` en un entorno academico o de laboratorio, sin necesidad de infraestructura GPU.
- Inferencia en CPU y dispositivos de borde: el modelo cabe en memoria de forma holgada y puede ejecutarse en portatiles o Raspberry Pi para experimentos de generacion de texto offline, aunque el rendimiento practico no esta documentado.
- Completado de texto y autocompletado en editores o formularios en ingles: su naturaleza base lo hace adecuado para continuaciones de frases cortas y plantillas de texto (correos, descripciones, titulares) siempre que el contexto no supere los 1.024 tokens.
- Generacion de texto en pipelines de investigacion sobre escalado: la model card publica comparativas contra Hilux-10M, por lo que sirve como referencia reproducible para medir el impacto de pasar de 10M a 53M de parametros y de 2,2B a 6B tokens.
- Filtrado y clasificacion mediante puntuaciones de probabilidad (perplejidad): el modelo puede usarse para asignar log-probabilidades a candidatos en tareas de seleccion de respuestas, ranking de completados o deteccion de texto improbable.
- Base para ajuste fino en tareas especificas del ingles: al ser Apache 2.0 y con embeddings compartidos, su coste de fine-tuning completo (o LoRA) es bajo para tareas de clasificacion de texto, resumen corto o generacion de titulos.
- Demos y ejemplos didacticos de despliegue: al integrarse con `transformers` y publicarse con `endpoints_compatible`, puede usarse como prueba minima en entornos de inferencia gestionada para validar conectores de API antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card con `lm_eval`, comparando Hilux-53M (base) con Hilux-10M (9.853.376 parametros, 2,2B tokens, contexto 512, vocabulario BPE de 8.192):

| Benchmark | Metrica | Hilux-10M | Hilux-53M (Base) | Delta |
|---|---|---|---|---|
| ARC-Easy | `acc` | 34,34% | 44,07% | +9,73 pp |
| ARC-Easy | `acc_norm` | 33,29% | 40,61% | +7,32 pp |
| SciQ | `acc` | 59,50% | 71,50% | +12,00 pp |
| SciQ | `acc_norm` | 52,60% | 64,20% | +11,60 pp |
| PIQA | `acc` | 56,80% | 59,14% | +2,34 pp |
| PIQA | `acc_norm` | 57,56% | 58,11% | +0,55 pp |
| HellaSwag | `acc` | 26,94% | 27,62% | +0,68 pp |
| HellaSwag | `acc_norm` | 27,68% | 28,91% | +1,23 pp |
| LAMBADA (OpenAI) | `acc` | 19,37% | 20,98% | +1,61 pp |
| LAMBADA (OpenAI) | `ppl` | 219,88 | 193,20 | -26,68 |

Notas de la model card: `SWAG`, `ARC-Challenge`, `OpenBookQA` y `WinoGrande` no se incluyeron en las ejecuciones de Hilux-53M. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de tareas de codigo o matematicas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `float32` (formato publicado): los pesos ocupan ~211 MB, por lo que el modelo cabe en cualquier GPU con al menos ~0,5 GB de VRAM libre una vez anadidas la cache KV y las activaciones para un contexto de 1.024 tokens.
- En cuantizacion `float16`/`bfloat16` el peso bajaria a ~105 MB, y en `int8` a ~53 MB (estimaciones teoricas a partir del recuento de parametros; no se publican variantes cuantizadas).
- GPU recomendadas: cualquier GPU consumer moderna sirve con holgura; el modelo solo requiere una fraccion minima de la memoria de una RTX 3060, RTX 4090, A100 o H100. No es necesario hardware de centro de datos.
- Cabe en GPU consumer y en CPU: al ser un modelo de 52,6M de parametros, incluso una CPU sin aceleracion puede ejecutarlo, aunque la latencia resultante no esta documentada.
- Opciones de despliegue: la model card proporciona codigo para `transformers` (`AutoTokenizer` y `AutoModelForCausalLM` cargando la subcarpeta `final`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados la ejecucion con llama.cpp/Ollama requeriria una conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota practica: el repositorio ocupa 8,6 GB en total aunque los pesos finales son ~211 MB; conviene cargar la subcarpeta `final` y revisar que artefactos se descargan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| Hilux-53M (este modelo) | 52,6M | 1.024 | 16.384 | Apache 2.0 | ARC-Easy 44,07% acc; SciQ 71,50% acc; PIQA 59,14% acc; HellaSwag 27,62% acc; LAMBADA 20,98% acc / 193,20 ppl | Hugging Face, `transformers`, `endpoints_compatible` |
| Hilux-10M (SynaptixLab) | 9,85M | 512 | 8.192 | no disponible en la informacion | ARC-Easy 34,34% acc; SciQ 59,50% acc; PIQA 56,80% acc; HellaSwag 26,94% acc; LAMBADA 19,37% acc / 219,88 ppl | Hugging Face (mismo autor) |
| Hilux-53M-Chat (SynaptixLab) | no disponible (variante instruida de este modelo) | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face, referenciado en la model card |
| Otras alternativas (Pythia-70M, TinyLlama-1.1B, etc.) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo proporciona comparativa formal frente a Hilux-10M; no se han publicado tablas comparativas contra modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Modelo base, no instruido: no responde a instrucciones ni mantiene formatos de chat de forma nativa. Para conversacion o QA hay que usar `SynaptixLab/Hilux-53M-Chat`.
- Riesgo de alucinacion alto: con 52,6M de parametros y 6B tokens de entrenamiento, la capacidad de almacenar conocimiento factual verificable es muy limitada; los resultados en HellaSwag (27,62% acc) y LAMBADA (20,98% acc) estan cerca de la aleatoriedad o de niveles muy bajos.
- Sesgos potenciales derivados de un dataset de entrenamiento no documentado: la model card no describe la composicion de los 6.000 millones de tokens, por lo que no se pueden evaluar sesgos por dominio, dosis de datos sinteticos o contaminacion.
- Solo ingles: no hay soporte multilingue documentado, y las metricas publicadas corresponden a benchmarks en ingles.
- Contexto corto (1.024 tokens): inadecuado para documentos largos, RAG con multiples pasajes o conversaciones extensas.
- Sin filtros de seguridad documentados: al ser un modelo base entrenado sin alineacion (no se documenta RLHF/DPO), puede generar contenido inapropiado o no verificado; no se recomienda su uso directo en produccion orientada a usuarios sin un sistema de moderacion externo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones copyleft.
- Tamano del repositorio: 8,6 GB frente a los ~211 MB de los pesos finales; en entornos con cuotas de descarga conviene seleccionar la subcarpeta `final`.
- Ausencia de variantes cuantizadas publicadas (GGUF, AWQ, GPTQ) y de documentacion para servidores de inferencia (vLLM, TGI, Ollama), lo que anade trabajo de conversion y integracion.
- Sin soporte documentado de tool calling, agentes, vision ni modo de razonamiento: no es adecuado para tareas que requieran estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynaptixLab/Hilux-53M
- Variante de chat e instrucciones: https://huggingface.co/SynaptixLab/Hilux-53M-Chat
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
