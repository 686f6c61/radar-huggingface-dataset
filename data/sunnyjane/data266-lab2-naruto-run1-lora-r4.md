# sunnyJane/data266-lab2-naruto-run1-lora-r4

## Resumen

`sunnyJane/data266-lab2-naruto-run1-lora-r4` es un adaptador LoRA de rango 4 entrenado sobre Stable Diffusion 1.5 para generar imagenes con el estilo visual de la serie Naruto. Lo publica el usuario sunnyJane como parte del curso DATA 266 (Lab 2) y se distribuye a traves de la libreria `diffusers`. No es un modelo de lenguaje: es un adaptador de difusion texto-a-imagen, por lo que su evaluacion se centra en fidelidad estilistica y adherencia al prompt, no en razonamiento ni codigo.

El adaptador se entrena sobre el dataset `lambdalabs/naruto-blip-captions` (1.098 imagenes de entrenamiento a 512x512, split 90/10 con semilla 266) durante 2.000 pasos con batch 4, LR 1e-4, scheduler coseno, fp16 y Adam de 8 bits. El resultado es un adaptador de solo 797.184 parametros entrenables que consume 1,017 GPU-horas en una Tesla T4 con un pico de 4,35 GB de VRAM.

Su relevancia es acotada y experimental: el propio autor lo describe como la "run pequena" de comparacion frente a una run 2 de rango 32 que seria el modelo final. Mueve la salida hacia el estilo Naruto (KID 0,059 frente a 0,117 del modelo base) a costa de perder adherencia al prompt (CLIP score 30,56 frente a 31,99). Es util como referencia docente de entrenamiento LoRA de bajo rango, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | 797.184 parametros entrenables en el adaptador; el modelo base SD 1.5 no se incluye en el repo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion texto-a-imagen; sin ventana de contexto de tokens) |
| Tipos de cuantizacion | no disponible en la model card; el entrenamiento uso fp16 y Adam de 8 bits |
| Idiomas soportados | no disponibles (los prompts de entrenamiento derivan de captions BLIP, presumiblemente en ingles) |
| Licencia | CreativeML OpenRAIL-M (heredada de SD 1.5), con restricciones de uso adicionales del autor |
| Formato de pesos | pesos de adaptador para `diffusers` (repo de 0,0 GB); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 inyectado en el modelo base Stable Diffusion 1.5, un diffusion model latente con UNet, VAE y text encoder CLIP. El entrenamiento se realizo sobre `lambdalabs/naruto-blip-captions` con split 90/10 y semilla 266 (1.098 imagenes de entrenamiento a 512x512), 2.000 pasos, batch 4, learning rate 1e-4, scheduler coseno, precision fp16 y optimizador Adam de 8 bits. El coste total fue de 1,017 GPU-horas en una Tesla T4 con un pico de 4,35 GB de VRAM.

No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un fine-tuning supervisado clasico sobre pares imagen-caption. La innovacion tecnica es minima por diseno: se trata de un ejercicio de bajo rango (r=4) pensado como baseline de comparacion frente a la run de rango 32. Las captions de entrenamiento son cortas y genericas, y la mayoria de las imagenes son retratos en primer plano, lo que condiciona el sesgo compositivo del adaptador.

## Capacidades

