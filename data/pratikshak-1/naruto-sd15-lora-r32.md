# PratikshaK-1/naruto-sd15-lora-r32

## Resumen

Naruto-style LoRA para Stable Diffusion 1.5 (rank 32) es un adaptador LoRA entrenado sobre los bloques de atencion del UNet de SD 1.5, concretamente en las proyecciones q, k, v y out. Lo desarrolla PratikshaK-1 y su objetivo es inyectar el estilo visual de la serie Naruto en el pipeline de generacion texto-a-imagen de SD 1.5 sin reentrenar el modelo base completo. El adaptador es pequeno (6.377.472 parametros entrenables) y se carga sobre un checkpoint SD 1.5 congelado mediante `load_lora_weights` de la libreria diffusers.

El modelo se entrena sobre 859 imagenes limpias del dataset `lambdalabs/naruto-blip-captions`, con un split 90/10 y semilla 266, a resolucion 512 y durante 3000 pasos con batch 4. Es relevante porque demuestra un flujo de fine-tuning ligero y reproducible (una sola Tesla T4, 1,372 GPU-horas, 3,61 GB de pico de memoria) para especializar un modelo generativo en un dominio estilistico concreto, con evaluacion cuantitativa incluida (KID, CLIP score, LPIPS y win rate humano).

La ficha describe un adaptador de investigacion, no un modelo de proposito general: la licencia del dataset no esta declarada y las imagenes proceden de material con copyright, por lo que el uso queda restringido a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion 1.5 (adaptadores en q, k, v, out) |
| Parametros totales | 6.377.472 parametros entrenables (adaptador LoRA); el modelo base SD 1.5 es no disponible en esta informacion |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen); resolucion de entrenamiento 512 px |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea float16) |
| Idiomas soportados | no disponible (prompts en ingles en el ejemplo de uso) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | pesos LoRA compatibles con diffusers (safetensors, presumiblemente; no confirmado en la informacion) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el UNet de Stable Diffusion 1.5, un modelo de difusion latente con arquitectura transformer convolucional. El LoRA de rango 32 modifica exclusivamente las capas de atencion (proyecciones query, key, value y output), dejando congelado el resto del modelo base. El entrenamiento usa 859 imagenes de `lambdalabs/naruto-blip-captions` (split 90/10, semilla 266), a resolucion 512, con learning rate 1e-4, scheduler coseno, 100 pasos de warmup, 3000 pasos y batch de 4. Se ejecuto en una Tesla T4 con 1,372 GPU-horas y un pico de memoria de 3,61 GB.

Las captions del dataset son generadas por BLIP y resultan genericas, lo que limita el seguimiento de prompts fuera de dominio y con multiples personajes. Las imagenes de entrenamiento se filtraron con el safety checker de SD (239 eliminadas) y se realizo una comprobacion de memorizacion por vecino mas cercano con CLIP, sin senales de memorizacion. No se menciona uso de RLHF ni DPO, algo esperable en un adaptador de difusion.

## Capacidades

- Generacion texto-a-imagen con estilo visual de Naruto sobre el modelo base SD 1.5.
- Especializacion estilistica: mejora la fidelidad al dominio de entrenamiento (KID in-domain de 0,0217 frente a 0,1337 del base).
- Composicion con el pipeline estandar de diffusers mediante `load_lora_weights`.
- Compatible con schedulers como DPMSolverMultistepScheduler (30 pasos, CFG 7,5 en la evaluacion).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; los prompts de ejemplo estan en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado de estilo para ilustracion: cargar el LoRA sobre SD 1.5 y generar variaciones de personajes con estetica Naruto para bocetos y exploracion visual, aprovechando el bajo coste de entrenamiento y despliegue.
- Investigacion en fine-tuning eficiente: usar el adaptador como referencia reproducible de un LoRA r32 sobre UNet, con hiperparametros y metricas documentados, para comparar metodologias de adaptacion.
- Generacion de assets para proyectos fan no comerciales: crear imagenes de ambientacion para maquetas, fanzines o demos internas, respetando la restriccion de uso no comercial derivada del dataset.
- Evaluacion de metricas generativas: emplear el par base/LoRA como caso de estudio para medir KID, CLIP score y LPIPS en tareas de especializacion estilistica.
- Experimentos de composicion de LoRAs: combinar este adaptador con otros LoRAs de estilo o personaje sobre SD 1.5 para estudiar interferencias y pesos de mezcla.
- Docencia y talleres: ilustrar el flujo completo de entrenamiento de un LoRA (dataset, split, scheduler, evaluacion) en cursos de difusion, dado el reducido coste en GPU (una T4, 1,372 GPU-horas).
- Pruebas de seguridad y memorizacion: reproducir el chequeo de vecino mas cercano con CLIP para validar que un adaptador no replica imagenes de entrenamiento.

## Benchmarks y rendimiento

Evaluacion con DPMSolverMultistepScheduler, 30 pasos, CFG 7,5, semillas 0 y 1:

| Metrica | Base SD 1.5 | Este modelo |
|---|---|---|
| KID in-domain (menor es mejor) | 0,1337 | 0,0217 |
| CLIP score (20 prompts) | 31,54 | 29,84 |
| LPIPS diversity | 0,808 | 0,749 |
| Win rate humano vs base (estilo) | - | 0,83 |
| Win rate humano vs base (prompt) | - | 0,40 |

El KID se calcula con solo 20 imagenes generadas, por lo que el autor advierte que es ruidoso. El win rate humano de 0,40 en seguimiento de prompt indica una perdida de fidelidad al texto respecto al base, coherente con el CLIP score inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento requirio 3,61 GB de pico en una Tesla T4, por lo que la inferencia en float16 sobre SD 1.5 deberia caber en GPUs consumer con 6-8 GB o mas.
- GPU recomendadas: Tesla T4 (usada en entrenamiento), RTX 3060/4060 o superiores para inferencia; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090; no confirmado por el autor.
- Opciones de despliegue: diffusers con `StableDiffusionPipeline` y `load_lora_weights`; otros runners (ComfyUI, A1111) no estan documentados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naruto-sd15-lora-r32 | 6,38 M (LoRA) | SD 1.5 | 512 px | creativeml-openrail-m | Hugging Face |
| SD 1.5 base | no disponible | - | 512 px | creativeml-openrail-m | Hugging Face |
| Otros LoRAs de estilo Naruto para SD 1.5 | no disponible | SD 1.5 | 512 px | variable | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las captions de entrenamiento son genericas (BLIP), lo que debilita el seguimiento de prompts fuera de dominio y con multiples personajes.
- La licencia del dataset no esta declarada y las imagenes proceden de narutopedia.com (Naruto tiene copyright); uso restringido a investigacion no comercial.
- La licencia creativeml-openrail-m del adaptador impone sus propias condiciones al uso comercial; hay que verificar su compatibilidad con el uso previsto.
- Riesgo de alucinacion visual: el modelo puede generar composiciones incoherentes en prompts alejados del dominio de entrenamiento.
- Perdida de fidelidad al prompt medida (win rate 0,40 y CLIP score inferior al base).
- El KID se calcula con solo 20 imagenes, por lo que la mejora reportada es ruidosa.
- No se documentan capacidades multilingues; los prompts de ejemplo estan en ingles.
- El repositorio figura con 0,0 GB de tamano, lo que puede indicar pesos no subidos o mal reportados; conviene verificar antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/PratikshaK-1/naruto-sd15-lora-r32
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- diffusers: https://github.com/huggingface/diffusers
