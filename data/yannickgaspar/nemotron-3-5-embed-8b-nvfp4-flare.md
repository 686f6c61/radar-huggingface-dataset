# YannickGaspar/Nemotron-3.5-Embed-8B-NVFP4-FLARE

## Resumen
Nemotron 3.5 Embed 8B NVFP4 FLARE es un port comunitario del checkpoint de embeddings densos de NVIDIA (nvidia/Nemotron-3.5-Embed-8B-NVFP4) para ejecutarse en una única GPU NVIDIA GB10 (arquitectura Blackwell SM121, plataforma DGX Spark). El modelo original codifica consultas y pasajes en vectores unitarios de 4.096 dimensiones para retrieval denso multilingüe, y esta variante empaqueta el encoder de texto para el runtime HyperFlare con una pila propia de grafos CUDA, kernels y especificación de cuantización NVFP4.

El backbone es un Ministral 3 bidireccional de 34 capas, anchura 4.096 y 32 cabezas de consulta por 8 de clave/valor, con 238 proyecciones NVFP4 empaquetadas junto con las escalas del checkpoint. Los estados ocultos se mantienen en BF16, el pooling es la media sobre tokens válidos y la salida final se normaliza L2 en FP32 con longitud 4.096.

La relevancia práctica está en que expone una API HTTP compatible con `POST /v1/embeddings` sobre una máquina de escritorio con memoria unificada, evitando depender de una GPU de centro de datos. Es, sin embargo, un concept build: el propio autor advierte de que no está totalmente optimizado ni probado.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Ministral 3 bidireccional, 34 capas, anchura 4.096, 32 cabezas Q / 8 cabezas KV |
| Parámetros totales | 8B (según nomenclatura del checkpoint base); desglose exacto no disponible |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens incluyendo formato; máximo 4 filas activas; grafos empaquetados de 512 / 2.048 / 8.192 / 32.768 tokens |
| Tipos de cuantización | NVFP4 (238 proyecciones empaquetadas con escalas del checkpoint); estados ocultos BF16; salida FP32 |
| Idiomas soportados | Multilingüe: 32 idiomas etiquetados (en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi) |
| Licencia | OpenMDW 1.1 (etiqueta `license: other`) más Apache 2.0 para la base Mistral |
| Formato de pesos | Core ejecutable FLARE sobre checkpoint NVFP4 de NVIDIA; tamaño del repo 5,3 GB |
| Salida | Vector FP32 L2-normalizado de 4.096 dimensiones (media sobre tokens válidos) |
| Pooling | Mean pooling sobre tokens válidos |
| Runtime | HyperFlare ARM64 (revisión probada `c07d799053a16500a90d4061ebb54ed0287a5a3d`), TP1 |

## Arquitectura y entrenamiento
El componente de red es un transformer bidireccional derivado de Ministral 3, con 34 capas de atención y dimensión de modelo 4.096. La atención usa GQA con 32 cabezas de consulta y 8 de clave/valor; la dimensión por cabeza se infiere de la suma de dimensiones proyectadas, aunque el dato exacto no figura en la documentación. La pila está cuantizada a NVFP4 en 238 proyecciones lineales mediante el formato de NVIDIA con escalas incluidas en el checkpoint; las activaciones intermedias y los estados ocultos se conservan en BF16 y la salida se produce en FP32 para no degradar la precisión del vector de embedding.

En cuanto al entrenamiento, esta ficha corresponde a un port de inferencia: el autor adaptó la receta de Local Inference Lab para Nemotron, preparó y validó el core GB10 y empaquetó la release. NVIDIA desarrolló el modelo y cuantizó el checkpoint original; la receta del frontend del encoder y del mecanismo de completado proviene de la receta BGE original de voipmonitor publicada en el repositorio hyperflare-blackwell-recipes. No hay información en la model card sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre objetivos de contraste empleados (por ejemplo InfoNCE). Esta variante concreta no añade entrenamiento: reutiliza los pesos de NVIDIA con un runtime y una configuración de inferencia distintos.

La innovación del paquete es de sistema, no de modelo: grafos CUDA empaquetados con capacidades fijas en potencias de dos hasta 32.768 tokens, un kernel set de 48 kernels y 4 grafos CUDA, y verificación opcional de integridad de pesos mediante clave pública. El core expone una operación sin estado `GraphOperation::ENCODE` y puede servirse mediante `POST /v1/embeddings` con `encoding_format` en `float` o `base64` (4.096 valores FP32 little-endian por fila).

