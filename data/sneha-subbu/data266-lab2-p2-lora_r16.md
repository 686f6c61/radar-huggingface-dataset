# Sneha-subbu/data266-lab2-p2-lora_r16

## Resumen

LoRA r16 es un adaptador de bajo rango (rank 16) para Stable Diffusion 1.5, desarrollado por Sneha Singh y Ritika Neema en el marco del curso DATA 266 Lab 2, Part 2 (Team 05). El adaptador se ha entrenado mediante fine-tuning sobre el dataset Pokemon BLIP captions para especializar el modelo base en la generacion de imagenes con estilo de personajes tipo Pokemon. No se trata de un modelo independiente, sino de un conjunto de pesos LoRA que se cargan sobre Stable Diffusion 1.5.

El adaptador anade 3.188.736 parametros entrenables al modelo base y se ha entrenado durante 1500 pasos con un batch de 4 y una tasa de aprendizaje de 0,0001, partiendo de 750 imagenes de entrenamiento y 83 de test a 512 px. El entrenamiento consumio 0,2399 GPU-horas en una NVIDIA L4 con un pico de memoria de 4,27 GB, lo que lo convierte en un experimento de bajo coste reproducible en hardware modesto.

Su relevancia es fundamentalmente academica y metodologica: sirve como ejemplo de evaluacion cuantitativa de un LoRA (KID, CLIP score, diversidad LPIPS y evaluacion humana ciega) y como caso de estudio de los modos de fallo tipicos del fine-tuning sobre datasets pequenos y estilisticamente homogeneos. La licencia CreativeML OpenRAIL-M y la presencia de personajes con copyright en el dataset restringen su uso a investigacion y coursework no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | 3.188.736 parametros entrenables (adaptador); el modelo base SD 1.5 no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; SD 1.5 usa CLIP con limite de 77 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en precision completa; el modelo base admite fp16 y cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible (el prompt de texto depende del text encoder CLIP de SD 1.5, predominantemente ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (formato de pesos LoRA compatible con diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 aplicado sobre Stable Diffusion 1.5, un modelo de difusion latente con un UNet, un VAE y un text encoder CLIP. El LoRA inyecta matrices de bajo rango en las capas del UNet, sumando 3.188.736 parametros entrenables sobre el modelo base congelado. La carga se realiza con `pipe.load_lora_weights()` de la libreria diffusers sobre el checkpoint `stable-diffusion-v1-5/stable-diffusion-v1-5`.

El entrenamiento utilizo el dataset `reach-vb/pokemon-blip-captions`, con 750 imagenes de entrenamiento y 83 de test (semilla 266), a resolucion de 512 px, durante 1500 pasos, batch de 4 y learning rate de 0,0001. El pico de memoria GPU fue de 4,27 GB y el coste total de 0,2399 GPU-horas en una NVIDIA L4. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el proceso es un fine-tuning supervisado estandar de un adaptador LoRA sobre pares imagen-texto.

## Capacidades

- Generacion de imagenes texto-a-imagen (text-to-image) condicionada por prompts en lenguaje natural, heredada de Stable Diffusion 1.5.
- Especializacion estilistica en criaturas y personajes con estetica tipo Pokemon, aprendida del dataset de captions BLIP.
- Carga como adaptador LoRA sobre el modelo base mediante diffusers, sin necesidad de reentrenar el modelo completo.
- Compatibilidad con el ecosistema diffusers: se puede combinar con otras herramientas y pipelines que acepten LoRA sobre SD 1.5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM.
- Capacidades multilingues no documentadas; el comportamiento dependera del text encoder CLIP de SD 1.5.
- No dispone de modo thinking, vision de entrada, audio ni otras capacidades multimodales mas alla de la generacion de imagen.

## Casos de uso

- Investigacion academica sobre fine-tuning eficiente: el adaptador sirve como referencia reproducible de un LoRA de rank 16 con metricas completas (KID, CLIP score, LPIPS) para comparar tecnicas de adaptacion de bajo rango en modelos de difusion.
- Docencia y coursework: permite ilustrar en clase el flujo completo de entrenamiento, evaluacion automatica y evaluacion humana ciega de un adaptador, con un coste de 0,24 GPU-horas.
- Generacion de arte conceptual no comercial: util para prototipar criaturas y personajes con estetica cartoon en fases exploratorias de un proyecto, siempre que no se comercialice el resultado.
- Estudio de modos de fallo: el modelo documenta fallos concretos (perdida de objetos, atributos y conteos en prompts composicionales; repeticion del mismo aspecto de criatura; deriva estilistica en prompts fuera de dominio) que resultan utiles para investigar robustez de LoRA.
- Benchmarking de pipelines de evaluacion: sus resultados publicados (KID 0,02314 frente a 0,06024 del base; CLIP score 0,3155 frente a 0,3220) permiten validar implementaciones de metricas de calidad y diversidad en generacion de imagen.
- Experimentos de composicion de adaptadores: al ser un LoRA estandar sobre SD 1.5, se puede combinar con otros LoRA o con tecnicas de control (ControlNet, IP-Adapter) para estudiar interacciones entre adaptadores en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion con 20 prompts fijos, semillas 0 y 1, 512 px, 30 pasos y guidance 7.5:

| Modelo | KID (menor es mejor) | CLIP score | Diversidad LPIPS |
|---|---|---|---|
| base (SD 1.5) | 0,06024 +/- 0,00852 | 0,3220 | 0,7349 |
| lora_r16 | 0,02314 +/- 0,00506 | 0,3155 | 0,7123 |

Evaluacion humana ciega (25 pares, 3 evaluadores, 75 votos): el rank 16 gano 29 de 75 comparaciones (win rate 0,387; IC 95%: 0,285 a 0,5). Por evaluador: Rajesh 0,4; Ritika Neema 0,44; Sneha Singh 0,32. Por tipo de prompt: en dominio 0,41 (39 votos), fuera de dominio 0,444 (18 votos) y composicional 0,278 (18 votos).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base SD 1.5 en fp16 requiere aproximadamente 4-6 GB de VRAM; el adaptador LoRA anade solo 3,19 M de parametros, un incremento marginal.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento, con pico de 4,27 GB), A100, H100 para produccion a mayor throughput; RTX 4090, RTX 3090 y RTX 3060 (12 GB) son suficientes para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en fp16; con cuantizacion del modelo base puede ejecutarse en GPUs de 4 GB.
- Opciones de despliegue: diffusers (via `StableDiffusionPipeline` y `load_lora_weights`), ademas de los runners compatibles con SD 1.5 y LoRA como ComfyUI o Automatic1111 (no verificado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo consumio 0,2399 GPU-horas en una L4.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lora_r16 (este) | LoRA sobre SD 1.5 | 3,19 M entrenables | no aplica (77 tokens CLIP) | creativeml-openrail-m | Hugging Face, 17 descargas |
| SD 1.5 base | Difusion latente | ~860 M (UNet) | 77 tokens CLIP | creativeml-openrail-m | Ampliamente disponible |
| Otros LoRA sobre SD 1.5 | Adaptadores de bajo rango | variable (millones) | 77 tokens CLIP | variable | Comunidad Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores LoRA especificos en la informacion proporcionada, por lo que la comparacion se limita al modelo base y a la categoria generica de adaptadores LoRA sobre SD 1.5.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento sobre un dataset estilisticamente homogeneo (Pokemon BLIP captions) provoca que el mismo aspecto de criatura se repita en prompts no relacionados y que los prompts fuera de dominio deriven hacia el estilo cartoon.
- Riesgo de alucinacion composicional: los prompts composicionales pierden objetos, atributos y conteos con frecuencia; el win rate humano en esta categoria es de solo 0,278.
- Limitacion de idioma: no se documentan idiomas soportados; el text encoder CLIP de SD 1.5 esta orientado al ingles, por lo que los prompts en castellano pueden degradar la calidad.
- Restricciones de licencia: la licencia CreativeML OpenRAIL-M impone restricciones de uso; ademas, la model card declara explicitamente que el uso es solo para investigacion y coursework no comercial, ya que las imagenes de entrenamiento muestran personajes con copyright.
- Caveat para produccion: el adaptador no incluye el modelo base; requiere descargar SD 1.5 por separado y cargar los pesos LoRA con diffusers.
- Evaluacion limitada: los benchmarks se basan en 20 prompts fijos y 75 votos humanos, una muestra pequena que reduce la significacion estadistica (IC 95% amplio en el win rate).
- Verificacion de memorizacion: una comprobacion con CLIP y distancia por tiles sobre 10 generaciones no encontro copias cercanas de imagenes de entrenamiento, pero la muestra es reducida.

## Enlaces

- Hugging Face: https://huggingface.co/Sneha-subbu/data266-lab2-p2-lora_r16
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/reach-vb/pokemon-blip-captions
- Libreria diffusers: https://github.com/huggingface/diffusers
