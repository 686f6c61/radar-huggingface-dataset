# tencent/WeMM-Embedding-Omni-35B-A3B

## Resumen

WeMM-Embedding-Omni-35B-A3B es un modelo de embeddings omniomodales desarrollado por el WeChat Vision Team de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video a un espacio vectorial compartido, de modo que sea posible recuperar contenido de cualquier modalidad mediante similitud coseno en un unico indice. El modelo puede codificar un video junto con su banda sonora y procesar entradas que intercalan varias modalidades en una misma secuencia.

Arquitectonicamente se apoya en un backbone de lenguaje de tipo Mixture of Experts con aproximadamente 3.000 millones de parametros activos por token y 35.668.509.560 parametros totales. El embedding completo tiene 2048 dimensiones y admite pooling Matryoshka (MRL) con dimensiones de 64, 128, 256, 512, 1024 y 2048, lo que permite ajustar el coste de almacenamiento y busqueda sin reentrenar. Cada embedding se deriva del estado oculto de la ultima capa, normalizado en L2, asociado a un token dedicado de embedding colocado por defecto al final de la secuencia.

Es relevante porque unifica la recuperacion multimodal en un solo modelo en lugar de mantener codificadores separados por modalidad, y porque su naturaleza MoE mantiene el coste de inferencia por token en el rango de los 3B activos pese al tamano total del checkpoint. Se distribuye bajo licencia Apache 2.0 con pesos en BF16, FP8 y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (tipo qwen3_5_moe) con capas de atencion lineal GDN (flash-linear-attention, causal-conv1d) |
| Parametros totales | 35.668.509.560 |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8, GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes FP8 y GGUF publicadas en repositorios separados |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje Mixture of Experts con unos 3B de parametros activos por token y 35,67B totales, sobre el que se acoplan codificadores para imagen, video y audio que proyectan sus representaciones al mismo espacio vectorial que el texto. La inferencia hace uso de kernels fusionados para las capas de atencion lineal GDN (flash-linear-attention 0.5.2 y causal-conv1d 1.7.0), lo que sugiere un diseno hibrido con componentes de estado recurrente o convolucional junto a la atencion clasica. El pooling es Matryoshka, con dimensiones nativas de 64 a 2048, y el embedding se extrae del estado oculto de la ultima capa normalizado en L2 en la posicion de un token dedicado de embedding.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO. La model card referencia dos articulos tecnicos (arXiv:2612.15097 y arXiv:2608.24053) que probablemente contienen esos detalles, pero su contenido no se incluye en la informacion proporcionada. Tampoco se detalla la estrategia de alineacion entre modalidades ni el procedimiento de entrenamiento contrastivo.

## Capacidades

- Generacion de embeddings multimodales para texto, imagenes, documentos visuales, audio y video en un espacio vectorial compartido.
- Codificacion conjunta de video con su banda sonora mediante el parametro `use_audio_in_video=True`, o con una pista de audio externa pasada junto al video.
- Procesamiento de entradas que intercalan modalidades, como una imagen acompanada de un texto descriptivo.
- Recuperacion cross-modal: consultas de texto contra indices de imagen, video o audio, y viceversa.
- Pooling Matryoshka con dimensiones seleccionables (64, 128, 256, 512, 1024, 2048) para equilibrar precision y coste.
- Interfaz compatible con Sentence Transformers (`encode_query`, `encode_document`, `similarity`) y con Transformers (`AutoModel`, `AutoProcessor`).
- Soporte de serving nativo mediante vLLM y SGLang con despliegue en Docker.
- Carga multi-GPU mediante `device_map="auto"`.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito; el modelo es un codificador de embeddings, no un modelo generativo de uso general.

## Casos de uso

- Busqueda multimodal unificada: indexar un corpus heterogeneo de articulos, imagenes, videos y audios en un solo indice vectorial y resolver consultas en lenguaje natural contra todas las modalidades con una unica puntuacion de similitud coseno.
- Busqueda dentro de videotecas: localizar fragmentos de video por descripcion textual, incluyendo el audio de la grabacion, util en archivos audiovisuales, television a la carta o plataformas de formacion.
- Recuperacion en bases de conocimiento empresariales: combinar documentos escaneados, presentaciones, grabaciones de reuniones y notas de texto en un mismo motor de busqueda interna.
- Moderacion y deduplicacion de contenido: detectar near-duplicates entre imagenes, videos y audios comparando embeddings a 256 o 512 dimensiones, con un coste de almacenamiento reducido gracias al pooling MRL.
- Sistemas de recomendacion: representar items de distinta naturaleza (catalogo visual, clips de audio, descripciones) en el mismo espacio para calcular afinidades de usuario de forma homogenea.
- Accesibilidad y transcripcion semantica: emparejar grabaciones de audio con material textual o visual relacionado, por ejemplo para generar subtitulos o descripciones alternativas en archivos multimedia.
- Clasificacion zero-shot y clustering multimodal: agrupar documentos visuales y auditivos por tematica sin entrenamiento especifico, usando los embeddings como caracteristicas de entrada a un clasificador ligero.
- Busqueda en comercio electronico: recuperar productos por imagen, por video de demostracion o por descripcion textual dentro del mismo indice.

