# Oulasong/WeMM-Embedding-Omni-0.9B-MLX-4bit

## Resumen

WeMM-Embedding-Omni-0.9B-MLX-4bit es una version cuantizada a 4 bits del modelo multimodal de embeddings WeMM-Embedding-Omni-0.9B de Tencent, convertida para Apple Silicon mediante la libreria `wemm-embedding-mlx`. Proyecta texto, imagenes, video (con o sin pista de audio), audio y combinaciones intercaladas de estos en un unico espacio vectorial de 1024 dimensiones, lo que permite busqueda semantica cruzada entre modalidades.

El modelo mantiene las tres torres originales: un modelo de lenguaje basado en Qwen3.5-0.8B, una torre de vision y una torre de audio (encoder Whisper-small + Q-Former, 108 M de parametros). Solo las capas lineales del modelo de lenguaje se cuantizan a 4 bits (group size 64); las torres de vision y audio y la tabla de embeddings de tokens permanecen en bf16. El checkpoint ocupa aproximadamente 1,2 GB y esta disenado para ejecutarse sin PyTorch en Macs con Apple Silicon.

Es relevante porque ofrece retrieval multimodal unificado (imagen, video, audio y texto) en un modelo sub-1B ejecutable en hardware de consumo, con soporte de Matryoshka Representation Learning (dimensiones reducidas de 64 a 512) y una licencia Apache-2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal embedding: LLM Qwen3.5-0.8B + torre de vision + torre de audio (Whisper-small encoder + Q-Former) |
| Parametros totales | 540.723.008 (metadatos del Hub); torre de audio: 108 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (group size 64) en capas lineales del LLM; vision, audio y embeddings de tokens en bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout MLX), libreria mlx |
| Dimension de embedding | 1024 (Matryoshka: 64...512) |
| Tamano del repo | 1,2 GB |
| Modelo base | tencent/WeMM-Embedding-Omni-0.9B |

## Arquitectura y entrenamiento

El modelo es un encoder multimodal de tres torres: un LLM Qwen3.5-0.8B que actua como columna vertebral, una torre de vision y una torre de audio compuesta por un encoder Whisper-small seguido de un Q-Former de 108 M de parametros. Las tres torres se conservan integras en esta conversion; los tensores se almacenan con nombres de parametros MLX y los kernels de convolucion se transpuestos al layout de MLX. La cuantizacion a 4 bits se aplica exclusivamente a las capas lineales del modelo de lenguaje, mientras que vision, audio y la tabla de embeddings de tokens permanecen en bf16.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El modelo original se describe en el informe tecnico arXiv:2612.15097. La conversion se genero con `wemm-mlx convert --bits 4` a partir de la revision `027287f5` del repositorio original.

## Capacidades

- Generacion de embeddings multimodales en un espacio unico de 1024 dimensiones para texto, imagen, video, audio y mezclas intercaladas.
- Busqueda cruzada entre modalidades: consulta en texto contra imagenes, video o audio.
- Soporte de video con o sin pista de audio (`with_audio=True`).
- Entrada de mensajes intercalados texto + medios (`pre.message`).
- Matryoshka Representation Learning: dimensiones reducidas de 64 a 512 para indexacion eficiente.
- Soporte de formatos de audio: wav, mp3, m4a, flac.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de embeddings, no generativo).
- Capacidades multilingues: ingles y chino.
- Interfaz CLI con integracion MCP (`wemm-mlx --model ... find "..." --in <directorio>`).

## Casos de uso

- Busqueda de capturas de pantalla por descripcion: el modelo indexa imagenes y permite recuperar la captura que coincide con una consulta textual. En las pruebas del autor alcanza un 97,7% de acierto en top-5 sobre 325 capturas y 130 consultas, frente al 70,8% de OCR + Qwen3-Embedding-0.6B.
- Recuperacion de momentos en video: permite localizar un instante concreto de un video a partir de sus fotogramas. En las pruebas del autor obtiene un 87,5% en top-3 sobre 99 ventanas y 48 consultas, frente al 68,8% de transcripcion + Qwen3-Embedding.
- Busqueda de planos por linea de guion: sobre material propio del autor (145 ventanas, 120 consultas, top-3) alcanza un 96,7% frente al 50,0% de la transcripcion.
- Indexacion de bibliotecas multimedia locales en Mac: el modelo se ejecuta en Apple Silicon sin PyTorch, con 12 ms por consulta, 0,38 s por captura de 1280 px, 0,28 s por ventana de video de 10 s y 0,12 s por clip de audio de 10 s, con un pico de 2,42 GB de memoria.
- Busqueda de efectos de sonido por descripcion: el modelo embebe audio de forma fiel (coseno 0,877-0,998 frente a fp32), aunque en las pruebas del autor el rendimiento (73,0% top-5) fue inferior a nombres de archivo + Qwen3-Embedding (96,0%), por lo que no se recomienda para esta tarea.
- Sistemas de recomendacion y clustering multimodal: al proyectar todas las modalidades en un mismo espacio de 1024 dimensiones (o reducido via MRL), permite agrupar y comparar elementos heterogeneos sin pipelines separados.
- Integracion en agentes via MCP: la CLI expone un servidor MCP que permite a un agente buscar en directorios locales por descripcion.

## Benchmarks y rendimiento

Paridad con el codigo Transformers de Tencent en fp32 sobre el fixture sintetico publico del repositorio (16 entradas):

| Metrica | Esta variante (4-bit) | Variante bf16 | bf16 upstream |
|---|---:|---:|---:|
| Minimo de las 16 entradas | 0,87729 | 0,99819 | 0,99839 |
| Minimo con audio (7) | 0,87729 | 0,99819 | 0,99839 |

