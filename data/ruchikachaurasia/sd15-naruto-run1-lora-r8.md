# RuchikaChaurasia/sd15-naruto-run1-lora-r8

## Resumen

sd15-naruto-run1-lora-r8 es un adaptador LoRA de bajo rango (rank 8) entrenado sobre Stable Diffusion 1.5 para reproducir el estilo visual del anime Naruto. Lo desarrolla RuchikaChaurasia y se publica como un adaptador compatible con la libreria diffusers, no como un modelo completo. El problema que resuelve es la personalizacion estilistica de un modelo texto-a-imagen generico sin necesidad de reentrenar los pesos base: el adaptador anade 1.594.368 parametros entrenables sobre las capas de atencion del UNet.

El entrenamiento se realizo sobre el dataset lambdalabs/naruto-blip-captions, con 1099 imagenes tras el filtrado y un 10 % reservado para validacion (semilla 266). Se emplearon 1500 pasos con batch 4, learning rate 0.0001 y precision mixta fp16 en una NVIDIA GeForce RTX 5090, con un coste de 0.096 GPU-horas y un pico de memoria de 2.87 GB. El resultado es un adaptador ligero orientado a investigacion y educacion no comercial.

La relevancia de esta ficha es acotada: se trata de un experimento de bajo coste con 31 descargas y 0 likes en el momento de la consulta, cuyo interes tecnico esta en las metricas de evaluacion reportadas (KID, CLIP score, LPIPS y win rate humano) y en las limitaciones explicitas que documenta el autor, especialmente el sesgo hacia figuras masculinas derivado de las caption BLIP genericas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8, alpha 8) sobre UNet de Stable Diffusion 1.5 (difusion latente, transformer convolucional) |
| Parametros totales | 1.594.368 parametros entrenables en el adaptador; pesos base de SD 1.5 no incluidos |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible (entrenado en fp16; el adaptador se distribuye en el formato propio de diffusers) |
| Idiomas soportados | no disponible |
| Licencia | CreativeML OpenRAIL-M (pesos base); uso del adaptador restringido por el autor a investigacion y educacion no comercial |
| Formato de pesos | safetensors via diffusers (`load_lora_weights`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 8 aplicado exclusivamente a las capas de atencion del UNet de Stable Diffusion 1.5. No modifica el text encoder ni el VAE. El entrenamiento se ejecuto durante 1500 pasos con batch de 4, learning rate 0.0001 y precision mixta fp16, con un consumo total de 0.096 GPU-horas y un pico de 2.87 GB de VRAM en una RTX 5090.

El dataset de entrenamiento es lambdalabs/naruto-blip-captions, con 1099 imagenes tras eliminar 0 corruptas y 0 duplicadas, y un 10 % reservado para validacion con semilla 266. Las caption son generadas por BLIP y son cortas y genericas: una media de 8.9 palabras, sin nombres de personajes, con un fuerte desequilibrio de genero ("man" aparece 692 veces frente a "woman" en 175). Como consecuencia, el adaptador aprende el estilo de dibujo general de Naruto y no personajes concretos, y tiende a generar figuras masculinas. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de imagenes texto-a-imagen en el estilo visual del anime Naruto, condicionada por prompts en lenguaje natural.
- Personalizacion estilistica sobre Stable Diffusion 1.5 sin reentrenar los pesos base, con un coste de almacenamiento minimo (adaptador de 1.59 M de parametros).
- Composicion con otros LoRA o con el modelo base mediante la API de diffusers.
- No soporta tool calling ni function calling (no aplica a modelos de difusion).
- No soporta razonamiento multi-paso ni agentes.
- Capacidades multilingues: no documentadas; las caption de entrenamiento estan en ingles.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Investigacion sobre personalizacion estilistica de modelos de difusion: el adaptador sirve como caso de referencia para estudiar como un LoRA de rango 8 sobre el UNet altera el estilo sin tocar el text encoder, con metricas de evaluacion publicadas (KID, CLIP score, LPIPS).
- Docencia en fine-tuning eficiente: con 0.096 GPU-horas y 2.87 GB de pico de memoria, es un ejemplo replicable de entrenamiento LoRA de bajo coste en una unica GPU consumer.
- Generacion de ilustraciones de estilo anime para prototipos no comerciales: util para maquetas visuales, storyboards o pruebas de concepto donde el estilo importa mas que la identidad de personajes concretos.
- Evaluacion de sesgos en datasets de captioning: el desequilibrio "man"/"woman" y la ausencia de nombres de personajes permiten analizar como las caption BLIP condicionan el genero y la especificidad de las salidas.
- Estudio de interaccion con el safety checker de Stable Diffusion: el autor documenta que el filtro bloqueo 5 de 40 salidas afinadas frente a 0 del modelo base, lo que lo convierte en un caso util para investigar falsos positivos en rostros de anime.
- Composicion con otros adaptadores: al ser un LoRA estandar de diffusers, puede cargarse junto a otros LoRA de estilo o personaje para experimentar con mezclas, siempre en el marco de uso no comercial que impone el autor.

## Benchmarks y rendimiento

Evaluacion reportada por el autor: 20 prompts x 2 semillas, 30 pasos de DPM-Solver, CFG 7.5.

| Metrica | Adaptador LoRA | Modelo base SD 1.5 |
|---|---|---|
| KID x1e3 (menor es mejor) | 57.24 | 118.89 |
| CLIP score (mayor es mejor) | 24.58 | 26.32 |
| LPIPS diversity (mayor es mejor) | 0.811 | 0.783 |
| Win rate humano vs base (estilo) | 0.48 | referencia |
| Win rate humano vs base (prompt) | 0.413 | referencia |

El KID mejora sustancialmente respecto al base (57.24 frente a 118.89), lo que indica mayor similitud distribucional con el dataset de referencia. El CLIP score cae (24.58 frente a 26.32), aunque el autor atribuye parte de la caida a que el safety checker bloqueo 5 de las 40 salidas afinadas generando imagenes negras, lo que subestima la alineacion con el prompt. El win rate humano es inferior a 0.5 en ambas dimensiones (estilo y prompt), es decir, los evaluadores no prefirieron claramente el adaptador frente al base.

## Requisitos de hardware

- VRAM para inferencia: el adaptador en si ocupa pocos megabytes; el requisito real lo marca Stable Diffusion 1.5, aproximadamente 4-6 GB en fp16 y 2-3 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM es suficiente para SD 1.5 en fp16; el entrenamiento del adaptador se realizo en una RTX 5090 con un pico de 2.87 GB.
- Cabe en GPU consumer: si, practicamente cualquier tarjeta moderna (RTX 3060 en adelante, e incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: diffusers con `pipe.load_lora_weights`, Automatic1111, ComfyUI, InvokeAI y otros frontends compatibles con LoRA de SD 1.5.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen enteramente del hardware y del numero de pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sd15-naruto-run1-lora-r8 | 1.59 M (LoRA) | no aplica | KID 57.24; CLIP 24.58 | OpenRAIL-M, uso no comercial por el autor | Hugging Face, 31 descargas |
| Stable Diffusion 1.5 (base) | 860 M (UNet) | no aplica | KID 118.89; CLIP 26.32 | OpenRAIL-M | Ampliamente disponible |
| Otros LoRA de estilo anime sobre SD 1.5 | variable | no aplica | no disponible | variable | multiples en Hugging Face |

No se dispone de datos de benchmarks de otros LoRA de estilo anime comparables en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Sesgo de genero: las caption de entrenamiento contienen "man" 692 veces frente a "woman" en 175, y ninguna incluye nombres de personajes; el adaptador aprende el estilo general y tiende a generar figuras masculinas.
- Especificidad limitada: no reproduce personajes concretos de Naruto, solo el estilo de dibujo, por lo que no debe esperarse fidelidad a personajes reconocibles.
- Falsos positivos del safety checker: el filtro bloqueo 5 de 40 salidas afinadas (frente a 0 del base), en su mayoria rostros de anime mal clasificados como inseguros, generando imagenes negras.
- CLIP score subestimado: la metrica de alineacion con el prompt esta afectada por los bloqueos del safety checker, por lo que no refleja del todo la calidad real del adaptador.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, artefactos y composiciones incoherentes con el prompt.
- Restriccion de licencia: aunque los pesos base estan bajo CreativeML OpenRAIL-M, las imagenes de entrenamiento representan personajes con derechos de autor, y el autor restringe explicitamente el adaptador a investigacion y educacion no comercial.
- Idiomas: no hay informacion sobre soporte multilingue; los prompts de entrenamiento estan en ingles.
- Madurez: 31 descargas y 0 likes indican un experimento temprano sin validacion comunitaria extensa; no se recomienda para produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/RuchikaChaurasia/sd15-naruto-run1-lora-r8
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