## Benchmarks y rendimiento

La model card menciona una evaluacion sobre MMEB-v3 y una figura comparativa con benchmarks publicos e internos, pero los valores numericos no estan incluidos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 71 GB solo para los pesos, mas overhead de activaciones y buffers; se recomienda un nodo con al menos 80 GB utiles o carga multi-GPU con `device_map="auto"`.
- VRAM estimada en FP8: aproximadamente la mitad del checkpoint BF16, alrededor de 36 GB para pesos, lo que permite un unico acelerador de 48-80 GB.
- VRAM estimada en GGUF: depende del nivel de cuantizacion; los niveles de 4-5 bits situarian los pesos en el rango de 18-25 GB, aptos para GPU de consumo de 24 GB con margen ajustado.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 en una sola tarjeta; A100 40 GB, L40S o H100 en FP8; RTX 4090 24 GB o RTX 5090 para variantes GGUF cuantizadas.
- Cabe en GPU de consumo unicamente con cuantizacion GGUF agresiva y procesando ejemplos multimedia de uno en uno; el checkpoint BF16 no cabe.
- Opciones de despliegue: Sentence Transformers 5.7.0 con Transformers 5.11.0, Transformers nativo con `attn_implementation="sdpa"`, vLLM y SGLang mediante Docker. Requiere compilar flash-linear-attention 0.5.2 y causal-conv1d 1.7.0 para los kernels fusionados GDN.
- Latencia y throughput: no disponibles. El procesamiento de medios se realiza ejemplo a ejemplo en el adaptador de Sentence Transformers, mientras que el texto de igual longitud puede batchearse; esto condiciona el throughput en cargas mixtas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Dimension del embedding | Licencia |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B | 35,67B totales / ~3B activos | no disponible | Texto, imagen, documento visual, audio, video | 64-2048 (MRL) | Apache 2.0 |
| Alternativas de embeddings multimodales de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card menciona una coleccion de modelos WeMM-Embedding y una grafica comparativa frente a otros sistemas en MMEB-v3, pero no se detallan nombres, tamanos ni resultados de los competidores.

## Limitaciones y advertencias

- El modelo es un codificador de embeddings: no genera texto ni mantiene conversaciones, por lo que no debe emplearse como sustituto de un LLM en tareas generativas.
- No se documentan los sesgos del modelo ni la composicion del corpus de entrenamiento, lo que impide evaluar riesgos de representacion en dominios sensibles.
- Riesgo de falsos positivos en recuperacion cross-modal cuando las modalidades tienen poca senal compartida (por ejemplo, audio ambiente sin habla frente a consultas textuales genericas).
- La longitud de contexto no esta publicada; el rendimiento con secuencias largas de video o audio no puede planificarse sin medirlo empiricamente.
- Los idiomas soportados no estan listados; el comportamiento multilingue debe validarse en el dominio de despliegue antes de asumir cobertura.
- La extraccion del embedding depende de un token dedicado de embedding colocado al final de la secuencia; alterar su posicion o truncar la entrada puede degradar la calidad de la representacion.
- El adaptador de Sentence Transformers procesa los ejemplos multimedia de uno en uno, lo que limita el throughput en cargas con muchas imagenes, videos o audios.
- El checkpoint BF16 requiere infraestructura de gama alta (entorno a 71 GB de pesos); en produccion conviene planificar FP8 o GGUF y validar la perdida de calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias (flash-linear-attention, causal-conv1d, Transformers 5.11.0) por si imponen restricciones adicionales.
- El modelo se publico en diciembre de 2026 y no registra descargas en el momento de la consulta; la madurez del ecosistema de serving (vLLM, SGLang) debe verificarse contra la version concreta desplegada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Version FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-FP8
- Version GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-GGUF
- Coleccion WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Repositorio en GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico (arXiv:2612.15097): https://arxiv.org/abs/2612.15097
- Articulo adicional (arXiv:2608.24053): https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents
