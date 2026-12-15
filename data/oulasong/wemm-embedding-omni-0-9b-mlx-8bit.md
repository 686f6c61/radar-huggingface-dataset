# Oulasong/WeMM-Embedding-Omni-0.9B-MLX-8bit

## Resumen

WeMM-Embedding-Omni-0.9B-MLX-8bit es una conversión cuantizada a 8 bits para Apple Silicon del modelo de embeddings multimodales WeMM-Embedding-Omni-0.9B de Tencent, distribuida por el usuario Oulasong. El modelo proyecta texto, imágenes, vídeo (con o sin banda sonora), audio y combinaciones intercaladas de todos ellos en un único espacio vectorial de 1024 dimensiones, lo que permite búsqueda semántica cruzada entre modalidades sin necesidad de pipelines de OCR o transcripción.

La conversión la realiza la herramienta `wemm-embedding-mlx` (licencia AGPL v3 con opción comercial) y mantiene las tres torres del original: modelo de lenguaje (basado en Qwen3.5-0.8B), torre de visión y torre de audio (encoder Whisper-small con Q-Former de 108 M de parámetros). Solo las capas lineales del modelo de lenguaje se cuantizan a 8 bits con group size 64; visión, audio y la tabla de embeddings de tokens permanecen en bf16. El resultado reduce la descarga un 25 % y el uso de memoria en 0,3 GB con una pérdida de recuperación dentro del ruido estadístico respecto a bf16.

Es relevante porque ofrece búsqueda multimodal local en Mac sin PyTorch, con soporte de Matryoshka Representation Learning (dimensiones de 64 a 512) y un rendimiento en recuperación de capturas de pantalla y ventanas de vídeo claramente superior a las alternativas basadas en OCR o transcripción más un modelo de embeddings de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal embedding: LLM Qwen3.5-0.8B + torre de visión + torre de audio (Whisper-small encoder + Q-Former, 108 M) |
| Parametros totales | 602.924.864 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en capas lineales del LLM (group size 64); visión, audio y embeddings de tokens en bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); código `wemm-embedding-mlx` bajo AGPL v3 con opción comercial |
| Formato de pesos | safetensors (MLX) |
| Dimension de embedding | 1024 (Matryoshka: 64 a 512) |
| Libreria | mlx |
| Pipeline | feature-extraction |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder multimodal de tres torres que produce embeddings unitarios en un espacio compartido de 1024 dimensiones. La torre de lenguaje parte de Qwen3.5-0.8B; la torre de visión y la torre de audio (encoder Whisper-small con Q-Former de 108 M de parámetros) se conservan íntegras respecto al checkpoint original de Tencent. En esta conversión MLX, los tensores se almacenan con los nombres de parámetros de MLX y los kernels de convolución se transpuestos al layout de MLX; las capas lineales del LLM se cuantizan a 8 bits con group size 64, mientras que visión, audio y la tabla de embeddings de tokens permanecen en bf16.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La conversión se generó con `wemm-mlx convert --bits 8` a partir de la revisión `027287f5` del repositorio original. El modelo soporta Matryoshka Representation Learning, lo que permite truncar el vector de 1024 dimensiones a rangos entre 64 y 512 para reducir coste de almacenamiento e índice con pérdida controlada. La paridad numérica con el código Transformers de Tencent en fp32 se verificó sobre un fixture sintético de 16 entradas (textos, imágenes, vídeo, audio en cuatro formatos, imagen+texto, vídeo+texto, vídeo con banda sonora propia y separada, y mensajes intercalados), con coincidencia exacta de token ids y similitud coseno mínima de 0,99774.

## Capacidades

- Generación de embeddings multimodales en un espacio compartido de 1024 dimensiones para texto, imagen, vídeo (con o sin audio), audio y mezclas intercaladas de ellos.
- Búsqueda semántica cruzada entre modalidades: consulta en texto contra imágenes, capturas de pantalla, ventanas de vídeo o clips de audio.
- Soporte de Matryoshka Representation Learning: truncado del vector a dimensiones entre 64 y 512.
- Procesamiento de audio en formatos wav, mp3, m4a, flac y otros.
- Procesamiento de vídeo por frames y, opcionalmente, con su banda sonora.
- Mensajes intercalados de texto y medios (`pre.message(["my bike", {"image": "bike.jpg"}])`).
- Interfaz CLI (`wemm-mlx`) con integración MCP para búsqueda sobre directorios locales.
- API Python (`WeMMEmbedding`, `Preprocessor`) sin dependencia de PyTorch.
- Idiomas: inglés y chino.

