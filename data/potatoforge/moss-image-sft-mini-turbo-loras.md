# PotatoForge/moss-image-sft-mini-turbo-loras

## Resumen

MOSS-Image-SFT Mini Turbo LoRAs es una coleccion de adaptadores LoRA de baja dimension (rank 1 y rank 4) para el modelo de generacion de imagenes OpenMOSS-Team/MOSS-Image-SFT, publicada por el usuario PotatoForge. El objetivo es comprimir LoRAs "turbo" de destilacion (que permiten generar imagenes en 3, 4 u 8 pasos de denoising en lugar de los 20-50 habituales) desde tamanos de cientos de megabytes o mas de 1 GB hasta apenas 4,7-9,4 MB en rank 1, manteniendo una calidad visual casi identica a los originales.

La tecnica empleada es una truncacion por SVD de cada capa LoRA a rank 1, sin reentrenamiento ni datos de calibracion: se parte de la hipotesis de que la mayor parte del efecto de un LoRA turbo se concentra en una unica direccion por capa. El repositorio incluye variantes para 3 pasos (basada en akhaliq/MOSS-Image-SFT-4-steps v1.0), 4 pasos (misma fuente, v2.0), 8 pasos (lodestones/MOSS-Image-SFT-8-steps-dmd) y cuatro checkpoints de lvladikov/MOSS-SFT-Distill-4step-LoRA (15k, 30k, 39k y un cuarto checkpoint parcialmente listado).

Es relevante porque reduce drasticamente el peso en disco y el tiempo de carga de los adaptadores turbo en flujos de trabajo con ComfyUI, manteniendo compatibilidad con las claves de estilo Kohya (`lora_down`, `lora_up`, `alpha`). El repo completo ocupa 1,8 GB, pero los ficheros individuales recomendados rondan los 4,7-9,4 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rank 1 y rank 4) sobre el modelo base de difusion OpenMOSS-Team/MOSS-Image-SFT; truncacion por SVD de LoRAs turbo originales |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros separados para cada uno) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con claves estilo Kohya (`lora_down` / `lora_up` / `alpha`) |

## Arquitectura y entrenamiento

No se trata de un modelo generativo completo, sino de adaptadores LoRA que se aplican sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT. Los LoRA originales (turbo, destilados para 3, 4 u 8 pasos) se truncan capa por capa mediante una SVD simple a rank 1 o rank 4. No hay reentrenamiento ni datos de calibracion: los pesos resultantes son directamente una reduccion algebraica de los originales.

El autor justifica la truncacion a rank 1 afirmando que casi todo el efecto de un LoRA turbo reside en una unica direccion por capa, mientras que los 127 rangos restantes (en el caso de un LoRA de rank 128) apenas contribuyen. El resultado son ficheros de 9,4 MB en fp32 o 4,7 MB en bf16 para rank 1, frente a los 1,2 GB (o 595 MB en el caso de lvladikov, rank 64) de los originales. Los ficheros fp32 se derivan directamente de los LoRA fp32 originales; los bf16 son copias convertidas, con una diferencia de aproximadamente 0,3% en el caso de 4 pasos rank 1, que no se aprecia visualmente.

## Capacidades

- Generacion de imagenes text-to-image en modo few-step (3, 4 u 8 pasos de denoising) cuando se combina con el modelo base MOSS-Image-SFT.
- Aceleracion de la inferencia al reducir el numero de pasos necesarios, manteniendo imagenes casi identicas a las de los LoRA turbo originales.
- Compatibilidad con ComfyUI mediante sus cargadores de LoRA estandar (claves Kohya `lora_down` / `lora_up` / `alpha`).
- Variantes por numero de pasos: 3 pasos (v1.0), 4 pasos (v2.0), 8 pasos (dmd) y cuatro checkpoints de lvladikov (15k, 30k, 39k y un cuarto parcialmente listado).
- Variantes por rango: rank 1 (recomendado) y rank 4 (cuatro veces mayor, conserva algo mas de detalle en pruebas de una sola imagen).
- Variantes por precision: fp32 y bf16.
- No se documentan capacidades de vision, audio, tool calling, agentes ni multilingues: es un adaptador puramente de generacion de imagen.

## Casos de uso

