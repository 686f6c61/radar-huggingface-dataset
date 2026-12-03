# ryuma007/embeddinggemma-2-en36k-GGUF

## Resumen

EmbeddingGemma 2 English 36k es una variante del modelo de embeddings EmbeddingGemma 2 de Google, publicada por el usuario ryuma007 en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una reconstruccion del fichero GGUF original `embeddinggemma-2-UD-Q4_K_XL.gguf` en la que se ha recortado el vocabulario multilingue de 262.144 tokens a 36.000 tokens centrados en ingles, sin desquantizar ni reentrenar. El resultado es un fichero de 92,45 MB frente a los 167,54 MB originales, una reduccion del 44,8 %, con un uso de RAM residente de 0,09 GB frente a 0,16 GB.

El modelo conserva la arquitectura y los pesos del EmbeddingGemma 2 original (155.216.920 parametros segun los datos de safetensors) y esta pensado para generacion de embeddings de texto en ingles en entornos con recursos muy limitados: dispositivos moviles, navegador, edge computing o pipelines de recuperacion documental de baja latencia. La poda del vocabulario afecta unicamente a la matriz `token_embd.weight` y a los metadatos del tokenizador (merges BPE reducidos de 514.906 a 80.634), manteniendo intactos el resto de tensores cuantizados en Q4_K_XL.

