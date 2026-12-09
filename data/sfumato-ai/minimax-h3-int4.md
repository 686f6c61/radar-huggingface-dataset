# sfumato-ai/MiniMax-H3-INT4

## Resumen

MiniMax-H3-INT4 es una versión cuantizada a 4 bits (esquema W4A8) de la familia MiniMax-H3, desarrollada por sfumato-ai para su runtime `tela`. Incluye los checkpoints del DiT (Ref2VA, FL2VA y la variante de imagen MiniMax-H3-Image) junto con un codificador de texto Qwen3-VL 32B también cuantizado. El modelo base MiniMax-H3 es un sistema generativo multimodal capaz de producir vídeo con audio, imagen a vídeo y texto a imagen, y esta versión reduce el peso en disco y en memoria lo suficiente como para ejecutarse en GPUs de consumo.

La relevancia de este artefacto es práctica: comprime el codificador de texto de 27,14 GB (INT8) a 14,73 GB manteniendo una similitud coseno de 0,999951 en las representaciones de texto y 0,997494 en las de visión, y permite renderizar imágenes de hasta 16,82 MP o swaps de personaje con audio en tarjetas desde la serie RTX 30 (sm_86) hasta Blackwell (sm_120/sm_121). El repo ocupa 50,1 GB y acumula más de 380.000 descargas.

La cuantización no es un simple redondeo: emplea GPTQ con rotación Walsh-Hadamard, migración de canales SmoothQuant y una rama de bajo rango BF16 de rango 32 (SVDQuant/HSVDQuant), calibrada con estadísticas reales de activación separadas para audio y vídeo. La licencia es la comunidad de MiniMax-H3 y H3-Image, de tipo "other", por lo que conviene revisar sus términos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) multimodal para vídeo, audio e imagen, con codificador de texto Qwen3-VL 32B de 50 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (pesos 4 bits, activaciones 8 bits), GPTQ con group_size=256, rama BF16 de bajo rango r=32, embed_tokens INT8, bloques de visión BF16; variante NVFP4 disponible en otro repo |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-and-h3-image-community-licenses (tipo "other") |
| Formato de pesos | safetensors (INT4 DiT, INT4 W4A8 para el text encoder) |

## Arquitectura y entrenamiento

El modelo base es un diffusion transformer (DiT) que genera vídeo y audio de forma conjunta, además de imágenes. Esta versión cuantizada incluye tres checkpoints DiT de 11,8 GB cada uno (Ref2VA, FL2VA y MiniMax-H3-Image) y un codificador de texto Qwen3-VL 32B de 50 capas comprimido a 14,73 GB. La cuantización se calibró con estadísticas de activación reales extraídas de pasadas de denoising, no con round-to-nearest.

La innovación técnica principal está en el proceso de calibración. Como los tokens de audio representan en torno al 1 % de la secuencia conjunta, una calibración solo de vídeo pierde picos SwiGLU de 25× a 52× en las capas `blocks.41..49.mlp.fc2` y degrada el habla; por eso se capturan Hessianos separados de vídeo y audio y se combinan con `H_bal = H_v / tr(H_v) + 0.15 * H_a / tr(H_a)`, lo que reduce el error Hessiano de audio en FL2VA un 68,7 %. Sobre esa base se aplica SmoothQuant para migrar picos de activación hacia los pesos, una rama BF16 de bajo rango de rango 32 siguiendo SVDQuant y HSVDQuant, y finalmente GPTQ con rotación Walsh-Hadamard de 256 y búsqueda de clip en 10 puntos. Todo el pipeline de calibración corre en C++ dentro de `tela`, sin dependencias de Python.

## Capacidades

- Generación de vídeo con audio (audio-video generation) a partir de referencias, incluyendo Ref2VA (referencia a vídeo con audio) y FL2VA.
- Generación de imagen a vídeo (image-to-video), que es el pipeline declarado del repo.
- Texto a imagen de alta resolución, con ejemplos de render de 3552x4736 (16,82 MP) usando el VAE 2D de Ostris.
- Sustitución de personaje (character swap) manteniendo audio forzado mediante referencias de imagen y vídeo.
- Condicionamiento multimodal por imagen de referencia gracias al codificador Qwen3-VL 32B, que aporta comprensión visual del prompt.
- Compatibilidad con LoRAs, como el ejemplo `pika_h3_flex_ref2va_v1_bf16.safetensors` aplicado en rama.
- Ejecución en GPUs CUDA desde sm_86 (RTX 30) hasta sm_120/sm_121 (Blackwell).

## Casos de uso

