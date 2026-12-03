# samsungzone/FLUX.2-klein-4B

## Resumen

FLUX.2 [klein] 4B es un modelo de difusion de tipo rectified flow transformer con aproximadamente 3.875 millones de parametros (3,875.544.576 segun los pesos en safetensors), desarrollado por Black Forest Labs y distribuido en el repositorio `samsungzone/FLUX.2-klein-4B`. Forma parte de la familia FLUX.2 [klein], presentada como la mas rapida de la compania, y unifica generacion texto-a-imagen y edicion de imagenes con multiples referencias en una sola arquitectura compacta. Su propuesta central es ofrecer inferencia de extremo a extremo en menos de un segundo en configuraciones optimizadas, manteniendo una calidad que, segun el autor, supera lo esperable para su tamano.

El modelo esta pensado para flujos de trabajo interactivos, despliegues en produccion y aplicaciones sensibles a la latencia, y puede ejecutarse en GPUs de consumo como la RTX 3090 o la RTX 4070 con aproximadamente 13 GB de VRAM. Se publica bajo licencia Apache 2.0, lo que permite uso comercial sin las restricciones de versiones anteriores de FLUX, y esta disponible tanto en Diffusers (mediante `Flux2KleinPipeline`) como en ComfyUI y la API de BFL.

Su relevancia actual radica en la combinacion de tres factores poco frecuentes en modelos de difusion abiertos: un tamano reducido que cabe en hardware de consumo, soporte nativo de edicion multi-referencia y generacion en pocos pasos de muestreo (el ejemplo oficial usa 4 pasos con `guidance_scale=1.0`), lo que lo posiciona como candidato para pipelines de generacion visual en tiempo real y despliegues en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified flow transformer (difusion, familia FLUX.2) |
| Parametros totales | 3.875.544.576 (~3,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, sin contexto textual medido en tokens) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; el ejemplo oficial usa bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single file, `diffusion-single-file`) |

## Arquitectura y entrenamiento

