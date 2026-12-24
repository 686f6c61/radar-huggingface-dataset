# rustam1221/topqir-uzbek-embedding

## Resumen

Topqir v1.1.4 (del uzbeko "perspicaz") es un modelo compacto de embeddings de texto desarrollado por rustam1221, orientado a búsqueda semántica y RAG en uzbeko. Convierte texto en vectores de 384 dimensiones y es capaz de leer uzbeko tanto en alfabeto latino como cirílico: una consulta en un alfabeto recupera documentos escritos en el otro. Soporta además ruso e inglés, así como consultas mixtas con palabras rusas o inglesas incrustadas en frases uzbekas.

El modelo se destiló a partir de dos grandes modelos de embeddings multilingües y un reranker cross-encoder hacia un encoder ModernBERT de 24,9 millones de parámetros de transformer (70,7 millones totales incluyendo embeddings de tokens), y se comprimió a 68 MB en formato int8 de OpenVINO para inferencia en CPU sin pérdida medible en uzbeko. Los resultados declarados por el autor lo sitúan por delante de `BAAI/bge-m3` en consultas naturales en uzbeko (58,3 % accuracy@1 frente a 53,6 %).

Es relevante ahora porque cubre un hueco poco atendido en NLP de lenguas de bajos recursos: un modelo de embeddings específico para uzbeko, listo para producción en CPU, con vectores Matryoshka (truncables a 256 o 128 dimensiones) y formatos safetensors, ONNX y OpenVINO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT, 13 capas, hidden size 384, 6 cabezas de atención, atención global y local alternada (128 tokens), RoPE |
| Parámetros totales | 70.745.088 (24,9 M transformer + 45,8 M embeddings de tokens) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens (longitud de entrenamiento) |
| Tipos de cuantización | int8 (OpenVINO y ONNX), pesos completos (safetensors, OpenVINO y ONNX) |
| Idiomas soportados | uz (latino y cirílico), ru, en |
| Licencia | Topqir Evaluation License (gratuita para pruebas e investigación; uso comercial requiere licencia) |
| Formato de pesos | safetensors, OpenVINO (`.xml`), ONNX (completo y `model_quantized.onnx`) |
| Vocabulario | 119.309 tokens (podado desde 256.000) |
| Dimensiones de salida | 384, mean pooling; Matryoshka a 256 y 128 |
| Similitud | coseno |
| Prefijos | ninguno (consultas y documentos se codifican igual) |
| Modelo base | `hotchpotch/bekko-embedding-v1-a25m` |

## Arquitectura y entrenamiento

Topqir es un bi-encoder (encoder de oraciones) basado en ModernBERT: 13 capas con tamaño oculto de 384 y 6 cabezas de atención, alternando atención global y atención local de 128 tokens, con RoPE. La salida se obtiene por mean pooling y norma coseno, con tres dimensiones disponibles (384, 256 y 128) mediante entrenamiento Matryoshka. El tokenizador convierte el cirílico a latino internamente, de modo que los corpus de alfabéto mixto no requieren preprocesado.

El modelo se destiló mediante knowledge distillation desde dos grandes modelos multilingües de embeddings y un reranker cross-encoder hacia el encoder ModernBERT. Los datos citados en la model card incluyen `Digitaluz/uzbek-language-corpus` y `miracl/miracl`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de embeddings de texto de 384 dimensiones para búsqueda semántica, recuperación y RAG.
- Compatibilidad entre alfabetos: consultas en cirílico recuperan documentos en latino y viceversa.
- Comprensión de uzbeko mixto con palabras rusas o inglesas incrustadas.
- Multilingüe: uzbeko (latino y cirílico), ruso e inglés.
- Vectores Matryoshka: truncables a 256 o 128 dimensiones para reducir el tamaño del índice hasta 3x.
- Inferencia en CPU (int8 OpenVINO, ~4,8 ms por consulta en un núcleo) y en GPU de consumo (~1.100 pasajes/s).
- Integración con sentence-transformers, Text Embeddings Inference y endpoints compatibles.
- Formato ONNX Runtime para despliegues sin PyTorch.

## Casos de uso

- Búsqueda semántica en corpus uzbekos en latino y cirílico: el tokenizador normaliza el alfabeto internamente, de modo que un índice único sirve a usuarios de ambos alfabetos sin preprocesado.
- RAG sobre documentación uzbeka: los embeddings de 384 dimensiones y los 320 tokens de contexto de entrenamiento permiten indexar pasajes de noticias, artículos o normativa para un LLM de generación aumentada con recuperación.
- Atención al cliente en uzbeko con consultas mixtas: la comprensión de frases con préstamos rusos o ingleses encaja con el habla real de usuarios bilingües en Uzbekistán.
- Despliegue en CPU sin GPU: el int8 de OpenVINO (68 MB, ~4,8 ms por consulta) permite servir búsqueda semántica en servidores modestos o entornos edge.
- Indexación a gran escala con vectores truncados: Matryoshka a 128 o 256 dimensiones reduce el tamaño del índice hasta 3x para corpus masivos de baja latencia.
- Integración en pipelines de búsqueda corporativa multilingüe: cobertura de uzbeko, ruso e inglés en un stesso modelo simplifica índices con contenido mixto.
- Re-ranking y recuperación en motores como Qdrant: el repositorio de GitHub incluye un ejemplo de RAG con Qdrant y un servidor FastAPI.

## Benchmarks y rendimiento

Datos declarados por el autor (accuracy@1 en recuperación):

| Dataset | Id de configuración | Accuracy@1 |
|---|---|---|
| Belebele (uzn_Latn, question to passage) | `facebook/belebele`, uzn_Latn, test | 83,1 |
| Belebele (rus_Cyrl, question to passage) | `facebook/belebele`, rus_Cyrl, test | 75,0 |
| Belebele (eng_Latn, question to passage) | `facebook/belebele`, eng_Latn, test | 90,6 |
| Uzbek news retrieval | `Dovud-Asadov/uzbek-embedding-dataset`, test | 77,7 |

Además, en pruebas propias del autor (no publicadas como resultado de benchmark estructurado) se declara 58,3 % accuracy@1 y 81,0 % en top 3 en consultas naturales en uzbeko, frente a 53,6 % y 70,2 % de `BAAI/bge-m3`.

## Requisitos de hardware

- VRAM muy reducida: modelo de 70,7 M parámetros; 68 MB en int8 OpenVINO; el repo completo ocupa 0,7 GB.
- Cabe sobradamente en cualquier GPU de consumo (incluso integradas) y en CPU.
- Inferencia en CPU: ~4,8 ms por consulta en un único núcleo con int8 OpenVINO (~1.100 pasajes/s en GPU de consumo, según el autor).
- Despliegue: sentence-transformers (PyTorch/safetensors), OpenVINO (`openvino/openvino_model_qint8.xml`), ONNX Runtime (`onnx/model_quantized.onnx`), Text Embeddings Inference y endpoints compatibles.
- No requiere GPU para producción habitual; la model card recomienda el int8 de OpenVINO cuando no hay GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento uzbeko |
|---|---|---|---|---|---|
| Topqir v1.1.4 | 70,7 M (24,9 M transformer) | 320 tokens (longitud de entrenamiento) | uz, ru, en | Topqir Evaluation License (comercial con licencia) | 58,3 % acc@1 en consultas naturales (pruebas del autor) |
| BAAI/bge-m3 | no disponible en la información | no disponible | multilingüe | no disponible en la información | 53,6 % acc@1 en consultas naturales (comparativa del autor) |
| hotchpotch/bekko-embedding-v1-a25m | no disponible en la información | no disponible | no disponible | no disponible en la información | no disponible (es el modelo base de Topqir) |

## Limitaciones y advertencias

- El contexto de entrenamiento es de 320 tokens: los pasajes o consultas más largos pueden perder información; se recomienda fragmentar.
- Solo se declaran capacidades vectoriales de similitud coseno tras mean pooling; no soporta prefijos de consulta/documento (ambos se codifican igual).
- Licencia Topqir Evaluation License: uso comercial requiere licencia contactando al autor; no es una licencia de código abierto estándar.
- Los resultados de benchmarks son declarados por el autor (`verified: false` en el model-index); no son verificados por un tercero.
- Cobertura lingüística limitada a uzbeko, ruso e inglés; para otras lenguas debe evaluarse antes de usar.
- El tamaño reducido del transformer (24,9 M parámetros) puede implicar menor precisión que modelos multilingües grandes en tareas fuera del dominio de recuperación.
- Riesgo de sesgos y alucinación en las representaciones derivadas de los corpus de entrenamiento (`Digitaluz/uzbek-language-corpus`, `miracl/miracl`); no se documentan análisis de sesgo.
- Los resultados de accuracy@1 varían notablemente entre idiomas (75,0 % en ruso frente a 90,6 % en inglés en Belebele); el rendimiento en ruso es el más bajo de los tres.

## Enlaces

- Hugging Face: https://huggingface.co/rustam1221/topqir-uzbek-embedding
- Demo Space: https://huggingface.co/spaces/rustam1221/topqir-demo
- Repositorio GitHub: https://github.com/rustammdev/topqir-embedding
- Paper referenciado en tags: arxiv:2612.01794 (no se proporciona URL directa en la información disponible)
- Datasets: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus, https://huggingface.co/datasets/miracl/miracl
- Modelo base: https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- Contacto para licencia comercial: rustamm.nuriddinov@gmail.com
