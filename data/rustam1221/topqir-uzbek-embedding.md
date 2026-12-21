# rustam1221/topqir-uzbek-embedding

## Resumen

Topqir v1.1.3 es un modelo de embeddings de texto compacto orientado a búsqueda y generación aumentada por recuperación (RAG) en uzbeko, desarrollado por el usuario de Hugging Face rustam1221. Se trata de un bi-encoder basado en ModernBERT que proyecta texto a vectores de 384 dimensiones y es capaz de leer uzbeko tanto en escritura latina como cirílica: una consulta en un alfabeto recupera documentos escritos en el otro, ya que el tokenizador convierte el cirílico a latino internamente.

El modelo se destila a partir de dos modelos de embeddings multilingües grandes y un reranker cross-encoder hacia un encoder ModernBERT de 24,9 millones de parámetros de transformer (70,7 millones totales, incluyendo 45,8 millones en embeddings de tokens), y después se comprime a 68 MB en int8 OpenVINO para inferencia en CPU. Su relevancia actual radica en que cubre un hueco poco atendido: recuperación semántica de calidad en uzbeko, un idioma con escasa representación en modelos de embeddings generalistas, con un coste de despliegue muy bajo (4,8 ms por consulta en un núcleo de CPU y unos 1.100 pasajes por segundo en GPU de consumo).

La versión v1.1.3 se publicó el 18 de diciembre de 2026 bajo la Topqir Evaluation License, gratuita para pruebas e investigación pero con necesidad de licencia para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (bi-encoder), 13 capas, hidden size 384, 6 cabezas de atención, atención alterna global y local (128 tokens), RoPE |
| Parametros totales | 70,7 M (24,9 M transformer + 45,8 M embeddings de tokens) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens (longitud de secuencia de entrenamiento); atención local de 128 tokens |
| Tipos de cuantizacion | int8 (OpenVINO y ONNX), además de variantes completas en PyTorch (safetensors), OpenVINO y ONNX |
| Idiomas soportados | uzbeko (latino y cirílico), ruso, inglés |
| Licencia | topqir-evaluation-license (gratuita para pruebas e investigación; uso comercial requiere licencia) |
| Formato de pesos | safetensors, OpenVINO, ONNX |
| Dimension de salida | 384 (mean pooling); Matryoshka a 256 y 128 |
| Vocabulario | 119.309 tokens (podado desde 256.000) |
| Similitud | coseno |
| Prefijos | ninguno (consultas y documentos se codifican igual) |
| Modelo base | hotchpotch/bekko-embedding-v1-a25m |

## Arquitectura y entrenamiento

El modelo es un bi-encoder de tipo sentence embedding construido sobre un encoder ModernBERT de 13 capas con tamaño oculto 384 y 6 cabezas de atención. La arquitectura alterna capas de atención global con capas de atención local de 128 tokens y emplea codificación posicional rotatoria (RoPE). El vocabulario se podó de 256.000 a 119.309 tokens, lo que reduce el tamaño de la matriz de embeddings (45,8 millones de parámetros) respecto al modelo base. La salida es un vector de 384 dimensiones obtenido por mean pooling, con soporte Matryoshka que permite truncar a 256 o 128 dimensiones para reducir el tamaño del índice hasta tres veces.

