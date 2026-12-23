# ProtonKicker/glm-ocr-1blk-tq1

## Resumen

`ProtonKicker/glm-ocr-1blk-tq1` es una exportacion a GGUF para llama.cpp del modelo OCR multimodal `zai-org/GLM-OCR`, publicada por el usuario ProtonKicker. Se trata de una cuantizacion hibrida experimental: el codificador de vision y el proyector se mantienen en q8_0, mientras que el decodificador de texto usa mayoritariamente q8_0 con un unico bloque (el bloque 8 de 16) cuantizado a ternario TQ1_0.

El objetivo del artefacto es reducir el peso del par GGUF original en BF16 de aproximadamente 2,23 GiB a 1,09 GiB (un 51,1 % menos) manteniendo la salida utilizable en tareas de OCR. Segun el autor, empujar mas de un bloque del decodificador a TQ1_0 provoca colapso en bucles de generacion, por lo que esta build representa el maximo uso de ternario que sigue siendo funcional en sus pruebas.

Es relevante porque demuestra una via practica de comprimir modelos multimodales de reconocimiento de documentos para ejecutarlos en entornos con VRAM limitada usando llama.cpp, con una evaluacion rapida de similitud frente a la version BF16 incluida en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de vision + proyector + decodificador de texto); familia GLM-4 segun los overrides `glm4.block_count` |
| Parametros totales | 673.285.632 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa `--image-max-tokens 4096`) |
| Tipos de cuantizacion | Decodificador: q8_0 con bloque 8/16 en TQ1_0 (ternario); vision encoder + proyector: q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); dos ficheros: `GLM-OCR.1blk.gguf` y `GLM-OCR.q8_0-mmproj.gguf` |

## Arquitectura y entrenamiento

