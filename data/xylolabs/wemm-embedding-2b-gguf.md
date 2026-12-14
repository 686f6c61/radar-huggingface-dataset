# Xylolabs/WeMM-Embedding-2B-GGUF

## Resumen

WeMM-Embedding-2B-GGUF es la conversión a formato GGUF del modelo multimodal de embeddings WeMM-Embedding-2B, desarrollado originalmente por Tencent y empaquetado para llama.cpp por Xylolabs. Se trata de un modelo de extracción de características (feature-extraction) que genera representaciones vectoriales densas tanto de texto como de imágenes, con una dimensión nativa de 2048 valores y soporte de Matryoshka Representation Learning (MRL), lo que permite truncar el embedding a 1024, 512, 256, 128 o 64 dimensiones sin reentrenar.

El modelo resuelve el problema de la búsqueda y recuperación multimodal en un único espacio vectorial: permite comparar directamente texto contra imagen, imagen contra imagen o texto contra texto mediante similitud coseno. Con 1.881.329.472 parámetros, mantiene un tamaño contenido que lo hace desplegable en hardware de consumo cuando se cuantiza, algo poco habitual en modelos de embeddings multimodales de calidad.

Su relevancia actual radica en que el ecosistema llama.cpp carecía de alternativas maduras para embeddings multimodales con licencia permisiva. Este empaquetado incluye cuantizaciones optimizadas con importance matrix, un proyector de visión en F16, un script cliente que replica el pooling del checkpoint original y una comparativa pública frente a otros GGUF disponibles. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención estándar y Gated DeltaNet (según los tensores de proyección presentes en la conversión) |
| Parámetros totales | 1.881.329.472 (aproximadamente 1,88 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en la configuración de ejemplo de llama-server |
| Tipos de cuantización | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q2_K; proyector de visión en F16 (también F32) |
| Idiomas soportados | no disponible (la model card no enumera idiomas; se mencionan pasajes de calibración en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base WeMM-Embedding-2B emplea una arquitectura híbrida que combina capas de atención estándar con capas Gated DeltaNet, un mecanismo de estado recurrente lineal que reduce el coste computacional en secuencias largas. La conversión a GGUF conserva las proyecciones de atención y de Gated DeltaNet como tensores separados, tal como aparecen en los ficheros originales de Tencent. El embedding se extrae como el estado oculto final de un token especial `` (ID 248077) que se añade al final de cada entrada, con pooling de tipo LAST.

El entrenamiento original corresponde a Tencent y no se detalla en la información disponible: no se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión de Xylolabs se realizó con llama.cpp b13072 y una modificación local del conversor para omitir la cabeza de vocabulario y escribir el tipo de pooling y el token de embedding en la cabecera. Las cuantizaciones (excepto Q8_0 y Q8_0-XL) usan una importance matrix construida a partir de 2600 párrafos de calibración renderizados en el formato de entrada del modelo. Q4_K_M no aparece en la tabla principal pero se menciona que mantiene atención y Gated DeltaNet en Q6_K.

## Capacidades

- Generación de embeddings de texto con dimensión nativa de 2048 valores y truncamiento MRL a 1024, 512, 256, 128 o 64 dimensiones.
- Generación de embeddings de imagen mediante el proyector de visión F16, en el mismo espacio vectorial que el texto.
- Recuperación multimodal cruzada: texto a imagen, imagen a texto, imagen a imagen y texto a texto.
- Búsqueda semántica y ranking por similitud coseno.
- Soporte de entradas multimodales combinadas (imagen más texto en un mismo turno, con la imagen colocada tras la línea de rol).
- Normalización L2 en BF16 sobre los 2048 valores completos y renaturalización del prefijo truncado para las dimensiones reducidas.
- No se documentan capacidades de tool calling, agentes, generación de texto libre ni razonamiento multi-paso: el modelo es exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica multilingüe en documentación técnica: indexar fragmentos de texto con embeddings de 256 dimensiones (prefijo MRL) para reducir el almacenamiento y consultar por similitud coseno, aprovechando que el truncamiento mantiene una similitud coseno superior a 0,999 frente al modelo BF16.
- Recuperación de imágenes por descripción textual: en un catálogo de productos o archivo fotográfico, generar embeddings de las imágenes con el proyector F16 y de las consultas de los usuarios con el modelo de lenguaje, y ordenar por similitud; la model card reporta un Recall@1 imagen-a-texto del 94,0 % en Flickr30k con Q8_0.
- Moderación y deduplicación de contenido: calcular embeddings de publicaciones o comentarios y detectar duplicados o contenido semánticamente próximo mediante umbrales de similitud coseno, con la ventaja de poder usar 64 dimensiones para comparaciones rápidas en memoria.
- Sistemas RAG (generación aumentada por recuperación): usar el modelo como recuperador denso en pipelines que alimentan a un LLM generador, con contexto de 8192 tokens para indexar pasajes largos y soporte de llama.cpp para despliegue en CPU o GPU de consumo.
- Búsqueda visual en aplicaciones de escritorio o móviles: al caber en GPUs de consumo y ofrecer cuantizaciones desde 968 MB (Q2_K), permite indexar librerías de fotos locales sin conexión a servicios en la nube.
- Clasificación zero-shot por prototipos: construir embeddings de etiquetas descriptivas y asignar la clase más próxima a cada texto o imagen, útil para etiquetado automático de tickets de soporte o de imágenes en flujos de datos.
- Verificación de similitud entre pares de documentos: comparar contratos, artículos o traducciones mediante similitud coseno de embeddings de 2048 valores, con la fidelidad de 0,99965 frente al modelo BF16 que reporta la cuantización Q8_0.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan cada cuantización GGUF con el modelo BF16 original (Transformers 5.2.0) sobre 2170 textos: 2000 párrafos de calibración y 170 pasajes reservados de Wikipedia en coreano y código.

| Cuantización | Tamaño (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 2.732.171.424 | 0,99988 | 0,99992 | 0,99994 | 0,6504 | 0,7998 |
| Q8_0 | 2.011.480.224 | 0,99965 | 0,99977 | 0,99986 | 0,6476 | 0,7898 |
| Q6_K | 1.555.978.816 | 0,99878 | 0,99919 | 0,99953 | 0,6609 | 0,8051 |
| Q5_K_M | 1.410.709.056 | 0,99730 | 0,99823 | 0,99892 | 0,6536 | 0,7964 |
| Q2_K | 968.130.112 | 0,90717 | 0,93687 | 0,96059 | 0,6454 | 0,7974 |

En imagen, Q8_0 con el proyector F16 se comparó con BF16 sobre 300 imágenes de test de Flickr30k: coseno medio de 0,99805 (mínimo 0,99451), Recall@1 imagen-a-texto del 94,0 % frente al 94,3 % de BF16, y Recall@1 texto-a-imagen del 93,7 % frente al 94,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB para Q8_0, 1,6 GB para Q6_K, 1,4 GB para Q5_K_M y 1,0 GB para Q2_K, más unos 0,67 GB adicionales del proyector de visión F16 si se procesan imágenes.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM libre para el conjunto completo (modelo Q8_0 más proyector); RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Para solo texto basta con GPUs de gama baja o incluso CPU.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, incluida la Q8_0-XL (2,7 GB) con el proyector.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`, usando el script `wemm_embed.py` incluido para aplicar el pooling del checkpoint. No se documenta soporte en vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato GGUF |
|---|---|---:|---|---|---|
| WeMM-Embedding-2B (este) | 1,88 mil millones | 8192 | Texto e imagen | Apache-2.0 | Sí, con proyector F16 |
| tencent/WeMM-Embedding-2B (base) | 1,88 mil millones | no disponible | Texto e imagen | Apache-2.0 | No (safetensors) |
| Alternativas GGUF de embeddings multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona comparaciones frente a "el mejor Q4_K_M público" y "el mejor Q8_0 público de igual o mayor tamaño", pero no identifica los modelos concretos. No se dispone de datos para comparar con alternativas como CLIP, SigLIP o E5 en esta información.

## Limitaciones y advertencias

- El modelo es exclusivamente de extracción de características: no genera texto, no razona y no soporta tool calling ni agentes.
- La cuantización Q2_K pierde fidelidad de forma notable: coseno de 0,90717 a 2048 dimensiones frente a 0,99965 de Q8_0; solo recomendable en entornos con memoria muy limitada.
- La model card advierte de que SciFact, con 300 consultas, no separa diferencias pequeñas del modelo BF16; las columnas de coseno son el indicador más fiable de la pérdida de cada fichero.
- El uso de imágenes requiere fijar la variable `LLAMA_MEDIA_MARKER` con el placeholder `<__media__>`; sin ella, la build de llama.cpp elige un placeholder aleatorio por petición y rechaza la imagen.
- El script `wemm_embed.py` es necesario para replicar el pooling del checkpoint; usar directamente la salida de llama-server sin ese postprocesado produce embeddings incorrectos.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni evaluación multilingüe sistemática; los idiomas soportados no están documentados.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en recuperación cuando los umbrales de similitud coseno no se calibran por dominio.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio para la atribución a Tencent como autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B
- Comparativa de cuantizaciones: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
