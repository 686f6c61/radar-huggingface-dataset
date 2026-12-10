# tanphongsudo/qwen35-2b-vlm-ocr-soup3h-exp3b-035-exp5-030

## Resumen

El modelo `qwen35-2b-vlm-ocr-soup3h-exp3b-035-exp5-030` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen, publicado por el usuario tanphongsudo en Hugging Face. Se trata de un modelo de vision-lenguaje (VLM) especializado en extraccion estructurada de documentos en vietnamita, concretamente en dos tareas: extraccion de JSON guiada por esquema (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction). El pipeline declarado es `image-text-to-text`, lo que confirma que acepta imagenes de documentos como entrada y genera texto estructurado como salida.

Tecnicamente, el modelo es el resultado de un "model soup" (promediado de pesos) de dos experimentos previos, Exp3b y Exp5, con coeficientes 0,35 y 0,30 respectivamente sobre un total alpha de 0,65, partiendo de un checkpoint base fijado en la revision `15852e8c16360a2fea060d615a32b45270f8a8fc`. El export es merged en `bfloat16` (16 bits) y el repositorio ocupa 4,4 GB, con 2.213.241.664 parametros reales confirmados por los safetensors. Es relevante por su enfoque muy concreto: OCR y extraccion de documentos vietnamitas con salida JSON, un nicho poco cubierto por los modelos generalistas.

El modelo no tiene descargas ni likes en el momento de la consulta, y la licencia no esta declarada en la informacion disponible, lo que supone una advertencia importante para uso comercial. Su interes practico reside en la combinacion de tamano contenido (2,2B parametros) con capacidades multimodales orientadas a documentos, lo que permite despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivado de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (2,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16 (merged 16-bit); otras cuantizaciones no disponibles |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer multimodal de la familia Qwen3.5 orientado a tareas image-text-to-text. Sobre esa base se ha realizado un ajuste fino especifico para extraccion estructurada de documentos vietnamitas, y posteriormente se ha aplicado un "model soup": un promediado de pesos entre dos experimentos (Exp3b y Exp5) con coeficientes 0,35 y 0,30, sumando un alpha total de 0,65. El resultado se ha exportado como checkpoint merged en `bfloat16`.

La model card menciona que el soup se realizo "same-basin html3770 all-llm_only float32", lo que sugiere que el promediado se hizo en float32 sobre un conjunto de pesos compatible y que la evaluacion se realizo sobre un benchmark interno denominado html3770. Los porcentajes indicados (87,54% para Exp3b y 87,62% para Exp5) parecen corresponder a la metrica de exito de cada experimento individual antes del soup. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye un `submission_config.json` con metadatos de la submission, pero su contenido no se detalla en la informacion proporcionada.

## Capacidades

- Extraccion de documentos guiada por esquema: recibe una imagen de documento y un esquema JSON, y devuelve un JSON estructurado conforme al esquema.
- Induccion de esquema: a partir de una imagen de documento, genera un esquema JSON que describe su estructura.
- OCR orientado a documentos vietnamitas: reconocimiento y transcripcion de texto en imagenes de documentos en vietnamita.
- Generacion de texto conversacional (tag `conversational`), heredada del modelo base.
- Procesamiento image-text-to-text: entrada multimodal con imagen y texto, salida de texto.
- Capacidades multilingues limitadas a vietnamita e ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y un esquema de factura, y devuelve un JSON con campos como numero de factura, fecha, importe e impuestos, listo para ingestar en un ERP.
- Extraccion de datos de formularios administrativos: util para convertir formularios escaneados en vietnamita en registros estructurados, reduciendo la transcripcion manual en procesos de back office.
- Procesamiento de documentos de identidad y KYC: con un esquema predefinido, el modelo puede extraer nombre, numero de documento y fecha de nacimiento de imagenes de carnets, siempre que se valide la salida aguas abajo.
- Construccion de pipelines de ingestion documental: al devolver JSON conforme a esquema, la salida se puede validar con JSON Schema y encadenar a bases de datos o colas de mensajes sin postprocesado complejo.
- Induccion de esquema para documentos desconocidos: cuando no se dispone de un esquema previo, el modelo puede generar uno a partir de la imagen, lo que facilita la creacion de plantillas de extraccion para nuevos tipos de documento.
- Investigacion en extraccion de documentos de bajo recurso: su tamano de 2,2B y su enfoque en vietnamita lo hacen util como linea base para experimentos academicos de OCR estructurado en idiomas con pocos recursos.
- Prototipado rapido en entornos con GPU de consumo: al caber en GPUs consumer con cuantizacion, permite validar ideas de extraccion documental antes de invertir en modelos mayores.

## Benchmarks y rendimiento

La model card menciona dos cifras internas asociadas a los experimentos promediados, pero no especifica la metrica exacta ni el conjunto de evaluacion mas alla de la referencia "html3770". Se presentan tal cual, sin interpretacion adicional:

| Modelo / experimento | Metrica reportada | Valor |
|---|---|---|
| Exp3b (componente del soup, peso 0,35) | porcentaje de exito en benchmark interno | 87,54% |
| Exp5 (componente del soup, peso 0,30) | porcentaje de exito en benchmark interno | 87,62% |
| Soup final (0,35*Exp3b + 0,30*Exp5, alpha 0,65) | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, DocVQA, etc.) en la informacion disponible. No se dispone de comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,5-3 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,5-2 GB de pesos.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM y TGI si el modelo base Qwen3.5-2B esta soportado por esas herramientas, llama.cpp/Ollama solo si se generan versiones GGUF (no publicadas en el repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo frente a alternativas, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen35-2b-vlm-ocr-soup3h-exp3b-035-exp5-030 | 2,2B | no disponible | vi, en | no disponible | OCR y extraccion JSON de documentos vietnamitas |
| Qwen/Qwen3.5-2B (base) | 2,2B (aproximado) | no disponible | multilingue (segun modelo base) | no disponible | VLM generalista |
| Alternativas OCR/VLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con datos verificables de rendimiento, contexto o licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar el repositorio antes de un despliegue en produccion.
- Especializacion estrecha: el ajuste fino esta orientado a documentos vietnamitas y a las tareas de extraccion JSON e induccion de esquema; su rendimiento en otras tareas o idiomas puede degradarse respecto al modelo base.
- Idiomas limitados a vietnamita e ingles: no hay evidencia de soporte para castellano u otros idiomas.
- Riesgo de alucinacion en la salida JSON: como todo modelo generativo, puede inventar campos o valores; es obligatorio validar la salida con JSON Schema y, en su caso, con revision humana.
- Sin datos de benchmarks estandar: las unicas cifras disponibles son internas (87,54% y 87,62%) y no se especifica la metrica, el conjunto de evaluacion ni el protocolo, por lo que no son comparables con resultados publicos.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos ni evaluaciones de robustez.
- Sin descargas ni validacion comunitaria: el modelo tiene 0 descargas y 0 likes, lo que implica ausencia de validacion externa.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que dificulta planificar el procesamiento de documentos largos o multiples paginas.
- Dependencia del modelo base: cualquier limitacion de Qwen3.5-2B (por ejemplo, en razonamiento complejo o matematicas) se hereda en este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup3h-exp3b-035-exp5-030
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revision fijada del modelo base: `15852e8c16360a2fea060d615a32b45270f8a8fc`
- Metadatos de la submission: `submission_config.json` dentro del repositorio del modelo
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