El modelo base `zai-org/GLM-OCR` es un modelo imagen-texto-a-texto orientado a reconocimiento optico de caracteres, con un codificador de vision, un proyector multimodal y un decodificador de texto de 16 bloques (segun el override `glm4.block_count=int:16`). La exportacion GGUF conserva esa estructura y aplica una cuantizacion mixta: el codificador de vision y el proyector van en q8_0, y el decodificador usa q8_0 salvo el bloque 8, que se cuantiza a ternario TQ1_0 mediante un fichero de overrides por tensor (`tensor_types_1blk.txt`) usado con `llama-quantize`.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base. La innovacion de este repositorio es exclusivamente de compresion: el autor indica que mas de un bloque en TQ1_0 hace que el modelo colapse en salidas en bucle, por lo que limita el ternario a un solo bloque. El resultado es una reduccion del 51,1 % del tamano del par GGUF (2,23 GiB en BF16 frente a 1,09 GiB en esta build hibrida).

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos: parrafos, recibos, tablas, identificadores numericos y maquetacion a dos columnas.
- Generacion de texto condicionada por imagen mediante el pipeline `image-text-to-text`.
- Interfaz conversacional compatible con el endpoint `/v1/chat/completions` de `llama-server` (formato OpenAI), aceptando `image_url` como data URL o URL HTTP.
- Ejecucion local en llama.cpp con soporte de offload completo a GPU (`-ngl 99`) y atencion flash (`-fa 1`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de recibos y facturas: el modelo procesa imagenes de tickets y extrae texto estructurado; en la evaluacion del autor la pagina `receipt` obtiene una similitud de 0,945 frente al BF16, lo que lo hace adecuado para pipelines de contabilidad donde la fidelidad de importes y lineas es critica.
- Extraccion de identificadores y numeros: con una similitud de 0,847 en `numbers_and_ids`, sirve para tareas de captura de codigos, referencias o importes en formularios escaneados donde se requiere un modelo pequeno ejecutable en local.
- Procesamiento de parrafos limpios en lote: la similitud de 0,811 en `clean_paragraphs` permite usarlo para OCR masivo de documentos de texto corrido en entornos sin GPU de gran capacidad.
- Despliegue en servidor compatible con OpenAI: mediante `llama-server` con `--mmproj` y los overrides de `glm4.block_count`, se puede integrar en aplicaciones existentes que ya consumen `/v1/chat/completions` enviando imagenes como data URL.
- Prototipado y experimentacion con cuantizacion ternaria: el repositorio incluye `tensor_types_1blk.txt`, util para investigadores que quieran reproducir o extender el esquema de cuantizacion mixta en llama.cpp.
- OCR en dispositivos con VRAM reducida: al ocupar aproximadamente 1,09 GiB, el par de ficheros cabe en GPUs de consumo y permite ejecutar reconocimiento de documentos sin depender de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: la tabla de similitud frente a BF16 permite usar este modelo como referencia para medir el impacto de TQ1_0 en tareas de vision-lenguaje.

## Benchmarks y rendimiento

El autor publica una evaluacion rapida de similitud de cadenas frente al GGUF BF16 original, ejecutando el mismo prompt de OCR en `llama-server`:

| Pagina | Similitud vs BF16 |
|---|---:|
| `clean_paragraphs` | 0,811 |
| `receipt` | 0,945 |
| `numbers_and_ids` | 0,847 |
| `table` | 0,613 |
| `twocolumn_simple` | 0,702 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,09 GiB para el par de ficheros GGUF (decodificador + mmproj), mas la memoria de activaciones y cache KV, que dependen de la resolucion de imagen y de `--image-max-tokens` (el ejemplo usa 4096).
- GPU recomendadas: no se especifican; el comando de ejemplo usa `-ngl 99`, es decir, offload completo a GPU.
- Cabe en GPU de consumo: si, por el tamano del par GGUF (aproximadamente 1,09 GiB), es viable en tarjetas con 4 GB o mas de VRAM, aunque no se documentan pruebas concretas por modelo.
- Opciones de despliegue: `llama-server` (API compatible con OpenAI) y `llama-mtmd-cli`, ambos con `--mmproj GLM-OCR.q8_0-mmproj.gguf` y los overrides `--override-kv glm4.block_count=int:16,glm4.nextn_predict_layers=int:0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ProtonKicker/glm-ocr-1blk-tq1` | 673.285.632 | no disponible | Similitud vs BF16 entre 0,613 y 0,945 en 5 paginas de prueba | Apache 2.0 | GGUF en Hugging Face |
| `zai-org/GLM-OCR` (BF16) | no disponible | no disponible | Referencia de la evaluacion anterior | Apache 2.0 (segun el repositorio derivado) | Modelo base en Hugging Face |
| Otras alternativas OCR multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos OCR de la misma categoria.

## Limitaciones y advertencias

- Build experimental: el propio autor la describe como un experimento y no como una version de produccion.
- Colapso con mas ternario: segun el autor, cuantizar mas de un bloque del decodificador a TQ1_0 provoca salidas en bucle; esta build es el limite maximo que siguio siendo utilizable en sus pruebas.
- Degradacion notable en tablas: la similitud frente a BF16 cae a 0,613 en `table` y a 0,702 en `twocolumn_simple`, por lo que no es recomendable para extraccion fiable de tablas o maquetacion compleja.
- Riesgo de alucinacion en OCR: al ser una cuantizacion agresiva, pueden aparecer caracteres o lineas incorrectas; se recomienda validacion posterior en documentos con numeros o identificadores.
- Idiomas soportados no documentados: no hay informacion sobre el rendimiento multilingue del modelo base ni de esta cuantizacion.
- Requiere overrides especificos: es necesario pasar `--override-kv glm4.block_count=int:16,glm4.nextn_predict_layers=int:0` en llama.cpp; sin ellos el modelo puede no cargar correctamente.
- Licencia: Apache 2.0 segun el repositorio, heredada del modelo base; no se detallan restricciones adicionales para uso comercial.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProtonKicker/glm-ocr-1blk-tq1
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
