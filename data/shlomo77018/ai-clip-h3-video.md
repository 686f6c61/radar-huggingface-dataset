# shlomo77018/ai-clip-h3-video

## Resumen

ai-clip-h3-video es un repositorio espejo (mirror) publicado por el usuario shlomo77018 que agrupa copias sin modificar de ficheros seleccionados de ComfyUI para el modelo MiniMax-H3, desarrollado originalmente por MiniMaxAI. No se trata de un modelo entrenado desde cero ni de un fine-tune con pesos propios: es un paquete de artefactos (modelos de difusion, text encoders, VAE, upscaler latente y un LoRA) reunidos en un unico repositorio para que un endpoint serverless de RunPod pueda cachearlos como un solo modelo y evitar descargas dispersas.

El contenido corresponde a la familia MiniMax-H3, un sistema generativo multimodal orientado a video y audio, con componentes de difusion para la generacion visual y un text encoder basado en Qwen3-VL de 32B. El repositorio incluye dos variantes del modelo de difusion (fl2va y ref2va, ambas podadas y en bf16), VAEs separados para video y audio, y un refinador LoRA de rango 384 para la regeneracion a 2K.

Su relevancia es practica mas que cientifica: simplifica el despliegue de MiniMax-H3 en ComfyUI sobre infraestructura serverless al consolidar rutas y ficheros. No aporta mejoras de rendimiento ni cambios en los pesos, y su uso esta sujeto a la MiniMax H3 Community License Agreement, que restringe los territorios donde puede emplearse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de artefactos: modelos de difusion, text encoder Qwen3-VL 32B, VAE de video y audio, upscaler latente 3D conv, LoRA) |
| Parametros totales | no disponible (el text encoder Qwen3-VL es de 32B; el resto de componentes no declara recuento) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (modelos de difusion, text encoder, upscaler y LoRA), fp16 (VAE de video), fp32 (VAE de audio) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni proceso de entrenamiento propios, ya que solo redistribuye ficheros de terceros sin modificar su contenido. Los componentes incluidos son: dos modelos de difusion podados en bf16 (minimax_h3_fl2va_pruned_bf16 y minimax_h3_ref2va_pruned_bf16), un text encoder qwen3vl_32b_minimax_h3_bf16, un VAE de video en fp16, un VAE de audio en fp32, un upscaler latente basado en convolucion 3D (minimax_h3_latent_upscaler_3d_conv_v1_bf16) procedente de Efficient-Large-Model/Open-H3-Regenerate-2K y un LoRA refinador de rango 384 en bf16 de Kijai/MiniMax-H3-experimental.

