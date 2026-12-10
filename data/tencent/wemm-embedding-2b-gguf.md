# tencent/WeMM-Embedding-2B-GGUF

## Resumen

WeMM-Embedding-2B-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings multimodales WeMM-Embedding-2B de Tencent. Se trata de un codificador basado en la arquitectura Qwen3.5 que acepta texto, imágenes, vídeos y documentos visuales renderizados como imágenes, ya sea de forma individual o en entradas intercaladas, y devuelve un embedding normalizado L2 de 2.048 dimensiones. El modelo deriva del checkpoint oficial BF16 de Tencent y está pensado para tareas de recuperación y búsqueda semántica multimodal.

La relevancia de esta variante GGUF radica en que permite ejecutar un modelo de embeddings multimodal de casi 1.900 millones de parámetros en entornos con recursos limitados, incluyendo CPU y GPU de consumo, mediante cuantización del bloque FFN del lenguaje mientras se mantienen en BF16 las proyecciones de atención, las proyecciones GDN y la tabla de tokens. El paquete incluye además un runtime propio en Python y C++ que combina el procesador de Hugging Face y la torre visual en BF16 con un worker de llama.cpp para las capas de lenguaje cuantizadas.

El modelo soporta Matryoshka Representation Learning (MRL), lo que permite truncar el embedding a 64, 128, 256, 512, 1.024 o 2.048 dimensiones y renormalizar el prefijo, facilitando el ajuste entre coste de almacenamiento y precisión en sistemas de búsqueda vectorial. Los idiomas declarados son chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder basado en Qwen3.5 (transformer multimodal con torre visual y proyecciones GDN) |
| Parametros totales | 1.881.329.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el runtime de ejemplo usa contexto de 8192) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (capas de lenguaje); torre visual en BF16; proyector visual en F16 |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | apache-2.0 (la model card indica `license: other` con `license_name: apache-2.0`) |
| Formato de pesos | GGUF (capas de lenguaje), safetensors (torre visual BF16), mmproj-F16.gguf (proyector visual) |

## Arquitectura y entrenamiento

WeMM-Embedding-2B es un codificador multimodal construido sobre Qwen3.5 que procesa entradas de texto, imagen y vídeo, así como secuencias intercaladas de estas modalidades, y produce un único embedding de 2.048 dimensiones normalizado en L2. La receta de cuantización del paquete GGUF cuantiza el bloque FFN del lenguaje, mantiene en BF16 la atención, las proyecciones GDN y la tabla de tokens, y omite la cabeza generativa de salida, ya que el modelo se emplea exclusivamente para extracción de características. Cada GGUF de lenguaje incluye el vocabulario BPE y metadatos de pooling LAST.

El runtime incluido combina el procesador original de Hugging Face y la torre visual BF16 con un worker de llama.cpp que ejecuta las capas de lenguaje cuantizadas. El modelo soporta Matryoshka Representation Learning (MRL): se toma el estado oculto del token de embedding final, se normaliza en BF16 y, para MRL, se toma un prefijo del embedding normalizado y se renormaliza. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de texto con 2.048 dimensiones normalizadas en L2.
- Generación de embeddings de imagen a partir de ficheros de imagen.
- Generación de embeddings de vídeo a partir de ficheros de vídeo.
- Procesamiento de documentos visuales renderizados como imágenes.
- Manejo de entradas intercaladas de texto, imagen y vídeo en un mismo request, respetando el orden indicado por el usuario.
- Soporte de Matryoshka Representation Learning (MRL) con dimensiones 64, 128, 256, 512, 1.024 y 2.048.
- Extracción de características mediante pooling LAST sobre el token de embedding.
- Soporte multilingüe limitado a chino e inglés.
- No dispone de tool calling, function calling ni capacidades de agente, al ser un modelo de embeddings y no generativo.

## Casos de uso

