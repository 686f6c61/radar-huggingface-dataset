# netprojects/Cosmos3-Edge-Omni-MLX-bf16

## Resumen

Cosmos3-Edge-Omni-MLX-bf16 es una conversión a MLX del generador de vídeo Cosmos3-Edge de NVIDIA, publicada por NetProjects (Internet Projects Ltd), sin afiliación con NVIDIA. El modelo original es un transformer de difusión de 28 capas orientado a generación de vídeo e imagen condicionada por texto, y esta build lo reempaqueta con los pesos bf16 originales de NVIDIA en el formato de ficheros de MLX, manteniendo el timestep embedder en fp32, para ejecutarse de forma nativa en Apple Silicon.

El problema que resuelve es la ausencia de soporte oficial de Cosmos3-Edge en el ecosistema MLX: permite a desarrolladores con Macs ejecutar text-to-video, image-to-video y text-to-image sin depender de CUDA ni de PyTorch. El repositorio ocupa 7,6 GB y conserva la licencia OpenMDW-1.1 del modelo base. La build bf16 es la variante de mayor fidelidad frente al pipeline de referencia de NVIDIA dentro de la familia publicada por NetProjects, que también incluye builds de 8 y 6 bits.

La relevancia actual reside en que acerca un modelo de generación de vídeo de NVIDIA al hardware consumer de Apple, con métricas de paridad publicadas frente al pipeline oficial en diffusers (coseno latente de 0,9975 y PSNR de 30,7 dB en image-to-video). No es un modelo de lenguaje: es un generador de vídeo con un flujo de texto interno heredado del reasoner de Cosmos3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion Cosmos3 Omni de 28 capas, hidden 2048, 16 cabezas query / 8 key-value, M-RoPE 3D intercalado; flujo de texto y flujo de generacion por capa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta build); existen builds 8-bit y 6-bit de la misma familia |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors en layout MLX (libreria mlx); VAE Wan 2.2 en bf16 |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion de 28 capas con hidden size 2048, 16 cabezas de query y 8 de key-value, y M-RoPE 3D intercalado. Cada capa contiene un flujo de texto (con los pesos del reasoner) y un flujo de generacion con atencion y MLP propios; los tokens de vídeo atienden a todos los tokens de texto y entre si. Las claves y valores del texto se calculan una vez por prompt y se reutilizan en cada paso de muestreo, lo que reduce el coste computacional del condicionamiento.

El VAE es el Wan 2.2 incluido en el repositorio de NVIDIA, con factor 16x espacial, 4x temporal y 48 canales latentes, en bf16, decodificando un frame latente cada vez. El muestreador es UniPC (prediccion de flujo, orden 2) con el schedule nativo de NVIDIA y classifier-free guidance. En image-to-video, el primer frame se codifica con el VAE y se mantiene fijo como primer frame latente. Esta build no incluye el `lm_head` del reasoner, por lo que no sirve para respuestas de texto sobre imagen o vídeo. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con recuentos de frames de la forma 4n+1 y resoluciones multiples de 16.
- Generacion de video a partir de una imagen inicial (image-to-video), manteniendo el primer frame fijo como latente.
- Generacion de imagen fija a partir de texto (text-to-image) solicitando un unico frame y salida PNG.
- Control fino del muestreo mediante `--steps`, `--guidance`, `--shift`, `--seed` y `--fps`.
- Soporte de prompts en texto plano y en JSON al estilo de NVIDIA (`--prompt-file` y `--negative-file`).
- Ejecucion nativa en Apple Silicon mediante MLX, con limites de memoria configurables (`COSMOS_MEMORY_LIMIT_GB`, `COSMOS_CACHE_LIMIT_GB`).
- No dispone de tool calling, function calling, agentes ni modo thinking en esta build.
- No incluye el reasoner de texto sobre imagen o vídeo; para eso el autor remite a las builds de 8 y 6 bits.

## Casos de uso

- Prototipado de video generativo en local sobre Mac: un desarrollador con un MacBook Pro puede generar clips de 121 frames a 24 fps sin GPU NVIDIA, usando la CLI o la API de Python del paquete `cosmos3_edge_mlx`.
- Animacion de storyboards: a partir de un primer frame dibujado o renderizado, image-to-video permite convertirlo en un clip coherente con un prompt descriptivo, util en previsualizacion de animacion.
- Generacion de material audiovisual para pruebas de pipelines: los equipos pueden producir clips sinteticos con semilla fija y parametros controlados para validar sistemas de edicion, transcodificacion o deteccion.
- Creacion de imagenes de referencia: con `--frames 1` el modelo produce una imagen fija desde texto, aprovechable para generar keyframes que luego se animan en una segunda pasada.
- Investigacion en difusion sobre Apple Silicon: la paridad publicada frente a diffusers (coseno 0,9975, PSNR 30,7 dB en i2v) permite usar esta build como referencia para estudiar el drift de baja precision en muestreo de 20 pasos.
- Demos y material educativo: al ejecutarse en hardware consumer, sirve para talleres y demostraciones de generacion de video sin infraestructura de datacenter.
- Evaluacion de la fidelidad de ports MLX: el repositorio incluye scripts de paridad (`scripts/gen_parity.py`) y tests con modelos aleatorios para verificar la conversion frente a diffusers.