La unica intervencion del autor es la reorganizacion de rutas de carpeta (por ejemplo, el upscaler latente se movio de latent_upsampler/ a latent_upscale_models/). No hay datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO, porque el mirror no entrena nada. La innovacion tecnica, en su caso, pertenece al modelo original MiniMax-H3 y no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de video y audio: el conjunto incluye modelos de difusion, VAE de video y VAE de audio, lo que apunta a sintesis multimodal de video con pista sonora.
- Generacion condicionada por texto e imagen: el text encoder Qwen3-VL 32B sugiere entrada de prompts textuales y posible condicionamiento visual.
- Refinamiento y escalado: el upscaler latente 3D y el LoRA refinador de rango 384 permiten regenerar a resolucion 2K.
- Integracion con ComfyUI: los ficheros estan organizados segun las rutas esperadas por ComfyUI (diffusion_models, text_encoders, vae, latent_upscale_models, loras).
- Despliegue serverless: disenado para cachearse como un unico modelo en un endpoint RunPod Serverless.
- Tool calling, agentes, thinking mode, vision o audio conversacional: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de MiniMax-H3 en RunPod Serverless: el repositorio permite cachear todos los artefactos como un solo modelo, reduciendo el tiempo de arranque en frio y evitando descargas desde multiples repositorios.
- Pipeline de generacion de video en ComfyUI: los ficheros encajan directamente en las carpetas de ComfyUI, de modo que un flujo de trabajo puede cargar modelos de difusion, text encoder y VAE sin reconfigurar rutas.
- Regeneracion y escalado a 2K: el upscaler latente 3D y el LoRA refinador permiten tomar una salida inicial y refinarla a mayor resolucion dentro del mismo grafo.
- Generacion de video con audio sincronizado: la presencia de un VAE de audio en fp32 junto al VAE de video habilita flujos que producen ambas modalidades en una sola pasada.
- Entornos de investigacion reproducibles: al fijar versiones concretas de cada fichero en un unico repositorio, se facilita la reproducibilidad de experimentos con MiniMax-H3.
- Pruebas de concepto con condicionamiento texto-imagen: el text encoder Qwen3-VL 32B permite experimentar con prompts multimodales en flujos de generacion visual.
- Distribucion interna en equipos: un mirror unico simplifica la sincronizacion de artefactos entre maquinas de un mismo equipo o cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el text encoder Qwen3-VL de 32B en bf16 requiere del orden de 64 GB solo para pesos, y los dos modelos de difusion podados en bf16 anaden una carga adicional significativa; el VAE de audio en fp32 tambien consume memoria apreciable.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del text encoder, se necesitarian GPU de clase profesional con 80 GB o mas (A100, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; con componentes de este tamano es improbable que quepa en una unica GPU de consumo sin cuantizacion adicional, que no se ofrece en el repositorio.
- Opciones de despliegue: ComfyUI (rutas nativas del repositorio) y RunPod Serverless (caso de uso declarado por el autor). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible, al no tratarse de un modelo de lenguaje autonomo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ai-clip-h3-video (este repositorio) | no disponible (text encoder 32B) | no disponible | MiniMax H3 Community License | Hugging Face, 0 descargas | Mirror de artefactos ComfyUI para MiniMax-H3 |
| MiniMaxAI/MiniMax-H3 (original) | no disponible | no disponible | MiniMax H3 Community License | Hugging Face | Modelo base del que proceden los ficheros |
| Comfy-Org/MiniMax-H3 | no disponible | no disponible | MiniMax H3 Community License | Hugging Face | Origen de los modelos de difusion, text encoder y VAEs |
| Kijai/MiniMax-H3-experimental | no disponible | no disponible | no disponible | Hugging Face | Origen del LoRA refinador |

No se dispone de datos de rendimiento ni de parametros comparables para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo original: no aporta pesos nuevos ni mejoras; cualquier limitacion de MiniMax-H3 se hereda sin cambios.
- Restriccion territorial: la MiniMax H3 Community License Agreement limita los territorios donde puede usarse el modelo; es obligatorio leer LICENSE y NOTICE antes de cualquier despliegue.
- Licencia "other": no es una licencia de codigo abierto estandar, por lo que la revision legal es imprescindible antes de uso comercial.
- Idiomas soportados no declarados: no hay informacion sobre cobertura linguistica.
- Sin datos de benchmarks, sesgos o alucinacion: el repositorio no publica evaluaciones, por lo que no puede caracterizarse su calidad de generacion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin garantia de mantenimiento ni actualizaciones.
- Dependencia de terceros: los ficheros proceden de Comfy-Org, Efficient-Large-Model y Kijai; cambios o retiradas en esos repositorios pueden afectar a la reproducibilidad.
- Requisitos de hardware elevados: el text encoder de 32B y los modelos de difusion en bf16 exigen infraestructura profesional; no se ofrecen versiones cuantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shlomo77018/ai-clip-h3-video
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Origen de los ficheros ComfyUI: https://huggingface.co/Comfy-Org/MiniMax-H3
- Origen del upscaler latente: https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K
- Origen del LoRA refinador: https://huggingface.co/Kijai/MiniMax-H3-experimental
- Licencia: fichero LICENSE dentro del repositorio (MiniMax H3 Community License Agreement)