- Búsqueda semántica multimodal: indexar documentos que combinan texto e imágenes y recuperarlos mediante consultas en lenguaje natural, aprovechando que el modelo genera un espacio de embeddings unificado para ambas modalidades.
- Búsqueda de vídeo por contenido: generar embeddings de fragmentos de vídeo y permitir consultas textuales sobre ellos, útil en plataformas de catálogo audiovisual o archivística.
- Clasificación y clustering de documentos visuales: convertir facturas, formularios o capturas de pantalla en embeddings de 256 dimensiones (MRL) para agruparlos o clasificarlos con un coste de almacenamiento reducido.
- Sistemas de recomendación de contenido visual: calcular similitud entre imágenes o vídeos y el perfil de un usuario representado como embedding textual.
- Detección de duplicados y near-duplicates multimedia: comparar embeddings de imágenes y vídeos para identificar contenido repetido en grandes repositorios.
- Recuperación aumentada en pipelines RAG multimodales: alimentar un almacén vectorial con embeddings de texto e imagen para que un LLM generativo recupere contexto visual relevante.
- Moderación de contenido asistida: representar imágenes y vídeos como vectores para compararlos contra embeddings de referencia de contenido no deseado.
- Despliegue en entornos sin GPU: la variante Q4_K_M y el runner nativo en C++ permiten ejecutar la extracción de embeddings en CPU, adecuado para servicios con presupuesto de hardware limitado.

## Benchmarks y rendimiento

La model card incluye una evaluación de alineación entre la variante GGUF y la referencia HF BF16 sobre 6 entradas fijas de texto, imagen y vídeo. Los IDs de tokens y las posiciones RoPE multimodales coincidieron con la referencia HF en 6/6 entradas. La tabla de resultados (tamaño del GGUF de lenguaje, coseno medio completo, coseno mínimo completo y coseno mínimo en MRL) aparece truncada en la información disponible, por lo que no se pueden reproducir los valores numéricos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 9,5 GB e incluye tres variantes de lenguaje (Q4_K_M, Q6_K, Q8_0), la torre visual BF16 y el proyector F16.
- GPU recomendadas: no especificadas en la información disponible. El runtime admite CUDA mediante `-DGGML_CUDA=ON` y `--gpu-layers` para descargar capas de lenguaje a GPU.
- GPU de consumo: la variante Q4_K_M, al ser la más pequeña del paquete, es la candidata para GPUs de consumo, aunque no se proporcionan cifras de VRAM por variante.
- CPU: el runner nativo en C++ (`wemm-native-embed`) funciona sin dependencias de Python y permite ejecución en CPU con `--gpu-layers 0`.
- Opciones de despliegue: runtime propio incluido en `runtime/` (Python + C++ sobre llama.cpp), con binarios `wemm-gguf-embed` y `wemm-native-embed`. No se menciona soporte directo para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas con otros modelos de embeddings multimodales en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen3.5 y compite en la categoría de embeddings multimodales de ~2B parámetros, pero no se han facilitado cifras que permitan una comparación rigurosa con alternativas como CLIP, SigLIP o modelos de embeddings de texto de tamaño similar.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-2B-GGUF | 1.881.329.472 | no disponible | Texto, imagen, vídeo | apache-2.0 | Hugging Face (GGUF) |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte para chino e inglés; el rendimiento en otros idiomas no está garantizado.
- Al ser un modelo de embeddings y no generativo, no puede producir texto, razonar de forma multi-paso ni invocar herramientas; su uso se limita a representación vectorial.
- La información sobre sesgos, datos de entrenamiento y riesgos de alucinación no está disponible en la model card proporcionada.
- La licencia aparece como `other` con `license_name: apache-2.0`; conviene revisar el fichero LICENSE del repositorio antes de un uso comercial para confirmar los términos exactos.
- El runtime requiere Python 3.10 o superior, CMake y un compilador C++17, además de FFmpeg para el procesamiento de vídeo local; no es un despliegue trivial con una sola dependencia.
- La evaluación de alineación con la referencia HF se realizó sobre solo 6 entradas, lo que constituye una muestra muy reducida.
- El contexto máximo no está documentado; el ejemplo del runtime usa 8192 tokens, pero no se confirma que sea el límite del modelo.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de adopción en la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-2B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B
- Revisión BF16 del modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B/tree/bbd6cd4bf52cfc6716f752a2df80b2706720bd95
- Colección WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Informe técnico (arXiv): https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- FFmpeg: https://ffmpeg.org/download.html
