# Qdrant/constella-zero

## Resumen

Constella Zero es un codificador de consultas para recuperación de información desarrollado por Qdrant, diseñado para funcionar sin transformer en el momento de la consulta. Se apoya en el modelo base NovaSearch/stella_en_400M_v5 (un encoder denso de 400M de parámetros) para generar los vectores de los documentos, pero sustituye el codificador de consultas por una tabla de búsqueda (lookup table) de 31 MB: cada token de la consulta se traduce en un vector mediante una única operación de consulta en la tabla, sin pasar por la red neuronal.

El modelo está pensado para búsqueda en dispositivo (on-device) y entornos con recursos muy limitados: en un Apple M5 Pro con CPU y cuatro hilos, la codificación mediana de una consulta es de 44 microsegundos (0,044 ms), unas 58 veces más rápida que BGE-small en CPU. Su formato es ONNX de 8 bits y se distribuye a través de la librería FastEmbed de Qdrant, con licencia MIT.

Su relevancia actual radica en que permite mantener un único índice de documentos (vectores generados por Stella 400M, 1.024 dimensiones, distancia coseno) y cambiar el codificador de consultas en cada petición —Zero, Nano o Stella— sin reindexar. Combinado con BM25 en búsqueda híbrida, mejora su nDCG@10 medio en BEIR-15 de 45,72 a 49,33 sin ejecutar ningún transformer en tiempo de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de búsqueda por token (zero-lookup-table); sin transformer en tiempo de consulta; encoder asimétrico dual con documentos generados por Stella 400M |
| Parametros totales | 31.285.050 (metadatos del Hub; tabla de búsqueda de 31 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de secuencia; dividir documentos largos en pasajes) |
| Tipos de cuantizacion | 8 bits (ONNX cuantizado) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors; distribuido vía FastEmbed |

## Arquitectura y entrenamiento

Constella Zero no es un transformer en tiempo de consulta: es una tabla de búsqueda de 31 MB que asigna un vector a cada token de la consulta. El pipeline es un encoder asimétrico dual: los documentos se codifican con Stella 400M (Qdrant/stella-en-400M-v5-doc-onnx) y las consultas se codifican con Zero mediante una única consulta a la tabla por token. Los vectores resultantes son normalizados y de 1.024 dimensiones, de modo que el producto escalar equivale a similitud coseno.

El modelo deriva de NovaSearch/stella_en_400M_v5 y forma parte de la familia Constella de Qdrant, que ofrece tres codificadores de consultas intercambiables sobre el mismo índice: Zero (más rápido), Nano (búsqueda contextual en CPU) y Stella (mayor puntuación de recuperación). Los detalles de entrenamiento de la tabla de búsqueda (datos, número de tokens, procedimiento de destilación) no están disponibles en la información proporcionada. Como innovación destacable, la arquitectura elimina la latencia de inferencia neuronal en la codificación de consultas, lo que habilita búsqueda híbrida (Zero + BM25 con fusión DBSF en Qdrant) en dispositivos de borde.

## Capacidades

- Extracción de características (feature-extraction) para búsqueda semántica de documentos en inglés.
- Codificación de consultas en microsegundos mediante tabla de búsqueda por token, sin transformer.
- Búsqueda híbrida densa + dispersa: se combina con BM25 (Qdrant/bm25) y fusión DBSF en Qdrant.
- Intercambio en caliente de codificadores de consultas (Zero, Nano, Stella) por petición sin reindexar documentos.
- Integración con FastEmbed (Python) y con Qdrant (cliente qdrant-client >= 1.21.0).
- Vectores normalizados de 1.024 dimensiones, compatibles con distancia coseno.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es exclusivamente un modelo de embeddings para recuperación.
- Limitación funcional conocida: otorga el mismo vector a "Paris to Rome" y "Rome to Paris"; no modela el orden de las palabras.

## Casos de uso

- Búsqueda en dispositivo (on-device): aplicaciones móviles o de escritorio que necesitan recuperación semántica local; con 31 MB de tabla y 44 microsegundos por consulta en CPU, cabe en memoria y responde de forma imperceptible sin GPU.
- Atención al cliente con preguntas frecuentes: indexar una base de artículos de ayuda con Stella 400M y responder consultas de usuarios con Zero en milisegundos; el ejemplo de la model card ("I forgot my password") ilustra el flujo completo.
- Búsqueda híbrida en Qdrant: combinar vectores densos de Zero con índices dispersos BM25 y fusión DBSF para mejorar el recall en consultas con términos exactos (nombres de producto, códigos de error), con una mejora media de nDCG@10 de 45,72 a 49,33 en BEIR-15.
- Sistemas de recuperación con presupuesto de latencia estricto: pipelines de RAG o motores de búsqueda donde la codificación de la consulta debe ser despreciable frente al resto del sistema; Zero reduce la latencia de codificación unas 58 veces respecto a BGE-small en CPU.
- Búsqueda multinivel con cambio dinámico de codificador: usar Zero para consultas de baja latencia y cambiar a Nano o Stella en la misma petición cuando se requiere mayor precisión contextual, sin re-embeder documentos ni reconstruir el índice.
- Prototipado y evaluación de motores de búsqueda: al no requerir código personalizado del Hub ni GPU, permite montar un índice de pruebas con FastEmbed y Qdrant en memoria (QdrantClient(":memory:")) y comparar codificadores de consultas con el mismo conjunto de vectores.