## Capacidades
- Generación de embeddings de texto para retrieval denso: codifica consultas y pasajes en vectores unitarios de 4.096 dimensiones.
- Prefijos de tarea obligatorios: `query: ` para consultas y `passage: ` para pasajes, con espacio tras los dos puntos; el core no antepone nada automáticamente.
- Codificación de lotes pequeños: hasta 4 filas activas simultáneas por petición.
- Contextos largos de hasta 32.768 tokens incluyendo formato, con grafos empaquetados por capacidad.
- Multilingüe en 32 idiomas etiquetados, con pruebas cualitativas registradas en neerlandés e inglés.
- Compatibilidad con la API de embeddings de estilo OpenAI (`POST /v1/embeddings`) y salida en JSON (`float`) o base64.
- Comparación por producto escalar o coseno entre vectores completos del mismo modelo del lado consulta y del lado documento.
- Sin capacidades de generación, visión, OCR ni renderizado de documentos: es exclusivamente un encoder de texto, y las entradas demasiado largas deben dividirse antes de enviarlas.
- Emparejamiento con un reranker complementario (`Nemotron-3.5-Rerank-8B-NVFP4-FLARE`) para un pipeline de retrieval en dos fases.

## Casos de uso
- Búsqueda semántica en intranet corporativa: se indexan pasajes con prefijo `passage:` y se consulta con `query:`, almacenando vectores FP32 de 4.096 dimensiones y recuperando por coseno; los 32.768 tokens de contexto permiten indexar secciones largas sin trocear agresivamente.
- Atención al cliente sobre base de conocimiento multilingüe: al cubrir 32 idiomas con un único encoder, se puede indexar documentación en un idioma y consultar en otro, lo que simplifica mantener un solo índice en lugar de uno por idioma.
- RAG sobre documentación técnica: los pasajes de referencia de hasta 32.768 tokens caben en una sola fila, y el reranker complementario sirve para reordenar los candidatos previos a la generación.
- Duplicado y deduplicación de documentos: codificar títulos o resúmenes con este encoder y detectar pares con coseno alto, útil para limpiar corpus antes de entrenar o indexar.
- Clasificación y agrupamiento ligero de textos: usar los vectores de 4.096 dimensiones como características para clustering, detección de temas o routed retrieval entre varias colecciones.
- Evaluación de calidad de recuperación en entornos de desarrollo: desplegado sobre una DGX Spark, permite ejecutar pruebas de precisión de ranking con conjuntos propios sin consumir cuotas de una GPU en la nube.
- Prototipado de pipelines de búsqueda con API compatible con OpenAI: el endpoint `/v1/embeddings` permite sustituir un proveedor externo en código existente sin reescribir la capa de cliente, siempre que se respete el prefijado de consulta y pasaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor describe únicamente dos pasadas manuales sin cuantificar métricas: tres consultas breves en neerlandés e inglés seleccionaron el pasaje esperado entre tres opciones. No hay cifras de MMLU, MTEB, BEIR ni similares, ni mediciones de throughput o latencia.

Sí hay datos de carga y despliegue a tener en cuenta: Flare reporta 14,70 GiB de memoria ocupada, de los que 4,9 GiB corresponden a pesos, junto a 4 grafos CUDA y 48 kernels. Esa cifra excluye el headroom adicional del sistema y de arranque en la memoria unificada del Spark.

## Requisitos de hardware
- GPU de destino: NVIDIA GB10 (Blackwell, SM121), plataforma DGX Spark con memoria unificada; el core probado es de arquitectura ARM64.
- Memoria: 14,70 GiB ocupados por el runtime cargado (4,9 GiB de pesos) más el headroom del sistema; en una Spark conviene contemplar margen sobre esa cifra.
- No cabe en consumidoras independientes: no hay soporte documentado para RTX 4090, RTX 5090, A100 ni H100; el paquete está empaquetado específicamente para GB10/SM121.
- Paralelismo: TP1, un único dispositivo; límite de 4 filas activas y de 32.768 tokens totales por fila en el grafo mayor.
- Despliegue: runtime HyperFlare ARM64 con soporte de ENCODE y el parche de idle-wait (revisión `c07d799053a16500a90d4061ebb54ed0287a5a3d`); no hay integraciones documentadas con vLLM, llama.cpp, Ollama ni TGI, porque el formato NVFP4 y el core propietario no son compatibles con esos servidores.
- Latencia y throughput: no disponibles; no se han publicado mediciones formales.
- Integridad: se recomienda ejecutar con `--verify-weights` y validar el fingerprint SHA-256 de la clave pública (`0d0628998ef32bdd5c17c7b78a18ce858ac8cf76826c8e66239139b18d5303af`) antes de ejecutar código GPU descargado.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Salida de embedding | Licencia | Despliegue |
|---|---|---|---|---|---|
| YannickGaspar/Nemotron-3.5-Embed-8B-NVFP4-FLARE | 8B | 32.768 tokens | 4.096 dims, FP32 L2 | OpenMDW 1.1 + Apache 2.0 | HyperFlare en GB10/SM121 |
| nvidia/Nemotron-3.5-Embed-8B-NVFP4 | 8B | no disponible en la información proporcionada | no disponible en la información proporcionada | OpenMDW 1.1 | Checkpoint original de NVIDIA |
| YannickGaspar/Nemotron-3.5-Rerank-8B-NVFP4-FLARE | 8B | no disponible | Reranker complementario | no disponible en la información proporcionada | HyperFlare en GB10 |