- Producción de vídeo publicitario con audio: el modelo Ref2VA genera clips con pista de audio sincronizada a partir de una imagen de referencia, lo que permite crear variaciones de personaje sin rodaje adicional.
- Sustitución de actores en postproducción: con `--ref sheet.png` y `--ref guide.mp4` más audio forzado, se reemplaza la persona de un vídeo guía por otra referencia manteniendo el movimiento y el sonido.
- Render de retratos en alta resolución: el checkpoint MiniMax-H3-Image permite generar imágenes de 16,82 MP con 13,3 GiB de VRAM pico en una RTX 4090, útil para impresión o material gráfico.
- Previsualización rápida de conceptos: FL2VA (primer y último fotograma a vídeo con audio) sirve para animar storyboards y validar transiciones antes de una producción completa.
- Prototipado en estaciones de trabajo con GPU de consumo: al caber en RTX 30 y 40, un estudio pequeño puede iterar localmente sin depender de clústeres.
- Investigación en cuantización de modelos generativos: el repo documenta el método completo y ofrece comandos `tela quantize` para reproducir la calibración o cuantizar checkpoints y LoRAs propios.
- Integración en pipelines de generación aumentada: el codificador Qwen3-VL cuantizado permite condicionar por imagen de referencia con un coste de codificación de 0,48-0,50 s en RTX 4090/3090.

## Benchmarks y rendimiento

| Metrica | Valor medido | Referencia |
|---|---:|---|
| Tamano del checkpoint de texto | 14,73 GB | Frente a 27,14 GB en INT8 (45,7 % menor) |
| Coseno de texto (50 capas) | 0,999951 | Frente a INT8, 1,0 es identico |
| Coseno de condicionamiento visual | 0,997494 | Frente a INT8 |
| PSNR extremo a extremo T2V | 31,88 dB | Cercania al texto INT8, 0 NaNs |
| Codificacion fijada en RTX 3090 | 0,50 s | Codificacion completa de 50 capas desde RAM fijada |
| Codificacion fijada en RTX 4090 | 0,48 s | Codificacion completa de 50 capas desde RAM fijada |
| VRAM pico en render de 16,82 MP | 13,3 GiB | RTX 4090, VAE 2D de Ostris |

No se han publicado resultados de benchmarks de calidad generativa (como FVD, CLIP score o similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,3 GiB pico para un render de imagen de 16,82 MP en RTX 4090; el codificador de texto se transmite desde RAM fijada en 0,48-0,50 s.
- GPUs compatibles: todas las CUDA desde sm_86 (RTX 30) y sm_89 (RTX 40) hasta sm_120/sm_121 (Blackwell). Para FP4 nativo en Blackwell existe `sfumato-ai/MiniMax-H3-NVFP4`.
- Cabe en GPU de consumo: sí, con al menos 16 GB de VRAM para los casos documentados; el repo total es de 50,1 GB, por lo que se recomienda almacenamiento amplio.
- Despliegue: runtime `tela` (C++), con comandos `tela render` y `tela quantize`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: solo se publica el tiempo de codificacion de texto (0,48-0,50 s); no hay datos de velocidad de generacion de vídeo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-INT4 (este) | no disponible | no disponible | W4A8, GPTQ + SVDQuant | comunidad MiniMax-H3 | Hugging Face, 50,1 GB |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | BF16/INT8 | comunidad MiniMax-H3 | Hugging Face |
| sfumato-ai/MiniMax-H3-NVFP4 | no disponible | no disponible | FP4 nativo | comunidad MiniMax-H3 | Hugging Face |
| MiniMax-H3-Image (base) | no disponible | no disponible | BF16/INT8 | comunidad MiniMax-H3 | Hugging Face / Comfy-Org |

No se dispone de datos de rendimiento comparativo con otros modelos generativos de vídeo en la informacion disponible.

## Limitaciones y advertencias

- La licencia es de tipo "other" (community license de MiniMax-H3 y H3-Image); es imprescindible revisar los terminos antes de cualquier uso comercial.
- La cuantizacion introduce una perdida medible: coseno de 0,999951 en texto y 0,997494 en visión, con PSNR de 31,88 dB frente a INT8; no es identico al modelo en precision completa.
- El repo no declara idiomas soportados, por lo que el comportamiento multilingue no esta garantizado.
- No se publican parametros totales, longitud de contexto ni benchmarks de calidad generativa, lo que dificulta evaluar el modelo frente a alternativas.
- Los ejemplos dependen del runtime `tela` y de rutas concretas (`~/.tela/models/`); no hay soporte documentado para otras herramientas de inferencia.
- Riesgo de alucinacion y sesgos: no hay informacion en la model card sobre evaluaciones de sesgo o fidelidad; en generacion de vídeo e imagen los artefactos y las desviaciones del prompt son un riesgo real en produccion.
- El calibrado esta ajustado a MiniMax-H3; cuantizar LoRAs o checkpoints propios requiere seguir la metodologia documentada para no degradar el audio.

## Enlaces

- Repo Hugging Face: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base de imagen: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Variante NVFP4: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Codificador Qwen3-VL 32B: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Checkpoint de imagen en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Runtime tela: https://github.com/sfumato-ai/tela
- Prompts de calibracion: https://github.com/sfumato-ai/tela/tree/main/docs/calibration
- Metodologia de calibracion: https://github.com/sfumato-ai/tela/blob/main/docs/calibration.md
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Paper HSVDQuant: https://arxiv.org/abs/2610.11315
- Paper GPTQ: https://arxiv.org/abs/2210.17323