El entrenamiento combina destilación de conocimiento desde dos modelos de embeddings multilingües grandes y un reranker cross-encoder hacia el encoder ModernBERT de 25 millones de parámetros de transformer. Se utilizaron los datasets Digitaluz/uzbek-language-corpus y miracl/miracl. El tokenizador incorpora conversión interna de cirílico a latino, de modo que corpus con escritura mixta no requieren preprocesado. La longitud de secuencia de entrenamiento es de 320 tokens. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline sentence-similarity).
- Recuperación de pasajes (retrieval) y búsqueda semántica sobre corpus en uzbeko, ruso e inglés.
- Manejo agnóstico de escritura: consultas en cirílico recuperan documentos en latino y viceversa.
- Vectores Matryoshka truncables a 256 y 128 dimensiones.
- Codificación sin prefijos: consultas y documentos usan el mismo formato.
- Integración con sentence-transformers, con backends PyTorch, OpenVINO y ONNX.
- Soporte para text-embeddings-inference y endpoints compatibles.
- Capacidad multilingüe limitada a uz, ru y en.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Búsqueda semántica en corpus uzbekos: el modelo permite indexar pasajes en latino y cirílico y recuperar los más relevantes ante consultas en cualquiera de las dos escrituras, sin preprocesado, gracias a la normalización interna del tokenizador.
- RAG sobre documentación en uzbeko: con vectores de 384 dimensiones y 320 tokens de contexto por fragmento, se integra en pipelines de recuperación que alimentan a un LLM generativo; el repositorio del autor incluye un ejemplo con Qdrant.
- Atención al cliente y buscadores internos: su latencia de 4,8 ms por consulta en un núcleo de CPU permite desplegar búsqueda semántica en servidores sin GPU.
- Recuperación multilingüe uz/ru/en: útil en organizaciones de Uzbekistán que manejan documentación en uzbeko, ruso e inglés y necesitan un único índice vectorial.
- Reducción de costes de índice con Matryoshka: truncando a 128 dimensiones se reduce el tamaño del índice hasta tres veces con pérdida controlada, adecuado para corpus de cientos de miles de pasajes.
- Despliegue en edge o entornos con CPU: la variante int8 OpenVINO de 68 MB cabe en servidores modestos y permite procesar unos 1.100 pasajes por segundo en GPU de consumo.
- Filtrado y deduplicación de corpus uzbekos: la similitud coseno entre embeddings permite detectar duplicados o near-duplicates en datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Retrieval | Belebele uzn_Latn (question to passage) | Accuracy@1 | 83,1 |
| Retrieval | Belebele rus_Cyrl (question to passage) | Accuracy@1 | 75,0 |
| Retrieval | Belebele eng_Latn (question to passage) | Accuracy@1 | 90,6 |
| Retrieval | Uzbek news retrieval (Dovud-Asadov/uzbek-embedding-dataset) | Accuracy@1 | 77,7 |

Además, la model card menciona que en sus pruebas con consultas naturales en uzbeko el modelo obtiene 58,3 % de accuracy@1 y 81,0 % en top-3, frente a 53,6 % y 70,2 % de BAAI/bge-m3.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 0,7 GB en el repositorio; la variante int8 OpenVINO pesa 68 MB. En GPU, el consumo de memoria es inferior a 1 GB en fp32 y muy inferior en int8.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es más que suficiente; en GPU de consumo el autor reporta unos 1.100 pasajes por segundo.
- Cabe en GPU de consumo: sí, con amplio margen, e incluso en CPU.
- Opciones de despliegue: sentence-transformers (PyTorch/safetensors), OpenVINO, ONNX Runtime, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: 4,8 ms por consulta en un solo núcleo de CPU con int8 OpenVINO; aproximadamente 1.100 pasajes por segundo en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en uzbeko | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| topqir-uzbek-embedding | 70,7 M | 320 tokens | 58,3 % acc@1 en consultas naturales (autor) | Topqir Evaluation License (comercial requiere licencia) | Hugging Face, GitHub |
| BAAI/bge-m3 | no disponible en la informacion | no disponible | 53,6 % acc@1 en consultas naturales (autor) | no disponible en la informacion | Hugging Face |
| hotchpotch/bekko-embedding-v1-a25m | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |

La comparación con bge-m3 procede de las pruebas del propio autor y no está verificada de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un modelo de embeddings y no generativo, no alucina texto, pero la recuperación puede devolver pasajes irrelevantes si el corpus o las consultas quedan fuera de dominio.
- Limitaciones de contexto: la longitud de entrenamiento es de 320 tokens, por lo que pasajes más largos deben fragmentarse; la atención local de 128 tokens puede limitar la captura de dependencias largas.
- Limitaciones de idioma: soporte limitado a uzbeko, ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: la Topqir Evaluation License es gratuita para pruebas e investigación, pero el uso comercial requiere contactar con el autor para obtener una licencia.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados; los backends ONNX y OpenVINO devuelven vectores sin normalizar, por lo que hay que usar similitud coseno o normalizar explícitamente.
- El modelo no genera texto ni soporta tool calling; debe combinarse con un LLM para tareas RAG completas.

## Enlaces

- Hugging Face: https://huggingface.co/rustam1221/topqir-uzbek-embedding
- Demo Space: https://huggingface.co/spaces/rustam1221/topqir-demo
- Repositorio GitHub: https://github.com/rustammdev/topqir-embedding
- Modelo base: https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- Dataset Digitaluz/uzbek-language-corpus: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset Uzbek news retrieval: https://huggingface.co/datasets/Dovud-Asadov/uzbek-embedding-dataset
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Paper (arXiv:2612.01794): https://arxiv.org/abs/2612.01794
