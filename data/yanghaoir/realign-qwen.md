# yanghaoir/ReAlign-Qwen

## Resumen

ReAlign-Qwen es un adaptador PEFT (LoRA) publicado por Hao Yang (Northeastern University) y colaboradores de Tsinghua University y Alibaba Group, construido sobre el modelo base Qwen2.5-VL-7B-Instruct. No es un modelo generativo de propósito general, sino un retriever visual de documentos: recibe una consulta textual y una imagen de página, y produce una representación para recuperación (visual document retrieval). El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo.

El método subyacente, ReAlign (Reasoning-Guided Alignment), emplea la capacidad de razonamiento de un VLM para generar descripciones visuales finas y conscientes de la consulta, identificando las regiones de la página relevantes para cada query. Esas descripciones actúan como señal de supervisión durante el entrenamiento del retriever, de modo que el modelo aprende a fijarse en las pistas visuales críticas de maquetaciones complejas (tablas, formularios, gráficos) en lugar de en el texto superficial de la página.

El trabajo fue aceptado en SIGIR 2026 (páginas 2162-2173) y se distribuye con licencia MIT. Es relevante para quien construye sistemas RAG sobre documentos escaneados o con estructura visual rica, donde los retrievers puramente textuales rinden mal. El modelo está orientado a inglés y su uso previsto es la recuperación, no la generación de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal con vision encoder) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y se aplica sobre el base en la precision que se elija |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

ReAlign-Qwen no entrena un transformer desde cero: es un adaptador LoRA que se acopla al VLM Qwen2.5-VL-7B-Instruct, que combina un encoder visual con un decoder de lenguaje. La innovacion del método es la generacion de supervisión: un VLM identifica las regiones de la página relacionadas con la consulta y redacta descripciones conscientes de la query, que se usan para alinear finamente el retriever con las pistas visuales relevantes. El resultado es una representación de documento que codifica tanto el contenido como la estructura visual relevante para la búsqueda.

El entrenamiento utiliza el corpus NTT-hil-insight/OpenDocVQA-Corpus como conjunto de datos. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO; esos datos deben consultarse en el paper (arXiv 2604.07419) y en el repositorio GitHub del proyecto. El repositorio incluye también una variante sobre Phi-3-vision-128k-instruct (ReAlign-Phi3v) y el conjunto de entrenamiento publicado (ReAlign-Trainset).

## Capacidades

- Recuperación visual de documentos: dado un par (consulta, imagen de página), genera la representación necesaria para ranking de documentos.
- Comprensión de maquetaciones complejas: tablas, formularios, gráficos y documentos con estructura visual densa.
- Alineación fina guiada por razonamiento: el entrenamiento le enseña a atender a regiones concretas de la página relevantes para la consulta.
- Procesamiento multimodal: hereda del modelo base la capacidad de procesar imagen y texto conjuntamente.
- Especialización en inglés: el corpus y el entrenamiento están orientados a documentos en inglés.
- No está pensado como modelo generativo de respuestas: su salida es una representación para recuperación, no texto libre.
- Tool calling, agentes y modo thinking: no documentados para este adaptador; no disponibles en la informacion proporcionada.

## Casos de uso

