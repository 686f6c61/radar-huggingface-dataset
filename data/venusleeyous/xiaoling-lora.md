# venusleeyous/xiaoling-lora

## Resumen

Xiaoling LoRA v3 es un adaptador LoRA de tipo text-to-image especializado en la generacion de retratos de una identidad concreta (una joven mujer china denominada "xiaoling"). Lo desarrolla el usuario venusleeyous y se distribuye a traves de Hugging Face bajo el pipeline text-to-image. No se trata de un modelo fundacional autonomo, sino de un adaptador que se aplica sobre el modelo base Krea 2 (en concreto Krea 2 Raw para entrenamiento y Krea 2 Turbo INT8 para inferencia), por lo que su funcion es inyectar un rostro y unos rasgos consistentes en el generador subyacente.

El adaptador se entrena con la herramienta ostris ai-toolkit usando un rango LoRA de 24 y alpha de 24, con un total de 1400 pasos y resoluciones de 512 y 768 en buckets multi-tamano. El repositorio incluye seis checkpoints intermedios (800, 1000, 1050, 1150, 1200 y 1400 pasos), la configuracion de entrenamiento original, ejemplos de generacion con condiciones fijas y varios flujos de trabajo de ComfyUI. El checkpoint recomendado por el autor es el de 1000 pasos, con el de 1150 como alternativa de mayor fijacion facial.

Su relevancia es practica y acotada: resuelve el problema de mantener una identidad facial coherente en generacion de retratos con Krea 2, con un enfasis explicito en evitar el sesgo de peinado recogido bajo que aparece en los checkpoints tardios. El repositorio pesa 2,1 GB y tiene un uso muy limitado en el momento de la consulta (21 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image Krea 2 (base de entrenamiento: Krea 2 Raw) |
| Parametros totales | no disponible (adaptador LoRA; el numero de parametros del adaptador no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; el texto se procesa con el codificador Qwen3-VL 4B) |
| Tipos de cuantizacion | Entrenamiento en bf16 con cuantizacion qfloat8 del modelo y del codificador de texto; inferencia documentada con Krea 2 Turbo INT8 y codificador FP8 escalado |
| Idiomas soportados | zh, en |
| Licencia | no disponible |
| Formato de pesos | safetensors (un archivo por checkpoint) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 24 y alpha 24 aplicado sobre Krea 2 Raw, un modelo de difusion para generacion de imagenes. El entrenamiento se realizo con ostris ai-toolkit, con precision bf16, cuantizacion qfloat8 tanto del modelo como del codificador de texto, optimizador AdamW8bit y tasa de aprendizaje 0,0002. Se emplearon resoluciones de 512 y 768 con buckets multi-tamano, batch de 1 y acumulacion de gradientes de 2, hasta un total de 1400 pasos. El caption dropout fue 0 y el codificador de texto no se entrena: se usan captions con embeddings de texto cacheados.

La innovacion tecnica destacable no esta en la arquitectura, sino en la meticulosa evaluacion por checkpoints. El autor documenta una comparacion controlada de siete prompts con seeds fijos sobre todos los checkpoints (600 a 1400 pasos), usando siempre el mismo modelo de inferencia (Krea 2 Turbo INT8), el mismo VAE (qwen_image_vae), el mismo codificador (qwen3vl_4b_fp8_scaled), sampler Euler con scheduler simple, 8 pasos, CFG 1.0, resolucion 1176 x 1776 y strength_model / strength_clip de 1.0 / 1.0. Esta comparacion identifica un sesgo de "bajo recogido" (low bun) que se intensifica en los checkpoints tardios y que el checkpoint de 1000 pasos minimiza.

## Capacidades

- Generacion de retratos de identidad fija: reproduce los rasgos faciales de "xiaoling" en angulos de frente, tres cuartos y perfil puro.
- Generalizacion de escena y vestuario: funciona con prompts de biblioteca, metro, museo, azotea o paisaje de montana sin perder la identidad.
- Generalizacion de peinado: el checkpoint de 1000 pasos permite pelo suelto de forma natural cuando el prompt no especifica recogido.
- Text-to-image condicionado por prompt en chino e ingles (segun los tags de idioma del repositorio).
- Compatibilidad con LoRA de estilo: el autor indica que el checkpoint de 1150 pasos es adecuado para superponer LoRAs de estilo o luces complejas.
- Integracion en ComfyUI: se carga en el nodo de LoRA y se activa con la palabra de disparo `xiaoling`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un adaptador de generacion de imagenes.

## Casos de uso

- Produccion de retratos de personaje consistente: usar el checkpoint de 1000 pasos con la palabra `xiaoling` para generar un mismo personaje en distintas escenas y angulos, util en narrativa visual o comics.
- Creacion de material de marca personal ficticio: generar un rostro estable para una mascota o personaje de campana a lo largo de multiples piezas graficas.
- Previsualizacion de vestuario y localizaciones: el adaptador mantiene la identidad mientras cambia ropa (jersey verde, abrigo rojo, trenca) y fondo (biblioteca, metro, museo), lo que sirve para pruebas de direccion de arte.
- Integracion en flujos de ComfyUI: los JSON incluidos permiten reproducir las condiciones de generacion y encadenar el LoRA con otros nodos de posprocesado o upscaling.
- Superposicion con LoRA de estilo: usar el checkpoint de 1150 pasos junto a un LoRA estetico cuando se necesita mayor fijacion facial bajo estilos o luces exigentes.
- Generacion de imagenes de referencia para anotacion o datasets: producir variaciones controladas de un mismo rostro con seeds fijos para tareas de verificacion de identidad o aumento de datos.
- Prototipado rapido de retratos en 8 pasos: la configuracion Turbo INT8 con Euler/simple y CFG 1.0 permite iterar rapido en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud facial) en la informacion disponible. El autor aporta una evaluacion cualitativa por checkpoints con condiciones fijas:

| Checkpoint | Valoracion del autor |
|---|---|
| 600-800 | Detalle algo blando, generalizacion laxa |
| 1000 | Recomendado: mejor equilibrio en frente, 3/4, perfil y cuerpo entero; no arrastra el sesgo de bajo recogido |
| 1050 | Buena fidelidad facial, pero mayor tendencia al bajo recogido |
| 1150 | Fijacion facial mas fuerte, sin sesgo marcado de recogido; recomendado como alternativa |
| 1200-1400 | Sin colapso, pero mayor inercia al bajo recogido y contraste/maquillaje mas duros |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 2,1 GB en total para seis checkpoints, por lo que cada archivo individual es pequeno y se suma a la VRAM del modelo base Krea 2.
- El modelo base documentado para inferencia es Krea 2 Turbo INT8, lo que sugiere que el autor prioriza configuraciones cuantizadas para reducir requisitos.
- GPU recomendadas: no disponible. La cuantizacion INT8/FP8 del base apunta a GPUs con soporte de esas precisiones (serie RTX 40 o superior, A100/H100), pero no se confirma en la documentacion.
- Cabe en GPU de consumo: no confirmado; depende enteramente del modelo base Krea 2, cuyos requisitos no se detallan.
- Opciones de despliegue: ComfyUI es el entorno documentado, con multiples flujos JSON incluidos (Turbo, Raw FP8, High-Low-Sigma, 4k). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: no disponible; la configuracion de 8 pasos con Euler/simple y CFG 1.0 sugiere inferencia rapida, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de identidad comparables ni datos de modelos alternativos con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgo de peinado: los checkpoints tardios (1050, 1200, 1400) arrastran una tendencia al bajo recogido incluso cuando el prompt no lo pide; el autor recomienda 1000 o 1150 para evitarlo.
- Dependencia total del modelo base: el LoRA solo funciona sobre Krea 2; no es un modelo autonomo y su calidad depende de la version y cuantizacion del base.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo relevante para produccion.
- Idiomas limitados a zh y en segun los tags; no se garantiza comportamiento con prompts en castellano.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar rasgos inconsistentes en angulos extremos o condiciones de luz no vistas en entrenamiento.
- Dataset de entrenamiento no documentado: no se especifica el numero de imagenes, su procedencia ni si existe consentimiento sobre la identidad representada, lo que plantea dudas eticas y legales.
- Adopcion muy baja (21 descargas, 0 likes) y sin validacion externa: no hay evidencia de terceros sobre su robustez.
- Requisitos de hardware del base no documentados: dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/venusleeyous/xiaoling-lora
- Configuracion de entrenamiento: config.yaml (en el repositorio)
- Evaluacion detallada: evaluation.json (en el repositorio)
- Flujo de comparacion: workflow/Xiaoling v3 Turbo Comparison.json (en el repositorio)
- Flujos adicionales de ComfyUI: workflow/Krea2 High-Low-Sigma Workflow v1.json, workflow/Krea2 Raw FP8 Test Workflow.json, workflow/Krea2 Turbo Base Workflow.json, workflow/Krea2 Turbo Standard 4k Workflow v2.json (en el repositorio)
