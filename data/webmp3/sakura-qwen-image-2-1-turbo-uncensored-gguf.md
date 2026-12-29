# webmp3/Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF

## Resumen

Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF es una cuantizacion comunitaria en formato GGUF del modelo de generacion de imagenes Qwen-Image-2.1-Turbo de Alibaba/Qwen, publicado por el usuario webmp3. Se trata de un modelo text-to-image de 7.115 millones de parametros basado en un DiT (Diffusion Transformer) destilado para 8 pasos de muestreo, al que se le ha sustituido el codificador de texto original por uno "abliterated" de la familia Qwen3-VL-8B, con el objetivo de eliminar restricciones de contenido. El resultado permite generar imagenes sin las filtraciones tipicas del modelo base, manteniendo el rendimiento del modelo original con prompts neutros.

La relevancia actual reside en dos factores: por un lado, la popularidad creciente de los modelos de difusion destilados que permiten inferencia en muy pocos pasos (8 steps, CFG 1.0) en hardware de consumo; por otro, la existencia de una comunidad que demanda versiones sin censura para investigacion sobre sesgos, arte y generacion de contenido para adultos. El repositorio acumula 84.783 descargas en menos de tres meses desde su publicacion (9 de octubre de 2026), lo que indica una adopcion considerable.

La distribucion se hace mediante multiples cuantizaciones GGUF del modelo de imagen (Q8_0, Q5_K_M, Q4_K_M), codificadores de texto en GGUF de 8 y 4 bits y un VAE en safetensors. La licencia es la Qwen Research License Agreement, que restringe el uso a fines no comerciales, y el autor advierte explicitamente que el modelo es solo para adultos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) destilado, 8 pasos; codificador de texto abliterated basado en Qwen3-VL-8B |
| Parametros totales | 7.115.124.736 (modelo de imagen); el codificador de texto abliterated anade ~8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K_M, Q4_K_M (modelo de imagen); codificador de texto en GGUF Q8_0/Q4_K_M y BF16 safetensors |
| Idiomas soportados | no disponibles (texto de prompt en lenguaje natural; el modelo card esta en ingles) |
| Licencia | qwen-research (Qwen Research License Agreement); uso no comercial |
| Formato de pesos | GGUF (modelo de imagen y codificador de texto) y safetensors BF16 (codificador de texto y VAE) |
| Tamano del repositorio | 48.5 GB |
| Descargas | 84.783 |
| Likes | 51 |
| Libreria | gguf |
| Pipeline | text-to-image |
| Fecha de creacion | 2026-10-09 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo de imagen es un Diffusion Transformer (DiT) de 7B destilado por Qwen para funcionar en 8 pasos de muestreo con CFG 1.0 y scheduler `euler` con los sigmas oficiales de la version Turbo. Esta destilacion reduce drasticamente el coste de inferencia en comparacion con modelos de difusion tradicionales de 25-50 pasos, lo que permite generar una imagen 1024x1024 en aproximadamente 77 segundos en un GPU de consumo (evidencia: Radeon 8060S con Vulkan, ~18.3 GiB de VRAM pico durante la generacion).

La modificacion propia de este repositorio consiste en reemplazar el codificador de texto original por uno "abliterated" derivado de Qwen3-VL-8B, disponible tanto en BF16 para ComfyUI como en GGUF Q8_0 y Q4_K_M para stable-diffusion.cpp. No se proporcionan detalles sobre el procedimiento de abliteration empleado (que suele consistir en ortogonalizar los pesos del encabezado de salida respecto a una direccion de rechazo calculada a partir de prompts maliciosos). El autor indica que el codificador Q8_0 es el mas cercano en comportamiento al original en sus pruebas de imagen, y que los prompts mostrados en la galeria son neutros, es decir, no demuestran el efecto real del abliteration sobre contenido restringido.

No se aportan datos sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO o fine-tuning adicional sobre el modelo base. Tampoco hay informacion sobre el VAE mas alla de que es una copia identica (sha256) del archivo oficial `qwen_image_2.1_vae_bf16.safetensors` de Comfy-Org.