- RAG sobre documentos escaneados: indexar páginas de PDF como imágenes y usar ReAlign-Qwen para recuperar las páginas relevantes ante una consulta, evitando los errores de extracción OCR en maquetaciones complejas.
- Búsqueda en informes financieros: localizar tablas y gráficos concretos dentro de memorias anuales donde la respuesta depende de la estructura visual y no solo del texto.
- Atención al cliente sobre manuales técnicos: recuperar la página exacta de un manual con diagramas o esquemas para alimentar un generador de respuestas posterior.
- Gestión documental empresarial: búsqueda semántica sobre facturas, formularios y contratos escaneados, donde el retriever debe fijarse en campos y regiones específicas.
- Investigación académica: recuperación de figuras y tablas relevantes en colecciones de papers, útil para revisiones sistemáticas y asistentes de lectura.
- Evaluación de pipelines de retrieval: servir como componente de referencia en experimentos de recuperación visual de documentos, dado que el método y los datos están publicados (SIGIR 2026).
- Construcción de bases vectoriales multimodales: generar embeddings de páginas para índices de búsqueda en sistemas de gestión del conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv 2604.07419) y a las actas de SIGIR 2026 para los resultados experimentales; no se incluyen cifras de MMLU, HumanEval, GSM8K ni métricas de retrieval (nDCG, Recall@k) en el material proporcionado.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB; el coste real lo determina el modelo base Qwen2.5-VL-7B-Instruct.
- VRAM estimada para inferencia del base en BF16: aproximadamente 15-16 GB, más el overhead del encoder visual y las activaciones.
- En cuantización de 8 bits: en torno a 8-9 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones para el base, no publicadas para este adaptador).
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y evaluación a escala; RTX 4090 (24 GB) suficiente para inferencia en BF16 de una sola instancia.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 en BF16; en GPUs de 8-12 GB requiere cuantización del base.
- Despliegue: el adaptador es PEFT, por lo que se carga con la librería `peft` sobre el base; para servicio se puede fusionar y servir con vLLM o TGI (verificar soporte de Qwen2.5-VL en la versión usada). llama.cpp y Ollama dependen de la disponibilidad de soporte para el base multimodal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReAlign-Qwen | Qwen2.5-VL-7B-Instruct | 7B (adaptador LoRA) | No disponible | Retrieval visual de documentos | MIT | Hugging Face (adaptador) |
| ReAlign-Phi3v | Phi-3-vision-128k-instruct | ~4,2B (adaptador LoRA) | 128k (base) | Retrieval visual de documentos | No disponible en la informacion | Hugging Face (adaptador) |
| ColPali (referencia de la categoría) | PaliGemma / otros | ~3B | No disponible | Retrieval visual de documentos | No disponible en la informacion | Hugging Face |

La comparación con ColPali y otros retrievers visuales de la misma categoría no puede completarse con datos de rendimiento porque no se han publicado métricas en la informacion disponible; se recomienda consultar el paper para la comparativa experimental.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere descargar y cargar Qwen2.5-VL-7B-Instruct, con el coste de almacenamiento y VRAM asociado.
- Uso restringido a recuperación: no debe emplearse como generador de respuestas ni como chatbot; su salida es una representación para ranking.
- Idioma: entrenado y evaluado en inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Sesgos: no se documentan análisis de sesgo; al heredar el base, puede reproducir los sesgos de Qwen2.5-VL y del corpus OpenDocVQA.
- Riesgo de alucinación: menor que en un modelo generativo, pero las descripciones generadas durante el entrenamiento podrían introducir ruido en la señal de supervisión si el VLM alucina regiones.
- Licencia MIT para el adaptador; conviene verificar los términos del modelo base Qwen2.5-VL-7B-Instruct antes de uso comercial en producción.
- Documentación escasa: la model card no detalla hiperparámetros de entrenamiento, composición del dataset ni métricas; para producción es imprescindible revisar el paper y el repositorio GitHub.
- Madurez: 52 descargas y 3 likes en el momento de la consulta; ecosistema pequeño y poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanghaoir/ReAlign-Qwen
- Paper (arXiv): https://huggingface.co/papers/2604.07419
- DOI SIGIR 2026: https://doi.org/10.1145/3805712.3809602
- Repositorio GitHub: https://github.com/NEUIR/ReAlign
- Colección ReAlign en Hugging Face: https://huggingface.co/collections/yanghaoir/realign
- Variante sobre Phi-3-vision: https://huggingface.co/yanghaoir/ReAlign-Phi3v
- Dataset de entrenamiento: https://huggingface.co/datasets/yanghaoir/ReAlign-Trainset
- Corpus OpenDocVQA: https://huggingface.co/datasets/NTT-hil-insight/OpenDocVQA-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Contacto: yanghao123@mails.neu.edu.cn
