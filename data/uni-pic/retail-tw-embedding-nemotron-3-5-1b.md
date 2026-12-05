# UNI-PIC/Retail-TW-Embedding-Nemotron-3.5-1B

## Resumen

Retail-TW-Embedding-Nemotron-3.5-1B es un modelo de embeddings multimodal (texto e imagen) desarrollado por President Information Corp. (統一資訊, PIC) y Uni-President Information Philippines Corp. (UNI-PIPC), orientado a la búsqueda de productos en el comercio minorista de Taiwán. Se construye sobre el modelo base `nvidia/Nemotron-3.5-Embed-1B-BF16` de NVIDIA, del que hereda la arquitectura Mistral3 y la capacidad de proyectar texto e imágenes en un mismo espacio vectorial de 2048 dimensiones, de modo que un único índice de títulos de producto puede responder tanto a búsquedas textuales como a búsquedas por fotografía.

El modelo resuelve un problema concreto: en catálogos de e-commerce en chino tradicional (zh-TW), las consultas de los compradores rara vez coinciden literalmente con los títulos de producto, y la búsqueda visual requiere alinear la foto del producto con su descripción textual. PIC adaptó el modelo de NVIDIA con un conjunto de datos propietario de retail taiwanés (consultas reales de compradores y títulos de producto, con negativos duros etiquetados por jueces), que no se publica con el modelo.

