# vwdubb/Qwen3.8-27B-Fable-Distill-FP8

## Resumen

Qwen3.8-27B-Fable-Distill-FP8 es una cuantización en FP8 del modelo TeichAI/Qwen3.8-27B-Fable-Distill, un ajuste fino sobre Qwen3.8-27B realizado por el usuario vwdubb. El modelo base es un transformer denso de 27.781 millones de parámetros (27,78 B) orientado a generación de texto y a tareas image-text-to-text, con una ventana de contexto que no se detalla en la información disponible. La versión FP8 reduce el peso del repositorio a 66,8 GB y emplea el formato compressed-tensors, lo que facilita su despliegue en infraestructura con aceleradores que soportan FP8 nativo.

El interés de esta ficha radica en que combina tres capas: la familia Qwen3.5 como arquitectura de referencia, un ajuste fino con datos de destilación de razonamiento (los datasets armand0e/claude-fable-5-claude-code y armand0e/Fable-5-Chat) y una cuantización FP8 lista para producción. El modelo incorpora un modo de razonamiento configurable mediante el parámetro enable_thinking y el nivel reasoning_effort (low, medium, xhigh), lo que permite ajustar el coste computacional por turno.

La licencia es Apache 2.0, lo que habilita uso comercial sin restricciones adicionales, y el modelo declara soporte únicamente para inglés. Con 34 descargas y 3 likes en el momento de la consulta, se trata de una publicación de nicho, con benchmarks limitados a tres tareas (ARC Challenge, ARC Challenge Easy y BoolQ) que muestran mejoras moderadas sobre el Qwen3.8-27B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia qwen3_5), pipeline image-text-to-text |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con compresion compressed-tensors (FP8) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia qwen3_5, con 27,78 B de parametros y una cabeza multimodal que lo registra en el pipeline image-text-to-text. El ajuste fino se realizo sobre TeichAI/Qwen3.8-27B-Fable-Distill, que a su vez parte de Qwen3.8-27B. El entrenamiento combino los datasets publicos armand0e/claude-fable-5-claude-code y armand0e/Fable-5-Chat con un corpus privado de datos "Fable 5" no especificado, segun la model card. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La model card indica que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, con una aceleracion declarada de 2x respecto al flujo estandar, y que los datos se formatearon, validaron y enmascararon con la herramienta Teich (github.com/TeichAI/teich). No se especifica si hubo RLHF, DPO u otra fase de alineamiento posterior al supervised fine-tuning. La innovacion principal del ajuste es la incorporacion de un modo de razonamiento configurable mediante enable_thinking y reasoning_effort, con valores low, medium y xhigh; el template por defecto es xhigh, que razona de forma extensa en cada turno. Esta version FP8 aplica cuantizacion de punto flotante de 8 bits sobre los pesos del modelo base, sin que se documenten cambios en la arquitectura ni en el tokenizador.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat propia.
- Razonamiento configurable: enable_thinking activa el modo de razonamiento y reasoning_effort permite elegir entre low, medium y xhigh para ajustar la profundidad del razonamiento por turno.
- Procesamiento image-text-to-text: el pipeline declarado admite entradas de imagen junto con texto.
- Generacion de codigo y tareas de programacion, segun los datasets de destilacion empleados (claude-fable-5-claude-code).
- Soporte de tool calling y function calling: no confirmado de forma explicita en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita, aunque el modo thinking y los datos de entrenamiento orientados a codigo lo sugieren.
- Multilingue: limitado al ingles segun la etiqueta de idioma del repositorio.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica integracion con la infraestructura de Inference Endpoints de Hugging Face.

## Casos de uso

- Asistente de programacion en IDE: el ajuste sobre datos de Claude Code y el modo thinking permiten resolver tareas de refactorizacion y depuracion con razonamiento explicito; el FP8 reduce el coste por token en GPUs con soporte nativo de FP8.
- Generacion de codigo en pipelines de CI/CD: la licencia Apache 2.0 y el formato safetensors facilitan su integracion en flujos automatizados de revision y generacion de parches sin restricciones de uso comercial.
- Atencion al cliente automatizada en ingles: la plantilla conversacional y el control de reasoning_effort permiten bajar a low en consultas simples para reducir latencia y subir a xhigh en casos complejos.
- Analisis de capturas y diagramas tecnicos: el pipeline image-text-to-text habilita la descripcion de imagenes y la extraccion de informacion de diagramas de arquitectura o interfaces.
- Destilacion de razonamiento en entornos de investigacion: al estar entrenado con datos de destilacion de Claude Fable 5, sirve como referencia para estudiar la transferencia de trazas de razonamiento a modelos abiertos de 27 B.
- Despliegue en Inference Endpoints de Hugging Face: la etiqueta endpoints_compatible y el formato compressed-tensors permiten servir el modelo con TGI sin conversion manual de pesos.
- Evaluacion comparativa de cuantizaciones: al existir el modelo base sin cuantizar, permite medir la perdida de calidad FP8 frente a BF16 en tareas de razonamiento y clasificacion.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son los siguientes, comparando el ajuste con el Qwen3.8-27B original:

| Modelo | ARC Challenge | ARC Challenge (Easy) | BoolQ |
|---|---|---|---|
| Qwen3.8-27B | 0,591 | 0,782 | 0,896 |
| Qwen3.8-27B-Fable-Distill | 0,637 | 0,832 | 0,911 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de la version FP8 en la informacion disponible. Los benchmarks corresponden al modelo base sin cuantizar, no a esta version FP8.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 28 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 32-40 GB para contextos cortos.
- En BF16 el modelo base requeriria unos 56 GB solo para pesos, por lo que la version FP8 es la opcion practica para GPUs de 40-48 GB.
- GPUs recomendadas: H100 (80 GB), H200, L40S (48 GB) y A100 de 80 GB; en A100 de 40 GB el margen es ajustado y depende de la longitud de contexto.
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar los pesos FP8 completos; seria necesario recurrir a cuantizaciones adicionales (por ejemplo, GGUF de 4-6 bits) no publicadas en este repositorio.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta text-generation-inference y endpoints_compatible) y servidores compatibles con compressed-tensors; llama.cpp u Ollama requeririan una conversion a GGUF no incluida.
- Latencia y throughput: no disponibles. El modo reasoning_effort xhigh incrementa de forma notable el numero de tokens generados por turno y, por tanto, la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Fable-Distill-FP8 (este) | 27,78 B | No disponible | Apache 2.0 | Hugging Face, 34 descargas | FP8, solo ingles, benchmarks limitados |
| TeichAI/Qwen3.8-27B-Fable-Distill | 27,78 B | No disponible | Apache 2.0 | Hugging Face (modelo base) | Pesos sin cuantizar, mismo ajuste |
| Qwen3.8-27B | 27 B (aprox.) | No disponible | Apache 2.0 | Hugging Face (modelo original) | Referencia de los benchmarks; sin ajuste Fable |
| Gemma 3 27B | 27 B | 128 K (segun documentacion publica de Google) | Gemma Terms of Use | Hugging Face | Alternativa de tamano similar con licencia no Apache |

La comparativa con otros modelos de 27 B queda limitada porque la informacion proporcionada no incluye sus especificaciones verificadas; los datos de Gemma 3 27B proceden de conocimiento general y no de la busqueda realizada.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad; al entrenarse con un corpus privado no auditado, el riesgo de sesgos no cuantificados es real.
- Alucinacion: no hay datos de evaluacion de veracidad; el modo xhigh por defecto genera razonamiento extenso que puede aumentar la confianza aparente en respuestas incorrectas.
- Idioma: soporte declarado solo en ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar despliegues con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de destilacion y del modelo Qwen subyacente antes de redistribuir.
- Madurez: 34 descargas y 3 likes indican una validacion comunitaria minima; los benchmarks publicados cubren solo tres tareas y no incluyen la version FP8.
- Despliegue: el formato compressed-tensors FP8 requiere herramientas compatibles; no hay GGUF publicado para inferencia en CPU o GPUs de consumo.
- Fecha: el repositorio se creo en agosto de 2026 y se actualizo en octubre de 2026; la informacion sobre versiones posteriores del modelo base no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vwdubb/Qwen3.8-27B-Fable-Distill-FP8
- Modelo base: https://huggingface.co/TeichAI/Qwen3.8-27B-Fable-Distill
- Dataset claude-fable-5-claude-code: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code
- Dataset Fable-5-Chat: https://huggingface.co/datasets/armand0e/Fable-5-Chat
- Herramienta Teich: https://github.com/TeichAI/teich
- Unsloth: https://github.com/unslothai/unsloth
- Perfil del autor de benchmarks: https://huggingface.co/nightmedia
