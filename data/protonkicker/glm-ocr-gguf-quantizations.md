# ProtonKicker/glm-ocr-gguf-quantizations

## Resumen

Repositorio de cuantizaciones GGUF para llama.cpp del modelo de OCR multimodal GLM-OCR, desarrollado originalmente por zai-org. El modelo base es un sistema de vision-language de 673 millones de parametros orientado a reconocimiento optico de caracteres sobre imagenes de documentos, formularios y recibos. Este repositorio, mantenido por ProtonKicker, empaqueta el codificador de vision y el decodificador de texto en archivos GGUF listos para su uso con llama.cpp, llama-server y llama-mtmd-cli.

La aportacion principal es la reduccion de tamano: el par BF16 original ocupa 2,23 GiB y las variantes cuantizadas lo reducen a unos 1,09 GiB (51,1 % menos), con la variante recomendada q4_k_m + q8_0-mmproj de aproximadamente 866 MiB. El autor incluye evaluaciones propias comparando cada cuantizacion contra el BF16 original en OCRBench (subconjunto de 80 imagenes) y en 45 documentos escaneados reales (FUNSD + SROIE).

El interes actual radica en que permite ejecutar un modelo OCR multimodal especializado en hardware muy modesto, incluso en GPUs de consumo, manteniendo una precision media de 0,909 en OCRBench frente a 0,907 del BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (encoder de vision + projector + decoder de texto, familia GLM-4) |
| Parametros totales | 673.285.632 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4_k_m, q8_0, TQ1_0 (ternaria experimental en un bloque), mmproj en q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (hereda la del modelo base zai-org/GLM-OCR) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-OCR es un modelo multimodal de tipo image-text-to-text con arquitectura de la familia GLM-4, compuesto por un codificador de vision, un projector y un decodificador de texto de 16 bloques (`glm4.block_count=int:16`). Los metadatos del Hub indican 673.285.632 parametros totales. El repositorio de cuantizaciones no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no esta disponible en la informacion proporcionada.