Es relevante porque demuestra que un ajuste fino de dominio sobre un embedder multimodal genérico de 1,55B parámetros puede multiplicar por cinco el rendimiento en búsqueda visual (R@1 del 6% al 31% en su catálogo grande) y mejorar la búsqueda textual (nDCG@10 de 0,43 a 0,56) manteniéndose cerca de sus modelos basados en Gemma. La licencia OpenMDW-1.1 permite uso comercial con condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (encoder multimodal texto-imagen, Sentence Transformers) |
| Parametros totales | 1.554.710.528 (1,55B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud maxima 192 tokens en el paso de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | zh (chino tradicional, zh-TW) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors |
| Dimension de embedding | 2048 |
| Entradas | texto (titulos de producto y consultas zh-TW) e imagenes RGB |
| Tamano del repo | 3,1 GB |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Nemotron-3.5-Embed-1B-BF16`, un embedder multimodal basado en la arquitectura Mistral3 que proyecta texto e imágenes a un espacio compartido de 2048 dimensiones. Sobre esa base, PIC aplicó un entrenamiento en dos fases diseñado para que la torre visual se alinee contra un espacio textual que permanece fijo.

En la primera fase se ajustó únicamente la torre de texto con el dataset propietario de retail taiwanés (consultas reales de compradores y títulos de producto, con negativos duros etiquetados por jueces), usando pérdida MNRL con caché, tamaño de lote 128, tasa de aprendizaje 1e-5, una época y longitud máxima de 192 tokens. En la segunda fase se congeló la torre de texto y se entrenaron solo la torre visual y el proyector con fotografías de producto del mismo dominio. Esta separación evita que el ajuste visual desplace el espacio textual ya optimizado.

El dataset de entrenamiento es propietario y no forma parte de la release pública, por lo que no es posible reproducir el ajuste ni auditar la composición de los datos.

## Capacidades

- Generación de embeddings de texto para consultas de búsqueda y títulos de producto en chino tradicional (zh-TW).
- Generación de embeddings de imagen para fotografías de producto (RGB).
- Espacio vectorial compartido texto-imagen de 2048 dimensiones: permite búsqueda cruzada (texto a imagen, imagen a texto) con un único índice.
- Similitud semántica entre consultas y títulos de producto, útil para recuperación y ranking.
- Búsqueda visual de producto a partir de una foto tomada por el usuario (teléfono móvil).
- Integración con la librería sentence-transformers y con endpoints compatibles de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes; es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda textual en catálogo de e-commerce: indexar los títulos de producto con el modelo y recuperar los más similares a la consulta del comprador, aprovechando el ajuste sobre consultas reales zh-TW para superar la coincidencia literal de palabras.
- Búsqueda por fotografía en tienda o app: el usuario fotografía un producto y el sistema lo proyecta al mismo espacio de 2048 dimensiones que los títulos, devolviendo candidatos sin necesidad de un índice visual separado.
- Deduplicación de fichas de producto: comparar embeddings de títulos y fotos para detectar productos duplicados o mal catalogados en el catálogo.
- Recomendación de productos similares: usar la similitud entre embeddings de título e imagen para generar listas de "productos relacionados" en la ficha de cada artículo.
- Enriquecimiento de catálogo: asignar automáticamente categorías o etiquetas comparando la foto del producto con títulos y descripciones de referencia.
- Búsqueda híbrida en marketplaces: combinar el score del embedder con un motor léxico (BM25) para mejorar la precisión en consultas cortas y ambiguas típicas del retail.
- Moderación y control de calidad de listados: detectar imágenes que no corresponden al título declarado midiendo la distancia entre ambos embeddings.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con el modelo base de NVIDIA y con los modelos de PIC basados en Gemma:

| Metrica | Nemotron base | Este modelo | retail-embeddinggemma-2-tw | retail-embeddinggemma-2-tw-vl |
|---|---|---|---|---|
| Búsqueda textual (nDCG@10) | 0,43 | 0,56 | ~0,57 (dentro de ~0,01) | no disponible |
| Búsqueda visual, catalogo grande (R@1) | 6% | 31% | no disponible | superior en otros conjuntos |
| Búsqueda visual, catalogo mediano | no disponible | mejora 4x-6x | no disponible | superior |
| Búsqueda visual, fotos de movil | no disponible | mejora 4x-6x | no disponible | superior |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un embedder y no un modelo generativo. Los datos de la tabla proceden exclusivamente de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 1,55B parámetros ocupan aproximadamente 3,1 GB de pesos; con activaciones y overhead de sentence-transformers, se recomienda al menos 6-8 GB de VRAM.
- En cuantización de 8 bits, el modelo cabría en torno a 1,6 GB de pesos, y en 4 bits alrededor de 0,8 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: NVIDIA A100, H100 o L40S para indexación a gran escala; RTX 4090, RTX 4080 o RTX 3090 para desarrollo y serving de baja concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en BF16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: sentence-transformers (nativo), Hugging Face Inference Endpoints (el modelo está marcado como endpoints_compatible), y servidores de embeddings compatibles con la API de Transformers. No se documenta soporte de vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Retail-TW-Embedding-Nemotron-3.5-1B | 1,55B | 2048 | no disponible (entrenado a 192) | Retail zh-TW, texto + imagen | OpenMDW-1.1 | Hugging Face |
| retail-embeddinggemma-2-tw (PIC) | no disponible | no disponible | no disponible | Retail zh-TW, texto | no disponible | Hugging Face |
| retail-embeddinggemma-2-tw-vl (PIC) | no disponible | no disponible | no disponible | Retail zh-TW, texto + imagen | no disponible | Hugging Face |
| nvidia/Nemotron-3.5-Embed-1B-BF16 | 1,55B | 2048 | no disponible | General, multilingue, texto + imagen | no disponible | Hugging Face |

Según la propia model card, este modelo es la opción preferible si se quiere el stack de NVIDIA con búsqueda textual y visual en un solo modelo de 2048 dimensiones; los modelos basados en Gemma de PIC siguen siendo superiores en búsqueda textual pura y en búsqueda visual sobre fotos de móvil.

## Limitaciones y advertencias

- El modelo está especializado en chino tradicional de Taiwán (zh-TW) y retail; su rendimiento fuera de ese dominio o idioma no está documentado y probablemente sea inferior al del modelo base de NVIDIA.
- El dataset de entrenamiento es propietario y no se publica, por lo que no es posible auditar sesgos de catálogo, cobertura de categorías ni calidad de los negativos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de recuperaciones erróneas en consultas ambiguas o productos poco representados en el catálogo de entrenamiento.
- Los resultados de búsqueda visual en fotos de móvil son inferiores a los del modelo basado en Gemma de PIC; conviene validar con imágenes reales del caso de uso.
- La licencia OpenMDW-1.1 impone condiciones adicionales al uso comercial; es necesario revisar `LICENSE` y `NOTICE` del repositorio antes de desplegar en producción.
- El modelo tiene muy poca tracción pública (6 descargas, 0 likes en el momento de la consulta), por lo que no hay validación independiente de los resultados reportados.
- No se documentan límites de longitud de entrada para imágenes ni para texto más allá de los 192 tokens usados en entrenamiento; entradas más largas pueden degradar la calidad del embedding.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UNI-PIC/Retail-TW-Embedding-Nemotron-3.5-1B
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Modelo de texto comparable de PIC: https://huggingface.co/UNI-PIC/retail-embeddinggemma-2-tw
- Modelo visual comparable de PIC: https://huggingface.co/UNI-PIC/retail-embeddinggemma-2-tw-vl
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Web corporativa de PIC: https://www.pic.net.tw/
- Web de UNI-PIPC: https://www.pic.net.ph/
- Chat LumineOne AI: https://lumineai.pic.net.tw/
- Organizacion en Hugging Face: https://huggingface.co/UNI-PIC
- GitHub del equipo de IA de PIC: https://github.com/pic-ai-team
- LinkedIn de PIC: https://www.linkedin.com/company/president-information-corporation/
- LinkedIn de UNI-PIPC: https://www.linkedin.com/company/uni-pipc/
