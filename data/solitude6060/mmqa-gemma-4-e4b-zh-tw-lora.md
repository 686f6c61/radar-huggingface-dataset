# solitude6060/mmqa-gemma-4-e4b-zh-tw-lora

## Resumen

mmqa-gemma-4-e4b-zh-tw-lora es un adaptador LoRA de rango 16 desarrollado por el usuario solitude6060 sobre el modelo base google/gemma-4-E4B-it. Su proposito es responder preguntas en chino tradicional (zh-tw) fundamentadas en un documento de Wikipedia suministrado, ya sea a partir del texto del documento, de su imagen o de ambos. El adaptador se entrena sobre el conjunto de datos ysh1257/multimodal-ir-zh-tw-qa y se publica como un unico archivo safetensors de aproximadamente 0,1 GB.

El modelo resuelve el problema del question answering multimodal con grounding documental en chino tradicional, una tarea con escasez de adaptadores especificos. La innovacion principal es el ajuste selectivo de las proyecciones de atencion (q, k, v, o) y de las proyecciones gate, up y down de cada capa del decodificador de lenguaje, manteniendo congelados el vision tower, el proyector, los embeddings y la cabeza de salida. El checkpoint publicado corresponde al paso 2188 del optimizador, seleccionado por minima perdida de desarrollo (0,6935).