## Benchmarks y rendimiento

| Codificador de consultas | BEIR-15 nDCG@10 (media exacta, escala 0-100) | Codificación mediana (Apple M5 Pro, CPU, 4 hilos) |
|---|---:|---:|
| Zero | 45,72 | 0,044 ms |
| Nano | 50,81 | 2,25 ms |
| Stella (NovaSearch/stella_en_400M_v5) | 56,14 | 31,6 ms |

- Zero + BM25 en búsqueda híbrida: nDCG@10 medio en BEIR-15 de 49,33 frente a 45,72 en solitario; mejora en 12 de 15 conjuntos de datos de BEIR.
- Velocidad: Zero codifica consultas aproximadamente 58 veces más rápido que BGE-small en CPU.
- Metodología: medias de búsqueda exacta sobre 15 conjuntos de BEIR con igual peso; tiempos medidos con 100 consultas de 5 a 12 palabras, una a una tras el calentamiento, en un Apple M5 Pro con cuatro hilos de CPU. Los métodos y puntuaciones por conjunto están en el repositorio del autor (EVIDENCE.md).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: mínima; la tabla de búsqueda ocupa 31 MB en formato de 8 bits y el repositorio completo pesa 0,3 GB. No requiere GPU.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU y ejecución en dispositivo.
- Cabe en cualquier GPU de consumo y en CPU de gama baja; el caso de referencia es un Apple M5 Pro con cuatro hilos de CPU.
- Opciones de despliegue: FastEmbed (>= 0.10.0) para la codificación de consultas; Qdrant (qdrant-client >= 1.21.0) para el índice vectorial e híbrido; ONNX Runtime como backend. Para los vectores de documentos se usa Qdrant/stella-en-400M-v5-doc-onnx vía FastEmbed, o Sentence Transformers con el checkpoint original de Stella (requiere trust_remote_code).
- Latencia y throughput: 0,044 ms de mediana por consulta de 5 a 12 palabras en CPU (Apple M5 Pro, 4 hilos); el throughput no está publicado, pero a esa latencia el cuello de botella es el índice, no la codificación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | BEIR-15 nDCG@10 | Codificación mediana | Licencia |
|---|---|---|---:|---:|---:|---|
| Constella Zero | Tabla de búsqueda (sin transformer) | 31,3 M (tabla de 31 MB) | 512 tokens | 45,72 | 0,044 ms | MIT |
| Constella Nano | Codificador contextual en CPU | no disponible | 512 tokens | 50,81 | 2,25 ms | MIT (según familia Constella; no confirmado en la información) |
| Stella 400M v5 | Transformer denso | ~400 M | 512 tokens | 56,14 | 31,6 ms | MIT (no confirmado en la información) |
| BGE-small | Transformer denso | no disponible | no disponible | no disponible | ~58× más lento que Zero | no disponible |

La comparativa se limita a los datos publicados en la model card: Zero sacrifica precisión (45,72 frente a 56,14 de Stella) a cambio de una codificación unas 700 veces más rápida que Stella y unas 58 veces más rápida que BGE-small en CPU. La ventaja diferencial es la intercambiabilidad sobre el mismo índice de documentos.

## Limitaciones y advertencias

- Insensible al orden de las palabras: "Paris to Rome" y "Rome to Paris" producen el mismo vector; para consultas donde el orden importa hay que usar Nano o Stella con su prompt s2p_query.
- Solo inglés: no hay soporte multilingüe declarado.
- Límite de 512 tokens: los documentos más largos deben dividirse en pasajes antes de indexar.
- Menor calidad de recuperación que sus alternativas: 45,72 frente a 50,81 (Nano) y 56,14 (Stella) en BEIR-15; no es adecuada cuando prima la precisión sobre la latencia.
- Dependencia de un índice asimétrico: los documentos deben estar codificados con Stella 400M (o el checkpoint compatible); mezclar codificadores de documentos rompe la compatibilidad de los vectores.
- Riesgo de alucinación no aplica en sentido generativo (no genera texto), pero sí existe riesgo de recuperación incorrecta por la pérdida de contexto y orden en la codificación por token.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base NovaSearch/stella_en_400M_v5 si se usa el checkpoint original con Sentence Transformers.
- Uso de trust_remote_code: el ejemplo con Sentence Transformers ejecuta código Python personalizado del repositorio de Stella; la ruta FastEmbed no carga código personalizado del Hub.
- Los detalles de entrenamiento, sesgos y datos de la tabla de búsqueda no están disponibles; la evaluación se limita a BEIR-15 en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qdrant/constella-zero
- Modelo base: https://huggingface.co/NovaSearch/stella_en_400M_v5
- Encoder de documentos: https://huggingface.co/Qdrant/stella-en-400M-v5-doc-onnx
- Constella Nano: https://huggingface.co/Qdrant/constella-nano
- FastEmbed (repositorio): https://github.com/qdrant/fastembed
- Evidencia y métodos de evaluación: https://github.com/Dylancouzon/asymmetric-dual-encoders/blob/main/m15/EVIDENCE.md
- Qdrant (web oficial): https://qdrant.tech/
- Qdrant (repositorio): https://github.com/qdrant/qdrant
- Documentación de instalación de Qdrant: https://qdrant.tech/documentation/installation/
- Qdrant Cloud: https://cloud.qdrant.io/