La innovacion tecnica de este repositorio es el empaquetado GGUF con cuantizacion mixta: el codificador de vision y el projector se exportan en q8_0 (`GLM-OCR.q8_0-mmproj.gguf`) y el decodificador de texto se ofrece en tres variantes. La variante experimental `1blk.gguf` aplica cuantizacion ternaria TQ1_0 solo al bloque 8 de 16, manteniendo el resto en q8_0; el autor advierte que empujar mas de un bloque a TQ1_0 provoca colapso en bucles o degradacion estructural. Se incluye tambien un archivo de overrides por tensor (`tensor_types_1blk.txt`) para `llama-quantize`.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de documentos: texto artistico, cadenas de digitos, escritura manuscrita, expresiones matematicas manuscritas, texto irregular y texto no semantico.
- Extraccion de informacion clave (Key Information Extraction) en formularios y recibos.
- Procesamiento de documentos escaneados de varias columnas y tablas.
- Entrada multimodal image-text-to-text mediante `image_url` (data URL o HTTP URL) en el endpoint `/v1/chat/completions` de llama-server.
- Compatible con endpoints OpenAI (`endpoints_compatible` en los tags del Hub).
- Soporte de conversacion multi-turno (tag `conversational`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de recibos y facturas: el modelo extrae campos como empresa, direccion, fecha y total de imagenes de tickets; el benchmark SROIE del propio repositorio muestra un word_recall de 0,981 con q4_k_m, adecuado para pipelines de contabilidad automatizada.
- Procesamiento de formularios escaneados: con FUNSD el modelo alcanza un word_recall de 0,862 en q4_k_m sobre 21 formularios reales, lo que permite reconstruir texto en orden de lectura para archivo documental.
- OCR en dispositivos con recursos limitados: la variante q4_k_m + mmproj ocupa unos 866 MiB, por lo que puede desplegarse en GPUs de consumo o incluso en entornos con poca VRAM para digitalizacion local sin enviar documentos a la nube.
- Extraccion de datos de tablas y documentos de dos columnas: el modelo reconoce estructura de tablas (similitud 0,613 frente a BF16 en la evaluacion rapida del autor), util para convertir PDFs escaneados en texto estructurado.
- Reconocimiento de escritura manuscrita y expresiones matematicas: precision de 0,955 en handwriting y 0,561 en expresiones matematicas manuscritas en OCRBench con q4_k_m, aplicable a digitalizacion de apuntes o examenes.
- Integracion en pipelines de extraccion documental con llama-server: al exponer una API compatible con OpenAI, puede conectarse a orquestadores existentes que envien imagenes como `image_url` y reciban texto extraido.
- Archivado masivo de documentos historicos: la variante q8full (unos 1148 MiB) es practicamente sin perdidas frente a BF16 (0,907 de precision media en OCRBench), adecuada cuando la fidelidad prima sobre el tamano.

## Benchmarks y rendimiento

Evaluacion rapida de similitud de texto frente al GGUF BF16 original (prompt OCR identico via llama-server):

| Pagina | Similitud vs BF16 |
|---|---:|
| `clean_paragraphs` | 0,811 |
| `receipt` | 0,945 |
| `numbers_and_ids` | 0,847 |
| `table` | 0,613 |
| `twocolumn_simple` | 0,702 |

OCRBench, subconjunto estratificado de 80 imagenes (precision por caracter, mayor es mejor):

| Tarea | BF16 | q8full | q4_k_m | 1blk_tq1 |
|---|---:|---:|---:|---:|
| Artistic Text Recognition | 0,989 | 0,989 | 0,989 | 0,989 |
| Digit String Recognition | 1,000 | 1,000 | 1,000 | 1,000 |
| Handwriting Recognition | 0,955 | 0,955 | 0,955 | 0,930 |
| Handwritten Mathematical Expression Recognition | 0,563 | 0,563 | 0,561 | 0,468 |
| Irregular Text Recognition | 1,000 | 1,000 | 1,000 | 1,000 |
| Key Information Extraction | 0,748 | 0,748 | 0,769 | 0,232 |
| Non-Semantic Text Recognition | 1,000 | 1,000 | 1,000 | 1,000 |
| Regular Text Recognition | 1,000 | 1,000 | 1,000 | 1,000 |
| **Media (todas las tareas)** | **0,907** | **0,907** | **0,909** | **0,827** |

FUNSD + SROIE, 45 documentos escaneados reales:

| Dataset | Metrica | BF16 | q8full | q4_k_m | 1blk_tq1 |
|---|---|---:|---:|---:|---:|
| FUNSD | char_acc | 0,637 | 0,637 | 0,629 | 0,539 |
| FUNSD | word_recall | 0,851 | 0,847 | 0,862 | 0,802 |
| SROIE | char_acc | 0,146 | 0,146 | 0,146 | 0,154 |
| SROIE | word_recall | 0,981 | 0,981 | 0,981 | 0,892 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 866 MiB con q4_k_m + q8_0-mmproj; unos 1148 MiB con q8full + q8_0-mmproj; unos 1123 MiB con 1blk_tq1 + q8_0-mmproj.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva; el modelo cabe con holgura en RTX 4090, RTX 3090, A100 y H100, y tambien en GPUs de consumo de gama media como RTX 3060 o inferiores.
- Cabe en GPU de consumo: si, dado el tamano inferior a 1,2 GiB de los archivos GGUF.
- Opciones de despliegue: llama.cpp (llama-server con API compatible OpenAI, llama-mtmd-cli). No se documentan despliegues en vLLM, Ollama ni TGI en la informacion disponible.
- Notas de ejecucion: requiere `--override-kv glm4.block_count=int:16,glm4.nextn_predict_layers=int:0`, `--image-max-tokens 4096`, `-ngl 99` y `-fa 1` segun el ejemplo del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-OCR GGUF (este repo) | 673 M | No disponible | OCR multimodal | Apache 2.0 | GGUF en HF |
| zai-org/GLM-OCR (base) | 673 M | No disponible | OCR multimodal | Apache 2.0 | Pesos originales en HF |
| Alternativas OCR especializadas | No disponible | No disponible | OCR | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos OCR en la informacion proporcionada; la unica comparacion documentada es entre las propias variantes de cuantizacion y el BF16 del modelo base.

## Limitaciones y advertencias

- La variante ternaria `1blk_tq1` degrada de forma significativa las tareas estructuradas: Key Information Extraction cae de 0,748 a 0,232 y la media de OCRBench baja a 0,827. El autor la incluye solo como experimento de compresion.
- El propio autor advierte que el modelo colapsa en bucles o degradacion estructural si se cuantizan a TQ1_0 mas de un bloque del decodificador.
- La similitud frente a BF16 en tablas (0,613) y documentos de dos columnas (0,702) es notablemente inferior que en recibos (0,945), por lo que la extraccion de estructura tabular es menos fiable.
- El char_acc en SROIE es bajo (0,146) en todas las variantes, aunque el word_recall es alto (0,981); la metrica de caracteres sugiere problemas con el formato exacto de la salida.
- Los benchmarks son evaluaciones propias del autor del repositorio de cuantizaciones, no del modelo base, y se basan en subconjuntos pequenos (80 imagenes y 45 documentos).
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible.
- La licencia Apache 2.0 hereda del modelo base; conviene verificar las condiciones del repositorio original zai-org/GLM-OCR antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no cuenta con validacion amplia de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ProtonKicker/glm-ocr-gguf-quantizations
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Dataset OCRBench: https://huggingface.co/datasets/echo840/OCRBench