FLUX.2 [klein] 4B es un transformer de flujo rectificado (rectified flow) de aproximadamente 4 mil millones de parametros que opera como modelo de difusion para sintesis y edicion de imagenes. La familia [klein] se describe como una version destilada de FLUX.2 orientada a velocidad: el ejemplo oficial de inferencia utiliza solo 4 pasos de muestreo con `guidance_scale=1.0`, lo que indica un proceso de destilacion para reducir el numero de pasos necesarios frente a los modelos de difusion convencionales. La arquitectura unifica generacion texto-a-imagen y edicion imagen-a-imagen con multiples referencias en un unico modelo, en lugar de requerir checkpoints separados.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma estandar a modelos de difusion). Si se mencionan mitigaciones de seguridad aplicadas antes y despues del entrenamiento: filtrado de datos NSFW y CSAM en preentrenamiento (con colaboracion del IWF) y rondas de ajuste fino dirigidas a reducir la generacion de contenido ilicito tanto en texto-a-imagen como en imagen-a-imagen.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) con resoluciones como 1024x1024.
- Edicion de imagenes (image-to-image) mediante prompts.
- Edicion con multiples referencias (multi-reference editing) en un mismo modelo unificado.
- Generacion en muy pocos pasos de muestreo (4 pasos en el ejemplo oficial), orientada a latencia baja.
- Inferencia de extremo a extremo en menos de un segundo en configuraciones optimizadas, segun el autor.
- Renderizado de texto en imagenes, aunque el propio autor advierte que puede ser inexacto o distorsionado.
- Ejecucion en GPUs de consumo (RTX 3090/4070 y superiores) con ~13 GB de VRAM.
- Soporte en Diffusers, ComfyUI y la API de BFL.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de imagenes interactivas en tiempo real: gracias a los 4 pasos de muestreo y a la inferencia sub-segundo, el modelo puede alimentar interfaces donde el usuario ajusta el prompt y ve el resultado casi al instante, algo inviable con modelos de difusion de 20-50 pasos.
- Edicion fotografica asistida: el soporte de image-to-image permite modificar una imagen existente con instrucciones en lenguaje natural, adecuado para herramientas de retoque semiautomatico en estudios pequenos.
- Composicion con multiples referencias: util para diseno de producto o moda, donde se combinan elementos de varias imagenes de referencia (prendas, fondos, estilos) en una sola salida coherente.
- Prototipado rapido de assets para videojuegos o interfaces: la licencia Apache 2.0 y el bajo requisito de VRAM permiten generar bocetos de personajes, iconos o texturas en estaciones de trabajo con RTX 4070.
- Despliegue en el borde o en local: al caber en ~13 GB de VRAM, puede ejecutarse en portatiles con GPU de gama alta o en servidores modestos sin depender de la nube, relevante por privacidad de datos.
- Pipelines de generacion por lotes en produccion: integrable en Diffusers o ComfyUI para tareas automatizadas de variacion de imagenes (por ejemplo, generar multiples versiones de un creativo publicitario) con coste por imagen bajo.
- Investigacion en destilacion y difusion eficiente: al ser abierto y compacto, sirve como base para experimentar con tecnicas de reduccion de pasos, cuantizacion o edicion multi-referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13 GB en bfloat16, segun la model card.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4070 y superiores; cabe en GPUs de consumo de gama alta.
- Cabe en GPU de consumo: si, en RTX 3090/4070 o equivalentes con al menos 13 GB de VRAM.
- Opciones de despliegue: Diffusers (`Flux2KleinPipeline`), ComfyUI, API de BFL; el ejemplo oficial usa `enable_model_cpu_offload()` para reducir consumo de VRAM.
- Latencia y throughput: el autor afirma inferencia de extremo a extremo en menos de un segundo en configuraciones optimizadas con 4 pasos; no se proporcionan cifras de throughput por GPU concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FLUX.2 [klein] 4B | ~3,9 mil millones | 1024x1024 en ejemplo; 4 pasos | Apache 2.0 | Hugging Face, Diffusers, ComfyUI, API BFL | Edicion multi-referencia unificada; ~13 GB VRAM |
| FLUX.1 [dev] | ~12 mil millones | no disponible en esta ficha | Licencia no comercial (FLUX.1 [dev]) | Hugging Face, Diffusers | Mayor tamano, no apto para uso comercial sin licencia |
| FLUX.1 [schnell] | ~12 mil millones | no disponible en esta ficha | Apache 2.0 | Hugging Face, Diffusers | Destilado para pocos pasos, pero mucho mayor que [klein] 4B |
| Stable Diffusion 3.5 Medium | ~2,5 mil millones | no disponible en esta ficha | Stability Community License | Hugging Face, Diffusers | Menor soporte documentado de edicion multi-referencia |

Los datos de FLUX.1 y SD 3.5 se incluyen como referencia de categoria; no se dispone de comparaciones de rendimiento publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no esta disenado para proporcionar informacion factual; no debe usarse como fuente de conocimiento.
- El texto renderizado en las imagenes puede ser inexacto o sufrir distorsiones.
- Como modelo estadistico, puede reproducir o amplificar sesgos presentes en los datos de entrenamiento.
- Puede no seguir fielmente el prompt; el seguimiento depende en gran medida del estilo de redaccion del prompt.
- Solo se declara soporte de ingles, lo que limita su uso con prompts en castellano u otros idiomas.
- Uso fuera de alcance prohibido por el autor: contenido ilicito, CSAM, NCII, desinformacion, acoso, datos personales daninos y decisiones automatizadas de alto riesgo.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones de uso fuera de alcance de la model card deben respetarse como guia etica (la propia card aclara que no modifican la licencia).
- El repositorio es una copia de terceros (`samsungzone`) con 69 descargas y 0 likes en el momento de la consulta; para produccion conviene verificar el repositorio oficial `black-forest-labs/FLUX.2-klein-4B`.
- No se detallan en la informacion disponible los tipos de cuantizacion soportados ni el comportamiento en precisiones reducidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/samsungzone/FLUX.2-klein-4B
- Repositorio oficial (referenciado en la model card): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Blog de BFL: https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence
- Repositorio GitHub de FLUX.2: https://github.com/black-forest-labs/flux2
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Diffusers: https://github.com/huggingface/diffusers
- API de BFL: https://bfl.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- IWF (colaborador en filtrado de datos): https://www.iwf.org.uk/