## Casos de uso

- Búsqueda de capturas de pantalla por descripción: el modelo indexa capturas y permite recuperar la imagen que coincide con una consulta textual. En las pruebas del autor alcanza un 97,7 % de acierto en top 5 (frente al 70,8 % de OCR + Qwen3-Embedding-0.6B), lo que lo hace adecuado para gestores de capturas y archivos personales.
- Búsqueda de momentos en vídeo a partir de los frames: con 87,5 % en top 3 sobre 99 ventanas y 48 consultas, es útil para localizar planos concretos en archivos de vídeo sin depender de transcripciones.
- Localización de planos para guiones: con 96,7 % en top 3 sobre material propio del autor (145 ventanas, 120 consultas), sirve para encontrar el plano que corresponde a una línea de guion en flujos de edición.
- Búsqueda de efectos de sonido por descripción: aunque el autor reporta un 73,0 % en top 5 (por debajo del 96,0 % de nombres de archivo + Qwen3-Embedding), el modelo sigue siendo válido para indexar bibliotecas de audio cuando no hay metadatos fiables.
- Búsqueda de grabaciones habladas por contenido: con 96,6 % en top 1 sobre 1.592 clips, es aplicable a archivos de voz cuando no se dispone de transcripciones.
- Indexación y búsqueda local en Mac sin PyTorch: la integración MLX y el CLI con MCP permiten montar un buscador multimodal sobre directorios locales (por ejemplo `~/Pictures/Screenshots`) con 15 ms por consulta y 0,37 s por captura de 1280 px en un M3 Max.
- Recuperación multimodal en aplicaciones de escritorio: la API Python con `pre.text`, `pre.image`, `pre.audio`, `pre.video` y `pre.message` facilita integrar búsqueda cruzada en herramientas nativas de macOS.

## Benchmarks y rendimiento

Paridad numérica con el código Transformers de Tencent en fp32 sobre el fixture sintético de 16 entradas (similitud coseno mínima):

| Variante | Mínimo de las 16 | Mínimo con audio (7) |
|---|---:|---:|
| Esta variante (MLX 8-bit) | 0,99774 | 0,99774 |
| Variante bf16 | 0,99819 | 0,99819 |
| bf16 de upstream | 0,99839 | 0,99839 |

Recuperación sobre archivos del autor (325 capturas / 130 consultas en+zh; 99 ventanas de vídeo / 48 consultas), IC bootstrap al 95 %:

| Sistema | Captura en top 5 | Ventana de vídeo en top 3 |
|---|---:|---:|
| Esta variante | 97,7 % [94,6; 100,0] | 87,5 % [77,1; 95,8] |
| bf16 | 98,5 % [96,2; 100] | 87,5 % [77,1; 95,8] |
| OCR / transcripción local + Qwen3-Embedding-0.6B | 70,8 % [63,1; 78,5] | 68,8 % [56,2; 81,2] |

Comparativa de tareas (bf16, IC bootstrap al 95 %):

