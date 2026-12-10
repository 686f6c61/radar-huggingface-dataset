# VAST-AI/EdenLive

## Resumen

EdenLive es un modelo de difusion para renderizado generativo en tiempo real desarrollado por VAST (Project Eden). Convierte una secuencia de video de referencia o proxy —procedente de escenas 2D/3D, motores graficos existentes o grabaciones— junto con un primer fotograma objetivo y un prompt de texto, en video refinado o estilizado. El modelo esta disenado para integrarse en pipelines interactivos donde el codigo upstream mantiene el estado de interaccion y EdenLive se encarga exclusivamente del renderizado visual.

Tecnicamente se apoya en una arquitectura de diffusion transformer (DiT) derivada de la familia Wan2.1/Wan2.2, con dos variantes de tamano (5B y 14B) y dos regimenes de inferencia: bidireccional y few-step con muestreo chunk-autoregresivo de 4 pasos por chunk. El control visual se inyecta mediante un encoder DINOv3 post-entrenado que embebe cada fotograma proxy y condiciona el DiT. La variante de 5B esta pensada para despliegue en una sola GPU a 720P.

El modelo es relevante porque aborda el renderizado generativo en tiempo real (mas de 24 FPS segun la pagina del proyecto, con generacion a escala de minutos y salidas en 480P/720P), un nicho donde la mayoria de los modelos de video generativo operan en modo offline por su elevado coste computacional. Se distribuye unicamente como pesos, con el codigo de inferencia y streaming en un repositorio separado de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) derivado de Wan2.1/Wan2.2, con encoder de vision DINOv3 para condicionamiento proxy |
| Parametros totales | Dos variantes: 5B y 14B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors sin indicacion de variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Mixta (edenlive-mixed): componentes DiT, VAE, UMT5 y scheduler bajo Apache 2.0; otros componentes con licencia especifica por componente |
| Formato de pesos | safetensors (DiT), .pth (VAE Wan2.1/Wan2.2, decoders TAEHV), arbol Diffusers FLUX para flux-c2f |

## Arquitectura y entrenamiento

EdenLive emplea un diffusion transformer con dos configuraciones de parametros (5B y 14B) y dos modos de muestreo: bidireccional y few-step con chunk-autoregressive sampling (4 pasos por chunk). El condicionamiento visual se realiza mediante un encoder DINOv3 post-entrenado que procesa cada fotograma del video proxy y cuyas caracteristicas alimentan al DiT. El texto se codifica con un encoder UMT5, y la variante I2V de 14B incorpora ademas un encoder de imagen CLIP (ViT-H/14 de LAION entrenado con OpenCLIP). La decodificacion usa VAEs de Wan2.1 (para 14B) y Wan2.2 (para 5B), con decoders TAEHV (LightTAE de LightX2V) para el modo en tiempo real. El componente flux-c2f incluye un arbol Diffusers de FLUX con una LoRA c2f para el primer fotograma en el workbench en tiempo real.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. La innovacion principal declarada es el renderizado en tiempo real (mas de 24 FPS, generacion a escala de minutos, 480P/720P) mediante el esquema few-step chunk-autoregresivo y el uso de decoders ligeros TAEHV, que permiten sustituir el VAE completo en el pipeline de streaming.

## Capacidades

- Generacion de video condicionada por imagen (image-to-video) a partir de un primer fotograma objetivo y un prompt de texto.
- Renderizado generativo en tiempo real: refinado o estilizacion de un flujo de video proxy o de referencia.
- Condicionamiento por referencia visual de multiples fuentes: escenas 2D/3D, motores graficos existentes o grabaciones.
- Dos regimenes de inferencia: bidireccional (calidad offline) y few-step chunk-autoregresivo (streaming en tiempo real).
- Salidas en 480P y 720P.
- Generacion a escala de minutos con interaccion mantenida por el codigo upstream.
- Integracion con Diffusers mediante `EdenLivePipeline`.
- Soporte de paralelismo de secuencia (`runtime.sequence_parallel`) para inferencia multi-GPU.
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible.
- Modo thinking, vision o audio: no disponible (el modelo es exclusivamente de generacion de video).

## Casos de uso

