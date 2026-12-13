# uaxen-com/stable_diffusion_1.5_models_qnn2.28_min

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una coleccion de pesos de Stable Diffusion 1.5 convertidos al formato QNN 2.28 (Qualcomm Neural Network) en su variante "min". El autor, uaxen-com, ha tomado diez checkpoints comunitarios de la familia SD 1.5 —principalmente modelos orientados a fotorrealismo publicados en Civitai— y los ha reempaquetado para su ejecucion en hardware con aceleracion NPU de Qualcomm.

El objetivo es permitir la inferencia de text-to-image en dispositivos moviles y plataformas embebidas con SoC Snapdragon, donde el runtime QNN puede aprovechar el motor Hexagon. Los pesos originales en safetensors se obtuvieron de fuentes publicas de Civitai (Realistic Vision, Unstable Illusion, RealFeel, 36Frames, Realspice, Fresh Photo, Analog Madness, entre otros) y se convirtieron siguiendo una guia publica y un script del propio autor.

Es relevante para desarrolladores que quieran desplegar generacion de imagenes en Android o en dispositivos con NPU Qualcomm sin partir de cero. El repositorio ocupa 13,5 GB y agrupa los diez modelos convertidos, no un unico checkpoint. No hay informacion sobre licencia, idiomas ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP), convertida a QNN 2.28 |
| Parametros totales | no disponible (depende del checkpoint; SD 1.5 base ronda 860M en UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; SD 1.5 usa CLIP con limite de 77 tokens) |
| Tipos de cuantizacion | variante "min" de QNN 2.28; no se detalla el esquema exacto |
| Idiomas soportados | no disponible (el text encoder CLIP es predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | QNN 2.28 (modelos convertidos); los originales eran safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Stable Diffusion 1.5: un UNet de difusion latente con text encoder CLIP y un VAE para codificar y decodificar imagenes. Cada checkpoint del repositorio es un fine-tune comunitario de esa base, orientado a distintos estilos fotorrealistas (retrato, fotografia analogica, escenas cotidianas, fotogramas de video). No hay informacion sobre los datos de entrenamiento de cada fine-tune ni sobre el proceso de RLHF o DPO, ya que estos modelos se distribuyeron originalmente en Civitai sin detallar sus pipelines.

La innovacion tecnica del repositorio es la conversion a QNN 2.28 en variante "min", que reduce el grafo y los pesos para que el runtime de Qualcomm pueda ejecutarlos en NPU. El autor documenta el procedimiento en una guia publica y en el script sd15conv de su repositorio de GitHub. No se especifica el numero de pasos de difusion, el scheduler ni el nivel de cuantizacion exacto aplicado durante la conversion.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con los diez checkpoints incluidos.
- Estilos fotorrealistas especializados: retrato realista, fotografia analogica, escenas cotidianas, fotogramas cinematograficos.
- Ejecucion en NPU Qualcomm mediante el runtime QNN 2.28.
- Compatibilidad con el ecosistema SD 1.5: prompts negativos, LoRAs y schedulers propios de la familia (sujeto a la implementacion del runtime).
- No incluye capacidades de vision, audio, tool calling ni agentes; es exclusivamente generacion de imagenes.
- Capacidad multilingue limitada por el text encoder CLIP original (predominantemente ingles).

## Casos de uso

- Generacion de imagenes en dispositivos Android con Snapdragon: el formato QNN permite ejecutar la difusion en la NPU Hexagon, reduciendo el consumo energetico frente a la GPU.
- Prototipado de apps de fotografia creativa: se puede integrar uno de los checkpoints fotorrealistas para generar retratos o escenas realistas en una app movil.
- Pruebas de conversion y benchmarking de QNN: util para desarrolladores que quieran comparar el rendimiento de distintos fine-tunes de SD 1.5 sobre la misma NPU.
- Generacion de material visual para entornos con conectividad limitada: al ejecutarse en local, no requiere llamadas a servicios en la nube.
- Investigacion en eficiencia de difusion en edge: los diez checkpoints permiten evaluar como varia la latencia y la calidad segun el fine-tune sobre el mismo hardware.
- Creacion de contenido para videojuegos o previsualizacion de assets: los modelos orientados a fotogramas (36Frames) y escenas realistas sirven para generar referencias visuales rapidas.
- Demostraciones educativas de difusion latente en hardware movil, usando el script de conversion como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: el repositorio esta pensado para NPU Qualcomm con soporte QNN 2.28; no se indica memoria requerida. El tamano del repo (13,5 GB) incluye los diez modelos, no un unico checkpoint.
- GPU recomendadas: no aplica directamente; el formato QNN esta orientado a Hexagon NPU en SoC Snapdragon. Para ejecutar los safetensors originales haria falta una GPU convencional (por ejemplo, RTX 3060 o superior para SD 1.5 en fp16).
- Cabe en GPU consumer: los pesos originales de SD 1.5 en fp16 caben en GPUs con 6-8 GB de VRAM; la version QNN no esta pensada para GPU de escritorio.
- Opciones de despliegue: runtime QNN de Qualcomm; el autor referencia el script sd15conv para la conversion. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (SD 1.5 QNN) | ~860M (UNet SD 1.5) | 77 tokens CLIP | QNN 2.28 | no disponible | Hugging Face |
| Stable Diffusion 1.5 original | ~860M (UNet) | 77 tokens CLIP | safetensors | CreativeML OpenRAIL-M | Hugging Face / Stability |
| SDXL | ~2.6B (UNet) | 77 tokens CLIP (doble encoder) | safetensors | CreativeML OpenRAIL++-M | Hugging Face / Stability |
| FLUX.1 schnell | ~12B | 512 tokens T5 | safetensors | Apache 2.0 | Hugging Face / Black Forest Labs |

La comparativa es orientativa: los tres alternativos son modelos base, mientras que este repositorio agrupa fine-tunes comunitarios de SD 1.5 en formato QNN. No hay datos de rendimiento para comparar calidad de forma objetiva.

## Limitaciones y advertencias

- No se especifica licencia: los checkpoints originales provienen de Civitai y cada uno puede tener su propia licencia; es imprescindible revisar los terminos de cada modelo de origen antes de uso comercial.
- El formato QNN 2.28 esta atado al runtime de Qualcomm; no es portable a GPU de escritorio ni a otros aceleradores sin reconversion.
- La variante "min" puede implicar recortes en precision o en el grafo que afecten a la calidad de las imagenes; no se documenta el impacto.
- El text encoder CLIP de SD 1.5 esta limitado a 77 tokens y funciona mejor en ingles; los prompts en castellano pueden degradar la calidad.
- Riesgo de sesgos y alucinaciones visuales inherente a los fine-tunes fotorrealistas comunitarios, sin documentacion de mitigacion.
- SD 1.5 tiene dificultades conocidas con manos, texto en imagen y composiciones complejas; los fine-tunes no eliminan esas limitaciones.
- No hay benchmarks ni evaluaciones de calidad publicadas para estos checkpoints convertidos.
- El repositorio agrupa diez modelos; conviene verificar cual se descarga y su tamano individual antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/uaxen-com/stable_diffusion_1.5_models_qnn2.28_min
- Arbol de archivos: https://huggingface.co/uaxen-com/stable_diffusion_1.5_models_qnn2.28_min/tree/main
- Guia de conversion: https://ld-guide.chino.icu/conversion/sd15
- Script de conversion: https://github.com/uaxen/sd15conv
- Realistic Vision V6.0: https://civitai.com/models/4201/realistic-vision-v60-b1?modelVersionId=245598
- Realistic Vision V5.1 Hyper: https://civitai.com/models/4201/realistic-vision-v60-b1?modelVersionId=501240
- UnStable Illusion Pro: https://civitai.com/models/147687/unstable-illusion-pro
- UnStable Illusion Hyper: https://civitai.com/models/1339663/unstable-illusion-hyper
- RealFeel Ordinary Day V1.0: https://civitai.com/models/2296633/realfeel-ordinary-day?modelVersionId=2584321
- RealFeel Extraordinary V1.0: https://civitai.com/models/2483205/realfeel-extraordinary
- 36Frames V5.0: https://civitai.com/models/319576/36-frames
- Realspice V4.0: https://civitai.com/models/158734/realspice
- Fresh Photo eddiemauro-mix V2.5: https://civitai.com/models/63149/fresh-photo-realism-eddiemauro-mix
- Analog Madness V7.0: https://civitai.com/models/8030/analog-madness-realistic-model
