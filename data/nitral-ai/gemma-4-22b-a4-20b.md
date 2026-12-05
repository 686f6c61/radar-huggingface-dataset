# Nitral-AI/Gemma-4-22B-A4.20B

## Resumen

Gemma-4-22B-A4.20B es una variante podada del modelo multimodal Gemma 4 26B A4B de Google, publicada por Nitral-AI. Se trata de un modelo de mezcla de expertos (MoE) con capacidad de procesamiento de imagen y texto, obtenido mediante la tecnica REAP (Router-weighted Expert Activation Pruning) con calibracion por capas. El resultado conserva 104 de los 128 expertos enrutados por capa del modelo original, reduciendo el peso en disco de aproximadamente 51,6 GB a 43,05 GB en bfloat16.

La relevancia de esta variante reside en el equilibrio entre tamano y capacidad activa: al elevar el top-k de enrutamiento de 8 a 10 expertos por token, el modelo activa unos 4,18B parametros por token generado, ligeramente por encima de los 3,8B del modelo base, pero con un 17% menos de parametros totales en el modelo de lenguaje. Esto lo situa como una alternativa mas ligera para despliegue, manteniendo el codificador de vision y la ventana de contexto heredada de 262.144 tokens.

El checkpoint incluye pesos del codificador de vision y proyeccion, esta empaquetado en 10 shards de safetensors y se distribuye bajo licencia Apache 2.0. No obstante, el autor no ha publicado aun resultados de evaluacion comparativa, de contexto largo, de vision ni de throughput, por lo que su calidad real frente al modelo original esta pendiente de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto |
| Parametros totales | 21.521.785.726 (21,52B, incluye vision) |
| Parametros activos | 4,177B por token de texto generado (aprox. 4,20B redondeado) |
| Longitud de contexto | 262.144 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 10 shards indexados) |

## Arquitectura y entrenamiento

El modelo es una variante podada del Gemma 4 26B A4B de Google, que emplea una arquitectura de mezcla de expertos con 30 capas en el modelo de lenguaje. Cada capa conserva 104 expertos enrutados (frente a los 128 del original) mas un experto compartido, y selecciona 10 expertos enrutados por token (frente a 8 en el modelo base). El proceso de poda se realizo con la implementacion REAP de Unsloth con modificaciones locales, empleando calibracion por capas para puntuar los expertos enrutados y eliminando 24 expertos por capa antes de fijar el top-k en 10.

El checkpoint en bfloat16 incluye el codificador de vision y los pesos de proyeccion. El modelo de lenguaje resultante tiene aproximadamente 20,95B parametros, y el total con vision alcanza los 21,52B. El paso de top-8 a top-10 anade unos 357M de pesos de expertos enrutados activos por token. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text), con codificador de vision incluido en el checkpoint.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4, si bien no se han publicado evaluaciones especificas para esta variante.
- Soporte de contexto largo de hasta 262.144 tokens a nivel de configuracion.
- Compatibilidad con endpoints (tag endpoints_compatible) y con la libreria transformers.
- Capacidades de tool calling y agentes: no confirmadas de forma explicita en la informacion disponible para esta variante.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Procesamiento de documentos largos con imagenes intercaladas: la ventana de 262.144 tokens permite ingerir manuales, informes o expedientes completos con graficos y extraer resumenes o respuestas, aprovechando el codificador de vision incluido.
- Analisis de capturas de pantalla y diagramas tecnicos: el pipeline image-text-to-text permite describir interfaces, interpretar diagramas de arquitectura o transcribir contenido visual en entornos de documentacion tecnica.
- Asistentes conversacionales en ingles con contexto extenso: el modelo puede mantener dialogos multi-turno con historial largo gracias a la ventana heredada, adecuado para atencion al cliente o soporte interno en organizaciones angloparlantes.
- Despliegue en infraestructura con VRAM limitada frente al modelo original: al reducir el peso en disco de 51,6 GB a 43,05 GB en bfloat16, facilita su alojamiento en nodos con menos memoria que los requeridos por Gemma 4 26B A4B.
- Prototipado e investigacion sobre poda de MoE: sirve como referencia para estudiar el impacto de REAP y del aumento de top-k en la calidad de generacion, al ser una variante reproducible del modelo base.
- Extraccion de informacion estructurada de facturas, formularios o tickets escaneados: combinando vision y contexto largo, puede procesar lotes de documentos y devolver campos estructurados en ingles.
- Evaluacion comparativa de eficiencia: util para medir throughput y latencia de una variante MoE podada frente al modelo base en pipelines de inferencia con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los resultados de calidad comparativa, precision en contexto largo, precision en vision y throughput estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 43 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda un minimo de 48-80 GB de VRAM.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para bfloat16. Para cuantizaciones de 8 o 4 bits (no publicadas por el autor) seria posible usar GPUs de 24-48 GB, como RTX 4090 o A6000, aunque requeriria conversion propia.
- Cabe en GPU de consumo: no en bfloat16; solo mediante cuantizacion adicional no oficial.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de vLLM, TGI o llama.cpp previa conversion, si bien no se confirma soporte oficial en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-22B-A4.20B | 21,52B | 4,177B | 262.144 | Apache 2.0 | Variante podada con REAP, top-10 |
| Gemma 4 26B A4B (base) | ~26B (25,2B LM) | ~3,8B | 262.144 | Apache 2.0 | Modelo original de Google, top-8 |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La poda de expertos y el aumento de top-k pueden alterar el comportamiento de generacion respecto al modelo base; no hay evaluaciones publicadas que cuantifiquen la degradacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- Idiomas: la model card solo declara ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud de contexto practica depende del runtime y de la memoria disponible, aunque la configuracion declare 262.144 tokens.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de Google (Gemma 4) antes de un uso comercial, ya que la variante deriva de el.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin trabajo adicional.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Nitral-AI/Gemma-4-22B-A4.20B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Ficheros del checkpoint base: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/main