Retrieval sobre archivos del autor (325 capturas / 130 consultas en+zh; 99 ventanas de video / 48 consultas), IC bootstrap al 95%:

| Metrica | Esta variante | bf16 | OCR/transcripcion + Qwen3-Embedding-0.6B |
|---|---:|---:|---:|
| Captura en top-5 | 97,7% [94,6; 100,0] | 98,5% [96,2; 100] | 70,8% [63,1; 78,5] |
| Ventana de video en top-3 | 87,5% [77,1; 95,8] | 87,5% [77,1; 95,8] | 68,8% [56,2; 81,2] |

Pruebas de idoneidad por tarea (bf16, IC bootstrap al 95%):

| Tarea | WeMM | Metodo habitual | Veredicto |
|---|---:|---:|---|
| Captura por descripcion (325 img, 130 q, top-5) | 98,5 [96,2; 100] | OCR + Qwen3-Embedding: 70,8 | Usar |
| Momento de video por fotogramas (99 vent, 48 q, top-3) | 87,5 [77,1; 95,8] | transcripcion + Qwen3-Embedding: 68,8 | Usar |
| Plano para linea de guion (145 vent, 120 q, top-3) | 96,7 [93,3; 99,2] | transcripcion: 50,0 | Usar |
| Ventanas de video con banda sonora vs solo fotogramas | 81,2 (momentos), 96,7 (planos) | solo fotogramas: 87,5, 96,7 | Solo fotogramas |
| Captura + OCR como una entrada | 97,7 | solo imagen: 98,5 | Solo imagen |
| Efecto de sonido por descripcion (157 arch, 50 q, top-5) | 73,0 | nombres + Qwen3-Embedding: 96,0 | No usar |
| Ranking de efectos de sonido a ciegas (16 elecciones) | 9/16 | CLAP: 10/16 | No usar |
| Grabacion hablada por contenido (1.592 clips, top-1) | 96,6 | transcripcion + Qwen3-Embedding: 100 | No usar |

## Requisitos de hardware

- VRAM/memoria estimada: pico de 2,42 GB medido en un M3 Max con esta variante 4-bit.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) mediante MLX. No se soporta CUDA en esta variante.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon; no aplica a GPUs NVIDIA porque la libreria es MLX.
- Opciones de despliegue: libreria `wemm-embedding-mlx` (instalacion via pip desde git), CLI `wemm-mlx` con servidor MCP, API Python (`WeMMEmbedding`, `Preprocessor`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en M3 Max: 12 ms por consulta, 0,38 s por captura de 1280 px, 0,28 s por ventana de video de 10 s, 0,12 s por clip de audio de 10 s, 0,59 s por video de 10 s con banda sonora.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B MLX 4-bit (este) | 540,7 M | no disponible | texto, imagen, video, audio | Apache-2.0 | Hugging Face (MLX) |
| WeMM-Embedding-Omni-0.9B (bf16, Tencent) | no disponible | no disponible | texto, imagen, video, audio | Apache-2.0 | Hugging Face |
| Qwen3-Embedding-0.6B | 0,6 B | no disponible | texto | Apache-2.0 | Hugging Face |
| CLAP | no disponible | no disponible | audio, texto | no disponible | no disponible |

El modelo se compara en la model card con Qwen3-Embedding-0.6B (solo texto, usado como baseline junto a OCR o transcripcion) y con CLAP (audio-texto). En las pruebas del autor, WeMM supera ampliamente al pipeline OCR/transcripcion + Qwen3-Embedding en retrieval visual, pero pierde frente a el en audio y habla, y queda ligeramente por debajo de CLAP en ranking de efectos de sonido (9/16 frente a 10/16).

## Limitaciones y advertencias

- Los vectores de esta variante 4-bit difieren de los de bf16 (coseno aproximado de 0,97 en general y de 0,88 a 0,97 en audio). Es obligatorio construir el indice con una sola variante; no mezclar 4-bit y bf16 en el mismo indice.
- Para audio se recomienda usar bf16 o 8-bit en lugar de 4-bit, dada la mayor divergencia de vectores.
- En las pruebas del autor, el modelo no es adecuado para buscar efectos de sonido por descripcion ni grabaciones habladas por contenido: un pipeline de transcripcion o nombres de archivo + Qwen3-Embedding obtiene mejores resultados.
- Para video, usar solo fotogramas rinde mejor que incluir la banda sonora (87,5% frente a 81,2% en momentos).
- Las consultas de las pruebas fueron escritas por el autor tras ver los medios, lo que favorece ligeramente a todos los metodos comparados.
- Solo soporta ingles y chino.
- La cuantizacion 4-bit solo afecta al LLM; las torres de vision y audio permanecen en bf16, por lo que el ahorro de memoria es parcial.
- El codigo `wemm-embedding-mlx` que ejecuta el modelo esta bajo GNU AGPL v3 con opcion comercial, distinta de la licencia Apache-2.0 de los pesos. Verificar implicaciones para uso comercial del codigo.
- Es un trabajo derivado de WeMM-Embedding-Omni (Copyright 2026 Tencent); los cambios no estan avalados por Tencent.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Oulasong/WeMM-Embedding-Omni-0.9B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Repositorio de codigo: https://github.com/realAllenSong/wemm-embedding-mlx
- Informe tecnico: https://arxiv.org/abs/2612.15097
- Modelo base del LLM: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base de audio: https://huggingface.co/openai/whisper-small