La relevancia actual del adaptador radica en que mejora de forma medible el rendimiento del modelo base en la tarea: en el split de desarrollo, el token F1 pasa de 0,542 a 0,660 y el F1 de rechazo en preguntas sin respuesta sube de 0,790 a 0,988, lo que indica una mayor fidelidad al documento y una menor tendencia a inventar respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre google/gemma-4-E4B-it, transformer multimodal image-text-to-text |
| Parametros totales | no disponible (adaptador de rango 16; el modelo base no se especifica en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens de presupuesto de contexto en entrenamiento; imagenes redimensionadas a un maximo de 280 tokens visuales |
| Tipos de cuantizacion | base cargado en 4-bit NormalFloat con doble cuantizacion durante el entrenamiento; computo en BF16 |
| Idiomas soportados | chino tradicional (zh) |
| Licencia | CC-BY-SA-4.0 (modelo base Apache-2.0; datos de entrenamiento CC-BY-SA-4.0) |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0, aplicado sobre las proyecciones de atencion (q, k, v, o) y las proyecciones gate, up y down de cada capa del decodificador de lenguaje del modelo base google/gemma-4-E4B-it. El vision tower, el proyector, los embeddings y la cabeza de salida permanecen congelados. El entrenamiento usa QLoRA: los pesos base se cargan en 4-bit NormalFloat con doble cuantizacion, el computo se realiza en BF16 y se emplea la libreria Unsloth junto con el Transformers Trainer.

Los datos de entrenamiento son 8.752 filas de ajuste del split oficial de train del dataset ysh1257/multimodal-ir-zh-tw-qa, con un conjunto de desarrollo de 989 filas procedentes de 178 documentos de entrenamiento reservados (split a nivel de documento, semilla 42). El entrenamiento consta de 2 epocas y 2.188 actualizaciones del optimizador, con 8 ejemplos por actualizacion mediante acumulacion de gradientes, tasa de aprendizaje maxima de 1e-4, calentamiento lineal durante 219 pasos, decaimiento coseno hasta 0 y norma maxima de gradiente de 1,0. La perdida se calcula solo sobre los tokens de respuesta y el fin de turno. La seleccion del checkpoint se realiza cada 219 pasos por perdida de desarrollo; se publica el de minima perdida (paso 2188). Todo el entrenamiento se ejecuto en una unica NVIDIA RTX 4090. El modo de razonamiento (thinking mode) se desactivo en la plantilla de chat.

## Capacidades

- Generacion de texto y respuesta a preguntas en chino tradicional fundamentadas en un documento suministrado.
- Comprension de imagenes: responde preguntas sobre la imagen del documento, sobre su texto o sobre ambos.
- Respuesta con rechazo explicito cuando la informacion no esta en el documento: formula una respuesta del tipo "提供的資料沒有提到……" y explica que informacion falta.
- Capacidad multimodal image-text-to-text heredada del modelo base.
- Capacidad de razonamiento en modo thinking desactivada por configuracion en la plantilla de chat.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al chino tradicional segun la model card.

## Casos de uso

- Atencion al ciudadano sobre documentacion oficial: el adaptador responde preguntas en chino tradicional citando exclusivamente el documento suministrado, lo que resulta adecuado para consultas sobre normativa o textos administrativos donde la fidelidad a la fuente es critica.
- Busqueda aumentada sobre articulos de Wikipedia: dado un articulo (texto e imagen) y una pregunta, el modelo genera una respuesta fundamentada con rechazo explicito si la respuesta no aparece, lo que reduce las alucinaciones en pipelines RAG.
- Extraccion de informacion de documentos escaneados con imagen: al aceptar la imagen del documento junto al texto, puede responder preguntas sobre figuras, tablas o elementos visuales del articulo.
- Sistemas de preguntas y respuestas educativas: util para construir asistentes que respondan dudas sobre un material de estudio concreto en chino tradicional, con la garantia de que no usaran conocimiento externo.
- Validacion de fidelidad documental: el alto F1 de rechazo (0,988 en desarrollo y 0,997 en test oficial) lo hace util como componente de verificacion en flujos donde debe detectarse cuando una pregunta no es respondible con la fuente.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo base cuantizable en 4 bits, puede desplegarse en una unica GPU de consumo para pruebas de concepto de QA multimodal en chino tradicional.
- Moderacion de respuestas basadas en fuentes: integrado en un pipeline que exige que toda respuesta este respaldada por el documento, el adaptador sirve para filtrar respuestas no fundamentadas antes de mostrarlas al usuario.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada comparacion usa el mismo checkpoint base y las mismas entradas, una vez con el adaptador desactivado y otra activado, con el documento fuente de referencia suministrado. Decodificacion greedy, maximo 512 tokens nuevos.

| Split | Version | Token F1 | Character F1 | Short-answer token F1 | LLM judge: correcto | LLM judge: incorrecto | Refusal F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Desarrollo (989 preguntas) | base, adaptador off | 0,542 | 0,542 | 0,290 | 0,624 | 0,131 | 0,790 |
| Desarrollo (989 preguntas) | este adaptador | 0,660 | 0,664 | 0,297 | 0,714 | 0,036 | 0,988 |
| Test oficial (734 preguntas) | base, adaptador off | 0,593 | 0,598 | 0,329 | no evaluado | no evaluado | 0,900 |
| Test oficial (734 preguntas) | este adaptador | 0,718 | 0,724 | 0,320 | no evaluado | no evaluado | 0,997 |

Definiciones: Token F1 con segmentacion mixta como en CMRC 2018 (cada caracter han es un token, cada secuencia latina o de digitos es un token); Character F1 por solapamiento de caracteres; Short-answer token F1 contra el campo answer_short del dataset (las preguntas sin respuesta se excluyen); LLM judge con Claude Haiku 5.5 (esfuerzo bajo) y rubrica de tres niveles (correcto, parcialmente correcto, incorrecto); Refusal F1 sobre la decision de rechazo en preguntas sin respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa aproximadamente 0,1 GB; el modelo base google/gemma-4-E4B-it en BF16 o en 4 bits determina el consumo principal.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA RTX 4090, lo que indica que el ajuste es viable en GPU de consumo.
- Cabe en GPU de consumo: si, segun la evidencia del entrenamiento en RTX 4090; la inferencia del modelo base cuantizado en 4 bits es compatible con GPU de consumo.
- Opciones de despliegue: PEFT con Transformers (carga mediante PeftModel.from_pretrained), con AutoModelForImageTextToText y AutoProcessor; Unsloth para carga y ajuste. Soporte de vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores o modelos comparables de question answering multimodal en chino tradicional. La unica comparacion disponible es contra el modelo base sin adaptador, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Todas las puntuaciones se obtienen con el documento fuente de referencia suministrado; no se evaluo el rendimiento sobre documentos recuperados por un sistema de retrieval.
- Entrenamiento con una unica semilla; no se reportan intervalos de confianza.
- Las preguntas y respuestas de referencia fueron generadas y filtradas por modelos de lenguaje sobre documentos de Wikipedia; las metricas miden la concordancia con esas referencias, no con anotaciones humanas.
- El LLM judge es un unico modelo ejecutado sin calibracion humana.
- El adaptador esta limitado al chino tradicional (zh) y a la tarea de QA fundamentado en documento; no se evaluo su comportamiento fuera de ese dominio.
- La licencia CC-BY-SA-4.0 impone obligaciones de atribucion y compartir igual para uso derivado; el texto e imagenes de Wikipedia del dataset tienen sus propios terminos de atribucion.
- El modo thinking esta desactivado en la plantilla de chat; el adaptador espera el prompt de entrenamiento exacto (mensaje de sistema y mensaje de usuario con la imagen, si la hay, seguida del bloque de texto).
- La carga del modelo base en BF16 no se evaluo por separado; el entrenamiento uso 4-bit NF4.
- Riesgo de alucinacion y sesgos: no cuantificados en la informacion proporcionada; el alto F1 de rechazo sugiere una tendencia reducida a responder sin fundamento, pero no se reportan analisis de sesgo.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/solitude6060/mmqa-gemma-4-e4b-zh-tw-lora
- Modelo base google/gemma-4-E4B-it: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Dataset ysh1257/multimodal-ir-zh-tw-qa: https://huggingface.co/datasets/ysh1257/multimodal-ir-zh-tw-qa/tree/37dc3a69f2daab2f2b2fecebf5a9f97080f7ba5a
