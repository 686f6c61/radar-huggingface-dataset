# rustam1221/topqir-uzbek-embedding

## Resumen

Topqir v1.0.0 es un modelo de embeddings de texto compacto desarrollado por el usuario rustam1221, disenado especificamente para busqueda y generacion aumentada por recuperacion (RAG) en uzbeko. El modelo emplea una arquitectura ModernBERT de 13 capas con 384 dimensiones ocultas y 6 cabezas de atencion, con un total de 70,7 millones de parametros (24,9M en el transformer y 45,8M en embeddings de tokens). Su principal innovacion es la capacidad de procesar uzbeko tanto en escritura latina como cirilica de forma agnostica al alfabeto: el tokenizador convierte automaticamente el cirilico a latino, permitiendo que una consulta en un alfabeto recupere documentos escritos en el otro.

El modelo se ha destilado a partir de dos grandes modelos multilingues de embeddings y un reranker cross-encoder, y se ha comprimido a 68 MB en formato int8 OpenVINO para inferencia en CPU. Con 384 dimensiones de salida y soporte Matryoshka (truncable a 256 y 128 dimensiones), ofrece un equilibrio entre calidad de recuperacion y eficiencia computacional. Es relevante ahora porque cubre un nicho poco atendido: la recuperacion semantica de alta calidad para uzbeko, un idioma con recursos limitados, con un rendimiento declarado superior a BAAI/bge-m3 en consultas naturales en uzbeko (58,3% accuracy@1 frente a 53,6%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder, 13 capas, hidden size 384, 6 cabezas de atencion, atencion global y local alternada (128 tokens), RoPE |
| Parametros totales | 70.745.088 (24,9M transformer + 45,8M embeddings de tokens) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens de entrenamiento; truncacion recomendada a 512 tokens en inferencia |
| Tipos de cuantizacion | int8 (OpenVINO y ONNX), pesos completos en safetensors |
| Idiomas soportados | uzbeko (latino y cirilico), ruso, ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), OpenVINO (full e int8), ONNX (full e int8) |

## Arquitectura y entrenamiento

Topqir es un bi-encoder de frases basado en ModernBERT, con 13 capas, dimension oculta de 384, 6 cabezas de atencion y atencion alternada entre global y local (ventana de 128 tokens) con embeddings posicionales rotatorios (RoPE). El vocabulario fue podado de 256.000 a 119.309 tokens. La salida es un vector de 384 dimensiones obtenido mediante mean pooling, con soporte Matryoshka para truncar a 256 o 128 dimensiones. La similitud se calcula por coseno y no requiere prefijos: consultas y documentos se codifican de la misma forma.

El entrenamiento se basa en destilacion de conocimiento (knowledge distillation) a partir de dos grandes modelos multilingues de embeddings y un reranker cross-encoder, utilizando el modelo base hotchpotch/bekko-embedding-v1-a25m. Los datasets citados incluyen Digitaluz/uzbek-language-corpus y miracl/miracl. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO. El modelo se ha comprimido a 68 MB en int8 OpenVINO sin perdida medible en uzbeko segun el autor.

## Capacidades

- Generacion de embeddings de texto de 384 dimensiones con mean pooling y similitud por coseno.
- Recuperacion semantica y busqueda de pasajes (retrieval) en uzbeko, ruso e ingles.
- Procesamiento agnostico al alfabeto: el tokenizador convierte cirilico a latino internamente, permitiendo recuperacion cruzada entre alfabetos sin preprocesamiento.
- Vectores Matryoshka truncables a 256 y 128 dimensiones para reducir el tamano del indice hasta 3x.
- Soporte de RAG (generacion aumentada por recuperacion) y busqueda semantica.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de embeddings, no generativo).
- No dispone de capacidades de vision, audio ni modo de razonamiento (thinking mode).
- Capacidades multilingues limitadas a uzbeko (latino y cirilico), ruso e ingles.

## Casos de uso