## Benchmarks y rendimiento

Los datos publicados por el autor miden paridad frente al pipeline `Cosmos3OmniPipeline` de NVIDIA en diffusers 0.42.1 (fp32), con la misma ruido inicial, imagen y prompts de ejemplo de NVIDIA, a 448x256, 17 frames, 20 pasos, guidance 6 y flow shift 12, sobre un MacBook Pro M5 Max de 128 GB.

| Build | Tamano | Coseno latente (i2v / t2v) | PSNR de video (i2v / t2v) |
|---|---|---|---|
| Omni-MLX-8bit | 5,0 GB | 0,9960 / 0,9959 | 29,8 / 26,0 dB |
| Omni-MLX-bf16 (esta) | 7,6 GB | 0,9975 / 0,9975 | 30,7 / 27,1 dB |
| fp32 (misma implementacion, referencia) | no disponible | 0,9998 / 0,9995 | 41,9 / 35,2 dB |

En modelos pequenos con pesos aleatorios, el port coincide con diffusers en torno a 1e-5 para text-to-video, image-to-video y text-to-image. Con la build de 8 bits, el ejemplo completo de image-to-video de NVIDIA (832x480, 121 frames, 24 fps, 20 pasos) tarda 113 s de extremo a extremo con un pico de 18,8 GB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM equivalente: la build de 8 bits alcanza un pico de 18,8 GB en el ejemplo completo de 832x480 y 121 frames; la build bf16, al ocupar 7,6 GB de pesos frente a 5,0 GB, requiere mas memoria unificada, aunque el autor no publica el pico exacto.
- GPU: exclusivamente Apple Silicon mediante MLX; las mediciones se hicieron en un MacBook Pro M5 Max de 128 GB. No hay soporte CUDA ni ROCm en esta build.
- Cabe en GPU consumer de Apple con memoria unificada suficiente; el limite por defecto de `COSMOS_MEMORY_LIMIT_GB` es 32 GB, lo que sugiere que 32 GB es un minimo practico para los ajustes por defecto.
- Despliegue: paquete `cosmos3_edge_mlx` (CLI y API de Python), instalado con `uv` sobre Python 3.12; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion MLX.
- Latencia: 113 s para 832x480, 121 frames, 24 fps y 20 pasos con la build de 8 bits en M5 Max; no se publica throughput para la build bf16.
- Gestion de memoria: la CLI limita la cache de MLX (`COSMOS_CACHE_LIMIT_GB`, por defecto 2) y la vacia en cada paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-Omni-MLX-bf16 | no disponible | no disponible | Generacion de video e imagen en MLX | OpenMDW-1.1 | Hugging Face (netprojects) |
| nvidia/Cosmos3-Edge | no disponible | no disponible | Generacion de video e imagen en PyTorch/diffusers | OpenMDW-1.1 | Hugging Face (nvidia) |
| netprojects/Cosmos3-Edge-Omni-MLX-8bit | no disponible | no disponible | Misma arquitectura, cuantizada a 8 bits | OpenMDW-1.1 | Hugging Face (netprojects) |
| netprojects/Cosmos3-Edge-MLX-6bit | no disponible | no disponible | Reasoner de texto sobre imagen y video, 6 bits | OpenMDW-1.1 | Hugging Face (netprojects) |

La comparativa se limita a la familia Cosmos3-Edge y sus derivados, ya que no se dispone de datos de otros modelos de generacion de video comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No incluye el `lm_head` del reasoner: no puede responder preguntas de texto sobre imagenes o video; para eso hay que usar las builds de 8 o 6 bits del mismo autor.
- La baja precision introduce drift frente al pipeline fp32 de NVIDIA: el PSNR cae de 41,9 a 30,7 dB en image-to-video y de 35,2 a 27,1 dB en text-to-video, con degradacion acumulada a lo largo de los 20 pasos de muestreo.
- La model card de NVIDIA pide a los usuarios anadir sus propias barreras de seguridad para su caso de uso; esta build no incorpora guardrails.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva estandar.
- El modelo no esta afiliado a NVIDIA; NetProjects es el autor de la conversion y no ofrece garantias equivalentes a las del publicador original.
- Restricciones de resolucion y frames: los frames deben ser de la forma 4n+1 y las dimensiones multiplos de 16.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni cobertura linguistica.
- Riesgo de alucinacion visual y de incoherencia temporal inherente a los modelos de difusion de video, no cuantificado en la informacion disponible.
- Dependencia exclusiva de Apple Silicon y MLX: no es portable a CUDA sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-bf16
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Build de 8 bits: https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-8bit
- Build de 6 bits: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-6bit
- Repositorio del port MLX: https://github.com/internet-projects/cosmos3-edge-mlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
