# Rajesh-Paruchuri/data266-naruto-lora-r4

## Resumen

`data266-naruto-lora-r4` es un adaptador LoRA de rango 4 entrenado sobre Stable Diffusion 1.5 para generar imagenes con el estilo visual del anime Naruto. Lo desarrolla Rajesh-Paruchuri en el contexto de un trabajo academico (DATA 266, Lab 2 Part 2, equipo 06), no como un modelo de produccion. El adaptador modifica unicamente las capas de atencion del UNet, con 797.184 parametros entrenables, y se distribuye en formato diffusers para cargarse sobre el checkpoint base.

El problema que aborda es el ajuste fino eficiente de un modelo texto-a-imagen con recursos muy limitados: se entreno en una unica GPU Tesla T4 con 4,26 GiB de pico de memoria y 44 minutos de tiempo total. El dataset es `lambdalabs/naruto-blip-captions`, con 1.221 capturas de pantalla del anime a 512x512 y captions cortos generados por BLIP.

Su relevancia es doble: por un lado, demuestra que un LoRA de rango bajo puede reducir el KID en dominio de 0,1411 (base) a 0,0613 con menos de un millon de parametros; por otro, la propia model card documenta con detalle sus modos de fallo en prompts fuera de dominio y en composiciones con multiples objetos, lo que lo convierte en un caso de estudio util sobre los limites del ajuste fino con datasets pequenos y captions ruidosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 4) sobre UNet de Stable Diffusion 1.5; pipeline text-to-image con VAE y text encoder congelados |
| Parametros totales | 797.184 parametros entrenables (adaptador LoRA); el modelo base SD 1.5 no se entrena |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompts de texto; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (los pesos LoRA se cargan en fp16 junto al base; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | no disponible (los captions de entrenamiento estan en ingles) |
| Licencia | other (adaptadores solo para investigacion y educacion no comercial; base bajo CreativeML OpenRAIL-M) |
| Formato de pesos | safetensors de diffusers (carga via `pipe.load_lora_weights`); tamano de repo 0.0 GB |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 4 sobre las capas de atencion del UNet de Stable Diffusion 1.5, usando el script `train_text_to_image_lora.py` de diffusers v0.31.0. El UNet, el VAE y el text encoder del modelo base permanecen congelados; solo se optimizan las matrices de bajo rango, lo que explica el reducido numero de parametros entrenables (797.184) y el bajo consumo de memoria.

El entrenamiento uso el dataset `lambdalabs/naruto-blip-captions`: 1.221 imagenes limpias a 512x512 (sin corruptas ni duplicadas), divididas 90/10 con semilla 266 en 1.099 de entrenamiento y 122 de test. Los captions BLIP tienen una media de 8,9 palabras (rango 6-41). Hiperparametros: learning rate 0,0001, 1.500 pasos, batch efectivo 4, precision fp16, pico de 4,26 GiB en una Tesla T4 y 44 minutos de entrenamiento (0,733 GPU-horas). No se documenta RLHF, DPO ni ninguna innovacion de decodificacion; la evaluacion usa DPM-Solver++ con 30 pasos y CFG 7,5.

## Capacidades

- Generacion de imagenes texto-a-imagen con estilo anime, especificamente el estilo visual de Naruto, al cargarse sobre Stable Diffusion 1.5.
- Reproduccion de estilo: aprende la estetica del anime (paleta, cel-shading, composicion de retratos) mejor que la adherencia a descripciones textuales detalladas.
- Generacion de retratos y primeros planos de personajes, que es el tipo de imagen dominante en el dataset.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; los captions de entrenamiento estan en ingles.
- No dispone de modo thinking, vision de entrada, audio ni ninguna capacidad multimodal mas alla del pipeline texto-a-imagen.

## Casos de uso

- Experimentacion academica con LoRA: sirve como referencia reproducible para comparar rangos (r4 frente a r32) con un presupuesto de una sola T4, gracias a los hiperparametros y metricas documentados.
- Generacion de arte estilo Naruto para prototipos no comerciales: retratos de personajes con la estetica del anime, adecuado porque el dataset esta dominado por primeros planos.
- Estudio de sesgos y fallos de ajuste fino: la model card documenta fugas de estilo en prompts fuera de dominio y errores de binding de atributos, util para investigar robustez de LoRA.
- Docencia sobre diffusers: ejemplo minimo de carga con `load_lora_weights` y evaluacion con KID, CLIP score y LPIPS.
- Pruebas de pipelines de evaluacion de imagen generativa: sus metricas (KID 0,0613, CLIP 31,41, LPIPS 0,780) permiten validar herramientas de comparacion contra el base.
- Generacion de bocetos de personajes para fan art no comercial: util para explorar variaciones de estilo antes de un trabajo manual, siempre respetando la restriccion de uso no comercial.

## Benchmarks y rendimiento

Evaluacion con 20 prompts fijos y 2 semillas, DPM-Solver++ 30 pasos y CFG 7,5:

| Modelo | KID (in-domain) ↓ | CLIP score ↑ | LPIPS diversity |
|---|---|---|---|
| Base (SD 1.5) | 0,1411 | 32,37 | 0,786 |
| Este modelo (r4) | 0,0613 | 31,41 | 0,780 |

La model card tambien reporta la variante r32 del mismo experimento (no publicada como este repo): KID 0,040, CLIP 30,65 y LPIPS 0,789, con 6,38M de parametros entrenables, 57 minutos de entrenamiento y 3 activaciones del safety checker en prompts inofensivos. La evaluacion humana (3 evaluadores x 25 pares) dio a r32 una tasa de victoria de aproximadamente 0,55 en estilo y 0,52 en coincidencia con el prompt frente al base, cerca del azar.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste despreciable sobre SD 1.5; el pipeline completo en fp16 requiere aproximadamente 4-6 GB de VRAM. El entrenamiento consumio 4,26 GiB de pico en una Tesla T4.
- GPU recomendadas: Tesla T4 (validada en entrenamiento), RTX 3060 12 GB, RTX 4090, A100. Cualquier GPU con al menos 6 GB de VRAM puede ejecutar la inferencia en fp16.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores; en GPUs con 4 GB puede requerir fp16 con atencion optimizada o resoluciones menores.
- Opciones de despliegue: diffusers (`StableDiffusionPipeline` + `load_lora_weights`), y por extension ComfyUI y Automatic1111/Forge al ser un LoRA compatible con SD 1.5. No se documentan pesos GGUF para llama.cpp ni soporte de vLLM/TGI (no aplica a difusion).
- Latencia y throughput: no disponibles en la informacion proporcionada; el tiempo de entrenamiento fue de 44 minutos para 1.500 pasos en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Contexto | KID in-domain | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| data266-naruto-lora-r4 | 797.184 (LoRA) | SD 1.5 | no disponible | 0,0613 | other (no comercial) | Hugging Face, 26 descargas |
| data266-naruto-lora-r32 (misma practica) | 6,38M (LoRA) | SD 1.5 | no disponible | 0,040 | other (no comercial) | No publicada como repo en la informacion disponible |
| Stable Diffusion 1.5 (base) | 860M (UNet) | - | 77 tokens de prompt | 0,1411 | CreativeML OpenRAIL-M | Ampliamente disponible |

No se dispone de datos de otros LoRA de estilo Naruto comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Captions genericos y a menudo incorrectos o repetitivos (por ejemplo, "a man with a hoodie and a hoodie"), lo que limita la adherencia a descripciones textuales detalladas.
- Dataset de una sola serie y un solo estilo, dominado por primeros planos de un conjunto reducido de personajes: el modelo sobreproduce retratos de cabeza y hombros y esta sesgado hacia la apariencia de esos personajes.
- Fuga de estilo en prompts fuera de dominio: con semilla 0 las imagenes se parecen a las del modelo base (tranvia, cabana, cachorro); con semilla 1 el r32 aplana la escena en colores cel-shaded. Ningun modelo dibujo coches voladores en el prompt 14.
- Errores de binding de atributos y objetos en prompts composicionales: en el prompt 16 los modelos ajustados eliminan al chico y dibujan dos gatos; en el 17 la bufanda amarilla y el vestido morado recaen sobre la persona equivocada; en el 19 la luna llena nunca aparece.
- Riesgo de alucinacion visual: el modelo inventa o sustituye sujetos cuando el prompt no encaja con el dominio de entrenamiento.
- Restriccion de licencia: los adaptadores son solo para investigacion y educacion no comercial; no deben usarse para arte comercial, merchandising ni imagenes que puedan confundirse con material oficial de Naruto. Las imagenes de entrenamiento son capturas con copyright.
- El safety checker puede bloquear prompts inofensivos (documentado en la variante r32 con los prompts 1, 6 y 15).
- Sin soporte documentado de otros idiomas distintos del ingles en los captions; el rendimiento con prompts en castellano no esta medido.
- Modelo de practica academica con 26 descargas y 0 likes: no hay garantia de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Rajesh-Paruchuri/data266-naruto-lora-r4
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Script de entrenamiento (diffusers v0.31.0): https://github.com/huggingface/diffusers/blob/v0.31.0/examples/text_to_image/train_text_to_image_lora.py
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
