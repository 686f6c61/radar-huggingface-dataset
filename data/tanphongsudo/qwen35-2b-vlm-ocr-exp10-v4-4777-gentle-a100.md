# tanphongsudo/qwen35-2b-vlm-ocr-exp10-v4-4777-gentle-a100

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp10-v4-4777-gentle-a100` es un fine-tune de tipo vision-language (VLM) construido sobre `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario de Hugging Face `tanphongsudo` y esta especializado en extraccion estructurada de documentos en vietnamita, en concreto en dos tareas: generacion de JSON guiado por esquema (Part 1 Schema-Guided JSON) e induccion de esquema a partir del documento (Part 2 Schema Induction). El modelo se distribuye como un merge completo en `bfloat16` de un adaptador LoRA (rango 16, alpha 1.00, semilla 777) sobre la revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc` del modelo base.

Con 2.213.241.664 parametros totales y un repositorio de 4,4 GB, se posiciona como un VLM pequeno orientado a despliegue en produccion de pipelines de digitalizacion documental. Su interes practico esta en la combinacion de tamano reducido con una tarea muy acotada (OCR estructurado en vietnamita), lo que permite ejecutarlo en hardware modesto y comparar su comportamiento frente a soluciones OCR genericas.

La informacion publica es escasa: la model card no incluye datos de entrenamiento, benchmarks, licencia ni detalles sobre la composicion del dataset. Todo lo que sigue se limita a lo verificable en los metadatos del repositorio y en la model card, marcando explicitamente como "no disponible" cualquier dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (2,21 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16; no se publican variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged 16-bit, bfloat16) |
| Modelo base | Qwen/Qwen3.5-2B (revision 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tipo de ajuste | LoRA (r=16, alpha=1.00, seed=777) fusionado en el modelo base |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer multimodal de 2,21 mil millones de parametros que procesa pares imagen-texto y genera texto. El fine-tune se realizo mediante LoRA de rango 16 y alpha 1.00 con semilla 777, y posteriormente se fusiono (merge) con el modelo base en precision `bfloat16`, por lo que se distribuye como un checkpoint completo listo para cargar con `transformers` sin necesidad de aplicar adaptadores.

La model card describe el experimento como "Exp10 V4 4777 diverse llm_only r16 gentle seed=777 merged bf16 alpha=1.00 16.78MP S0", lo que sugiere un dataset de 4777 ejemplos diversos, un entrenamiento "gentle" (probablemente con learning rate bajo) y una resolucion de imagen de 16,78 megapixeles en la etapa S0. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si se congelaron capas del encoder visual o del LLM durante el ajuste.

## Capacidades

- Extraccion de documentos estructurados en vietnamita: genera JSON guiado por un esquema proporcionado por el usuario (Part 1 Schema-Guided JSON).
- Induccion de esquema: a partir de una imagen de documento, infiere un esquema JSON que describe los campos presentes (Part 2 Schema Induction).
- Procesamiento de imagenes de documentos en alta resolucion (hasta 16,78 MP segun la configuracion del experimento).
- Generacion de texto conversacional heredada del modelo base Qwen3.5-2B.
- Comprension bilingue vietnamita-ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y un esquema JSON con los campos esperados (numero de factura, fecha, importe, NIF) y devuelve el JSON relleno, lo que permite integrarlo en un pipeline de contabilidad automatizada.
- Extraccion de datos de formularios administrativos: para tramites con estructura fija (solicitudes, certificados), el modelo puede mapear los campos del formulario al esquema definido por el organismo y reducir la introduccion manual de datos.
- Induccion de esquema para documentos desconocidos: cuando llega un tipo de documento nuevo sin plantilla previa, el modelo puede generar un esquema JSON propuesto que un humano revisa y valida antes de incorporarlo al catalogo de plantillas.
- Procesamiento de documentos de identidad y KYC: extraccion de campos de carnets y pasaportes vietnamitas hacia un JSON normalizado para sistemas de verificacion de identidad, con la ventaja de un modelo pequeno que puede desplegarse on-premise.
- Enriquecimiento de archivos historicos: conversion de documentos escaneados en vietnamita a registros estructurados para bases de datos de archivo, aprovechando la ventana de contexto del modelo base para procesar documentos de varias paginas si se confirma su longitud.
- Prototipado rapido de pipelines OCR: al ser un modelo de 2,2 B en bfloat16, cabe en una GPU consumer y permite iterar sobre esquemas y prompts sin costes de infraestructura elevados.
- Evaluacion comparativa de tecnicas de extraccion: util como baseline ligero frente a soluciones OCR propietarias en benchmarks internos de extraccion documental en vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para los pesos, mas el overhead de activaciones y del encoder visual; en la practica se recomienda entre 8 y 12 GB de VRAM para imagenes de alta resolucion.
- GPU recomendadas: NVIDIA A100 o H100 para procesamiento por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y produccion de volumen medio.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en bfloat16; con cuantizacion a 8 bits o 4 bits (si se genera) cabria en GPUs de 6 GB, aunque no se publican variantes cuantizadas.
- Opciones de despliegue: `transformers` (formato nativo safetensors), vLLM y TGI si el modelo base Qwen3.5-2B es compatible con dichos motores; llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr | 2,21 B | no disponible | vi, en | no disponible | OCR estructurado vietnamita |
| Qwen/Qwen3.5-2B (base) | 2,21 B | no disponible | multilingue | no disponible | VLM generalista |
| Donut (base) | ~0,2 B | no disponible | multilingue | MIT | OCR documento a JSON |
| LayoutLMv3 | ~0,13 B | 512 tokens | multilingue | MIT | Comprension de documentos |

La comparativa se limita a familias conocidas de OCR documental porque no se dispone de benchmarks publicados del modelo evaluado. El fine-tune hereda el tamano y la licencia del modelo base Qwen3.5-2B, por lo que su licencia efectiva depende de la del base, no indicada en esta ficha.

## Limitaciones y advertencias

- La model card no especifica la licencia, por lo que no puede confirmarse el uso comercial sin consultar al autor o la licencia del modelo base Qwen3.5-2B.
- El entrenamiento se limita a vietnamita e ingles; el rendimiento en otros idiomas, incluido el castellano, es desconocido y probablemente degradado.
- El ajuste se realizo sobre 4777 ejemplos, un volumen reducido que puede provocar sobreajuste a los formatos de documento del dataset y pobre generalizacion a layouts no vistos.
- No se publican evaluaciones de sesgo, alucinacion ni robustez frente a imagenes de baja calidad, rotaciones o documentos manuscritos.
- La tarea de induccion de esquema puede producir esquemas plausibles pero incorrectos; se recomienda validacion humana antes de usar la salida en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.
- No se publican variantes cuantizadas ni convertidas a GGUF, lo que limita el despliegue en entornos sin GPU.
- El identificador del modelo incluye "gentle" y "a100", lo que sugiere un entrenamiento con hiperparametros conservadores en una A100; no hay informacion sobre la estabilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp10-v4-4777-gentle-a100
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del autor: https://huggingface.co/tanphongsudo
- Configuracion de la submission: `submission_config.json` dentro del repositorio del modelo
