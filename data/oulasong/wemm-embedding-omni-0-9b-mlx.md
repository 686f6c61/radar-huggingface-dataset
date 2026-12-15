# Oulasong/WeMM-Embedding-Omni-0.9B-MLX

## Resumen

WeMM-Embedding-Omni-0.9B-MLX es la conversión a MLX del modelo multimodal de embeddings WeMM-Embedding-Omni-0.9B de Tencent, orientada a Apple Silicon. El modelo proyecta texto, imágenes, vídeo (con o sin pista de audio), audio y combinaciones intercaladas de todos ellos en un único espacio vectorial de 1024 dimensiones, lo que permite búsqueda cruzada entre modalidades sin pipelines separados de OCR o transcripción. La conversión mantiene las tres torres originales (lenguaje, visión y audio) en bf16 y produce salidas numéricamente idénticas al checkpoint de Tencent.

El modelo base se apoya en Qwen/Qwen3.5-0.8B y en el encoder openai/whisper-small, ambos con licencia Apache-2.0. Con 960.585.536 parámetros y un tamaño de repositorio de 1,9 GB, está pensado para ejecutarse en Macs con chip Apple Silicon sin dependencias de PyTorch, mediante la librería wemm-embedding-mlx. Su relevancia actual radica en que ofrece búsqueda multimodal unificada (imagen, vídeo, audio y texto) en hardware de consumo, con soporte de Matryoshka Representation Learning para reducir la dimensión del embedding de 1024 hasta 64-512.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal con tres torres: modelo de lenguaje (Qwen3.5-0.8B), visión y audio (encoder Whisper + Q-Former, 108 M parámetros) |
| Parámetros totales | 960.585.536 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (pesos en bf16; no se mencionan otras cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un encoder multimodal de tipo embedding que combina tres torres: un modelo de lenguaje basado en Qwen/Qwen3.5-0.8B, una torre de visión y una torre de audio compuesta por un encoder Whisper más un Q-Former de 108 M parámetros. Todas las modalidades se proyectan a un espacio común de 1024 dimensiones, con soporte de Matryoshka Representation Learning (MRL) que permite truncar la dimensión a 64-512 sin reentrenar. La conversión a MLX reorganiza los tensores bajo nombres de parámetros MLX y transpone los kernels de convolución al layout de MLX, manteniendo los pesos en bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta conversión no detalla el proceso de entrenamiento de WeMM-Embedding-Omni-0.9B, solo referencia el informe técnico arXiv:2612.15097. La conversión se generó con `wemm-mlx convert` a partir de la revisión `027287f5` del repositorio original.

## Capacidades

- Generación de embeddings multimodales en un espacio unificado de 1024 dimensiones para texto, imágenes, vídeo y audio.
- Búsqueda cruzada entre modalidades: texto a imagen, texto a vídeo, texto a audio, imagen a texto, etc.
- Procesamiento de vídeo con o sin pista de sonido (frames + soundtrack).
- Procesamiento de audio en formatos wav, mp3, m4a, flac y otros.
- Soporte de mensajes intercalados de texto y medios (texto + imagen en una misma entrada).
- Reducción de dimensión mediante Matryoshka Representation Learning (de 1024 a 64-512).
- Ejecución nativa en Apple Silicon mediante MLX, sin PyTorch.
- Interfaz de línea de comandos (`wemm-mlx`) y API Python (`WeMMEmbedding`, `Preprocessor`).
- Soporte de MCP (Model Context Protocol) mediante el extra `[mcp]` de la librería.
- Idiomas: inglés y chino.

## Casos de uso

- Búsqueda de capturas de pantalla por descripción: el modelo permite localizar una captura concreta a partir de una consulta textual (por ejemplo, "the pricing page with three plans") sin depender de OCR. En las pruebas del autor alcanza un 98,5% de acierto en top-5 frente al 70,8% de OCR + Qwen3-Embedding-0.6B.
- Búsqueda de momentos en vídeo a partir de los frames: permite localizar un instante concreto de un vídeo mediante una descripción textual, con un 87,5% de acierto en top-3 (99 ventanas, 48 consultas) frente al 68,8% de transcripción + Qwen3-Embedding.
- Búsqueda de planos para líneas de guion en material propio: con 145 ventanas y 120 consultas alcanza un 96,7% en top-3 frente al 50,0% de la transcripción, útil en flujos de edición y postproducción.
- Organización y recuperación de bibliotecas de imágenes en local: al ejecutarse en Apple Silicon con MLX, permite indexar y buscar en carpetas de capturas o fotos sin subir datos a la nube.
- Búsqueda multimodal en aplicaciones de escritorio: integrable mediante la CLI `wemm-mlx` o la API Python para construir buscadores locales sobre archivos del usuario.
- Clasificación y agrupamiento de medios por similitud: los embeddings de 1024 dimensiones (o truncados con MRL) permiten clustering de imágenes, vídeos y audio por contenido semántico.
- Sistemas de recomendación basados en contenido: al proyectar texto, imagen, vídeo y audio en el mismo espacio, se pueden calcular similitudes coseno entre consultas y elementos multimedia de forma directa.

## Benchmarks y rendimiento

Paridad numérica con el checkpoint original de Tencent (similitud coseno en fp32 sobre un fixture sintético de 16 entradas):

| Métrica | Esta variante | Variante bf16 | bf16 upstream |
|---|---:|---:|---:|
| Mínimo de las 16 entradas | 0.99819 | 0.99819 | 0.99839 |
| Mínimo con audio (7) | 0.99819 | 0.99819 | 0.99839 |

Recuperación en archivos del autor (intervalos de confianza bootstrap al 95%, versión 0.1.0, sin conjunto de recuperación de audio):

| Métrica | Esta variante | OCR/transcripción + Qwen3-Embedding-0.6B |
|---|---:|---:|
| Captura en top-5 (325 imágenes, 130 consultas) | 98.5% [96.2, 100.0] | 70.8% [63.1, 78.5] |
| Ventana de vídeo en top-3 (99 ventanas, 48 consultas) | 87.5% [77.1, 95.8] | 68.8% [56.2, 81.2] |

Rendimiento medido en un M3 Max: 26 ms por consulta, 0,36 s por captura de 1280 px, 0,29 s por ventana de vídeo de 10 s, 0,13 s por clip de audio de 10 s, 0,58 s por vídeo de 10 s con pista de sonido, con un pico de memoria de 2,93 GB.

Ajuste medido por tarea (bf16, intervalos bootstrap al 95%):

| Tarea | WeMM | Método habitual | Veredicto |
|---|---|---|---|
| Buscar captura por descripción (325 imágenes, 130 consultas, top-5) | 98.5 [96.2, 100] | OCR + Qwen3-Embedding: 70.8 | Usar |
| Buscar momento de vídeo por frames (99 ventanas, 48 consultas, top-3) | 87.5 [77.1, 95.8] | transcripción + Qwen3-Embedding: 68.8 | Usar |
| Buscar plano para línea de guion (145 ventanas, 120 consultas, top-3) | 96.7 [93.3, 99.2] | transcripción: 50.0 | Usar |
| Ventanas de vídeo con soundtrack frente a solo frames | 81.2 (momentos), 96.7 (planos) | solo frames: 87.5, 96.7 | Solo frames |
| Captura + texto OCR como una entrada | 97.7 | solo imagen: 98.5 | Solo imagen |
| Buscar efecto de sonido por descripción (157 archivos, 50 consultas, top-5) | 73.0 | nombres de archivo + Qwen3-Embedding: 96.0 | No para esto |
| Ordenar efectos de sonido según elección a ciegas (16 elecciones) | 9/16 | CLAP: 10/16 | No para esto |
| Buscar grabación hablada por lo que se dice (1.592 clips, top-1) | 96.6 | transcripción + Qwen3-Embedding: 100 | No para esto |

## Requisitos de hardware

- VRAM estimada: 2,93 GB de pico en inferencia bf16 (medido en M3 Max).
- GPU recomendadas: chips Apple Silicon (M3 Max medido; no se especifican otros modelos).
- No está pensado para GPU NVIDIA: la librería es MLX, específica de Apple Silicon.
- Opciones de despliegue: librería `wemm-embedding-mlx` (instalable vía pip desde el repositorio de GitHub), CLI `wemm-mlx`, API Python `WeMMEmbedding` y `Preprocessor`, y soporte MCP mediante el extra `[mcp]`.
- Latencia y throughput medidos en M3 Max: 26 ms por consulta, 0,36 s por captura de 1280 px, 0,29 s por ventana de vídeo de 10 s, 0,13 s por clip de audio de 10 s, 0,58 s por vídeo de 10 s con soundtrack.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B-MLX | 960.585.536 | No disponible | Texto, imagen, vídeo, audio | Apache-2.0 | Hugging Face (MLX) |
| WeMM-Embedding-Omni-0.9B (Tencent) | 960.585.536 | No disponible | Texto, imagen, vídeo, audio | Apache-2.0 | Hugging Face (Transformers) |
| Qwen3-Embedding-0.6B | No disponible | No disponible | Texto | No disponible | Hugging Face |
| CLAP | No disponible | No disponible | Audio y texto | No disponible | No disponible |

El modelo base de Tencent es la referencia directa; esta variante MLX produce salidas numéricamente idénticas en bf16. Frente a Qwen3-Embedding-0.6B combinado con OCR o transcripción, WeMM obtiene mejores resultados en búsqueda de capturas y vídeo (98,5% frente a 70,8% en top-5 de capturas; 87,5% frente a 68,8% en top-3 de vídeo), pero peor en búsqueda de audio por descripción (73,0% frente a 96,0% con nombres de archivo + Qwen3-Embedding) y en búsqueda de grabaciones habladas (96,6% frente a 100% con transcripción). Frente a CLAP en ordenación de efectos de sonido, WeMM obtiene 9/16 frente a 10/16.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un modelo de embeddings (no generativo), el riesgo se limita a recuperaciones incorrectas por similitud semántica; las métricas de recuperación son las reportadas por el autor.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; no se especifica la longitud de contexto.
- Restricciones de licencia: los pesos son Apache-2.0, pero la librería `wemm-embedding-mlx` que los ejecuta está bajo GNU AGPL v3 con opción comercial, lo que puede afectar a su uso en productos propietarios.
- Es una obra derivada de WeMM-Embedding-Omni (Copyright 2026 Tencent) y los cambios de la conversión no están avalados por Tencent.
- El modelo no es adecuado para búsqueda de audio por descripción ni para búsqueda de grabaciones habladas por contenido: en las pruebas del autor, métodos basados en transcripción o nombres de archivo obtuvieron mejores resultados.
- Incluir el soundtrack en ventanas de vídeo empeora la recuperación de momentos (81,2 frente a 87,5 con solo frames); se recomienda usar solo frames para búsqueda de momentos.
- Incluir texto OCR junto a la imagen empeora ligeramente la recuperación (97,7 frente a 98,5 con solo imagen).
- Las consultas de las pruebas fueron escritas por el autor tras ver el medio, lo que infla ligeramente los resultados de todos los métodos comparados.
- No hay conjunto de recuperación de audio en las evaluaciones (versión 0.1.0); las cifras de audio pueden variar con otras librerías y consultas.
- El modelo está orientado exclusivamente a Apple Silicon (MLX); no hay soporte documentado para GPU NVIDIA u otros aceleradores en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Oulasong/WeMM-Embedding-Omni-0.9B-MLX
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Repositorio de la librería MLX: https://github.com/realAllenSong/wemm-embedding-mlx
- Informe técnico: https://arxiv.org/abs/2612.15097
