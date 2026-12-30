# unNyx/minimax-h3-video-atomicunsloth-uncensored-gguf

## Resumen

Este repositorio empaqueta una version cuantizada en GGUF de MiniMax-H3, un modelo de generacion de video a partir de texto (con audio estereo sincronizado), afinada sin censura por SulphurAI/FusionCow (Sulphur-3) sobre el modelo base de MiniMax. El modelo se presenta como un bundle listo para cargar en Unsloth Studio (pagina Video) y en stable-diffusion.cpp, con todos los componentes necesarios: master BF16 en safetensors, varias cuantizaciones GGUF del DiT, el text encoder Qwen3-VL-32B sin censura y los VAE oficiales de video y audio.

El modelo base almacena 20.111.438.744 parametros (20B), aunque el autor describe un tamano de diseno completo de 33B que incluye los parametros AdaLN plegados en la tabla de curva podada. La arquitectura es un DiT (Diffusion Transformer) con condicionamiento por texto, un text encoder Qwen3-VL-32B de 50 capas y VAE separados para video y audio. El pipeline declarado es text-to-video y tambien admite generacion con primer y ultimo fotograma (FL2VA). Es relevante para desarrolladores que necesiten ejecutar generacion de video con audio en hardware AMD ROCm, Apple Silicon (Metal) o CPU, dentro de un ecosistema de cuantizacion GGUF de la familia llama.cpp/sd.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE de video y audio; text encoder Qwen3-VL-32B (50 capas) |
| Parametros totales | 20.111.438.744 en los pesos almacenados; el autor declara 33B de diseno completo (incluye parametros AdaLN plegados en la tabla de curva podada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ3_M, Q3_K_XL, Q5_K_XL (layout dinamico con tensores sensibles protegidos en BF16); text encoder Q4_K_M |
| Idiomas soportados | no disponibles (el text encoder subyacente es Qwen3-VL-32B-Instruct) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (master BF16); VAE en safetensors |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) para generacion de video con pista de audio estereo sincronizada. Segun la model card, el maestro BF16 almacena 20B de pesos tras un recorte (pruning) y un repack realizado por Comfy-Org, mientras que el diseno completo seria de 33B contando los parametros AdaLN plegados en la tabla de curva podada. El condicionamiento por texto se resuelve con Qwen3-VL-32B (50 capas) en una version sin censura (ablated por llmfan46 "Heretic", empaquetado por webmp3 "Sakura"), y la generacion de imagen usa VAE separados para video y audio. El muestreo es destilado y libre de CFG (guidance 1.0), con 20 pasos recomendados (8 segun el autor son suficientes) y 24 fps.

No se dispone de detalles sobre el volumen de tokens o laps de entrenamiento del modelo base ni sobre el proceso de alineacion. La model card indica que el finetune sin censura procede de SulphurAI/FusionCow (Sulphur-3) e incluye una pasada de RL ya integrada. Las cuantizaciones GGUF se generaron con una matriz de importancia (imatrix) de MarxistLeninist y aplican reglas de proteccion sobre tensores sensibles (`condition_proj` en BF16, upcast del token refiner y de los ultimos bloques) porque una cuantizacion uniforme colapsa el condicionamiento en este DiT.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 24 fps en resoluciones como 864x480.
- Generacion con primer y ultimo fotograma (FL2VA), es decir, interpolacion o continuacion condicionada por imagenes.
- Generacion de audio estereo sincronizado con el video.
- Muestreo destilado y libre de CFG (guidance 1.0), lo que reduce el coste de inferencia.
- Ejecucion en backend ROCm/HIP (verificado en AMD RX 6800 XT), Apple Silicon (Metal) y CPU.
- Carga directa en Unsloth Studio (pagina Video) y stable-diffusion.cpp mediante los nombres de fichero esperados por sus loaders.
- Variantes sin censura tanto del DiT como del text encoder (Qwen3-VL-32B Sakura), orientadas a contenido para adultos.
- No se documentan tool calling, uso como agente, razonamiento multi-paso ni modo de pensamiento; el pipeline es text-to-video, no text-generation.

## Casos de uso

