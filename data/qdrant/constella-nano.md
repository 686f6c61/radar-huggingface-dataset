# Qdrant/constella-nano

## Resumen

Constella Nano es un codificador de consultas (query encoder) en inglés de 34,5 millones de parámetros, publicado por Qdrant dentro de la familia Constella y pensado para la recuperación asimétrica de documentos indexados con Stella 400M. Su función es transformar la consulta del usuario en un vector de 1.024 dimensiones directamente comparable con los vectores de documentos generados por Stella, lo que permite desplegar un modelo mucho más pequeño únicamente en el lado de la consulta sin reindexar la colección.

El modelo se distribuye en formato ONNX y safetensors a través de FastEmbed, la librería de embeddings locales de Qdrant, y toma como base BAAI/bge-small-en-v1.5, un transformer tipo BERT. Según la documentación del autor, retiene el 90,5 % de la puntuación BEIR-15 de Stella 400M (50,81 nDCG@10 frente a 56,14) y codifica consultas 14 veces más rápido en CPU, con una mediana de 2,25 ms frente a 31,6 ms.

Su relevancia práctica reside en la posibilidad de intercambiar en caliente tres codificadores de consulta (Zero, Nano y Stella) sobre el mismo índice: se elige Zero para latencias mínimas, Nano para búsqueda contextual en CPU y Stella para la máxima calidad, sin volver a embeber los documentos ni reconstruir la colección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (codificador denso asimétrico), base BAAI/bge-small-en-v1.5 |
| Parametros totales | 34.392.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 512 tokens de entrada (texto corto: consultas y segmentos de documento) |
| Tipos de cuantizacion | no disponible (la ficha solo documenta „base_model:quantized” sobre BGE-small y artefactos ONNX, sin detallar esquemas de cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (FastEmbed) y safetensors |
| Libreria | fastembed (>= 0.10.0) |
| Dimension de embedding | 1.024, con distancia coseno |
| Pipeline | feature-extraction |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

Constella Nano parte de BAAI/bge-small-en-v1.5, un codificador BERT de 12 capas y 34,4 millones de parámetros, y se presenta como un codificador de consultas dentro de un esquema de recuperación asimétrica de doble codificador: los documentos se indexan con Stella 400M y las consultas se codifican con Nano. Según el autor, Nano se ha ajustado para consultas sin prefijos, admitiendo hasta 512 tokens por entrada; la verificación de calidad se realiza con búsqueda exacta sobre 15 conjuntos de BEIR.

La documentación del autor indica que el modelo retiene el 90,5 % de la puntuación BEIR-15 de Stella 400M y que su encodificación de consultas es 14 veces más rápida en CPU. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon métodos de alineación adicionales como RLHF o DPO.

## Capacidades

- Generación de embeddings de consulta para búsqueda semántica y recuperación de documentos en inglés.
- Recuperación asimétrica: consultas codificadas con Nano contra documentos codificados con Stella 400M, sin prefijos especiales.
- Intercambio en caliente entre codificadores de consulta (Zero, Nano, Stella) sobre un índice ya construido.
- Integración directa con FastEmbed y Qdrant (1.024 dimensiones, distancia coseno).
- Ejecución local en CPU con latencias por consulta de ~2,25 ms (mediana en Apple M5 Pro, cuatro hilos, batch size 1).
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales, al ser un modelo exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica en base de conocimiento interna: se indexan documentos una vez con Stella 400M y todas las consultas se resuelven con Nano en CPU, reduciendo el coste de infraestructura sin reindexar.
- Atención al cliente con FAQ: consultas cortas del usuario (hasta 512 tokens) se codifican con Nano y se buscan sobre las preguntas ya indexadas, manteniendo buena calidad semántica con latencia de milisegundos.
- Recuperación para pipelines RAG en producción: Nano actúa como primera etapa de recuperación de bajo coste que alimenta a un LLM en la generación, permitiendo servir consultas en lotes de miles por segundo en CPU.
- Aplicaciones de escritorio o edge sin GPU: el tamaño de 34,4 millones de parámetros y la distribución ONNX hacen viable ejecutar el buscador completamente en local.
- Selección dinámica de calidad por SLA: los equipos pueden usar Zero para peticiones instantáneas y Nano para peticiones de mayor calidad sobre el mismo índice, cambiando el codificador sin tocar los datos.
- Evaluación rápida de corpus mediante BEIR: la documentación pública de BEIR-15 por dataset permite reproducir y contrastar el rendimiento antes de adoptar el modelo.
- Migración incremental desde BGE-small: al proceder de bge-small-en-v1.5 y soportar FastEmbed, los equipos con índices ya embebidos en BGE-small pueden evaluar Nano como encodificador de consulta alternativo.

## Benchmarks y rendimiento

Resultados publicados por el autor en el model card (BEIR-15, búsqueda exacta, media de 15 datasets en escala 0–100, nDCG@10; tiempos de codificación de consulta medidos en Apple M5 Pro con 4 hilos, batch size 1, 100 consultas de 5–12 palabras tras warmup):

| Sistema | BEIR-15 nDCG@10 | Mediana de codificación de consulta |
|---|---:|---:|
| Stella 400M | 56,14 | 31,582 ms |
| LEAF-IR Asym | 54,02 | 1,388 ms |
| BGE-small-en-v1.5 | 51,71 | 2,567 ms |
| **Nano** | **50,81** | **2,254 ms** |
| Zero | 45,72 | 0,044 ms |
| BM25 | 40,06 | — |

Por conjunto de datos (extracto de la tabla publicada):

| Dataset | Nano | BGE-small | LEAF | Stella | Zero |
|---|---:|---:|---:|---:|---:|
| SciFact | 72,11 | 71,27 | 69,90 | 77,96 | 61,01 |
| TREC-COVID | 78,71 | 75,75 | 83,01 | 82,34 | 54,90 |
| FiQA | 47,78 | 40,35 | 41,65 | 55,36 | 37,28 |
| FEVER | 62,31 | 86,62 | 86,71 | 82,07 | 69,78 |
| DBpedia-entity | 41,90 | 40,03 | 45,20 | 46,03 | 39,00 |

Según el autor, Nano supera a BGE-small en 9 de los 15 datasets pero BGE-small queda por delante 0,90 puntos de media; LEAF obtiene mayor puntuación y codifica más rápido que ambos.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 34,4 millones de parámetros, por lo que la inferencia cabe ampliamente en cualquier GPU de consumo (varios cientos de MB en precisión completa y aún menos con cuantización ONNX).
- GPU recomendadas: no se requiere GPU; el autor reporta latencias de 2,254 ms de mediana por consulta en CPU (Apple M5 Pro, 4 hilos, batch 1). En GPU el rendimiento dependerá del despliegue, sin cifras publicadas.
- GPU de consumo: cabe en cualquier RTX de gama media/baja, Jetson o incluso Raspberry Pi con la versión cuantizada.
- Opciones de despliegue: FastEmbed (ruta oficial y documentada en la ficha), ONNX Runtime, y soporte de Sentence Transformers mediante FastEmbed para las consultas mientras Stella sigue generando los vectores de documento; también es desplegable en vLLM/TGI solo si se trata como modelo de embeddings (no documentado por el autor).
- Latencia y throughput: mediana de 2,254 ms por consulta en CPU con las condiciones indicadas; el resto de métricas (throughput en GPU, latencias P99) no están disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-15 nDCG@10 | Mediana de consulta | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Constella Nano | 34,4 M | 512 tokens | 50,81 | 2,254 ms | MIT | Hugging Face / FastEmbed |
| BGE-small-en-v1.5 | ~33 M | 512 tokens | 51,71 | 2,567 ms | MIT | Hugging Face / FastEmbed |
| Constella Zero | no disponible | 512 tokens | 45,72 | 0,044 ms | MIT | Hugging Face / FastEmbed |
| Stella 400M | ~400 M | 512 tokens | 56,14 | 31,582 ms | MIT | Hugging Face / FastEmbed |
| LEAF-IR Asym | no disponible | no disponible | 54,02 | 1,388 ms | no disponible | no disponible |
| BM25 | — | — | 40,06 | — | — | Referencia léxica |

Nota: las comparativas de BGE-small y LEAF emplean sus propios índices de documentos, mientras que Nano busca contra documentos embebidos con Stella 400M.

## Limitaciones y advertencias

- Solo para consultas: la model card advierte explícitamente de que Nano está diseñado para codificar consultas, no documentos; usar el mismo modelo para ambos lados rompe la premisa asimétrica.
- Solo inglés: el model card etiqueta el idioma como „en”; no se documenta capacidades multilingües.
- Contexto limitado a 512 tokens: las consultas o documentos más largos deben dividirse en fragmentos antes de indexar.
- Dependencia de la indexación: para aprovechar la calidad anunciada, los documentos deben haberse embebido previamente con Stella 400M; la comparación directa de scores con BGE-small y LEAF es relativa a su propio índice y no es un ranking absoluto.
- Brecha en FEVER: Nano obtiene 62,31 frente a 86,62 de BGE-small en FEVER, lo que evidencia un rendimiento desigual según el dominio; conviene validar sobre cada caso de uso.
- Sesgos y alucinación: al ser un modelo de embeddings puro, no genera texto ni alucina, pero los sesgos del preentrenamiento de BGE-small se trasladan a la recuperación.
- Licencia MIT: permisiva para uso comercial, sin obligación de redistribución del código fuente; aun así, conviene revisar los términos hereditarios del modelo base en el uso interno.
- Latencia competitiva: el modelo de codificación Zero es 51 veces más rápido (0,044 ms) a costa de perder 5,09 puntos en BEIR-15; la elección depende del compromiso calidad/latencia.

## Enlaces

- Hugging Face: https://huggingface.co/Qdrant/constella-nano
- Stella 400M (modelo de documentos): https://huggingface.co/Qdrant/stella-en-400M-v5-doc-onnx
- Stella en NovaSearch: https://huggingface.co/NovaSearch/stella_en_400M_v5
- Constella Zero: https://huggingface.co/Qdrant/constella-zero
- FastEmbed: https://github.com/qdrant/fastembed
- Evidencia y metodología de benchmarks (BEIR-15): https://github.com/Dylancouzon/asymmetric-dual-encoders/blob/main/m15/EVIDENCE.md
- Qdrant (motor de búsqueda vectorial): https://qdrant.tech/
- Repositorio Qdrant: https://github.com/qdrant/qdrant
- Documentación de instalación de Qdrant: https://qdrant.tech/documentation/installation/
- Qdrant Cloud: https://cloud.qdrant.io/
