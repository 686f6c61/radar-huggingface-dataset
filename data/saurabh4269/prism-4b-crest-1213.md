# saurabh4269/Prism-4B-Crest-1213

## Resumen

Prism-4B-Crest-1213 es un modelo de extraccion de informacion en formato JSON, derivado mediante un ajuste fino con LoRA y posterior fusion de pesos (merge) sobre Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario saurabh4269 y esta publicado bajo licencia Apache 2.0. Su proposito concreto es recibir texto, una pregunta y un JSON Schema en el mensaje de usuario, y devolver la extraccion estructurada correspondiente.

El modelo parte de la arquitectura Qwen3 de 4.022 millones de parametros (4B) y conserva la configuracion nativa de 262.144 tokens de contexto del modelo base. El entrenamiento se hizo con LoRA de tipo completion-only sobre 384 documentos generados programaticamente con sus correspondientes objetivos JSON calculados, sin usar registros de oposiciones ni de examenes competitivos. El autor indica que el desarrollo conto con asistencia de IA.

Su relevancia es acotada: no es un modelo generalista ni compite en benchmarks abiertos, sino una variante especializada en extraccion estructurada con soporte de esquemas JSON y pistas aritmeticas opcionales generadas por plantilla Jinja. Resulta util como pieza de un pipeline de parsing documental, siempre que se validen las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (configuracion nativa conservada) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4B parametros con atencion estandar y ventana de contexto nativa de 262.144 tokens. Sobre esa base se aplico un ajuste fino con LoRA en modo completion-only, es decir, calculando la perdida unicamente sobre la respuesta del asistente y no sobre el prompt. Posteriormente los adaptadores se fusionaron en los pesos base en BF16, dando lugar a un checkpoint unico sin adaptadores separados.

El corpus de entrenamiento son 384 documentos generados de forma programatica junto con sus objetivos JSON calculados, lo que sugiere un dataset sintetico y de dominio acotado. No se emplearon registros de oposiciones ni de examenes competitivos. La innovacion practica no esta en la arquitectura sino en la plantilla de chat: el template inyecta instrucciones de extraccion cuando no hay mensaje de sistema y deriva pistas aritmeticas opcionales (sumatorios de listas de items, tramos de GST y balances corrientes) a partir del texto del documento usando operaciones Jinja estandar. Esta variante comparte pesos con la version "beam" pero incorpora una plantilla Jinja revisada.

## Capacidades

- Extraccion de informacion estructurada: devuelve JSON conforme a un esquema proporcionado por el usuario.
- Generacion de texto conversacional heredada del modelo base Qwen3-4B-Instruct.
- Razonamiento aritmetico acotado: resumenes opcionales de sumatorios de listas, tramos de GST y balances, derivados por plantilla y no garantizados.
- Procesamiento de documentos largos: conserva la ventana de 262.144 tokens del modelo base.
- Compatibilidad con vLLM y text-generation-inference, segun los tags del repositorio.
- Soporte de tool calling y function calling: no confirmado de forma explicita para esta variante (el modelo base lo ofrece, pero la model card no lo detalla).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de campos en facturas y recibos: se envia el texto OCR junto con un JSON Schema de lineas, importes y tramos de impuestos; el modelo devuelve el JSON y la plantilla puede anadir un sumatorio de items como comprobacion.
- Parsing de documentos financieros con balances: util para extraer saldos corrientes y movimientos de extractos, usando las pistas aritmeticas de la plantilla para contrastar totales.
- Normalizacion de formularios y expedientes: conversion de texto libre o semiestructurado a JSON validable contra un esquema, integrable en un pipeline de ingesta.
- Enriquecimiento de datos en ETL: el modelo actua como paso de extraccion schema-driven antes de cargar en base de datos, con validacion posterior obligatoria.
- Procesamiento de documentos largos en un solo paso: gracias a los 262.144 tokens de contexto, permite pasar contratos o informes extensos sin trocear, aunque la recuperacion en contextos muy largos puede fallar segun el autor.
- Prototipado de asistentes de consulta documental: combinado con decodificacion greedy, sirve para responder preguntas puntuales sobre un documento y devolver la respuesta en JSON.
- Extraccion por lotes con vLLM: el tag vLLM y el formato safetensors permiten desplegar el modelo en servidores de inferencia de alto throughput para lotes de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 8 GB solo para pesos (4.022 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; el repositorio ocupa 8,1 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 o H100 para contexto largo y lotes grandes; RTX 4090 (24 GB) para BF16 con contextos moderados.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y, con cuantizacion, en tarjetas de 8-12 GB; los 262.144 tokens de contexto exigen mucha memoria de cache KV y no son practicos en GPU de consumo.
- Opciones de despliegue: transformers, vLLM y text-generation-inference segun los tags; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Crest-1213 | 4,02B | 262.144 | Extraccion JSON schema-driven | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 | Instrucciones general | Apache 2.0 | Hugging Face |
| Variante "beam" del mismo autor | 4,02B | 262.144 | Extraccion JSON con plantilla previa | Apache 2.0 | Hugging Face |

La comparacion con alternativas de terceros no esta disponible en la informacion proporcionada. Frente a su modelo base, Prism anade la plantilla de extraccion y las pistas aritmeticas, pero no se han publicado metricas que cuantifiquen la mejora.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la aritmetica, el OCR y la recuperacion en contexto largo pueden fallar; hay que validar las respuestas antes de confiar en ellas.
- Entrenado sobre solo 384 documentos sinteticos, por lo que la generalizacion a dominios y formatos reales es incierta.
- Riesgo de alucinacion en campos JSON no presentes en el documento; se recomienda validacion contra el esquema y verificacion de valores.
- Sin datos publicados de benchmarks, idiomas soportados ni evaluacion independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Requiere decodificacion greedy segun el autor; otros ajustes de muestreo pueden degradar la extraccion.
- Licencia Apache 2.0 permite uso comercial, pero sin garantias del autor sobre exactitud en produccion.
- El desarrollo fue asistido por IA, lo que puede afectar a la trazabilidad del proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Crest-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