- Prototipado de video generativo en GPU de consumo: con la cuantizacion atomicunsloth_iq3_m el modelo cabe en tarjetas de 16 GB, lo que permite iterar sobre prompts desde un equipo personal con AMD o Apple Silicon.
- Generacion de clips publicitarios o de redes sociales con audio estereo sincronizado: el pipeline FL2VA permite fijar primer y ultimo fotograma para encajar transiciones y duraciones concretas.
- Interpolacion de video y animacion entre dos imagenes clave: la capacidad FL2VA se usa para crear transiciones entre fotogramas proporcionados por el usuario a 24 fps.
- Flujos de trabajo en ComfyUI o stable-diffusion.cpp: el master BF16 en safetensors es compatible con loaders tipo ComfyUI y las cuantizaciones GGUF se cargan directamente en sd.cpp.
- Pipelines sobre GPU AMD no NVIDIA: el autor verifica ROCm/HIP en RX 6800 XT, y la misma estructura GGUF sirve para Apple Silicon con Metal, algo util para equipos sin CUDA.
- Contenido creativo para adultos: las variantes sin censura del DiT y del text encoder permiten generar material para audiencias adultas bajo las restricciones de la licencia.
- Generacion de assets audiovisuales sin conexion: al ejecutarse en local con GGUF (IQ1_M para VRAM muy ajustada), es posible generar video y audio sin depender de APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor sugiere `atomicunsloth_iq3_m` para tarjetas de 16 GB y `atomicunsloth_q5_k_xl` cuando la VRAM lo permita; `atomicunsloth_iq1_m` es la variante pensada para VRAM muy ajustada o para CPU.
- El repo completo ocupa 103,3 GB, pero solo es necesario descargar la cuantizacion elegida, el text encoder Qwen3-VL-32B en Q4_K_M y los VAE; el master BF16 en safetensors no hace falta para inferencia en GGUF.
- GPU verificadas: AMD RX 6800 XT con ROCm/HIP y flash-attention activado, con VAE en GPU. El autor senala que AMD + Apple Silicon son el objetivo prioritario.
- Apple Silicon: se emplean los mismos ficheros GGUF mediante Unsloth o stable-diffusion.cpp con backend Metal.
- No se documentan rendimientos concretos ni tokens/s sobre NVIDIA (A100, H100, RTX 4090); el fabricante prioriza AMD y Apple Silicon.
- Opciones de despliegue: Unsloth Studio (pagina Video) y stable-diffusion.cpp (fork de leejet, compilacion ROCm para AMD). Tambien es posible ejecutar en CPU.
- Aviso de rendimiento: en RDNA2 (RX 6800) los kernels de flash-attention y de VAE de video en ggml bajo Vulkan/RADV corrompen la salida de H3; hay que usar ROCm o CPU en esas tarjetas.
- Parametros de muestreo recomendados por el autor: 20 pasos (8 funcionan), guidance 1.0 (CFG-free), 24 fps, resolucion inicial 864x480.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pipeline | Disponibilidad |
|---|---|---|---|---|---|
| unNyx/minimax-h3-video-atomicunsloth-uncensored-gguf (esta ficha) | 20B almacenados (33B de diseno) | no disponible | MiniMax H3 Community License Agreement | text-to-video con audio | GGUF + safetensors en Hugging Face |
| MiniMaxAI/MiniMax-H3 (base) | 20B almacenados (repack) | no disponible | MiniMax H3 Community License Agreement | text-to-video | Hugging Face, pesos originales |
| SulphurAI/Sulphur-3 | no disponible | no disponible | no disponible | text-to-video (finetune sin censura) | Hugging Face |
| Qwen3-VL-32B-Instruct (solo text encoder) | 32B | no disponible | Apache-2.0 | vision-language | Hugging Face |

La comparativa con modelos de generacion de video de otros fabricantes (Sora, Veo, Kling, Wan) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: MiniMax H3 Community License Agreement. Uso reservado a adultos; prohibido contenido con menores o con personas reales sin consentimiento; obligacion de declarar que el contenido es generado por IA al publicarlo. Los terminos territoriales y comerciales se detallan en el fichero LICENSE del repo.
- El repositorio esta etiquetado como `not-for-all-audiences` y esta afinado sin censura; el contenido generado puede ser inapropiado para entornos corporativos o publicos sin moderacion adicional.
- Riesgo de alucinacion visual y de artefactos propios de difusion: no es un modelo verificable ni con garantias de consistencia entre fotogramas a largo plazo; no se publican evaluaciones cuantitativas.
- El autor advierte que el Vulkan/RADV de RDNA2 (RX 6800) corrompe la salida de H3 en los kernels de flash-attention y VAE de video de ggml; es imprescindible usar ROCm o CPU en esas tarjetas.
- La cuantizacion uniforme colapsa el condicionamiento del DiT; las cuantizaciones incluyen tensores sensibles en BF16, lo que incrementa el peso real respecto a una cuantizacion uniforme del mismo nivel.
- No se proporciona informacion sobre idiomas soportados, longitud de contexto del text encoder ni rendimiento numerico en benchmarks; la evaluacion queda en manos del usuario.
- El modelo no incluye soporte documentado de agentes, tool calling ni modo razonamiento; su alcance es estrictamente generacion de video y audio.
- El proceso de cuantizacion es de terceros (unNyx) y no ha sido auditado por MiniMax; conviene validar calidad de salida frente al maestro BF16 antes de usar en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unNyx/minimax-h3-video-atomicunsloth-uncensored-gguf
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Finetune sin censura: https://huggingface.co/SulphurAI/Sulphur-3
- Text encoder Qwen3-VL-32B-Instruct: no disponible en la informacion proporcionada
- Paper de MiniMax-H3: no disponible en la informacion proporcionada
- Blog o demo oficial: no disponible en la informacion proporcionada
