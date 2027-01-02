# Pedro21613/PS-IMAGE-2.1

## Resumen

PS-IMAGE-2.1 es un LoRA de tipo UNet para Stable Diffusion XL 1.0 desarrollado por el usuario Pedro21613, publicado en Hugging Face con licencia Apache 2.0. Se trata de la continuacion de PS-IMAGE-2.0 y esta especializado en la generacion de imagenes relacionadas con Brasil: placas de matricula Mercosul (formato LLLNLNN), cultura y ciudades brasilenas, aves autoctonas (arara, tucano, sabia, bem-te-vi, maritaca, calopsita) y retratos fotorrealistas.

El adaptador se entrena sobre el UNet de `stabilityai/stable-diffusion-xl-base-1.0` con rango 16 y alpha 32, e incorpora 54 imagenes curadas procedentes de Wikimedia Commons (CC/PD) y 24 placas Mercosul en 1024 px. Es relevante para desarrolladores que necesiten generar imagenes con elementos visuales brasilenos especificos, como matricula Mercosul, fauna local o escenas culturales, sin tener que reentrenar un modelo completo.

El repositorio ocupa 0,2 GB, no registra descargas ni likes en el momento de la consulta y se publica en formato safetensors compatible con `diffusers` y `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de SDXL 1.0 (r=16, alpha=32) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion) |
| Tipos de cuantizacion | no disponible (adaptador LoRA en safetensors; cuantizacion dependiente del modelo base) |
| Idiomas soportados | no disponible (prompts probablemente en ingles/portugues) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA para `diffusers` + `peft`) |

## Arquitectura y entrenamiento

PS-IMAGE-2.1 es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre el UNet de Stable Diffusion XL 1.0. Se inicializa desde `Pedro21613/PS-IMAGE-2.0` y se entrena durante 400 pasos con acumulacion de gradiente de 4, resolucion 1024x1024 y `min-SNR gamma=5`. El dataset consta de 54 imagenes curadas (fotografias reales de Wikimedia Commons bajo licencia CC/PD, mas 24 placas Mercosul del formato `LLLNLNN` en 1024 px).

El entrenamiento se realizo en una Tesla T4 (Kaggle) en 54,37 minutos, con VAE en float32, pesos maestros del LoRA en float32 y autocast fp16 en el UNet. La loss final en ventana alcanzo 0,08218, frente a 0,11216 en la version 2.0. Entre los ultimos pasos, la loss vario entre 0,05475 y 0,08680 con un LR que decae hasta 3,51e-10 en el paso 400.

## Capacidades

- Generacion de imagenes de placas de coche brasilenas Mercosul, incluyendo formato LLLNLNN (ejemplo: `CRU9B15`).
- Generacion de escenas de cultura y ciudades brasilenas (por ejemplo, Cristo Redentor / Rio de Janeiro).
- Generacion de aves brasilenas: arara, tucano, sabia, bem-te-vi, maritaca y calopsita.
- Retratos fotorrealistas (menciona objetivo de 50mm).
- Comida brasilena (ejemplo: feijoada).
- Compatible con el pipeline `StableDiffusionXLPipeline` de `diffusers` y con `DPMSolverMultistepScheduler` (DPMSolver++ Karras).
- Compatible con `SDXL-Lightning` para generacion en 4-8 pasos (segun la model card).

## Casos de uso

- Generacion de imagenes con placas Mercosul para prototipos, simulaciones o material editorial: el LoRA aprende el formato `LLLNLNN` y la franja azul superior con "BRASIL", util para disenar ejemplos realistas sin fotografiar vehiculos reales.
- Contenido cultural brasileno: ilustraciones de Rio de Janeiro, Cristo Redentor y escenas tipicas para medios, blogs o material divulgativo.
- Material ornitologico: generacion de ilustraciones de aves autoctonas (arara, tucano, sabia, calopsita) para guias, fichas escolares o contenido educativo.
- Retratos fotorrealistas: generacion de retratos con estetica de camara de 50mm para proyectos de personajes o marketing.
- Gastronomia brasilena: generacion de imagenes de platos tipicos como la feijoada para recetarios o cartas de restaurante.
- Integracion en pipelines `diffusers`: el adaptador se carga con `PeftModel.from_pretrained` y `merge_and_unload` sobre el UNet de SDXL, lo que permite servirlo en flujos de generacion por lotes.
- Generacion rapida con `SDXL-Lightning` en 4-8 pasos para entornos con baja latencia o GPU limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (loss final 0,08218 en ventana, 400 pasos, 54,37 min en Tesla T4) y una lista de imagenes de ejemplo generadas con 20 pasos y DPMSolver++ Karras.

## Requisitos de hardware

- VRAM estimada para inferencia: dependiente del modelo base SDXL 1.0; el adaptador LoRA ocupa 0,2 GB en disco y se fusiona en el UNet. Para SDXL en fp16 se necesita aproximadamente el rango tipico de SDXL (no proporcionado en la model card).
- GPU recomendadas: el autor uso Tesla T4 (Kaggle) para entrenamiento; no se especifican GPUs de inferencia.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `diffusers` con `StableDiffusionXLPipeline` + `peft`, `DPMSolverMultistepScheduler` (DPMSolver++ Karras) y `SDXL-Lightning` para 4-8 pasos.
- Latencia y throughput: no disponibles. El entrenamiento de 400 pasos con 54 imagenes se completo en 54,37 min en una Tesla T4.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Contexto / resolucion | Disponibilidad |
|---|---|---|---|---|---|
| PS-IMAGE-2.1 | LoRA UNet | SDXL 1.0 | Apache 2.0 | 1024x1024 | Hugging Face (0 descargas, 0 likes) |
| PS-IMAGE-2.0 | LoRA UNet | SDXL 1.0 | no disponible | 1024x1024 | Hugging Face (referenciado como init) |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo base | SDXL | CreativeML OpenRAIL++-M (segun modelo base) | 1024x1024 | Hugging Face |

La comparativa con otros LoRA de tematica brasilena o de placas Mercosul no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion visual: al ser un LoRA con solo 54 imagenes curadas, puede generar placas con caracteres mal formados o textos incorrectos ("BRASIL" deformado, digitos inexistentes).
- Sesgos conocidos: el dataset se limita a un conjunto pequeno y curado de Wikimedia Commons, por lo que la diversidad geografica, etnica y cultural dentro de Brasil puede ser reducida.
- Capacidad multilingue de prompts no documentada; la model card no especifica idiomas soportados.
- Restricciones de licencia: el LoRA se publica bajo Apache 2.0, pero el uso del modelo base SDXL 1.0 esta sujeto a su propia licencia (CreativeML OpenRAIL++-M), que impone restricciones de uso adicionales; el usuario debe verificar ambas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad ni benchmarks publicados.
- No se documentan pruebas de robustez frente a prompts adversarios, NSFW o contenido sensible.
- No hay informacion sobre cuantizacion del adaptador ni sobre el rendimiento en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Pedro21613/PS-IMAGE-2.1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo previo (init): https://huggingface.co/Pedro21613/PS-IMAGE-2.0 (referenciado en la model card; enlace inferido del identificador)
