# Younicorn/bge-m3-CT2

## Resumen

bge-m3-CT2 es una conversion a CTranslate2 del modelo de embeddings BAAI/bge-m3, realizada por el usuario Younicorn. BAAI/bge-m3 es un modelo de recuperacion de informacion y similitud semantica basado en la arquitectura XLM-RoBERTa que produce representaciones densas, dispersas y multi-vector, orientado a tareas de retrieval multilingue. Esta conversion no modifica los pesos originales, sino que los reempaqueta en el formato de CTranslate2 con cuantizacion int8 opcional para acelerar la inferencia en produccion.

La relevancia de esta ficha radica en que bge-m3 es uno de los modelos de embedding multilingue mas utilizados en pipelines RAG (Retrieval-Augmented Generation), y su version en CTranslate2 permite desplegarlo con menor huella de memoria y mayor throughput en GPU y CPU. El repositorio ocupa 1,7 GB e incluye dos carpetas: una en float16 (1.163 MB) y otra en int8_float16 (606 MB), con tipos de computo seleccionables en tiempo de carga.

Segun la model card, la version int8_float16 alcanza 2.868 queries/s en una RTX 4070 Ti con 857 MB de memoria en carga ligera, frente a 2.336 queries/s y 1.401 MB de la version float16, manteniendo valores de ndcg10 muy cercanos en los conjuntos de evaluacion bitext-fr-en y squad-en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, modelo de embeddings) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (en CPU Intel) |
| Idiomas soportados | no disponible (el modelo base BAAI/bge-m3 es multilingue) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo subyacente BAAI/bge-m3 emplea una arquitectura XLM-RoBERTa, un transformer encoder preentrenado de forma multilingue. bge-m3 esta disenado para generar simultaneamente representaciones densas, dispersas y multi-vector a partir de una misma pasada, lo que permite combinar recuperacion lexica y semantica en un unico modelo. Esta conversion a CTranslate2 no aporta cambios arquitectonicos: reempaqueta los pesos originales en el formato optimizado de CTranslate2 y ofrece dos variantes de precision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta conversion, ya que la model card solo documenta el proceso de conversion y los resultados de evaluacion. La innovacion tecnica destacable es la propia conversion a CTranslate2 con cuantizacion int8, que reduce el tamano a la mitad (606 MB frente a 1.163 MB) y permite elegir el tipo de computo en tiempo de carga sin reentrenar.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Produccion de representaciones densas, dispersas y multi-vector (heredadas de BAAI/bge-m3).
- Similitud de frases y oraciones (pipeline sentence-similarity).
- Recuperacion multilingue (el modelo base bge-m3 esta orientado a multiples idiomas; esta conversion no restringe idiomas).
- Extraccion de caracteristicas (feature-extraction).
- Inferencia acelerada en GPU y CPU mediante CTranslate2.
- Seleccion del tipo de computo en tiempo de carga (float16, bfloat16, int8, etc.).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en produccion: el modelo genera embeddings para indexar y consultar documentos en un motor vectorial, con la ventaja de que la version int8_float16 reduce memoria a 857 MB y aumenta el throughput a 2.868 queries/s en una RTX 4070 Ti.
- Pipelines RAG: se usa como retriever para recuperar fragmentos relevantes antes de pasarlos a un LLM generativo, aprovechando las representaciones densas y dispersas de bge-m3.
- Deduplicacion de documentos a gran escala: se calculan embeddings de grandes corpus y se agrupan por similitud coseno, con la version int8 para procesar volumenes mayores en el mismo hardware.
- Clasificacion y clustering de textos: los embeddings sirven como entrada para clasificadores o algoritmos de clustering en tareas de analisis de contenido.
- Sistemas de recomendacion basados en contenido: se comparan embeddings de items y consultas para sugerir resultados similares.
- Recuperacion multilingue: al heredar el caracter multilingue de bge-m3, permite buscar documentos en un idioma con consultas en otro.
- Despliegue en CPU: la variante int8 y el soporte de int16 para CPU Intel permiten ejecutar el modelo en servidores sin GPU.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB con CTranslate2 y CUDA):

| Variante | Tamano | ndcg10 bitext-fr-en | ndcg10 squad-en | Velocidad (GPU) | Memoria (carga ligera) |
|---|---|---|---|---|---|
| float16/ | 1.163 MB | 100,00 % | 86,83 % | 2.336,6 queries/s | 1.401 MB |
| int8_float16/ | 606 MB | 99,88 % | 87,10 % | 2.868,2 queries/s | 857 MB |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1.401 MB en carga ligera para float16 y 857 MB para int8_float16 (un batch mayor incrementa el consumo).
- GPU recomendadas: la model card reporta mediciones en una NVIDIA RTX 4070 Ti (12 GB); CTranslate2 con CUDA funciona en GPUs NVIDIA compatibles.
- Cabe en GPU de consumo: si, con amplio margen en tarjetas de 8 GB o superiores; la variante int8_float16 ocupa menos de 1 GB en carga ligera.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo), con soporte de CUDA y CPU; la variante float16 admite float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (Intel CPUs); la variante int8_float16 carga tipos int8.
- Latencia y throughput: 2.336,6 queries/s (float16) y 2.868,2 queries/s (int8_float16) en RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bge-m3-CT2 | no disponible | no disponible | ndcg10 99,88-100 % (bitext-fr-en), 86,83-87,10 % (squad-en) | MIT | CTranslate2 |
| BAAI/bge-m3 (original) | no disponible | no disponible | no disponible en esta ficha | MIT | Hugging Face (transformers) |
| Otros modelos de embedding multilingue | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base BAAI/bge-m3, del que esta conversion hereda pesos y capacidades; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar los pesos de BAAI/bge-m3, comparte los sesgos del modelo base.
- Riesgo de alucinacion: al ser un modelo de embeddings y no generativo, no produce texto libre; el riesgo se traslada a los sistemas que lo usan como retriever.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en esta ficha; el soporte multilingue depende del modelo base.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion.
- Caveats para produccion: la model card advierte que la memoria medida corresponde a carga ligera y que un batch mayor consume mas; la calidad se evaluo solo en dos conjuntos (bitext-fr-en y squad-en), por lo que el rendimiento en otros dominios no esta verificado.
- El repositorio tiene pocas descargas (67) y ningun like, lo que indica una adopcion limitada y menor validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/bge-m3-CT2
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
