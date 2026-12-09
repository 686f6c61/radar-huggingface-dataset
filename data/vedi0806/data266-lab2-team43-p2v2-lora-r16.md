# vedi0806/data266-lab2-team43-p2v2-lora-r16

## Resumen

`data266-lab2-team43-p2v2-lora-r16` es un adaptador LoRA de rango 16 para el modelo de difusion Stable Diffusion 1.5, desarrollado por el usuario vedi0806 como parte de la practica 2 de la asignatura DATA 266 Lab 2. No se trata de un modelo base autonomo, sino de un conjunto de pesos de bajo rango que se cargan sobre el UNet de SD 1.5 para especializarlo en la generacion de imagenes con un estilo visual concreto, aprendido del dataset `reach-vb/pokemon-blip-captions`.

El adaptador entrena unicamente las proyecciones de atencion del UNet (`to_k`, `to_q`, `to_v`, `to_out.0`), con un total de 3.188.736 parametros entrenables. El entrenamiento se realizo sobre 740 imagenes de entrenamiento (de un total de 822 tras eliminar 11 casi duplicados), a resolucion 512x512, durante 1500 pasos con batch 4, optimizador AdamW, learning rate 1e-4 con decaimiento coseno, ponderacion min-SNR con gamma 5.0 y un 10% de caption dropout. La huella de memoria pico fue de 9,53 GB y el tiempo total de 32,2 minutos en una Tesla T4.

Es relevante ahora como ejemplo de adaptacion eficiente de modelos de difusion con recursos limitados: demuestra que es posible ajustar un estilo visual con una sola GPU de consumo y menos de una GPU-hora, aunque los resultados cuantitativos muestran que la mejora de estilo no es concluyente y que la alineacion con el prompt empeora respecto al modelo base. Su licencia es exclusivamente de investigacion y docencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de Stable Diffusion 1.5 (difusion latente) |
| Parametros totales | 3.188.736 parametros entrenables (adaptador); el modelo base SD 1.5 no se incluye en el repo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no usa contexto de texto largo) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en el formato nativo de diffusers; el modelo base admite fp16 y cuantizaciones de la comunidad) |
| Idiomas soportados | no disponibles (los prompts se procesan con el text encoder CLIP de SD 1.5, orientado a ingles) |
| Licencia | research-only (uso exclusivo de investigacion y docencia no comercial; el dataset de origen es CC-BY-NC-SA-4.0) |
| Formato de pesos | safetensors dentro del formato diffusers (carga via `load_lora_weights`) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema estandar de LoRA aplicado a un modelo de difusion latente: se congelan los pesos del UNet de Stable Diffusion 1.5 y se insertan matrices de descomposicion de bajo rango (rank 16, alpha 16) en las proyecciones de atencion `to_k`, `to_q`, `to_v` y `to_out.0`. El text encoder y el VAE no se modifican. Esto limita el entrenamiento a 3,19 millones de parametros y permite cargar el adaptador sobre cualquier instancia del modelo base.

El entrenamiento uso el dataset `reach-vb/pokemon-blip-captions`, con 822 imagenes tras eliminar 11 casi duplicados (0 corruptas, 0 duplicados exactos), divididas en 740 de entrenamiento y 82 de test (90/10, semilla 266). Las imagenes se rellenaron a cuadrado y se redimensionaron a 512x512. Los captions son descripciones cortas generadas automaticamente con BLIP. Se aplicaron 1500 pasos con batch 4, AdamW con learning rate 1e-4 y decaimiento coseno, ponderacion min-SNR (gamma 5.0), 10% de caption dropout, autocast en fp16 y semilla 266. El pico de memoria fue de 9,53 GB y el tiempo total de 32,2 minutos (0,536 GPU-horas) en una Tesla T4.

## Capacidades

- Generacion de imagenes text-to-image condicionada por prompts en ingles, con el estilo visual aprendido del dataset de Pokemon.
- Especializacion de estilo: reproduce la estetica de las ilustraciones del dataset de entrenamiento.
- Compatible con el ecosistema diffusers: se carga con `load_lora_weights` sobre `StableDiffusionPipeline` y puede combinarse con otras LoRAs o con tecnicas de muestreo del modelo base.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision de entrada, audio ni otras capacidades multimodales mas alla de la generacion de imagen a partir de texto.
- Capacidades multilingues: no disponibles; los captions de entrenamiento estan en ingles y el text encoder CLIP de SD 1.5 esta orientado a ingles.

## Casos de uso