El modelo upstream, del que este es derivado directo, es la referencia natural: mismos pesos base y cuantización NVFP4, pero sin la capa de servicio FLARE para GB10. El reranker companion no es un sustituto sino una pieza complementaria de una segunda fase de ordenación. No se dispone de datos de rendimiento comparativo entre ninguno de ellos, ni de alternativas de terceros evaluadas en la información proporcionada, de modo que no es posible establecer una comparativa de calidad.

## Limitaciones y advertencias
- Concept build: la model card lo califica explícitamente como no totalmente optimizado ni probado; no debe considerarse un artefacto de producción sin validación propia.
- Solo tarea de embedding: no hay generación, visión, OCR ni renderizado; los documentos imágenes o escaneados requieren un paso previo ajeno a este modelo.
- Prefijado manual obligatorio: sin `query: ` y `passage: ` con espacio, la calidad de recuperación no está garantizada; el core no lo añade automáticamente.
- Longitud: el límite real es de 32.768 tokens incluyendo formato, y una fila a longitud máxima ocupa todo el grafo mayor; las entradas que lo excedan deben dividirse antes de enviarlas.
- Escala de concurrencia: un máximo de cuatro filas activas y TP1 implican una capacidad de servicio baja; no está pensado para una API multiusuario intensiva.
- Vectores abreviados: reducir la dimensionalidad de salida no ofrece ninguna garantía de calidad según las comprobaciones del propio autor.
- Idiomas: aunque se etiquetan 32 idiomas, las pruebas descritas se limitaron a neerlandés e inglés en tres consultas por pasada; el rendimiento en los demás idiomas no está cuantificado.
- Sesgos y alucinación: no hay análisis de sesgos publicado; al ser un encoder, el riesgo de fabricación de contenido no aplica igual que en un modelo generativo, pero los sesgos de representación del corpus de entrenamiento sí pueden afectar al ranking.
- Licencia: OpenMDW 1.1 con `license: other`, más Apache 2.0 para la base Mistral; hay que revisar sus condiciones para uso comercial por separado del código runtime.
- Código GPU firmado: se requiere revisar `publisher.json` y la guía de firma antes de confiar en los binarios descargados; el autor recomienda comparar el fingerprint de la clave con una copia de confianza.
- Memoria: la cifra de 14,70 GiB no incluye headroom del sistema ni de arranque; conviene prever margen sobre la memoria unificada de la Spark.
- Rendimiento no medido: no existen cifras de latencia, throughput ni benchmarks de recuperación, por lo que cualquier decisión basada en calidad debe apoyarse en una evaluación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YannickGaspar/Nemotron-3.5-Embed-8B-NVFP4-FLARE
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4
- Revisión del checkpoint base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4/tree/4b87b4556ec5320fe8fec698c2f56c8dbd3c2040
- Reranker complementario: https://huggingface.co/YannickGaspar/Nemotron-3.5-Rerank-8B-NVFP4-FLARE
- Revisión `gb10` del repositorio: https://huggingface.co/YannickGaspar/Nemotron-3.5-Embed-8B-NVFP4-FLARE/tree/gb10
- Licencia OpenMDW 1.1: https://huggingface.co/YannickGaspar/Nemotron-3.5-Embed-8B-NVFP4-FLARE/blob/main/LICENSE
- Texto de la licencia: https://openmdw.ai/license/1-1/
- Licencia Apache 2.0 (base Mistral): https://huggingface.co/YannickGaspar/Nemotron-3.5-Embed-8B-NVFP4-FLARE/blob/main/licenses/Apache-2.0.txt
- `publisher.json` del repositorio: https://huggingface.co/YannickGaspar/Nemotron-3.5-Embed-8B-NVFP4-FLARE/blob/main/publisher.json
- Runtime HyperFlare (revisión probada): https://github.com/NVIDIA/hyperflare-inference/tree/c07d799053a16500a90d4061ebb54ed0287a5a3d
- Parche de idle-wait del runtime: https://github.com/NVIDIA/hyperflare-inference/pull/1563
- Guía de firma de código GPU: https://github.com/NVIDIA/hyperflare-inference/blob/c07d799053a16500a90d4061ebb54ed0287a5a3d/docs/signing.md
- Receta de base BGE (PR #813): https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/813
- Plantilla de chat del modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4/blob/4b87b4556ec5320fe8fec698c2f56c8dbd3c2040/chat_template.jinja
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Artículo arXiv referenciado en las etiquetas: arxiv:2612.02850
