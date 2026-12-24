# PotatoForge/moss-image-sft-mini-turbo-loras

## Resumen

MOSS-Image-SFT Mini Turbo LoRAs es una colección de adaptadores LoRA de muy baja dimensión (rango 1, y opcionalmente rango 4) publicada por PotatoForge el 8 de diciembre de 2026. El objetivo es acelerar la inferencia de texto a imagen sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT: los adaptadores «turbo» originales permiten generar imágenes en 3, 4 u 8 pasos de difusión, pero pesan alrededor de 1,2 GB; esta colección los comprime hasta unos 9 MB en fp32 (4,7 MB en bf16), reduciendo el peso en un factor aproximado de 130.

La técnica es un truncado SVD directo: cada capa LoRA del adaptador original se corta a rango 1. El autor sostiene que prácticamente todo el efecto del LoRA turbo reside en una única dirección por capa y que los demás rangos son residuales, por lo que las imágenes resultantes son casi idénticas a las originales sin reentrenamiento ni datos de calibración. La colección incluye variantes derivadas de tres fuentes distintas (akhaliq/MOSS-Image-SFT-4-steps v1.0 y v2.0, lodestones/MOSS-Image-SFT-8-steps-dmd y kefallrain/moss-sft-turbo-v1), así como cuatro checkpoints de lvladikov/MOSS-SFT-Distill-4step-LoRA.

