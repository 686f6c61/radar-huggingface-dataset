# TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ6-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-oQ6-mtp es una cuantizacion no oficial del modelo Qwen4-35B-A3B Uncensored en formato BF16, publicada por el usuario independiente TokenAI-zer para su uso en Apple Silicon mediante la libreria MLX y el runtime oMLX. El modelo base procede de AtomicChat, que a su vez deriva de la familia Qwen4 de Alibaba Cloud. Esta variante aplica una cuantizacion oMLX oQ6 (Affine 6-bit con grupo 64) sobre los pesos BF16 fusionados, conservando tanto el codificador de vision como la cabeza MTP (multi-token prediction) del modelo original para habilitar decodificacion especulativa Lightning MTP.

El modelo emplea una arquitectura MoE (mezcla de expertos) denominada Qwen4MoeForConditionalGeneration, con 40 capas que alternan Gated DeltaNet y Qwen Sparse Attention en proporcion 3:1, un tamano oculto de 2048, 256 expertos enrutados con top-8 mas un experto compartido, y una tabla de embeddings n-gram en la capa 2. El checkpoint completo alberga 56.823 millones de parametros logicos, aunque solo una fraccion se activa por token (de ahi la denominacion A3B). La longitud de contexto configurada alcanza 1.048.576 tokens, si bien el contexto utilizable depende de la memoria disponible.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizacion de 6 bits optimizada para Apple Silicon, soporte multimodal image-text-to-text y decodificacion especulativa con cabeza MTP. El resultado es un modelo de gran tamano desplegable en un MacBook Pro con memoria unificada de 128 GB, con velocidades de decodificacion medidas de en torno a 92 tok/s. La licencia Apache 2.0 y la etiqueta "uncensored" del modelo base condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE hibrida: Gated DeltaNet + Qwen Sparse Attention 3:1, 40 capas, hidden size 2048) |
| Parametros totales | 56.823.261.843 (56,82 B) |
| Parametros activos | No disponible como cifra exacta; top-8 de 256 expertos enrutados mas un experto compartido |
| Longitud de contexto | 1.048.576 tokens en config; el contexto util depende de la memoria disponible |
| Tipos de cuantizacion | oMLX oQ6 (Affine 6-bit, grupo 64 por defecto; tabla n-gram en grupo 32); variantes oQ4 y oQ8 en el mismo repositorio familiar |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (10 shards, 45,37 GiB / 48,72 GB) |

## Arquitectura y entrenamiento

La arquitectura es una MoE condicional para generacion multimodal. Consta de 40 capas que combinan bloques Gated DeltaNet y Qwen Sparse Attention en una proporcion 3:1, con un tamano oculto de 2048. La capa de mezcla de expertos contiene 256 expertos enrutados de los que se activan los 8 mejores por token, mas un experto compartido siempre activo. En la capa 2 se incorpora una tabla de embeddings n-gram de 20.480 millones de pesos logicos, que en esta cuantizacion ocupa 16,69 GiB con 7,00 bits por peso efectivos (Affine 6-bit, grupo 32). El modelo incluye un codificador de vision de 0,447 B de parametros que se mantiene en BF16 (16 bits por peso) y una cabeza MTP de 0,859 B de parametros cuantizada a 6,63 bits por peso.

La cuantizacion oQ6 se aplica sobre los pesos BF16 fusionados del modelo base (revision `95e7771c7eddf10c46201b6f425bf03d353b175c`). El checkpoint final promedia 6,859 bits por peso, con el modelo de lenguaje a 6,67 y la tabla n-gram a 7,00. La distribucion de formatos de almacenamiento es: 58,11% de los pesos en Affine 6-bit grupo 64, 36,04% en Affine 6-bit grupo 32, 4,80% en Affine 8-bit grupo 64, 0,83% en BF16 y 0,23% en Affine 8-bit grupo 128. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; la model card no detalla esos aspectos. La innovacion tecnica destacable es la conservacion de la cabeza MTP para decodificacion especulativa Lightning MTP, que acepta borradores de tokens y acelera la generacion.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens (sujeto a memoria).
- Capacidades multimodales image-text-to-text gracias al codificador de vision integrado en BF16.
- Generacion de codigo: la prueba de velocidad del autor usa un prompt de funcion Python con type hints, docstring y tests de pytest.
- Razonamiento con esfuerzo configurable (`reasoning_effort=low` en las pruebas) y generacion de tokens de razonamiento.
- Decodificacion especulativa mediante cabeza MTP (Lightning MTP), con tasas de aceptacion de borradores medidas entre el 69,9% y el 80,4%.
- Soporte multilingue limitado a ingles y chino.
- Capacidad "uncensored": el modelo base elimina filtros de rechazo, lo que permite generar contenido que otros modelos bloquearian.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el modelo genera funciones completas con type hints, docstrings y tests, como demuestra el prompt de la prueba de velocidad; encaja en flujos de trabajo de un desarrollador en un MacBook Pro con 128 GB de memoria unificada.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto configurados, puede ingerir libros tecnicos, expedientes o bases de codigo extensas en una sola pasada, siempre que la memoria lo permita.
- Analisis de imagenes y texto combinados: el pipeline image-text-to-text permite describir capturas, extraer datos de graficos o responder preguntas sobre diagramas tecnicos.
- Generacion de codigo en pipelines de CI/CD: aunque no se documenta tool calling, puede integrarse como generador de parches o de tests en un runner macOS con memoria unificada suficiente.
- Investigacion sobre alineacion y censura: al ser una variante "uncensored", sirve para estudiar el comportamiento de modelos sin filtros de rechazo y comparar respuestas frente a versiones alineadas.
- Prototipado de asistentes conversacionales multilingues en ingles y chino: util para demos y pruebas de concepto en entornos Apple, sin depender de GPUs dedicadas.
- Experimentacion con decodificacion especulativa: la cabeza MTP conservada permite medir tasas de aceptacion y aceleracion en hardware Apple, como documenta el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo proporciona pruebas de velocidad de decodificacion:

| Variante | Directorio | Bits/peso efectivos | Decodificacion media (3 ejecuciones) |
|---|---|---|---|
| oQ4-mtp | 32,82 GiB (35,24 GB) | 4,958 | 129,1 tok/s (rango 106-154) |
| oQ6-mtp | 45,40 GiB (48,75 GB) | 6,859 | 92,1 tok/s (rango 84-98) |
| oQ8-mtp | 57,82 GiB (62,08 GB) | 8,736 | 102,2 tok/s (rango 84-127) |

Prueba realizada el 2026-12-09 en un MacBook Pro con Apple M5 Max (18 nucleos CPU, 40 nucleos GPU, 128 GB de memoria unificada, macOS 27.2.1) y oMLX 0.8.6rc1, con `reasoning_effort=low`, `max_tokens=4096` y Lightning MTP activado. En la variante oQ6, las tasas de aceptacion de borradores MTP fueron del 77,0%, 79,3% y 80,4% en las tres ejecuciones.

## Requisitos de hardware

- VRAM/memoria estimada: el directorio completo del modelo ocupa 45,40 GiB (48,75 GB); se recomienda un minimo de 64 GB de memoria unificada y, para trabajar con comodidad junto al sistema y el contexto, 96-128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor valida el modelo en un Apple M5 Max con 128 GB. No se documenta soporte para GPUs NVIDIA (A100, H100, RTX 4090) en esta variante MLX.
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama alta con 64 GB o mas de memoria unificada; no en GPUs consumer convencionales de 24 GB.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior, con Trust Remote Code activado (el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio: `tokenization_qwen4.py`, `encoding_qwen4.py`). Requiere `tiktoken`, que oMLX incluye. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: 92,1 tok/s de media en decodificacion para oQ6 con MTP activo; 129,1 tok/s para oQ4 y 102,2 tok/s para oQ8 en el mismo hardware.
- Nota de memoria: en oQ6 el autor uso la tabla n-gram mapeada desde SSD y Memory Guard en modo `aggressive`; en oQ4 la tabla residia en memoria con Memory Guard en `balanced`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored oQ6-mtp (esta ficha) | 56,82 B totales (MoE) | 1.048.576 | oQ6, 6,859 bits/peso | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Uncensored oQ4-mtp | 56,82 B totales (MoE) | 1.048.576 | oQ4, 4,958 bits/peso | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Uncensored oQ8-mtp | 56,82 B totales (MoE) | 1.048.576 | oQ8, 8,736 bits/peso | Apache 2.0 | Hugging Face, MLX |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (BF16) | 56,82 B totales (MoE) | 1.048.576 | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) frente a modelos de otras familias, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion es con perdida (lossy); el autor lo advierte explicitamente y no cuantifica la degradacion respecto a BF16.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que supone un riesgo de seguridad si no se audita.
- El modelo base es "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido toxico, ilegal o danino; no es apto para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Contexto configurado de 1.048.576 tokens, pero el contexto util depende de la memoria disponible; en la practica sera mucho menor en equipos de 64-128 GB.
- Riesgo de alucinacion no cuantificado; no hay benchmarks que permitan estimarlo.
- Solo soportado en Apple Silicon mediante MLX/oMLX; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama en esta variante.
- Modelo publicado por un autor independiente (TokenAI-zer), sin afiliacion a AtomicChat, Qwen ni Alibaba Cloud; la licencia Apache 2.0 se hereda del modelo base, pero la procedencia de la cadena de cuantizaciones conviene verificarla.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ6-mtp
- Variante oQ4-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ4-mtp
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ8-mtp
- Modelo base (AtomicChat, GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16
- Licencia del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16/LICENSE