La relevancia de esta publicacion es practica: demuestra que es posible reducir a la mitad el peso en disco de un modelo de embeddings sin degradar de forma significativa la calidad en ingles, manteniendo paridad casi exacta en tareas de clasificacion y en embeddings de imagen. Es una opcion a considerar cuando el objetivo es desplegar busqueda semantica o clasificacion ligera en ingles sobre hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (EmbeddingGemma 2, base del modelo original; detalles internos no disponibles) |
| Parametros totales | 155.216.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (unica variante publicada en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo es una adaptacion del EmbeddingGemma 2 original de Google, del que hereda arquitectura y pesos. La intervencion de ryuma007 no incluye entrenamiento ni ajuste fino: se limita a recortar el vocabulario del fichero GGUF. En concreto, se conservan todos los tokens especiales, de control y multimodales, los 256 tokens de fallback UTF-8 (`<0x00>` a `<0xFF>`) y todos los caracteres ASCII simples, y el presupuesto restante se rellena con los tokens ingleses/ASCII de mayor frecuencia respetando el orden original de token-ID. Los merges BPE se filtran en consecuencia (de 514.906 a 80.634) y se remapean los IDs de tokens especiales en los metadatos GGUF.

La operacion sobre los pesos es un slice directo de filas cuantizadas Q4_K de `token_embd.weight`, que pasa de forma `(262144, 288)` a `(36000, 288)`. Esto garantiza que cada token conservado mantiene sus pesos bit a bit identicos a los del modelo original. No hay desquantizacion, recalibracion ni reentrenamiento, por lo que las innovaciones tecnicas del modelo base (arquitectura de embeddings de EmbeddingGemma 2) se mantienen sin cambios; la unica innovacion de esta ficha es el propio procedimiento de poda de vocabulario sobre pesos cuantizados.

## Capacidades

- Generacion de embeddings de texto para similitud semantica, recuperacion y clasificacion en ingles.
- Embeddings multimodales de imagen: la model card reporta paridad exacta (coseno 1.000000) con el `mmproj-embeddinggemma-2-Q8_0.gguf` original.
- Clasificacion ligera: en el conjunto de prueba `kiln_decide` (sentimiento y banca) mantiene un 100 % de acuerdo (7/7) con el modelo original.
- Soporte de busqueda semantica y deduplicacion de documentos en ingles.
- Compatible con endpoints (tag `endpoints_compatible`) y con la CLI `kiln-cli`.
- Orientado a despliegue on-device (tag `on-device`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no un modelo generativo conversacional.
- Capacidades multilingues limitadas: los guiones no ingleses caen en tokens de bytes UTF-8, lo que aumenta el numero de tokens y reduce la calidad.

## Casos de uso

- Busqueda semantica en ingles sobre corpus pequenos: indexar y consultar documentacion, articulos o FAQs usando embeddings de 92 MB, adecuado para servidores con poca RAM o contenedores ligeros.
- Clasificacion de sentimiento y tickets de soporte: el modelo mantiene paridad con el original en el test `kiln_decide`, por lo que puede sustituirlo en pipelines de etiquetado en ingles sin reentrenar.
- Deduplicacion y clustering de documentos: calcular similitud coseno entre embeddings para agrupar noticias, resenas o registros duplicados con un coste de almacenamiento minimo.
- Recuperacion aumentada (RAG) en aplicaciones de escritorio o moviles: al ocupar 0,09 GB de RAM residente, cabe en dispositivos con 2-4 GB de memoria y permite busqueda local sin llamadas a la nube.
- Filtrado previo en pipelines de datos: precalcular embeddings en lotes para descartar contenido irrelevante antes de pasarlo a un modelo mayor, reduciendo el coste computacional global.
- Moderacion y triaje de contenido en ingles: usar la similitud con embeddings de referencia para marcar textos proximos a categorias conocidas (spam, quejas, resenas positivas).
- Busqueda multimodal ligera: combinado con `mmproj-embeddinggemma-2-Q8_0.gguf`, permite recuperar imagenes por texto manteniendo la calidad del modelo original segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible. La model card solo incluye comparativas internas frente al modelo original:

| Metrica | Original (262k vocab) | Recortado (en36k) |
|---|---:|---:|
| Tamano de fichero | 167,54 MB | 92,45 MB (-44,8 %) |
| RAM residente | 0,16 GB | 0,09 GB |
| Tamano de vocabulario | 262.144 | 36.000 |
| Merges BPE | 514.906 | 80.634 |
| 20 textos ingleses diversos | baseline | 8/20 identicos bit a bit, coseno medio 0,9745, mediana 0,9813 |
| `kiln_decide` (sentimiento y banca) | baseline | 7/7 (100 %) de acuerdo |
| Embedding de imagen con mmproj Q8_0 | baseline | coseno 1,000000, max_abs_diff 0,000000 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,09 GB residentes en el build recortado (0,16 GB en el original), segun medicion en Apple M4 Pro con Metal.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo es tan pequeno que la GPU no es un cuello de botella. Funciona tambien en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, integradas Apple Silicon) y en dispositivos moviles con 2 GB de RAM o mas.
- Opciones de despliegue: `kiln-cli` (documentado en la model card), llama.cpp y cualquier runtime compatible con GGUF/ggml (por ejemplo, Ollama si acepta el fichero). vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles de forma numerica; por el tamano del modelo (92 MB) se espera inferencia en milisegundos en hardware moderno, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Tamano |
|---|---|---|---|---|---|---|
| EmbeddingGemma 2 en36k (esta ficha) | 155,2 M | no disponible | en | Apache 2.0 | GGUF Q4_K_XL | 92,45 MB |
| EmbeddingGemma 2 original (262k vocab) | 155,2 M | no disponible | multilingue | Apache 2.0 | GGUF Q4_K_XL | 167,54 MB |
| Otros modelos de embeddings ligeros | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos verificables es frente al EmbeddingGemma 2 original, del que deriva directamente. No se dispone de informacion sobre alternativas de la misma categoria (por ejemplo, otros modelos de embeddings GGUF de tamano similar) en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: los textos en otros idiomas caen en tokens de bytes UTF-8, lo que incrementa el numero de tokens y degrada la calidad; para cargas multilingues debe usarse el modelo original de 262k.
- Perdida de calidad medible: en la prueba de 20 textos ingleses, solo 8 de 20 embeddings son identicos bit a bit al original; el coseno medio es 0,9745, por lo que hay deriva en algunos dominios (codigo, ciencia, resenas).
- Es un modelo de embeddings, no generativo: no produce texto, no razona, no soporta tool calling ni agentes.
- Riesgo de sesgo heredado del modelo base EmbeddingGemma 2; no se documentan evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud semantica puede producir falsos positivos en recuperacion si el corpus es muy especializado.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en documentos largos sin verificar el limite del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al ser una modificacion de un modelo de Google conviene revisar los terminos del EmbeddingGemma 2 original.
- Repositorio con 136 descargas y 0 likes: ecosistema muy reducido, sin garantias de mantenimiento ni soporte.
- El procedimiento de poda depende del fichero GGUF concreto (`embeddinggemma-2-UD-Q4_K_XL.gguf`); no es portable a otras cuantizaciones sin repetir el proceso.

## Enlaces

- Hugging Face: https://huggingface.co/ryuma007/embeddinggemma-2-en36k-GGUF
- Modelo base EmbeddingGemma 2: no disponible en la informacion proporcionada
- `mmproj-embeddinggemma-2-Q8_0.gguf`: no disponible en la informacion proporcionada
- `kiln-cli`: no disponible en la informacion proporcionada
