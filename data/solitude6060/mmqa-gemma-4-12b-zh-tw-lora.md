# solitude6060/mmqa-gemma-4-12b-zh-tw-lora

## Resumen

mmqa-gemma-4-12b-zh-tw-lora es un adaptador LoRA de rango 16 desarrollado por el usuario solitude6060 sobre el modelo base google/gemma-4-12B-it. Su funcion es responder preguntas en chino tradicional sobre un documento de Wikipedia suministrado, ya sea a partir de su texto, de su imagen o de ambos. El adaptador se entreno sobre el conjunto de datos ysh1257/multimodal-ir-zh-tw-qa y se selecciono en el paso de optimizador 2188 por perdida minima de desarrollo (0.6303). Resuelve un problema concreto de question answering document-grounded multimodal en un idioma con poca cobertura especifica: el chino tradicional.

El modelo es relevante para desarrolladores que necesiten un sistema de QA extractivo y con capacidad de rechazo controlada sobre documentos con contenido visual, sin tener que reentrenar un modelo completo. El adaptador mejora de forma sustancial las metricas del modelo base en las tres particiones evaluadas, especialmente en la deteccion de preguntas sin respuesta (Refusal F1 pasa de 0.534 a 0.983 en held_out). El repositorio ocupa 0.3 GB y se distribuye bajo licencia CC-BY-SA-4.0.

