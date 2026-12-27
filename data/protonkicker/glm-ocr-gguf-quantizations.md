# ProtonKicker/glm-ocr-gguf-quantizations

## Resumen

ProtonKicker/glm-ocr-gguf-quantizations es un repositorio de cuantizaciones GGUF para llama.cpp del modelo zai-org/GLM-OCR, un modelo multimodal de tipo image-text-to-text orientado al reconocimiento optico de caracteres (OCR). El autor, ProtonKicker, publica tres variantes del decodificador de texto (q4_k_m, q8_0 "q8full" y una ternaria experimental de un bloque) junto con un proyector de vision en q8_0, empaquetadas como ficheros GGUF independientes. Los pesos originales rondan los 673 millones de parametros, con 16 bloques de decodificador y un encoder de vision acoplado mediante proyector.

El problema que resuelve es permitir la ejecucion local de un modelo OCR multimodal de alta fidelidad en hardware modesto: la variante recomendada (q4_k_m + q8_0-mmproj) ocupa aproximadamente 866 MiB, lo que la hace viable en portatiles y equipos sin GPU dedicada de gama alta. Ademas, el repositorio incluye evaluaciones comparativas frente al export BF16 original sobre subconjuntos de OCRBench, FUNSD y SROIE, lo que permite al desarrollador estimar la perdida de precision por cuantizacion antes de desplegar.

Su relevancia ahora es doble: por un lado, democratiza un pipeline OCR multimodal con licencia Apache 2.0 y servidor compatible con la API de OpenAI (llama-server); por otro, documenta experimentos de ingenieria (traslado de pesos entre bloques y cuantizacion ternaria TQ1_0) con resultados medidos, algo poco comun en repositorios de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision + proyector + decodificador GLM, familia glm4) |
| Parametros totales | 673.285.632 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limite de imagen: `--image-max-tokens 4096` en llama-server) |
| Tipos de cuantizacion | q4_k_m (decodificador recomendado), q8_0 (decodificador "q8full" y mmproj), TQ1_0 mixto en 1 bloque (experimental) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros separados para decodificador y mmproj |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-OCR emplea una arquitectura multimodal compuesta por un encoder de vision, un proyector y un decodificador de 16 bloques de tipo GLM (los metadatos de llama.cpp referencian la clave `glm4.block_count=int:16` y `glm4.nextn_predict_layers=int:0`, lo que indica que la variante distribuida aqui no incluye capas MTP, Multi-Token Prediction). El repositorio publica el proyector y el encoder de vision en q8_0 (`GLM-OCR.q8_0-mmproj.gguf`) y el decodificador en tres formatos distintos. No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica del repositorio es la evaluacion sistematica de cuantizaciones sobre tareas de OCR y la experimentacion con transformers "looped". El autor creo un script (`tie_gguf_blocks.py`) que copia a nivel de tensores los pesos de un bloque fuente sobre otros bloques, de modo que llama.cpp ejecuta un modelo nominal de 16 bloques en el que varios bloques calculan la misma funcion (equivalente a aplicar iterativamente el mismo bloque N veces). Los experimentos con cuantizacion ternaria TQ1_0 muestran que el modelo colapsa en bucles o degrada su estructura cuando mas de un bloque se cuantiza a TQ1_0, por lo que la variante `GLM-OCR.1blk.gguf` (bloque 8 en TQ1_0, resto en q8_0) se incluye solo como experimento de compresion.

## Capacidades

- Reconocimiento de texto en imagenes: texto artistico, cadenas de digitos, texto manuscrito, texto impreso regular, texto irregular y texto no semantico.
- Reconocimiento de expresiones matematicas manuscritas.
- Extraccion de informacion estructurada (Key Information Extraction) en documentos.
- Procesamiento de documentos escaneados reales con ruido (formularios FUNSD, recibos SROIE).
- Entrada multimodal imagen + texto con salida conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Soporte de servidor compatible con OpenAI (`/v1/chat/completions` con `image_url` en data URL o HTTP URL) mediante llama-server.
- Ejecucion en llama.cpp con llama-mtmd-cli y llama-server; compatibilidad con `endpoints_compatible`.
- Capacidad de procesar imagenes de hasta 4096 tokens de vision (`--image-max-tokens 4096`).
- Soporte de Flash Attention (`-fa 1`) y descarga completa de capas a GPU (`-ngl 99`).
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de recibos y facturas: el modelo extrae campos clave (empresa, direccion, fecha, total) de recibos escaneados; el benchmark SROIE muestra un word_recall de 0.981 en la variante q4_k_m, lo que lo hace adecuado para pipelines de contabilidad automatizada.
- Procesamiento de formularios administrativos: con word_recall de 0.862 en FUNSD (formularios escaneados), puede alimentar sistemas de extraccion de campos en back-office sin enviar datos a la nube.
- OCR en dispositivos sin GPU dedicada: la variante q4_k_m + mmproj ocupa ~866 MiB, por lo que puede ejecutarse en portatiles, mini-PC o entornos edge con llama-mtmd-cli.
- Servicio local compatible con OpenAI: desplegando `llama-server` con el endpoint `/v1/chat/completions`, se integra como sustituto de APIs de vision en aplicaciones existentes sin cambiar el codigo cliente.
- Reconocimiento de texto manuscrito en entornos educativos o de archivo: el benchmark de escritura manual obtiene 0.955 de precision por caracter en q4_k_m, adecuado para digitalizar apuntes y documentos historicos.
- Extraccion de expresiones matematicas: util para convertir formulas manuscritas en texto estructurado en herramientas de estudio o publicacion cientifica (precision por caracter de 0.561 en el subconjunto evaluado).
- Evaluacion comparativa de cuantizaciones: los ficheros de benchmark incluidos (`ocrbench_80_summary.json`, `funsd_sroie_45_summary.json`) sirven a equipos de ML para decidir el equilibrio entre tamano y precision en sus propios despliegues.
- Investigacion sobre transformers recurrentes: la tecnica de traslado de pesos entre bloques documentada permite experimentar con refinamiento iterativo en modelos OCR sin reentrenamiento.