- Investigacion academica sobre adaptacion eficiente de modelos de difusion: sirve como referencia reproducible de un entrenamiento LoRA con menos de una GPU-hora en una T4, util para comparar hiperparametros y estrategias de bajo rango.
- Docencia en cursos de generacion de imagenes: permite ilustrar el flujo completo de carga de un adaptador sobre SD 1.5 y la evaluacion con metricas como KID, CLIP score y LPIPS.
- Generacion de ilustraciones de estilo cartoon para prototipos no comerciales: el adaptador produce imagenes coherentes con la estetica del dataset, adecuadas para maquetas o demostraciones internas.
- Experimentos de composicion de LoRAs: al ser un adaptador ligero, se puede combinar con otras LoRAs de estilo o de personaje para estudiar la mezcla de pesos en pipelines de diffusers.
- Evaluacion de metricas de fidelidad y alineacion: el modelo card documenta KID (0,0533), CLIP score (27,15 global) y LPIPS (0,77), lo que lo convierte en un caso practico para estudiar la relacion entre estas metricas y la calidad percibida.
- Estudio de sesgos del safety checker: el propio autor documenta que el filtro de seguridad de Stable Diffusion marco 3 de 40 imagenes de dibujos animados inofensivas, lo que permite analizar falsos positivos en sistemas de moderacion.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| KID (generaciones in-domain vs test retenido) | 0,0533 (std 0,0065) | 20 imagenes generadas vs 82 de test; ruidoso |
| KID del modelo base (referencia) | 0,0569 | 20 imagenes; el adaptador queda dentro del ruido |
| CLIP score global | 27,15 | 20 prompts fijos x 2 semillas |
| CLIP score in-domain | 24,7 | frente a 28,35 del modelo base |
| CLIP score out-of-domain | 30,84 | frente a 31,9 del modelo base |
| CLIP score compositional | 28,35 | frente a 31,46 del modelo base |
| LPIPS entre dos semillas del mismo prompt | 0,77 | medida de variabilidad |
| KID en imagenes no filtradas por el safety checker | 0,0335 | 37 de 40 imagenes |
| CLIP score en imagenes no filtradas | 27,9 | 37 de 40 imagenes |
| Comparacion humana ciega con el modelo base | no realizada | el autor indica "not rated yet" |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste minimo sobre SD 1.5; en fp16 el pipeline completo requiere aproximadamente 4-6 GB de VRAM, dependiendo de la resolucion y del scheduler.
- VRAM estimada para entrenamiento: 9,53 GB de pico documentados en el autor con batch 4, fp16 y resolucion 512x512.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6 GB de VRAM en fp16 (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: diffusers con `StableDiffusionPipeline` y `load_lora_weights`; tambien es posible convertirlo a otros formatos de la comunidad, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles; el unico dato temporal es el entrenamiento (32,2 minutos, 0,536 GPU-horas en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| data266-lab2-team43-p2v2-lora-r16 | 3,19 M (adaptador LoRA) | no aplica | KID 0,0533; CLIP 27,15 | research-only | Hugging Face (30 descargas) |
| Stable Diffusion 1.5 (base) | 860 M (UNet) | no aplica | KID 0,0569; CLIP hasta 31,9 en out-of-domain | CreativeML OpenRAIL-M | Ampliamente disponible |
| Otras LoRAs de estilo para SD 1.5 | variable (tipicamente 1-10 M) | no aplica | no disponible | variable | Hugging Face / Civitai |

No se dispone de datos de benchmarks comparables de otras LoRAs de estilo en la informacion proporcionada.

## Limitaciones y advertencias

- El KID del adaptador (0,0533) esta dentro del ruido del modelo base (0,0569) con solo 20 imagenes generadas, por lo que no se puede afirmar una mejora de estilo a partir de esta metrica.
- La alineacion con el prompt empeora respecto al modelo base en las tres categorias evaluadas: in-domain (24,7 vs 28,35), out-of-domain (30,84 vs 31,9) y compositional (28,35 vs 31,46).
- Los captions son descripciones cortas generadas automaticamente con BLIP, por lo que colores, recuentos y relaciones espaciales se siguen de forma laxa.
- El dataset contiene un unico estilo artistico y mayoritariamente una criatura por imagen, lo que limita la generalizacion a otras composiciones.
- El safety checker de Stable Diffusion marco 3 de 40 imagenes de dibujos animados inofensivas (falsos positivos), lo que puede bloquear generaciones legitimas.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede producir detalles anatomicos o compositivos incoherentes, especialmente con prompts fuera de dominio.
- Licencia research-only: prohibido el uso comercial. El dataset de origen es CC-BY-NC-SA-4.0 y los personajes de Pokemon estan sujetos a derechos de autor.
- No se ha realizado comparacion humana ciega con el modelo base, por lo que la calidad percibida no esta validada.
- El repositorio tiene un tamano de 0,0 GB y solo 30 descargas, lo que sugiere un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vedi0806/data266-lab2-team43-p2v2-lora-r16
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