La arquitectura subyacente es la del modelo Gemma 4 de 12B parametros en su variante instruction-tuned, con capacidades de vision y texto (pipeline image-text-to-text). El adaptador solo modifica las proyecciones de lenguaje, manteniendo congelados los pesos multimodales y el resto de la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre transformer multimodal Gemma 4 |
| Parametros totales | no disponible (adaptador de 0.3 GB; base de 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de presupuesto de entrada en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | QLoRA con 4-bit NormalFloat y doble cuantizacion en entrenamiento; el adaptador se puede cargar en BF16 o 4-bit |
| Idiomas soportados | chino tradicional (zh); el base soporta multilingue, pero el adaptador esta especializado en zh-tw |
| Licencia | CC-BY-SA-4.0 (base Apache-2.0; datos CC-BY-SA-4.0) |
| Formato de pesos | safetensors (adapter_model.safetensors) |
| Libreria | peft |
| Modelo base | google/gemma-4-12B-it |
| Imagenes | redimensionadas a un maximo de 280 tokens visuales |
| Hardware de entrenamiento | una NVIDIA RTX 4090 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-12B-it, un transformer multimodal que procesa texto e imagenes. El entrenamiento uso QLoRA: los pesos base se cargaron en 4 bits NormalFloat con doble cuantizacion, el computo se hizo en BF16 y se empleo la libreria Unsloth junto con el Trainer de Transformers. El adaptador tiene rango 16, alpha 32 y dropout 0, y se aplica unicamente sobre las proyecciones de lenguaje listadas en adapter_config.json, dejando intactos los modulos de vision.

Los datos de entrenamiento son 8.752 filas de fit del split oficial de train, con un conjunto de desarrollo de 989 filas provenientes de 178 documentos de entrenamiento apartados a nivel de documento (semilla 42). Se entrenaron 2 epocas con 2.188 actualizaciones de optimizador, 8 ejemplos por actualizacion mediante acumulacion de gradiente, tasa de aprendizaje maxima 1e-4, calentamiento lineal de 219 pasos, decaimiento coseno hasta 0 y norma maxima de gradiente 1.0. La perdida se calculo solo sobre los tokens de respuesta y el token de fin de turno. El presupuesto de contexto fue de 4.096 tokens y las imagenes se redimensionaron a un maximo de 280 tokens visuales. El modo de razonamiento (thinking) se desactivo en la plantilla de chat.

## Capacidades

- Question answering extractivo en chino tradicional sobre un documento suministrado (texto, imagen o ambos).
- Generacion de respuestas fundamentadas exclusivamente en el documento, con instruccion explicita de no usar conocimiento externo.
- Rechazo controlado: responde con una frase de plantilla cuando la respuesta no esta en el documento (Refusal F1 de 0.997 en test oficial).
- Procesamiento multimodal: acepta imagenes junto con el texto del documento y la pregunta.
- Comprension de documentos de Wikipedia con estructura de titulo y cuerpo.
- Soporte de preguntas sin respuesta (unanswerable) con evaluacion especifica.
- Capacidad multilingue heredada del base, aunque el adaptador esta especializado en zh-tw.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente sobre base documental: el modelo responde consultas en chino tradicional citando unicamente el documento de referencia, lo que reduce respuestas inventadas en entornos donde la trazabilidad es obligatoria.
- Busqueda aumentada (RAG) sobre articulos de Wikipedia: se puede integrar como generador final de un pipeline de recuperacion, aunque el autor advierte que el adaptador se evaluo solo con el documento gold suministrado, no con documentos recuperados.
- Asistencia educativa: responder preguntas de estudiantes sobre un texto o una imagen de un articulo enciclopedico, con rechazo explicito cuando la informacion no aparece en el material.
- Accesibilidad de contenido visual: describir y responder preguntas sobre imagenes de documentos (diagramas, fotografias) junto con su texto asociado.
- Moderacion y verificacion documental: el alto Refusal F1 (0.997 en test) lo hace util para detectar preguntas fuera del alcance del documento y derivarlas a un humano.
- Prototipado rapido en investigacion: al ser un adaptador de 0.3 GB sobre un base de 12B, permite experimentar con QA multimodal en zh-tw sin reentrenar el modelo completo.
- Extraccion de respuestas cortas: el campo answer_short del dataset sugiere uso en tareas de respuesta concisa, adecuado para interfaces de busqueda o asistentes de voz.

## Benchmarks y rendimiento

Resultados con decodificacion greedy, maximo 512 tokens nuevos, documento gold suministrado:

| Split | Version | Token F1 | Character F1 | Short-answer token F1 | LLM judge correcto | LLM judge incorrecto | Refusal F1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Development (989 preguntas) | base sin adaptador | 0.538 | 0.540 | 0.280 | 0.587 | 0.241 | 0.622 |
| Development (989 preguntas) | este adaptador | 0.662 | 0.664 | 0.326 | 0.719 | 0.042 | 0.983 |
| Test oficial (734 preguntas) | base sin adaptador | 0.588 | 0.595 | 0.303 | 0.672 | 0.174 | 0.713 |
| Test oficial (734 preguntas) | este adaptador | 0.721 | 0.728 | 0.328 | 0.817 | 0.018 | 0.997 |
| Held_out oficial (1.000 preguntas) | base sin adaptador | 0.535 | 0.540 | 0.289 | 0.545 | 0.236 | 0.534 |
| Held_out oficial (1.000 preguntas) | este adaptador | 0.671 | 0.678 | 0.316 | 0.681 | 0.032 | 0.983 |

Definiciones: Token F1 con segmentacion mixta tipo CMRC 2018 (cada caracter han es un token, cada secuencia latina o de digitos es un token); Character F1 de solapamiento de caracteres; Short-answer token F1 contra el campo answer_short (excluye preguntas sin respuesta); Refusal F1 sobre la decision de rechazo en preguntas sin respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0.3 GB, pero requiere cargar el base de 12B. En BF16 se estiman aproximadamente 24 GB de VRAM; en 4-bit NF4 unos 7-8 GB, mas el overhead del procesador de vision.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, RTX 4090 (24 GB) para BF16; RTX 3090, RTX 4080 o superiores para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: Transformers con PEFT (metodo documentado), vLLM con soporte de adaptadores, TGI. llama.cpp y Ollama no estan documentados para este adaptador multimodal en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento se realizo en una unica RTX 4090, lo que sugiere viabilidad en hardware de consumo, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros adaptadores de la misma categoria en la informacion proporcionada. La comparacion mas directa disponible es contra el propio modelo base sin adaptador, reflejada en la tabla de benchmarks: el adaptador mejora Token F1 de 0.588 a 0.721 en test oficial y Refusal F1 de 0.713 a 0.997.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mmqa-gemma-4-12b-zh-tw-lora | 12B (base) + adaptador | 4.096 en entrenamiento | CC-BY-SA-4.0 | Hugging Face (0 descargas) |
| google/gemma-4-12B-it (base) | 12B | no disponible | Apache-2.0 | Hugging Face |
| Otros adaptadores zh-tw comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Todas las puntuaciones se obtuvieron con el documento gold suministrado; no se evaluo el comportamiento con documentos recuperados por un sistema de RAG.
- Un unico seed de entrenamiento y sin intervalos de confianza reportados; la robustez estadistica de las mejoras no esta cuantificada.
- Las preguntas y respuestas de referencia fueron generadas y filtradas por modelos de lenguaje sobre documentos de Wikipedia, por lo que las metricas miden acuerdo con esas referencias, no verdad absoluta.
- El adaptador esta especializado en chino tradicional; su rendimiento en otros idiomas o en chino simplificado no esta documentado.
- Riesgo de alucinacion persistente aunque reducido: el LLM judge incorrecto baja a 0.018 en test, pero no es cero.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y compartir igual, lo que puede imponer obligaciones de licencia sobre obras derivadas.
- El texto e imagenes de Wikipedia del dataset tienen sus propios terminos de atribucion.
- El modo thinking se desactivo en la plantilla; el adaptador no esta entrenado para razonamiento extendido.
- El adaptador solo modifica proyecciones de lenguaje; no se documenta si afecta a la calidad de la comprension visual mas alla del entrenamiento realizado.
- Repositorio con 0 descargas y 0 likes: sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/solitude6060/mmqa-gemma-4-12b-zh-tw-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Dataset de entrenamiento: https://huggingface.co/datasets/ysh1257/multimodal-ir-zh-tw-qa/tree/37dc3a69f2daab2f2b2fecebf5a9f97080f7ba5a
