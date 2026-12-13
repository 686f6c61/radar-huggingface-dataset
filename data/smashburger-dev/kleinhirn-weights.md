# smashburger-dev/kleinhirn-weights

## Resumen

`smashburger-dev/kleinhirn-weights` no es un modelo único, sino un repositorio de pesos convertidos para el motor [kleinhirn](https://github.com/smashburger-dev/kleinhirn), un runtime que ejecuta modelos encoder pequeños directamente en el navegador mediante WebGPU, con un fallback WASM-SIMD en CPU. El repositorio empaqueta diez modelos encoder de terceros (embeddings, clasificación de secuencias, reranking, clasificación zero-shot con GLiNER y una cabeza de decisión) en un formato propio binario con manifiestos y checksums, pensado para ser consumido por ese motor y no por Transformers.

El modelo base declarado en los metadatos de Hugging Face es `fastino/gliner2.5-small-v1`, pero el contenido real del repositorio es una colección de conversiones de modelos como all-MiniLM-L6-v2, DistilBERT SST-2, DeBERTa-v3 prompt-injection, los GLiNER 2.5 (small, base y multi) y Granite Embedding Small English R2, entre otros. El tamaño total del repositorio es de 8,1 GB, repartido entre las carpetas `f16` (WebGPU con `shader-f16`) y `f32` (WebGPU f32 y WASM) de cada modelo.

Su relevancia es práctica: permite desplegar tareas de NLP clásicas (embeddings, sentimiento, detección de prompt injection, NER zero-shot) íntegramente en el cliente, sin backend, con verificación criptográfica de los pesos y carga parcial por rangos HTTP. No es un modelo generativo ni un checkpoint estándar: es infraestructura de distribución de pesos para inferencia en navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección de encoders transformer (BERT, RoBERTa, DistilBERT, DeBERTa-v3, MiniLM, GLiNER 2.5); no es un modelo único |
| Parámetros totales | No disponible (depende de cada modelo incluido; el repo pesa 8,1 GB en total) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Dos precisiones: `f16` (WebGPU con `shader-f16`) y `f32` (WebGPU f32 y WASM) |
| Idiomas soportados | No disponible (depende de cada modelo; varios son solo inglés, `gliner2.5-multi-v1` y `mmarco-mMiniLMv2` son multilingües) |
| Licencia | `other` con `license_name: per-model`: cada modelo conserva su licencia (mayoritariamente Apache 2.0, una CC-BY-4.0); el `LICENSE` raíz es Apache 2.0 |
| Formato de pesos | Formato propietario del motor: `manifest.json`, `tokenizer.bin`, `shard-*.bin`, `words.bin` (no es safetensors ni GGUF) |

Modelos incluidos y tamaños (MB, suma de tokenizer, shards y `words.bin`):

| Carpeta | Modelo origen | Tarea | Licencia | f16 MB | f32 MB |
|---|---|---|---|---|---|
| `sentence-transformers/all-MiniLM-L6-v2/` | all-MiniLM-L6-v2 | embeddings | apache-2.0 | 45,4 | 90,5 |
| `cardiffnlp/twitter-roberta-base-sentiment-latest/` | twitter-roberta-base-sentiment-latest | sequence-classification | cc-by-4.0 | 249,9 | 499,2 |
| `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1/` | mmarco-mMiniLMv2-L12-H384-v1 | reranking | apache-2.0 | 238,3 | 473,6 |
| `distilbert/distilbert-base-uncased-finetuned-sst-2-english/` | distilbert-base-uncased-finetuned-sst-2-english | sequence-classification | apache-2.0 | 134,2 | 268,1 |
| `protectai/deberta-v3-base-prompt-injection-v2/` | deberta-v3-base-prompt-injection-v2 | sequence-classification | apache-2.0 | 388,3 | 775,3 |
| `ibm-granite/granite-embedding-small-english-r2/` | granite-embedding-small-english-r2 | embeddings | apache-2.0 | 95,9 | 191,2 |
| `fastino/gliner2.5-small-v1/` | gliner2.5-small-v1 | gliner2-classification | apache-2.0 | 152,6 | 303,9 |
| `fastino/gliner2.5-base-v1/` | gliner2.5-base-v1 | gliner2-classification | apache-2.0 | 390,0 | 778,8 |
| `fastino/gliner2.5-multi-v1/` | gliner2.5-multi-v1 | gliner2-classification | apache-2.0 | 578,9 | 1155,2 |
| `SupersonicLabs/Julia-1/` | Julia-1 | julia-decision | apache-2.0 | 293,3 | 581,9 |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es un proceso de conversión de checkpoints upstream a un formato binario propio. Cada carpeta replica la estructura del modelo origen y contiene un `manifest.json` con el layout de tensores, tamaños de archivo, sha256 de cada fichero y la revisión exacta del modelo fuente; un `tokenizer.bin` con el `tokenizer.json` upstream serializado en secciones binarias que se decodifica al objeto idéntico; los shards de tensores `shard-*.bin`; y `words.bin`, una tabla de embeddings de palabras con un checksum de 32 bits tras cada fila.

La innovación técnica está en el runtime, no en los pesos: el motor kleinhirn ejecuta estos encoders sobre WebGPU con soporte de `shader-f16` o sobre WASM-SIMD en CPU. Verifica cada archivo contra el sha256 del manifiesto y, con la opción `words: 'rows'`, descarga únicamente las filas de los tokens presentes en un texto mediante HTTP Range, comprobando el checksum de cada fila. Esto reduce el ancho de banda inicial a costa de revelar al host qué tokens contiene el texto. No hay información sobre datos de entrenamiento, RLHF ni DPO, ya que corresponde a cada modelo upstream.

## Capacidades

- Embeddings de frases y texto para búsqueda semántica y similitud (all-MiniLM-L6-v2, granite-embedding-small-english-r2).
- Clasificación de sentimiento en tres clases sobre texto tipo Twitter (twitter-roberta-base-sentiment-latest).
- Clasificación binaria de sentimiento (distilbert SST-2).
- Reranking de pares consulta-documento multilingüe (mmarco-mMiniLMv2-L12-H384-v1).
- Detección de prompt injection (deberta-v3-base-prompt-injection-v2).
- Extracción de entidades y clasificación zero-shot guiada por etiquetas (GLiNER 2.5 small, base y multi).
- Tarea propietaria `julia-decision` (SupersonicLabs/Julia-1), sin más detalle en la información disponible.
- Extracción de features a nivel de encoder (tag `feature-extraction`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: son encoders, no modelos generativos.
- Ejecución en cliente sin backend: WebGPU o WASM-SIMD, con verificación de integridad de pesos.

## Casos de uso

- Búsqueda semántica en el navegador: usar all-MiniLM-L6-v2 (45,4 MB en f16) para indexar y consultar documentos locales sin enviar datos a un servidor, con latencia baja gracias al tamaño reducido del encoder.
- Moderación de sentimiento en redes sociales: twitter-roberta-base-sentiment-latest clasifica en positivo, neutro y negativo texto informal; puede ejecutarse en el cliente para prefiltrar antes de enviar a un backend.
- Filtro de prompt injection en aplicaciones LLM: deberta-v3-base-prompt-injection-v2 (388,3 MB en f16) actúa como primera barrera en el navegador o en el edge antes de reenviar la entrada a un modelo generativo.
- Reranking multilingüe en buscadores: mmarco-mMiniLMv2-L12-H384-v1 reordena los resultados de recuperación para consultas en varios idiomas, con 238,3 MB en f16 aptos para WASM.
- Extracción de entidades zero-shot: los GLiNER 2.5 permiten definir etiquetas en tiempo de inferencia (por ejemplo, "medicamento", "dosis") sin reentrenar, útil en pipelines de extracción de datos clínicos o financieros en el cliente.
- Clasificación de texto offline en aplicaciones de escritorio o extensiones: el fallback WASM-SIMD permite ejecutar DistilBERT SST-2 (134,2 MB en f16) sin GPU dedicada.
- Verificación de integridad de modelos en despliegues distribuidos: el manifiesto con sha256 por archivo y checksum por fila en `words.bin` permite auditar que los pesos servidos por CDN no han sido manipulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta tamaños de archivo por modelo y precisión, no métricas de calidad ni de latencia.

## Requisitos de hardware

- No requiere GPU dedicada: el motor funciona sobre WebGPU (con o sin `shader-f16`) o sobre WASM-SIMD en CPU.
- VRAM estimada: proporcional al tamaño del modelo elegido; en f16, desde 45,4 MB (all-MiniLM-L6-v2) hasta 578,9 MB (gliner2.5-multi-v1); en f32, desde 90,5 MB hasta 1155,2 MB.
- Cabe en cualquier GPU de consumo con WebGPU (integrada o dedicada) para los modelos pequeños; los GLiNER base y multi en f32 requieren alrededor de 1 GB de memoria gráfica.
- Despliegue: exclusivamente mediante el motor kleinhirn apuntando a `<org>/<name>/f16/manifest.json` en una revisión fijada, no a `main`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | kleinhirn-weights | ONNX Runtime Web | Transformers.js | TensorFlow.js |
|---|---|---|---|---|
| Tipo | Repositorio de pesos convertidos | Runtime de inferencia | Runtime de inferencia | Runtime de inferencia |
| Modelos incluidos | 10 encoders concretos | Depende del usuario | Amplio catálogo | Amplio catálogo |
| Backend | WebGPU + WASM-SIMD | WebGPU, WASM, WebGL | WebGPU, WASM | WebGL, WASM |
| Formato de pesos | Propietario con manifiesto y sha256 | ONNX | ONNX / safetensors | TF SavedModel / GraphModel |
| Carga parcial por filas | Sí (`words: 'rows'` con HTTP Range) | No documentado | No documentado | No documentado |
| Licencia | Per-model (mayoría Apache 2.0) | MIT | Apache 2.0 | Apache 2.0 |

La comparación es estructural: kleinhirn es un formato y motor cerrado a su propio catálogo, mientras que las alternativas son runtimes genéricos. No hay datos de rendimiento para comparar calidad ni velocidad.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no puede cargarse con `AutoModel` ni con bibliotecas estándar; requiere el motor kleinhirn.
- El modelo base declarado en los metadatos (`fastino/gliner2.5-small-v1`) no representa el contenido completo del repositorio, que incluye diez modelos distintos.
- Licencia `other` con `license_name: per-model`: el uso comercial depende de la licencia de cada modelo; `twitter-roberta-base-sentiment-latest` es CC-BY-4.0 y exige atribución, el resto es Apache 2.0. Revisar el `NOTICE` de cada carpeta.
- Con `words: 'rows'`, las peticiones HTTP Range revelan al host qué tokens contiene cada texto, lo que puede ser un problema de privacidad.
- Varios modelos son solo en inglés (DistilBERT SST-2, Granite Embedding Small English R2, prompt-injection v2); el soporte multilingüe se limita a `mmarco-mMiniLMv2` y `gliner2.5-multi-v1`.
- Al ser encoders de clasificación y extracción, no generan texto y pueden producir falsos positivos o negativos en tareas como detección de prompt injection o sentimiento.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Fijar siempre una revisión concreta: la model card advierte explícitamente de no apuntar a `main`.
- No disponible información sobre sesgos específicos, límites de longitud de contexto ni rendimiento real medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/smashburger-dev/kleinhirn-weights
- Motor kleinhirn: https://github.com/smashburger-dev/kleinhirn
- Modelo base declarado: https://huggingface.co/fastino/gliner2.5-small-v1
- all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- twitter-roberta-base-sentiment-latest: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- mmarco-mMiniLMv2-L12-H384-v1: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- distilbert-base-uncased-finetuned-sst-2-english: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english
- deberta-v3-base-prompt-injection-v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- granite-embedding-small-english-r2: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- gliner2.5-base-v1: https://huggingface.co/fastino/gliner2.5-base-v1
- gliner2.5-multi-v1: https://huggingface.co/fastino/gliner2.5-multi-v1
- SupersonicLabs/Julia-1: https://huggingface.co/SupersonicLabs/Julia-1