## Benchmarks y rendimiento

Resultados del subconjunto OCRBench (80 imagenes, precision por caracter, mayor es mejor):

| Tarea | BF16 | q8full | q4_k_m | 1blk_tq1 |
|---|---:|---:|---:|---:|
| Artistic Text Recognition | 0.989 | 0.989 | 0.989 | 0.989 |
| Digit String Recognition | 1.000 | 1.000 | 1.000 | 1.000 |
| Handwriting Recognition | 0.955 | 0.955 | 0.955 | 0.930 |
| Handwritten Mathematical Expression Recognition | 0.563 | 0.563 | 0.561 | 0.468 |
| Irregular Text Recognition | 1.000 | 1.000 | 1.000 | 1.000 |
| Key Information Extraction | 0.748 | 0.748 | 0.769 | 0.232 |
| Non-Semantic Text Recognition | 1.000 | 1.000 | 1.000 | 1.000 |
| Regular Text Recognition | 1.000 | 1.000 | 1.000 | 1.000 |
| **Media (todas las tareas)** | **0.907** | **0.907** | **0.909** | **0.827** |

Resultados en FUNSD (21 formularios escaneados) y SROIE (24 recibos):

| Dataset | Metrica | BF16 | q8full | q4_k_m | 1blk_tq1 |
|---|---|---:|---:|---:|---:|
| FUNSD | char_acc | 0.637 | 0.637 | 0.629 | 0.539 |
| FUNSD | word_recall | 0.851 | 0.847 | 0.862 | 0.802 |
| SROIE | char_acc | 0.146 | 0.146 | 0.146 | 0.154 |
| SROIE | word_recall | 0.981 | 0.981 | 0.981 | 0.892 |

Conclusiones del autor: q8full iguala al BF16 en este subconjunto; q4_k_m iguala o supera ligeramente al BF16 en media; la variante ternaria 1blk_tq1 degrada significativamente las tareas estructuradas, especialmente la extraccion de informacion clave (0.232 frente a 0.769). No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada (decodificador + mmproj): q4_k_m + q8_0-mmproj ~866 MiB en total; q8full + q8_0-mmproj ~1148 MiB; 1blk_tq1 + q8_0-mmproj ~1123 MiB.
- Tamano total del repositorio en el Hub: 2,3 GB (incluye todas las variantes y los JSON de benchmarks).
- Cabe holgadamente en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM puede ejecutar la variante recomendada sin problemas. Tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli`), con soporte de `-ngl 99` para capas en GPU y `-fa 1` para Flash Attention. Se requiere la sobreescritura `--override-kv glm4.block_count=int:16,glm4.nextn_predict_layers=int:0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La configuracion del servidor admite imagenes de hasta 4096 tokens de vision, lo que incrementa el uso de contexto y compute en imagenes grandes.

## Comparativa con modelos similares

| Aspecto | GLM-OCR (este GGUF) | No disponible | No disponible |
|---|---|---|---|
| Parametros | 673 M | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento OCR | Media 0.909 en subconjunto OCRBench (q4_k_m) | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Formato | GGUF (llama.cpp) | no disponible | no disponible |
| Ejecucion local sin GPU | Si (~866 MiB) | no disponible | no disponible |

No se han publicado comparaciones con modelos alternativos en la informacion disponible del repositorio.

## Limitaciones y advertencias

- La cuantizacion ternaria TQ1_0 degrada severamente la extraccion de informacion estructurada (0.232 frente a 0.769 en Key Information Extraction) y provoca bucles o degradacion estructural si se aplica a mas de un bloque. La variante `1blk_tq1` es experimental y no deberia usarse en produccion.
- La precision en expresiones matematicas manuscritas es baja incluso en BF16 (0.563), por lo que no es fiable para ese caso de uso sin revision humana.
- El char_acc en SROIE es muy bajo (0.146) para todas las variantes, aunque el word_recall es alto (0.981): el modelo recupera las palabras pero la exactitud por caracter no es fiable en recibos.
- El uso requiere las sobreescrituras de clave `glm4.block_count` y `glm4.nextn_predict_layers`, una particularidad de los ficheros de este repositorio que puede causar errores de carga si no se aplican.
- Licencia Apache 2.0, permisiva para uso comercial, pero se hereda de zai-org/GLM-OCR; conviene revisar la licencia upstream para confirmar condiciones adicionales.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinacion en la informacion disponible.
- Los benchmarks se han realizado sobre subconjuntos reducidos (80 imagenes en OCRBench, 45 documentos en FUNSD/SROIE), por lo que las cifras no deben extrapolarse sin validacion propia.
- El tamano de imagen recomendado en servidor (`--image-max-tokens 4096`) puede elevar latencia y memoria en paginas de gran resolucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProtonKicker/glm-ocr-gguf-quantizations
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Dataset OCRBench: https://huggingface.co/datasets/echo840/OCRBench
- Libreria llama.cpp: https://github.com/ggml-org/llama.cpp