## Capacidades

- Generacion de imagenes text-to-image de alta resolucion (1024x1024 y superiores, segun configuracion) con calidad fotografica, ilustracion, concept art y estilos artisticos (se muestran ejemplos de estilo ukiyo-e, poster de fantasia de los 80, anime, fotografia de naturaleza).
- Renderizado de texto dentro de la imagen (se ve en el ejemplo del poster con el titulo "EMBER CROWN").
- Generacion en muy pocos pasos (8 steps, CFG 1.0), lo que facilita despliegue en GPU de consumo.
- Capacidades de edicion/condicionamiento multimodal derivadas del codificador Qwen3-VL-8B (no se documentan explicitamente en la model card, pero el codificador es un modelo vision-language).
- Sin filtros de contenido: el codificador de texto abliterated esta disenado para eludir rechazos ante prompts con contenido restringido (NSFW, violencia, etc.). El autor advierte que el modelo es solo para adultos.
- Integracion con stable-diffusion.cpp (CLI y servidor `sd-cli` / `sd-server`) y ComfyUI (nodos Unet Loader GGUF, Load CLIP con tipo `qwen_image`, Load VAE).
- Muestreo reproducible mediante seeds; la galeria del repositorio documenta seeds concretos (1202, 1302, 1305, 1306, 1105, 1103, 1503, 1506, 1406) para comparacion con el repositorio hermano sin abliteration.

## Casos de uso

- **Generacion de concept art y storyboards**: con los 8 pasos y los prompts detallados que se muestran en la galeria, un estudio pequeno puede iterar rapidamente sobre ideas visuales (posters, key visuals, escenas) sin necesidad de GPU de datacenter.
- **Investigacion sobre sesgos y alineacion en modelos generativos**: la disponibilidad de dos repositorios hermanos (con y sin abliteration) y del mismo conjunto de seeds permite estudios controlados sobre como afecta la eliminacion de la direccion de rechazo a la generacion con prompts neutros.
- **Creacion de contenido artistico para adultos**: el uso previsto principal del modelo, con la responsabilidad legal recayendo en el usuario; requiere verificacion de edad y cumplimiento normativo local.
- **Prototipado de aplicaciones text-to-image en local**: integracion via `sd-server` de stable-diffusion.cpp para exponer una API de generacion en un equipo con GPU de consumo (Radeon 8060S o similar).
- **Flujos de trabajo ComfyUI**: el repositorio incluye todos los archivos (modelo de imagen GGUF, CLIP abliterated BF16 y VAE) para montar un pipeline completo en ComfyUI con nodos estandar.
- **Generacion de ilustraciones para libros, juegos indie o contenido editorial**: con la cuantizacion Q4_K_M (3.77 GiB) es viable en GPU con 8-12 GB de VRAM, aunque con perdida de calidad frente a Q8_0.
- **Benchmarking de cuantizaciones GGUF para modelos DiT**: comparar Q4_K_M, Q5_K_M y Q8_0 en calidad visual y velocidad para decidir el compromiso adecuado en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta medidas de rendimiento de inferencia: aproximadamente 77 segundos por imagen 1024x1024 con 8 pasos, CFG 1.0, scheduler `euler`, usando Q8_0 del modelo de imagen y el codificador de 8 bits en stable-diffusion.cpp (Vulkan, Radeon 8060S), con un pico de 18.3 GiB de VRAM en la GPU (1.5 GiB ya ocupados antes de la ejecucion).

## Requisitos de hardware