- Busqueda semantica en corpus uzbekos: el modelo codifica consultas y documentos en el mismo espacio vectorial de 384 dimensiones, permitiendo recuperar pasajes relevantes de un corpus en uzbeko con una precision declarada de 83,1% accuracy@1 en Belebele uzbeko. Es adecuado porque maneja tanto latino como cirilico sin preprocesamiento.
- RAG sobre documentacion en uzbeko: integrado en un pipeline de generacion aumentada por recuperacion, el modelo recupera pasajes relevantes para alimentar a un LLM generativo. Su ventana de 320 tokens de entrenamiento y su eficiencia en CPU lo hacen viable para despliegues con recursos limitados.
- Busqueda cruzada entre alfabetos: en corpus mixtos donde algunas fuentes estan en cirilico y otras en latino, el modelo permite que una consulta en un alfabeto recupere documentos en el otro gracias a la conversion interna en el tokenizador.
- Indexacion y recuperacion en produccion con CPU: con 68 MB en int8 OpenVINO y 4,8 ms por consulta en un solo nucleo de CPU, el modelo es adecuado para servicios de busqueda desplegados sin GPU, como intranets o aplicaciones web de bajo trafico.
- Clasificacion y agrupamiento de textos uzbekos: los embeddings de 384 dimensiones pueden usarse para tareas de clustering, deduplicacion o clasificacion semantica de documentos en uzbeko, ruso o ingles.
- Sistemas de recomendacion de contenido en uzbeko: el modelo permite calcular similitud entre consultas de usuarios y articulos o noticias, facilitando recomendaciones semanticas en un idioma con pocos recursos.
- Deteccion de duplicados y near-duplicates en corpus multilingues: la similitud por coseno sobre vectores Matryoshka truncados a 128 dimensiones permite comparaciones rapidas con indices reducidos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Retrieval | Belebele (uzn_Latn, question to passage) | Accuracy@1 | 83,1 |
| Retrieval | Belebele (rus_Cyrl, question to passage) | Accuracy@1 | 75,0 |
| Retrieval | Belebele (eng_Latn, question to passage) | Accuracy@1 | 90,6 |
| Retrieval | Uzbek news retrieval (Dovud-Asadov/uzbek-embedding-dataset) | Accuracy@1 | 77,7 |

El autor declara ademas, en pruebas propias sobre consultas naturales en uzbeko, un 58,3% de accuracy@1 y un 81,0% en top-3, frente al 53,6% y 70,2% de BAAI/bge-m3. Estos datos no aparecen en el model-index oficial y no estan verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en safetensors ocupa aproximadamente 0,7 GB en disco; en int8 OpenVINO o ONNX se reduce a 68 MB, por lo que la huella en memoria es inferior a 1 GB en cualquier formato.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede ejecutar el modelo con holgura; en GPU de datacenter (A100, H100) el modelo no aprovecha la capacidad de computo por su tamano reducido.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: sentence-transformers (PyTorch/safetensors), OpenVINO (recomendado para CPU), ONNX Runtime, y compatibilidad con text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: 4,8 ms por consulta en un solo nucleo de CPU (int8 OpenVINO) y aproximadamente 1.100 pasajes por segundo en una GPU consumer, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Idiomas | Licencia | Rendimiento uzbeko |
|---|---|---|---|---|---|---|
| topqir-uzbek-embedding | 70,7M | 320 tokens (entrenamiento) | 384 (Matryoshka 256/128) | uz, ru, en | MIT | 83,1% acc@1 Belebele uz; 58,3% acc@1 consultas naturales |
| BAAI/bge-m3 | no disponible en la informacion | no disponible | no disponible | multilingue | MIT | 53,6% acc@1 consultas naturales (segun el autor) |
| hotchpotch/bekko-embedding-v1-a25m | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | modelo base del que se destila Topqir |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa completa con otros modelos de embeddings especializados en uzbeko.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre corpus uzbekos y MIRACL, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: al ser un modelo de embeddings y no generativo, no alucina texto, pero puede producir recuperaciones erroneas si los documentos del indice son ambiguos o el dominio es muy especializado.
- Limitaciones de contexto: la longitud de entrenamiento es de 320 tokens; textos mas largos deben truncarse, lo que puede degradar la calidad de recuperacion en documentos extensos.
- Limitaciones de idioma: solo cubre uzbeko, ruso e ingles; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones significativas, pero se recomienda conservar el aviso de copyright.
- Caveats para produccion: los backends ONNX y OpenVINO devuelven vectores sin normalizar; es necesario usar similitud por coseno o normalizar explicitamente. Los benchmarks declarados por el autor no estan verificados. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rustam1221/topqir-uzbek-embedding
- Modelo base: https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- Dataset Digitaluz/uzbek-language-corpus: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
- Dataset miracl/miracl: https://huggingface.co/datasets/miracl/miracl
- Dataset Dovud-Asadov/uzbek-embedding-dataset: https://huggingface.co/datasets/Dovud-Asadov/uzbek-embedding-dataset
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Paper referenciado (arxiv:2612.01794): no disponible como URL directa en la informacion proporcionada