- Generacion de imagenes texto-a-imagen en el estilo visual de Naruto, partiendo de un prompt de texto.
- Transferencia de estilo sobre el modelo base SD 1.5: desplaza la distribucion de salida hacia la estetica del dataset de entrenamiento.
- Composicion de retratos y primeros planos de personajes, que es el tipo de imagen dominante en el dataset.
- Integracion con el ecosistema `diffusers` como adaptador cargable junto al modelo base.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues documentadas; los prompts de entrenamiento son captions BLIP, presumiblemente en ingles.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Docencia y experimentacion con LoRA: sirve como baseline de rango 4 para comparar frente a adaptadores de mayor rango en ejercicios de fine-tuning de difusion, con metricas KID, CLIP y LPIPS ya reportadas.
- Generacion de arte conceptual de fan: producir ilustraciones de personajes con estetica Naruto para prototipos creativos no comerciales, aceptando la perdida de adherencia al prompt.
- Estudio de transferencia de estilo: analizar como un adaptador de solo 797.184 parametros desplaza la distribucion de salida de SD 1.5 (KID 0,059 frente a 0,117 del base) y como afecta a la fidelidad del prompt.
- Evaluacion de metricas de difusion: usar los valores publicados (KID 0,0591, CLIP 30,56, LPIPS 0,7885 sobre 20 prompts fijos y semillas 0/1) como referencia reproducible en trabajos de evaluacion.
- Pruebas de seguridad de modelos generativos: el autor reporta 1 falso positivo de 40 imagenes inocuas en el safety checker, lo que lo convierte en un caso de estudio sobre tasas de falsos positivos en filtros de contenido.
- Generacion de variaciones de personajes para moodboards: combinado con el modelo base en `diffusers`, permite explorar variaciones estilisticas de retratos con semillas fijas para comparacion controlada.

## Benchmarks y rendimiento

| Metrica | Este adaptador (r=4) | SD 1.5 base |
|---|---|---|
| KID (in-domain vs test) | 0,0591 | 0,117 |
| CLIP score | 30,56 | 31,99 |
| LPIPS diversity | 0,7885 | no disponible |

Evaluacion sobre 20 prompts fijos con semillas 0 y 1. El adaptador mejora la similitud distribucional con el dominio Naruto (KID mas bajo) pero empeora la adherencia al prompt (CLIP score mas bajo). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento tuvo un pico de 4,35 GB en una Tesla T4, por lo que la inferencia con el modelo base SD 1.5 en fp16 deberia caber en GPUs consumer de 8 GB o mas.
- GPU recomendadas: Tesla T4 (usada en entrenamiento), asi como cualquier GPU con al menos 8 GB de VRAM para inferencia con SD 1.5.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060 y superiores con 8 GB o mas, aunque no se documenta una medicion directa.
- Opciones de despliegue: `diffusers` (libreria declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sunnyJane/data266-lab2-naruto-run1-lora-r4 | LoRA r=4 sobre SD 1.5 | 797.184 (adaptador) | no aplica | KID 0,0591; CLIP 30,56 | CreativeML OpenRAIL-M | Hugging Face, 38 descargas |
| Run 2 (r=32) del mismo autor | LoRA r=32 sobre SD 1.5 | no disponible | no aplica | no disponible en esta ficha | no disponible | mencionada como modelo final, sin enlace |
| Stable Diffusion 1.5 base | Diffusion model latente | no disponible | no aplica | KID 0,117; CLIP 31,99 | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos de otros adaptadores LoRA de estilo Naruto comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una run de comparacion, no el modelo final: el autor indica que la run 2 de rango 32 es el modelo definitivo.
- Perdida de adherencia al prompt: CLIP score 30,56 frente a 31,99 del modelo base.
- Captions de entrenamiento cortas y genericas, y dataset dominado por retratos en primer plano, lo que sesga la composicion hacia close-ups.
- Safety checker con falsos positivos: 1 de 40 imagenes inocuas fue bloqueada.
- No apto para representar personas reales, segun el autor.
- Restriccion de uso: solo para uso academico no comercial (curso DATA 266); esta restriccion no otorga ningun permiso de copyright.
- Los personajes de Naruto estan protegidos por copyright de Masashi Kishimoto y Shueisha; no presentar las salidas como arte oficial de Naruto.
- El dataset de entrenamiento (`lambdalabs/naruto-blip-captions`) no declara licencia.
- Riesgo de alucinacion visual y de artefactos propios de SD 1.5, no cuantificado en la model card.
- El repo ocupa 0,0 GB segun Hugging Face, lo que sugiere que los pesos del adaptador podrian no estar subidos o ser de tamano despreciable; conviene verificar la disponibilidad real de los ficheros antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunnyJane/data266-lab2-naruto-run1-lora-r4
- Modelo base Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Libreria diffusers: https://github.com/huggingface/diffusers