- Flujos de trabajo en ComfyUI con recursos limitados: los ficheros de 4,7-9,4 MB permiten cargar rapidamente adaptadores turbo sin ocupar espacio en disco ni VRAM adicional significativa, ideales para entornos con muchos LoRA encadenados.
- Generacion rapida de imagenes en produccion: usar la variante de 3 o 4 pasos reduce el coste computacional por imagen frente a un muestreo completo, manteniendo calidad casi identica al LoRA turbo original.
- Prototipado e iteracion rapida: al ocupar menos de 10 MB, es viable versionar y distribuir los adaptadores en repositorios, contenedores o pipelines de CI sin penalizacion de tamano.
- Despliegue en entornos con ancho de banda limitado o edge: el peso minimo del adaptador facilita incluirlo en imagenes Docker o distribuciones empaquetadas junto al modelo base.
- Comparacion de checkpoints de destilacion: las variantes de lvladikov (15k, 30k, 39k) permiten evaluar distintos puntos de entrenamiento con un coste de almacenamiento minimo.
- Integracion en servicios de generacion de imagenes bajo demanda: combinado con el modelo base MOSS-Image-SFT, un backend puede servir peticiones text-to-image en pocos pasos con un adaptador ligero intercambiable.
- Investigacion sobre compresion de LoRA: el repositorio sirve como referencia empirica de que la truncacion SVD a rank 1 preserva la mayor parte del efecto de un LoRA turbo, util para estudiar tecnicas de compresion de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comparaciones cualitativas: "imagenes casi identicas a las originales" y que en una prueba de una sola imagen con 8 pasos, rank 4 conservo algo mas de detalle que rank 1. No hay metricas cuantitativas (FID, CLIP score, SSIM, etc.) en la model card.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada; depende del modelo base MOSS-Image-SFT, no del adaptador LoRA, que anade una sobrecarga minima (4,7-9,4 MB en rank 1).
- GPU recomendadas: no disponible; al ser un adaptador sobre un modelo de difusion, los requisitos vienen determinados por el modelo base.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: ComfyUI (cargadores de LoRA estandar, claves Kohya). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusion.
- Latencia y throughput: no disponible; el beneficio principal es la reduccion del numero de pasos (3, 4 u 8) frente a un muestreo completo, pero no se aportan cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PotatoForge/moss-image-sft-mini-turbo-loras | LoRA truncado (rank 1/4) | 4,7-37,2 MB por fichero | 3, 4, 8 | Apache 2.0 | Hugging Face y Civitai |
| akhaliq/MOSS-Image-SFT-4-steps | LoRA turbo original | No disponible (original del que derivan las minis de 3 y 4 pasos) | 3 y 4 | No disponible | Hugging Face |
| lodestones/MOSS-Image-SFT-8-steps-dmd | LoRA turbo original | No disponible (origen de la mini de 8 pasos) | 8 | No disponible | Hugging Face |
| lvladikov/MOSS-SFT-Distill-4step-LoRA | LoRA turbo original (rank 64) | 595 MB | 4 | No disponible | Hugging Face |

La ventaja principal de esta coleccion frente a los originales es el tamano (hasta 130x menor en el caso de 1,2 GB a 9 MB) con calidad visual casi identica segun el autor. No se dispone de datos de benchmarks objetivos para comparar rendimiento numerico.

## Limitaciones y advertencias

- La truncacion a rank 1 es una aproximacion: el autor reconoce que rank 4 conserva algo mas de detalle en pruebas, por lo que en casos exigentes puede ser preferible rank 4 (37,2 MB en fp32).
- La calidad final depende del modelo base OpenMOSS-Team/MOSS-Image-SFT y de su combinacion con el adaptador; no se documentan resultados fuera de ComfyUI.
- Los ficheros bf16 son copias convertidas de los fp32; aunque la diferencia reportada es de ~0,3% en 4 pasos rank 1, no se detallan diferencias para el resto de variantes.
- La mini de 8 pasos se construyo a partir de `lora.safetensors` (no de `lora_latest.safetensors`, que su autor recomienda a fuerza 0,7); debe usarse a fuerza 1.0.
- No hay informacion sobre sesgos, alucinacion visual, idiomas soportados ni limitaciones de contenido del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 cubre los adaptadores, pero el uso comercial del modelo base MOSS-Image-SFT debe verificarse por separado.
- El repositorio tiene 0 descargas y 46 likes en el momento de la consulta; es un proyecto reciente (creado en diciembre de 2026) sin validacion comunitaria extensa.
- No se proporcionan metricas objetivas de calidad ni comparativas cuantitativas frente a los LoRA originales.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/moss-image-sft-mini-turbo-loras
- Civitai: https://civitai.com/models/3077665
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA original 3/4 pasos (v1.0 y v2.0): https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- LoRA original 8 pasos (dmd): https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- LoRA original 4 pasos (lvladikov): https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