| Tarea | WeMM | Método habitual | Veredicto |
|---|---:|---:|---|
| Buscar captura por descripción (325 imágenes, 130 consultas, top 5) | 98,5 [96,2; 100] | OCR + Qwen3-Embedding: 70,8 | Usar |
| Buscar momento en vídeo por frames (99 ventanas, 48 consultas, top 3) | 87,5 [77,1; 95,8] | transcripción + Qwen3-Embedding: 68,8 | Usar |
| Buscar plano para línea de guion (145 ventanas, 120 consultas, top 3) | 96,7 [93,3; 99,2] | transcripción: 50,0 | Usar |
| Ventanas de vídeo con banda sonora frente a solo frames | 81,2 (momentos), 96,7 (planos) | solo frames: 87,5, 96,7 | Solo frames |
| Captura más su OCR como una entrada | 97,7 | solo imagen: 98,5 | Solo imagen |
| Buscar efecto de sonido por descripción (157 archivos, 50 consultas, top 5) | 73,0 | nombres de archivo + Qwen3-Embedding: 96,0 | No para esto |
| Ranking de efectos de sonido elegidos a ciegas (16 elecciones) | 9/16 | CLAP: 10/16 | No para esto |
| Buscar grabación hablada por lo que se dice (1.592 clips, top 1) | 96,6 | transcripción + Qwen3-Embedding: 100 | No para esto |

Rendimiento en M3 Max: 15 ms por consulta, 0,37 s por captura de 1280 px, 0,30 s por ventana de vídeo de 10 s, 0,13 s por clip de audio de 10 s, 0,59 s por vídeo de 10 s con banda sonora; pico de memoria de 2,65 GB.

## Requisitos de hardware

- VRAM/unified memory estimada: pico medido de 2,65 GB en M3 Max con la variante 8-bit; la cuantización reduce el uso de memoria en 0,3 GB respecto a bf16.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Max/Ultra) con soporte MLX; no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; el modelo base bf16 requiere algo más de memoria.
- Opciones de despliegue: librería `mlx` de Apple; CLI `wemm-mlx` con integración MCP; API Python `wemm_mlx`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es de generación de texto sino de extracción de features y depende de MLX.
- Latencia y throughput medidos en M3 Max: 15 ms por consulta, 0,37 s por captura de 1280 px, 0,30 s por ventana de vídeo de 10 s, 0,13 s por clip de audio de 10 s, 0,59 s por vídeo de 10 s con banda sonora.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidades | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B-MLX-8bit | 602,9 M | texto, imagen, vídeo, audio, mixto | no disponible | Apache-2.0 (pesos) | Hugging Face, MLX |
| WeMM-Embedding-Omni-0.9B (bf16 original) | no disponible | texto, imagen, vídeo, audio, mixto | no disponible | Apache-2.0 | Hugging Face, Transformers |
| Qwen3-Embedding-0.6B | no disponible | solo texto | no disponible | no disponible | Hugging Face |
| CLAP | no disponible | audio y texto | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de parámetros, contexto ni licencia de Qwen3-Embedding-0.6B y CLAP más allá de lo citado en las pruebas del autor. En recuperación de capturas y ventanas de vídeo, WeMM supera claramente a la combinación de OCR/transcripción con Qwen3-Embedding-0.6B; en búsqueda de efectos de sonido y grabaciones habladas, la combinación de transcripción o nombres de archivo con Qwen3-Embedding-0.6B obtiene mejores resultados.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado análisis de sesgos en la información disponible.
- Riesgo de alucinación: el modelo produce embeddings, no texto generado, por lo que no aplica la alucinación en sentido estricto; sin embargo, la recuperación puede devolver resultados semánticamente próximos pero incorrectos, especialmente en audio.
- Limitaciones de contexto o idioma: solo inglés y chino; no se especifica longitud de contexto. Las pruebas de recuperación se hicieron con consultas escritas por el autor tras ver el material, lo que favorece a todos los sistemas comparados.
- Restricciones de licencia: los pesos son Apache-2.0, pero el código `wemm-embedding-mlx` que los ejecuta es AGPL v3 con opción comercial; el uso en producción del código requiere revisar esa licencia. Es una obra derivada de WeMM-Embedding-Omni (Copyright 2026 Tencent) y los cambios no están avalados por Tencent.
- Caveats para producción: el modelo está orientado a Apple Silicon y MLX; no hay soporte para GPUs NVIDIA ni para frameworks de serving estándar. La cuantización a 8 bits solo afecta al LLM; visión y audio permanecen en bf16. No se recomienda para búsqueda de efectos de sonido ni de grabaciones habladas, donde los métodos basados en transcripción o nombres de archivo rinden mejor. No hay conjunto de evaluación de recuperación de audio publicado.