Es relevante ahora porque permite incorporar generación rápida con pocos pasos en flujos de ComfyUI con un consumo de disco y memoria despreciable, al contrario que los LoRA turbo de rango alto, y por tanto facilita la distribución empaquetada y el despliegue en entornos con poco espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (LaRA sobre el modelo de difusión MOSS-Image-SFT) |
| Parametros totales | No aplica; es un adaptador LoRA de rango 1 o 4 |
| Parametros activos | No aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 |
| Idiomas soportados | no disponible (modelo text-to-image independiente del idioma de la interfaz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (claves de estilo Kohya: `lora_down`, `lora_up`, `alpha`) |

Tabla de variantes disponibles:

| Pasos | Rango | fp32 | bf16 | Origen |
| ---: | ---: | ---: | ---: | --- |
| 3 | 1 | 9,4 MB | 4,7 MB | akhaliq/MOSS-Image-SFT-4-steps v1.0 |
| 4 | 1 | 9,4 MB | 4,7 MB | akhaliq/MOSS-Image-SFT-4-steps v2.0 |
| 8 | 1 | 9,4 MB | 4,7 MB | lodestones/MOSS-Image-SFT-8-steps-dmd (`lora.safetensors`) |
| 3 | 4 | 37,2 MB | 18,7 MB | akhaliq/MOSS-Image-SFT-4-steps v1.0 |
| 4 | 4 | 37,2 MB | 18,7 MB | akhaliq/MOSS-Image-SFT-4-steps v2.0 |
| 8 | 4 | 37,2 MB | 18,7 MB | lodestones/MOSS-Image-SFT-8-steps-dmd (`lora.safetensors`) |
| 8 | 4 | no disponible | no disponible | kefallrain/moss-sft-turbo-v1 (solo rango 4) |
| 4 (lvladikov, checkpoints 15k/30k/39k y otro adicional) | 1 y 4 | 9,4 MB / 37,2 MB | 4,7 MB / 18,7 MB | lvladikov/MOSS-SFT-Distill-4step-LoRA |

El repositorio completo ocupa 1,8 GB, aunque los archivos individuales son de 9,4 MB (rango 1, fp32), 4,7 MB (rango 1, bf16), 37,2 MB (rango 4, fp32) y 18,7 MB (rango 4, bf16).

## Arquitectura y entrenamiento

Los archivos son adaptadores LoRA aplicados al modelo de difusión OpenMOSS-Team/MOSS-Image-SFT, que no se describe en la información disponible. La transformación realizada por PotatoForge no implica entrenamiento: cada matriz LoRA del adaptador turbo original se descompone mediante SVD y se conservan únicamente los componentes de mayor rango, quedando en rango 1 (o rango 4 cuando se indica). El autor justifica la decisión afirmando que casi todo el efecto de un LoRA turbo se concentra en una dirección por capa y que los 127 rangos restantes tienen una influencia mínima.

Los ficheros fp32 se generan directamente a partir de los LoRA fp32 originales; los bf16 son copias de los anteriores. El autor informa de que, en el caso de 4 pasos y rango 1, la diferencia entre fp32 y bf16 es de aproximadamente un 0,3 %, sin efecto visible en las imágenes. Para el adaptador de 8 pasos se utilizó `lora.safetensors` del repositorio de origen (no `lora_latest.safetensors`, que su autor recomienda usar a fuerza 0,7), por lo que la versión Mini funciona a fuerza 1,0. Los LoRA de lvladikov originales pesan 595 MB y tienen rango 64; las versiones Mini conservan rango 1 o 4.

## Capacidades

- Generación de imágenes a partir de texto en pocos pasos (3, 4 u 8 pasos de difusión según la variante).
- Compatible con las interfaces de carga de LoRA de ComfyUI, dado el formato de claves Kohya.
- Compatible con el modelo base OpenMOSS-Team/MOSS-Image-SFT; no es un modelo autónomo y requiere ese checkpoint para funcionar.
- Sustitución directa de los LoRA turbo de rango alto por equivalentes de muy poco peso con una calidad visual declarada como casi idéntica por el autor.
- Opción de rango 4 para conservar algo más de detalle a cambio de cuatro veces más tamaño.
- No se documentan capacidades de tool calling, agentes, lenguajes naturales, visión ni audio; es un adaptador exclusivamente de generación de imagen.
- No se han documentado modos especiales como etiquetas think, razonamiento o control condicional por imagen.

## Casos de uso

- Despliegue de un flujo ComfyUI en un contenedor o servicio con imagen mínima: al cambiar los 1,2 GB del LoRA turbo por los 9 MB del Mini rango 1, la imagen de contenedor puede empaquetarse en una capa mucho más pequeña y el tiempo de descarga se reduce drásticamente.
- Generación rápida de vistas previas en una aplicación web interactiva: con 3 o 4 pasos de difusión y un LoRA de 9,4 MB, la latencia se reduce al mínimo permitido por el modelo base, adecuado para sugerencias o miniaturas que el usuario ve antes de generar la imagen final.
- Integración en pipelines de CI o pruebas de UI: el peso mínimo de los adaptadores permite versionarlos y distribuirlos en repositorios sin superar los límites habituales de tamaño de artefactos, usando la variante bf16 (4,7 MB).
- Edición de prototipos en sistemas con almacenamiento limitado: en Raspberry Pi, NAS o contenedores edge con poco disco, el adaptador de rango 1 cabe en cualquier imagen y mantiene el comportamiento del LoRA turbo original.
- Comparación de pipelines de destilación de pasos: al disponer de versiones Mini de los adaptadores de akhaliq (3 y 4 pasos), lodestones (8 pasos DMD), kefallrain (8 pasos) y lvladikov (4 pasos), un equipo puede evaluar la calidad de cada destilación con mucho menos coste de almacenamiento y más rápido de versionar.
- Investigación en técnicas de compresión de LoRA: los archivos permiten reproducir o comparar la estrategia de truncado SVD a rango 1 frente a los originales con rango 64 (ldavidkov) o rango 128.
- Distribución ligera mediante Civitai o repositorios comunitarios: el autor publica además el modelo en Civitai con los mismos archivos, lo que constituye una forma práctica de compartir una versión acelerada del modelo base sin subir cientos de megas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta una comparación cualitativa con imágenes de ejemplo y la afirmación de una diferencia numérica del 0,3 % entre fp32 y bf16 en el adaptador de 4 pasos rango 1, sin métricas de FID, CLIP, preferencia humana ni comparativas estandarizadas frente a los LoRA originales.

## Requisitos de hardware

- VRAM: no disponible para el adaptador por separado; el consumo real vendrá determinado por el modelo base OpenMOSS-Team/MOSS-Image-SFT, cuyos requisitos no se indican en la información disponible.
- Los LoRA ocupan entre 4,7 MB y 37,2 MB, por lo que su impacto en memoria es despreciable frente al modelo base.
- GPU recomendadas: no disponibles. El autor no especifica GPUs compatibles ni VRAM mínima.
- La reducción de pasos (3, 4 u 8 en lugar del número de pasos completo del modelo base) disminuye el tiempo de inferencia de forma significativa, pero no se aportan cifras de latencia ni de throughput.
- Opciones de despliegue: ComfyUI con sus nodos de carga de LoRA, por las claves Kohya incluidas. No se documentan integraciones con otras herramientas (Diffusers, A1111, Forge, etc.).
- El repositorio total ocupa 1,8 GB porque contiene todas las variantes y checkpoints; cualquier uso individual solo necesita descargar uno de los ficheros de 9,4 MB o 37,2 MB.

## Comparativa con modelos similares

| Modelo | Tipo | Rango | Tamaño | Pasos | Licencia | Comentarios |
|---|---|---:|---:|---:|---|---|
| PotatoForge/moss-image-sft-mini-turbo-loras | LoRA sobre MOSS-Image-SFT | 1 o 4 | 4,7–37,2 MB | 3/4/8 | Apache 2.0 | Varias fuentes, fp32 y bf16 |
| akhaliq/MOSS-Image-SFT-4-steps | LoRA turbo sobre MOSS-Image-SFT | no disponible | ≈1,2 GB | 4 | no disponible en esta información | Versiones v1.0 y v2.0 |
| lodestones/MOSS-Image-SFT-8-steps-dmd | LoRA DMD sobre MOSS-Image-SFT | no disponible | no disponible | 8 | no disponible en esta información | `lora_latest.safetensors` recomendado a fuerza 0,7 |
| kefallrain/moss-sft-turbo-v1 | LoRA turbo sobre MOSS-Image-SFT | 4 | no disponible | 8 | no disponible en esta información | Solo rango 4 |
| lvladikov/MOSS-SFT-Distill-4step-LoRA | LoRA destilado sobre MOSS-Image-SFT | 64 | 595 MB | 4 | no disponible en esta información | Cuatro checkpoints (15k/30k/39k y otro) |

La ventaja concreta de la colección Mini es el tamaño (hasta 130 veces menor que los LoRA turbo originales de ≈1,2 GB), a cambio de un truncado de rango que, según el autor, no cambia significativamente la calidad visual.

## Limitaciones y advertencias

- La principal limitación es que no es un modelo autónomo: requiere el checkpoint OpenMOSS-Team/MOSS-Image-SFT y no funciona por sí solo.
- El truncado a rango 1 elimina mucha información de cada capa. El autor confirma que «casi todo» el efecto del LoRA está en una dirección, pero no aporta métricas objetivas de calidad; conviene validar visualmente en la aplicación concreta antes de producción. La versión de rango 4 debería usarse si se quieren conservar más detalles.
- La variante de 8 pasos se basa en `lora.safetensors` (no en `lora_latest.safetensors`), por lo que debe aplicarse a fuerza 1,0 y no a 0,7; usar la otra fuerza cambiaría el comportamiento esperado.
- Los LoRA de lvladikov no proceden del mismo adaptador que akhaliq ni lodestones; los resultados entre fuentes no son intercambiables y conviene etiquetarlos claramente en producción.
- La licencia Apache 2.0 del adaptador no cubre automáticamente el modelo base ni los adaptadores originales de terceros; antes de uso comercial hay que revisar la licencia de OpenMOSS-Team/MOSS-Image-SFT y de cada LoRA de origen.
- No se documentan idiomas soportados ni comportamiento multilingüe de los prompts; la calidad en textos en castellano no está evaluada.
- La información tampoco indica resultados de sesgo, riesgo de alucinación visual ni limitaciones de contexto, por lo que esas evaluaciones quedan pendientes para el usuario final.
- El espacio de nombres PotatoForge y su escasa antigüedad (creado en diciembre de 2026) implican que el modelo tiene poca trayectoria; a la fecha de esta ficha se registran 0 descargas y 50 likes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PotatoForge/moss-image-sft-mini-turbo-loras
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Adaptador 4 pasos v1.0 y v2.0 (akhaliq): https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- Adaptador 8 pasos DMD (lodestones): https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- Adaptador 8 pasos turbo (kefallrain): https://huggingface.co/kefallrain/moss-sft-turbo-v1
- Adaptador 4 pasos destilado (lvladikov): https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
- Versión en Civitai: https://civitai.com/models/3077665
- Descargas directas rango 1 fp32 (3 pasos): https://huggingface.co/PotatoForge/moss-image-sft-mini-turbo-loras/resolve/main/moss_image_sft_3step_v1.0_rank1.safetensors?download=true
- Descargas directas rango 1 bf16 (3 pasos): https://huggingface.co/PotatoForge/moss-image-sft-mini-turbo-loras/resolve/main/moss_image_sft_3step_v1.0_rank1_bf16.safetensors?download=true
- Descargas directas rango 4 fp32 (8 pasos): https://huggingface.co/PotatoForge/moss-image-sft-mini-turbo-loras/resolve/main/rank4/moss_image_sft_8step_dmd_rank4.safetensors?download=true