- Renderizado en tiempo real para videojuegos y motores 3D: el modelo recibe el flujo de un motor grafico como proxy y lo refina o estiliza a mas de 24 FPS, permitiendo estetica generativa sin rehacer el pipeline de render del juego.
- Previsualizacion arquitectonica y de producto: a partir de una escena 3D y un primer fotograma objetivo, se genera video fotorrealista o estilizado para presentaciones interactivas, aprovechando la ventana de generacion a escala de minutos.
- Postproduccion y estilizacion de metraje existente: se usa una grabacion como referencia proxy y se aplica un estilo definido por prompt de texto, manteniendo la estructura del metraje original.
- Prototipado de experiencias interactivas: el codigo upstream gestiona el estado de interaccion y EdenLive renderiza la respuesta visual, adecuado para demos de instalaciones o entornos interactivos.
- Entrenamiento y simulacion con datos sinteticos: generacion de video condicionado por referencias de simuladores para aumentar datasets de vision por computador.
- Renderizado en produccion con una sola GPU: la variante de 5B a 720P permite desplegar el modelo en una unica GPU, util para estudios pequenos o entornos con recursos limitados.
- Investigacion en diffusion transformers para video: los pesos separados por componente (DiT bidireccional y few-step, VAEs, decoders) facilitan experimentos de ablacion sobre el esquema de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento declarada es la de la pagina del proyecto: mas de 24 FPS, generacion a escala de minutos y salidas en 480P/720P.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio completo ocupa aproximadamente 210 GB (290,4 GB de tamano de repo en el Hub), e incluye pesos de 5B y 14B, dos VAEs, decoders, encoder de texto UMT5, CLIP y encoder de vision.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card indica que el modelo de 5B soporta despliegue en una sola GPU a 720P.
- Cabe en consumer GPU: no disponible; el modelo de 5B es el candidato, pero no se especifican requisitos de VRAM.
- Opciones de despliegue: inferencia via el repositorio de GitHub (`edenlive.scripts.infer`) con configuraciones YAML por perfil; servicio en tiempo real mediante `realtime/deploy.conf` y la variable `MODEL_ROOT`; integracion con Diffusers (`EdenLivePipeline`). Soporte de paralelismo de secuencia multi-GPU con `torchrun`.
- Latencia y throughput: mas de 24 FPS en el modo en tiempo real segun la pagina del proyecto; sin cifras adicionales de latencia por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdenLive (VAST) | 5B / 14B | No disponible | I2V con renderizado en tiempo real desde referencia proxy | Mixta (edenlive-mixed) | Pesos en Hugging Face, codigo en GitHub |
| Wan2.1-I2V-14B | 14B | No disponible | Image-to-video offline | Apache 2.0 | Pesos publicos |
| Wan2.2-TI2V-5B | 5B | No disponible | Text/image-to-video offline | Apache 2.0 | Pesos publicos |

EdenLive se construye sobre Wan2.1/Wan2.2 y reutiliza sus VAEs, por lo que la comparacion directa con esos modelos es la mas pertinente: la diferencia principal es el modo de inferencia few-step chunk-autoregresivo y el condicionamiento por video proxy, orientados a streaming en tiempo real en lugar de generacion offline. No se dispone de datos de benchmarks que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- Licencia mixta (edenlive-mixed): los pesos no estan cubiertos por una unica licencia; es necesario revisar el archivo LICENSE y la tabla de licencias por componente antes de cualquier uso comercial. La informacion proporcionada se interrumpe en la tabla de licencias, por lo que la cobertura exacta de componentes como los decoders y el encoder de vision no esta confirmada.
- El modelo solo genera video condicionado por una referencia visual y un primer fotograma; no es un modelo de texto a video puro ni un modelo de lenguaje.
- Requiere que el codigo upstream mantenga el estado de interaccion; el repositorio de Hugging Face solo contiene pesos, y la funcionalidad completa depende del repositorio de GitHub.
- El repositorio es muy pesado (aproximadamente 210 GB en disco, 290,4 GB de tamano de repo), lo que supone una barrera de almacenamiento y descarga considerable.
- No se dispone de informacion sobre sesgos, tasas de alucinacion visual, idiomas soportados ni comportamiento en dominios fuera de los datos de entrenamiento.
- No se dispone de datos de benchmarks que permitan estimar la calidad objetiva frente a alternativas.
- Los requisitos exactos de VRAM no estan publicados; el despliegue en una sola GPU a 720P solo esta confirmado para la variante de 5B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VAST-AI/EdenLive
- Pagina del proyecto: https://vast-eden.ai/?p=edenlive
- Codigo en GitHub: https://github.com/VAST-AI-Research/EdenLive
- Paper (arXiv): https://arxiv.org/abs/2612.11880
- Wan2.1 / Wan2.2: https://github.com/Wan-Video
- Diffusers: https://github.com/huggingface/diffusers
- DINOv3: https://github.com/facebookresearch/dinov3
- FLUX.2 [klein] de Black Forest Labs: https://bfl.ai/models/flux-2-klein
- Decoders LightTAE de LightX2V: https://huggingface.co/lightx2v/Autoencoders
- CLIP ViT-H/14 de LAION: https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
- OpenCLIP: https://github.com/mlfoundations/open_clip
- VAST / Tripo3D: https://www.tripo3d.ai/
- Project Eden: https://vast-eden.ai/
