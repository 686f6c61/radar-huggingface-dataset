# Rajesh-Paruchuri/data266-naruto-lora-r32

## Resumen

data266-naruto-lora-r32 es un adaptador LoRA de rango 32 entrenado sobre Stable Diffusion 1.5 para generar imagenes con el estilo visual de la serie de anime Naruto. Lo desarrolla Rajesh-Paruchuri en el contexto de un laboratorio academico (DATA 266, Lab 2 Part 2, equipo 06) y se publica como el resultado final seleccionado de una comparativa interna frente a un LoRA de rango 4 y al modelo base sin ajustar.

El modelo no es un modelo de lenguaje ni un transformer de texto: es un adaptador de difusion que modifica las capas de atencion del UNet de Stable Diffusion 1.5 para inducir un estilo artistico concreto. Su interes practico es acotado y experimental: sirve como referencia reproducible de un flujo completo de fine-tuning con `train_text_to_image_lora.py` de diffusers v0.31.0, con metricas objetivas (KID, CLIP score, diversidad LPIPS) y un analisis honesto de modos de fallo.

La relevancia es limitada fuera del ambito docente e investigador. El dataset es pequeno (1.221 imagenes de 512x512), las captions son genericas y a menudo incorrectas, y la licencia restringe el uso a investigacion y educacion no comercial. Aun asi, la ficha tecnica resulta util para quien quiera evaluar como se comporta un LoRA de estilo de rango 32 frente a alternativas de menor capacidad en un dominio visual muy estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion 1.5 (difusion latente, text-to-image) |
| Parametros totales | 6.377.472 parametros entrenables (adaptador LoRA); el modelo base SD 1.5 no se especifica en la informacion disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la ventana de texto la define el text encoder CLIP de SD 1.5, no detallada en la model card) |
| Tipos de cuantizacion | no disponible (el entrenamiento se realizo en fp16; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | no disponible (las captions del dataset estan en ingles, pero la model card no declara idiomas) |
| Licencia | other (adaptadores compartidos solo para investigacion y educacion no comercial; modelo base bajo CreativeML OpenRAIL-M) |
| Formato de pesos | no disponible de forma explicita; el repo usa la libreria diffusers y se carga con `load_lora_weights`, lo que implica pesos compatibles con diffusers (safetensors presumiblemente, no confirmado) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a las capas de atencion del UNet de Stable Diffusion 1.5. Se entreno con el script `train_text_to_image_lora.py` de diffusers v0.31.0 sobre el dataset `lambdalabs/naruto-blip-captions`, compuesto por 1.221 imagenes limpias de 512x512 (0 corruptas y 0 duplicadas segun la model card), divididas 90/10 con semilla 266 en 1.099 de entrenamiento y 122 de test. Las captions son descripciones BLIP cortas, con una media de 8,9 palabras y un rango de 6 a 41.

Los hiperparametros documentados son: learning rate 0,0001, 1.500 pasos, batch efectivo de 4, precision fp16, pico de memoria GPU de 4,35 GiB y un tiempo de entrenamiento de 57,0 minutos (0,949 GPU-horas) sobre una Tesla T4. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un fine-tuning supervisado puro sobre pares imagen-texto. La innovacion tecnica destacable es la propia comparativa controlada entre rangos (r4 frente a r32 frente al base) con evaluacion mediante KID in-domain, CLIP score y diversidad LPIPS sobre 20 prompts fijos y 2 semillas, usando DPM-Solver++ a 30 pasos y CFG 7,5.

## Capacidades

- Generacion de imagenes text-to-image en el estilo visual del anime Naruto, integrada en pipelines de diffusers.
- Induccion de estilo artistico (cel-shading, paleta y composicion propias de la serie) sobre el modelo base SD 1.5.
- Mayor fidelidad al dominio de entrenamiento que el modelo base: KID in-domain de 0,0405 frente a 0,1411 del base.
- Diversidad de salida mantenida: LPIPS de 0,789, ligeramente superior al base (0,786), sin colapso a un unico aspecto.
- Carga como adaptador sobre el modelo base mediante `pipe.load_lora_weights`, lo que permite combinarlo con el pipeline estandar de Stable Diffusion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.
- No soporta vision de entrada, audio ni otras modalidades; solo genera imagenes a partir de texto.
- Capacidades multilingues: no documentadas; las captions de entrenamiento estan en ingles.

## Casos de uso

- Experimentacion academica en fine-tuning de difusion: sirve como referencia reproducible de un flujo LoRA completo con diffusers, con hiperparametros, metricas y analisis de fallos documentados, adecuado para comparar rangos y metodos en un curso o laboratorio.
- Generacion de arte conceptual no comercial con estetica anime: util para ilustraciones de prototipos, fan art o material de investigacion donde se requiera un estilo cercano a Naruto sin pretension comercial.
- Estudio de sesgos y modos de fallo en modelos generativos: la model card documenta fallos concretos de binding de atributos y de fuga de estilo en prompts fuera de dominio, lo que lo convierte en un caso de analisis para investigacion sobre robustez composicional.
- Evaluacion comparativa de adaptadores LoRA: permite reproducir la comparativa r4 frente a r32 frente al base usando KID, CLIP score y LPIPS, como banco de pruebas de metricas de calidad y diversidad.
- Generacion de retratos y primeros planos de personajes: dado que el dataset esta dominado por close-ups de personajes principales, el modelo es adecuado para producir retratos de busto con el estilo aprendido, no para escenas complejas.
- Docencia sobre licencias y etica en IA generativa: el caso ilustra las restricciones de uso de imagenes con copyright y la aplicacion de la licencia CreativeML OpenRAIL-M sobre el modelo base, util para discutir buenas practicas.
- Pruebas de integracion de LoRA en pipelines de diffusers: sirve para validar la carga de adaptadores, el ajuste de CFG y pasos de muestreo (DPM-Solver++ a 30 pasos, CFG 7,5) en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 20 prompts fijos y 2 semillas, con DPM-Solver++ a 30 pasos y CFG 7,5:

| Modelo | KID (in-domain) ↓ | CLIP score ↑ | Diversidad LPIPS |
|---|---|---|---|
| Base (SD 1.5) | 0,1411 | 32,37 | 0,786 |
| Este modelo (r32) | 0,0405 | 30,64 | 0,789 |
| r4 (referencia interna) | 0,061 | 31,41 | no disponible |

Datos adicionales de la evaluacion humana: 3 evaluadores x 25 pares otorgaron a r32 una tasa de victoria de aproximadamente 0,55 en estilo y 0,52 en ajuste al prompt frente al modelo base, cercana al azar. Dos evaluadores mostraron un fuerte sesgo de posicion izquierda/derecha, por lo que la model card considera esta evidencia debil y se apoya principalmente en KID.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio 4,35 GiB de pico en una Tesla T4 con batch efectivo 4 y fp16, por lo que la inferencia con el adaptador cabe holgadamente en GPUs de 8 GB o mas.
- GPU recomendadas: Tesla T4 (validada en entrenamiento), asi como A100, H100, RTX 4090 o RTX 3090 para inferencia y experimentacion; cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para el pipeline de SD 1.5 con el LoRA.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores; no confirmado por el autor.
- Opciones de despliegue: diffusers con `StableDiffusionPipeline` y `load_lora_weights`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no aplican porque no es un modelo de lenguaje. No se documentan integraciones con ComfyUI, A1111 u otros frontends.
- Latencia y throughput: no disponibles; la model card solo reporta tiempos de entrenamiento (57,0 minutos, 0,949 GPU-horas en T4).

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto / resolucion | KID in-domain | CLIP score | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| data266-naruto-lora-r32 | 6.377.472 | 512x512 | 0,0405 | 30,64 | other (solo investigacion no comercial) | Hugging Face, 29 descargas |
| data266-naruto-lora-r4 (referencia interna) | 0,80 M aprox. | 512x512 | 0,061 | 31,41 | no disponible | no disponible publicamente |
| Stable Diffusion 1.5 (base) | 0 (sin adaptador) | 512x512 | 0,1411 | 32,37 | CreativeML OpenRAIL-M | Ampliamente disponible |

No se dispone de informacion sobre otros LoRA de estilo Naruto comparables en la informacion proporcionada; la comparativa se limita a las variantes internas del mismo experimento y al modelo base.

## Limitaciones y advertencias

- Captions genericas y a menudo incorrectas o repetitivas (por ejemplo, "a man with a hoodie and a hoodie"), lo que hace que el modelo aprenda estilo mucho mejor que el seguimiento de texto detallado.
- Dataset de una sola serie y un solo estilo, dominado por primeros planos de un conjunto reducido de personajes principales; el modelo sobreproduce retratos de busto y esta sesgado hacia la apariencia de esos personajes.
- Fuga de estilo e inconsistencia en prompts fuera de dominio (prompts 10-14): con semilla 0, r4 y r32 producen imagenes casi fotograficas como el base; con semilla 1, r32 aplana la escena en colores posterizados tipo cel-shading. Ningun modelo dibujo coches voladores en el prompt 14.
- Fallo de binding de atributos y objetos en prompts composicionales (prompts 15-19): en el prompt 16 los modelos ajustados eliminan al nino y dibujan dos gatos; en el 17 la bufanda amarilla y el vestido morado recaen sobre la persona equivocada; en el 18 mas de una persona lleva chaqueta verde; en el 19 la luna llena nunca aparece.
- El safety checker bloqueo una salida de r32 (prompt 15, semilla 1) y se activo en 3 prompts inofensivos (1, 6 y 15) que r4 no disparo.
- Evidencia humana debil: tasa de victoria cercana al azar (0,55 en estilo, 0,52 en ajuste al prompt) y sesgo de posicion en dos evaluadores.
- Restricciones de licencia: las imagenes de entrenamiento son capturas de anime con copyright y el modelo base esta bajo CreativeML OpenRAIL-M; los adaptadores se comparten solo para investigacion y educacion no comercial y no deben usarse para arte comercial, merchandising ni imagenes que puedan confundirse con material oficial de Naruto.
- Riesgo de alucinacion visual y de composicion incorrecta en escenas complejas, objetos multiples y relaciones espaciales; no apto para produccion sin validacion humana.
- No es un modelo de lenguaje: no soporta texto, razonamiento, codigo, tool calling ni agentes; cualquier expectativa en ese sentido es inaplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rajesh-Paruchuri/data266-naruto-lora-r32
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/lambdalabs/naruto-blip-captions
- Script de entrenamiento de diffusers: https://github.com/huggingface/diffusers/blob/main/examples/text_to_image/train_text_to_image_lora.py
- Documentacion de diffusers: https://huggingface.co/docs/diffusers
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
