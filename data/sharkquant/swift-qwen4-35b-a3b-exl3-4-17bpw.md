# SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw

## Resumen

Swift-Qwen4-35B-A3B-EXL3-4.17bpw es una cuantización EXL3 de 4,17 bits por peso del checkpoint Swift-Qwen4-35B-A3B de UkisAI, publicada por SharkQuant. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidades multimodales (image-text-to-text), tool calling y decodificación especulativa, orientado a inferencia de alto rendimiento sobre hardware Intel Arc (Battlemage, en concreto la Arc Pro B70 de 32 GB). El modelo base deriva de la familia Qwen4 y conserva su licencia Apache 2.0.

La relevancia de esta ficha reside en que demuestra un flujo completo de despliegue de un MoE de gran tamaño en una única GPU de consumo profesional Intel, con throughput medido de hasta 297,5 tokens/s en modo mixto y 275,6 tokens/s en modo agéntico sobre un solo B70. La cuantización combina 4 bits en los expertos enrutados, 8 bits en la atención y el backbone de expertos compartidos, y 5 bits en la cabeza del modelo de lenguaje, con una media de 4,16868 bits por peso en el decodificador.

El checkpoint no ha recibido entrenamiento adicional: es una conversión directa desde BF16 con ExLlamaV3. El repositorio incluye tres shards EXL3 (18,79 GiB de tensores) y una tabla n-gram de 19,37 GiB, aunque para xe-serve se recomienda usar una tabla PLE INT8 externa servida desde NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con visión y decodificación especulativa |
| Parametros totales | 35B (según nomenclatura del modelo base); pesos completos en metadatos Hub: 10.090.264.192 |
| Parametros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | Configuración de benchmark: 524.288 tokens (contexto máximo usable no medido) |
| Tipos de cuantizacion | EXL3 4,17 bpw: 4 bits expertos enrutados, 8 bits atención y expertos compartidos, 5 bits cabeza LM; KV INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3); shards EXL3 + ngram_embedding.safetensors + tabla PLE INT8 externa |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (tag `qwen4_moe`) de 35B parámetros totales y aproximadamente 3B activos por token (A3B), lo que permite un throughput elevado con un coste computacional por token reducido. Incorpora un codificador visual para entrada image-text-to-text, una cabeza de lenguaje cuantizada a 5 bits y soporte de decodificación especulativa mediante un drafter DBlaze-FT externo (1,57 GiB combinados con los pesos de visión). El checkpoint EXL3 fue convertido directamente desde BF16 sin entrenamiento adicional, por lo que las capacidades del modelo son las del checkpoint Swift-Qwen4-35B-A3B original.

La innovación técnica destacable de esta release es la cadena de verificación adaptativa DBlaze-FT implementada en xe-serve v0.15.0-rc.2, que combina decodificación especulativa con verificación selectiva de árbol y modos de dos caminos. El benchmark reporta 2.048/2.048 IDs greedy coincidentes con la referencia, lo que indica paridad de salida con el modelo sin cuantizar en las comprobaciones realizadas. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Capacidades multimodales de visión: pipeline image-text-to-text, con pesos de visión externos cualificados para xe-serve.
- Tool calling / function calling (tag `tool-calling`).
- Razonamiento agéntico multi-paso (modo agéntico medido en benchmarks).
- Modo thinking configurable: el ejemplo de la model card desactiva el razonamiento con `reasoning_effort: "off"` y `enable_thinking: false`.
- Decodificación especulativa con drafter DBlaze-FT y verificación en cadena adaptativa, árbol selectivo y dos caminos.
- Soporte de streaming y aislamiento de peticiones concurrentes (smoke tests superados).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional de bajas latencia y alto throughput: con 275-297 tokens/s en un solo B70, es adecuado para atención al cliente automatizada con múltiples turnos y contexto largo (hasta 524.288 tokens configurados), manteniendo una sola GPU.
- Agentes autónomos con tool calling: el modo agéntico medido (275,6 tok/s) y el soporte de function calling permiten orquestar pipelines de agentes con llamadas a herramientas externas en producción sobre hardware Intel Arc.
- Procesamiento de documentos con imágenes: la entrada image-text-to-text permite extraer información de capturas, formularios o diagramas y combinarla con razonamiento textual en un mismo modelo.
- Generación de código asistida en IDE: el modelo soporta tool calling y contexto largo, lo que facilita integrarlo en entornos de desarrollo con recuperación de contexto de repositorio.
- Despliegue en infraestructura Intel existente: organizaciones con GPUs Arc Pro B70 pueden servir un MoE de 35B sin migrar a NVIDIA, usando xe-serve y la tabla PLE INT8 servida desde NVMe.
- Prototipado e investigación en cuantización: el repositorio incluye 17 pasadas de benchmark, CSV por ejecución y muestras de decodificación, lo que lo convierte en una referencia reproducible para estudiar EXL3 y decodificación especulativa.
- Inferencia con contexto muy largo en una sola GPU: la configuración de 524.288 tokens con KV INT8 y dos slots permite casos de resumen de corpus extensos o análisis de conversaciones largas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre una Intel Arc Pro B70 de 32 GB, xe-serve v0.15.0-rc.2, una petición activa, dos slots, KV INT8 y contexto configurado de 524.288 tokens:

| Modo de verificación | Mixto (tok/s) | Agéntico (tok/s) | Calidad | J/token | IDs greedy coincidentes |
|---|---:|---:|---:|---:|---:|
| Cadena adaptativa | 295,6 | 275,6 | 34/34 | 1,059 | 2.048 / 2.048 |
| Árbol selectivo | 297,5 | 259,6 | 34/34 | 1,076 | 2.048 / 2.048 |
| Árbol de dos caminos | 272,5 | 248,6 | 34/34 | 1,146 | 2.048 / 2.048 |

Comparativa de control reportada por el autor: B-Line rc9 con un cuantizado Swift INT4 separado alcanzó 363,4 tok/s mixto y 340,2 tok/s agéntico en la pasada final de control, aunque tanto los pesos como el motor difieren. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: xe-serve cargó 17,21 GiB de pesos objetivo en el B70; el total de VRAM incluye además el drafter, la KV cache y el workspace. Los tensores EXL3 suman 18,79 GiB.
- GPU recomendada: Intel Arc Pro B70 de 32 GB (Battlemage); el autor indica que es la configuración recomendada para empezar.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo NVIDIA; el foco es Intel Arc con driver soportado, Level Zero loader y cabeceras.
- Almacenamiento: aproximadamente 40 GiB de disco para el modelo y dependencias, más el motor, ficheros de build y caché de descarga; la tabla PLE INT8 (19,37 GiB) debe servirse desde NVMe.
- Despliegue: xe-serve v0.15.0-rc.2 (commit probado `8a4b2b40ad223a48049ed29eb56948857b6267d6`), con script `serve-b70.sh` para preparación y arranque; puerto 8000 por defecto. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 295,6 tok/s mixto y 275,6 tok/s agéntico con cadena adaptativa; 297,5 tok/s mixto con árbol selectivo. Eficiencia energética de 1,059 J/token en el mejor caso.
- Host de referencia: Ubuntu 26.04.1, C++20, CMake, Git, Bash y Hugging Face CLI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-EXL3-4.17bpw (este) | 35B totales / ~3B activos | 524.288 configurado | 295,6 tok/s mixto, 275,6 agéntico en B70 | Apache 2.0 | Hugging Face, requiere xe-serve |
| B-Line rc9 + Swift INT4 | 35B totales / ~3B activos | no disponible | 363,4 tok/s mixto, 340,2 agéntico en B70 | no disponible | Referencia de control del autor |
| ukisai/Swift-Qwen4-35B-A3B (base BF16) | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9 | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face (pesos de visión) |

La comparación con modelos de otros fabricantes (por ejemplo, alternativas MoE de 30-40B con visión) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El contexto máximo usable no fue medido; los 524.288 tokens son una configuración de benchmark, no una garantía de calidad en esa longitud.
- Los benchmarks son de una sola pasada por fila (13 de diciembre de 2026) con 56 peticiones muestreadas y 34 comprobaciones greedy; el propio autor advierte que diferencias pequeñas pueden deberse a varianza de ejecución.
- El benchmark se realizó con una sola petición activa y dos slots; el throughput con alta concurrencia no está caracterizado.
- La tabla n-gram incluida (19,37 GiB) no se usó en el benchmark de xe-serve y no debe descargarse para ese motor; se requiere la tabla PLE INT8 externa.
- Los pesos de visión y el drafter DBlaze-FT son descargas separadas con licencias propias que pueden diferir de Apache 2.0.
- El paquete contiene tensores de visión y MTP convertidos que no fueron cualificados como rutas de inferencia independientes.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo base.
- Dependencia fuerte de hardware Intel Arc y del motor xe-serve; no se documentan alternativas de despliegue.
- El modelo no ha recibido entrenamiento adicional tras la cuantización; hereda las limitaciones del checkpoint Swift-Qwen4-35B-A3B original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Pesos de visión: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-XeBit4.9
- Drafter DBlaze-FT: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
- Tabla PLE INT8: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Guía de hardware xe-serve: https://github.com/SergiioB/xe-serve/blob/8a4b2b40ad223a48049ed29eb56948857b6267d6/docs/HARDWARE-SETUP-GUIDE.md
- Benchmarks y metodología: benchmarks/README.md (dentro del repositorio del modelo)
- CSV por ejecución: benchmarks/runs.csv
- Muestras de decodificación: benchmarks/decode-samples.csv
- Comprobaciones de calidad: benchmarks/quality.csv
- Paridad greedy: benchmarks/greedy.csv