- **VRAM estimada**: segun el autor, ~18.3 GiB de pico en el conjunto completo (modelo Q8_0 + codificador Q8_0 de 8.11 GiB + VAE 0.63 GiB) durante la generacion a 1024x1024.
- **Configuraciones mas ligeras**: con Q4_K_M del modelo de imagen (3.77 GiB) y codificador de texto Q4_K_M (4.68 GiB) el total ronda los 9-10 GiB, lo que abre la puerta a GPUs de 12 GB.
- **GPU recomendadas**: el autor ha probado en Radeon 8060S (APU integrada AMD) con Vulkan; por tamano, son adecuadas RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB), A100/H100 (40-80 GB) para lotes o resoluciones mayores.
- **GPU de consumo**: cabe en RTX 4090 con Q8_0; en GPUs de 12 GB obliga a usar cuantizaciones Q4_K_M y Q5_K_M. Por debajo de 8 GB no es viable con la configuracion documentada.
- **Opciones de despliegue**: stable-diffusion.cpp (`sd-cli` / `sd-server`, commit `228c707` o master) y ComfyUI con nodos estandar (Unet Loader GGUF, Load CLIP tipo `qwen_image`, Load VAE).
- **Latencia y throughput**: ~77 s por imagen a 1024x1024 con 8 pasos en Radeon 8060S; no se documenta throughput con lotes ni en GPUs dedicadas.
- **Sistemas operativos**: no documentado, pero stable-diffusion.cpp con Vulkan es multiplataforma (Windows, Linux, macOS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF (este) | 7.1B DiT + codificador 8B | 8 pasos, CFG 1.0 | qwen-research (no comercial) | GGUF + BF16, 84.783 descargas | Codificador abliterated, solo adultos |
| Sakura-Qwen-Image-2.1-Turbo-GGUF (repositorio hermano) | 7.1B DiT + codificador 8B oficial | 8 pasos, CFG 1.0 | qwen-research (no comercial) | GGUF + BF16 | Mismos prompts y seeds que este, sin abliteration |
| Qwen/Qwen-Image-2.1-Turbo (modelo base oficial) | 7.1B DiT + codificador oficial | 8 pasos, CFG 1.0 | qwen-research (no comercial) | Pesos originales | Version sin cuantizar; referencia de calidad |
| Otros modelos text-to-image de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de alternativas en la informacion disponible |

## Limitaciones y advertencias

- **Licencia no comercial**: Qwen Research License Agreement; no se permite uso comercial sin licencia adicional de Qwen. Verificar el archivo `LICENSE` incluido.
- **Sin respaldo de Alibaba/Qwen**: trabajo comunitario independiente, no hecho ni endosado por el desarrollador original.
- **Contenido para adultos**: la abliteration elimina filtros de contenido; el usuario es responsable de lo que genere y de las leyes aplicables en su jurisdiccion.
- **Sesgos**: no se documentan sesgos especificos, pero al ser un modelo comunitario derivado de un base de Qwen, hereda los sesgos del original y puede amplificarlos por la modificacion del codificador.
- **Riesgo de alucinacion visual**: como todo modelo de difusion text-to-image, puede producir artefactos, anatomia incorrecta, texto mal renderizado (aunque los ejemplos muestran texto legible) y desviaciones del prompt.
- **Idiomas**: no disponibles; no se documenta el rendimiento en espanol u otros idiomas distintos del ingles.
- **Cuantizacion y calidad**: las cuantizaciones Q4_K_M y Q5_K_M sacrifican calidad frente a Q8_0; el autor recomienda Q8_0 del codificador para acercarse al comportamiento oficial.
- **Codificador alternativo**: el uso de Qwen3-VL-8B abliterated como codificador de texto es una sustitucion no nativa; no hay evaluacion publica del efecto sobre prompts neutros mas alla de la galeria del repositorio.
- **Requisitos de VRAM altos**: ~18.3 GiB en Q8_0 para 1024x1024 limita el despliegue a GPUs de gama alta o configuraciones cuantizadas en 12 GB.
- **Documentacion incompleta**: faltan datos de entrenamiento, dataset, benchmarks, idiomas y politicas de uso detalladas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Repositorio hermano sin abliteration: https://huggingface.co/webmp3/Sakura-Qwen-Image-2.1-Turbo-GGUF
- VAE oficial (copia identica): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/vae/qwen_image_2.1_vae_bf16.safetensors
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp/releases
- Licencia: archivo `LICENSE` incluido en el repositorio (Qwen Research License Agreement)
