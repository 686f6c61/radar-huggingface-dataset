# seanlab007/FLUX.2-klein-4B

## Resumen

FLUX.2 [klein] 4B es un modelo de difusion de tipo rectified flow transformer de 3.875 millones de parametros (aproximadamente 4B) desarrollado por Black Forest Labs, distribuido en el Hub mediante el repositorio `seanlab007/FLUX.2-klein-4B`. Unifica generacion de imagen a partir de texto (text-to-image) y edicion de imagen con multiples referencias (image-to-image y multi-reference editing) en una unica arquitectura compacta, disenada para inferencia en menos de un segundo de extremo a extremo.

Su relevancia actual reside en que combina calidad competitiva con requisitos de hardware de consumo: el modelo cabe en aproximadamente 13 GB de VRAM y funciona en GPU como la RTX 3090 o la RTX 4070, ademas de ofrecer pesos abiertos bajo licencia Apache 2.0 para uso comercial. El checkpoint esta integrado en Diffusers mediante la clase `Flux2KleinPipeline` y en ComfyUI, lo que facilita su adopcion en flujos interactivos, despliegues de produccion y aplicaciones sensibles a la latencia.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified flow transformer (diffusion) |
| Parametros totales | 3.875.544.576 (aprox. 4B, segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explicita; los ejemplos usan bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tags: diffusers, safetensors, diffusion-single-file) |

Datos adicionales del repositorio: tamano de 23,7 GB, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-29. Pipeline declarado: image-to-image. Libreria: diffusers.

## Arquitectura y entrenamiento

El modelo es un rectified flow transformer de aproximadamente 4B de parametros que genera imagenes a partir de descripciones textuales y soporta edicion con multiples referencias. La familia FLUX.2 [klein] se presenta como la mas rapida de Black Forest Labs hasta la fecha, con inferencia de extremo a extremo en menos de un segundo segun la model card. El ejemplo de Diffusers emplea `guidance_scale=1.0` y `num_inference_steps=4` en bfloat16, lo que indica un checkpoint destilado para pocos pasos de muestreo.

No se han detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si menciona mitigaciones de seguridad: filtrado de datos de preentrenamiento para NSFW y CSAM (con colaboracion de la Internet Watch Foundation) y rondas de fine-tuning posteriores orientadas a bloquear ataques de text-to-image y image-to-image.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) con resoluciones configurables; el ejemplo oficial usa 1024x1024.
- Edicion de imagen (image-to-image) en el mismo modelo unificado.
- Edicion con multiples referencias (multi-reference editing).
- Generacion en muy pocos pasos (4 pasos en el ejemplo oficial) para inferencia de baja latencia.
- Renderizado de texto dentro de la imagen, aunque la propia model card advierte de posibles distorsiones o imprecisiones.
- Integracion con Diffusers (`Flux2KleinPipeline`), ComfyUI y la API de BFL.
- Soporte unicamente en ingles segun los metadatos.
- No se documentan capacidades de tool calling, agentes, audio, video ni vision mas alla de la edicion de imagen.

## Casos de uso

- Edicion interactiva de imagenes en herramientas creativas: el modelo unifica generacion y edicion en una sola inferencia de 4 pasos, lo que permite iterar sobre una imagen de referencia con latencias por debajo del segundo en GPU de consumo.
- Prototipado de activos visuales para desarrollo local: con menos de 14 GB de VRAM, se puede ejecutar en una estacion de trabajo con RTX 3090 o RTX 4070 sin depender de servicios en la nube.
- Generacion de variantes a partir de varias referencias: la capacidad de multi-reference editing permite mantener consistencia de estilo o sujeto entre imagenes para maquetas de producto o ilustracion.
- Despliegue en produccion con requisitos de baja latencia: la naturaleza destilada del checkpoint y su integracion en Diffusers lo hacen adecuado para servicios que priorizan el tiempo de respuesta.
- Flujos de trabajo en ComfyUI: al estar soportado oficialmente, se puede insertar en grafos de nodos para pipelines de edicion y generacion encadenados.
- Uso mediante API gestionada de BFL: cuando no se desea administrar infraestructura propia, el modelo esta disponible en la API de BFL con la misma familia de capacidades.
- Filtrado y moderacion de contenido generado: las mitigaciones documentadas (preentrenamiento y postentrenamiento) hacen que el modelo sea una base para aplicaciones con requisitos de seguridad, aunque no sustituyen a los controles propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas de rendimiento declaradas son cualitativas: inferencia de extremo a extremo en menos de un segundo y ejecucion en aproximadamente 13 GB de VRAM. No hay cifras comparativas de calidad (por ejemplo, FID, CLIP score o evaluaciones humanas) en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13 GB en bfloat16, segun la model card. No se documentan requisitos para otras cuantizaciones.
- GPU recomendadas: NVIDIA RTX 3090 o RTX 4070 y superiores. No se confirman requisitos para A100, H100 u otras GPU de datacenter.
- Uso en GPU de consumo: si, cabe en las RTX 3090 y 4070 mencionadas por el autor.
- Opciones de despliegue: Diffusers (`Flux2KleinPipeline`), ComfyUI y la API de BFL. La model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no se proporcionan cifras numericas; la model card afirma inferencia de extremo a extremo en menos de un segundo con 4 pasos de muestreo.
- Consideracion adicional: el repositorio ocupa 23,7 GB, por lo que se necesita espacio en disco acorde para descargar los pesos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks publicados para este checkpoint en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2 [klein] 4B (este) | Aprox. 4B | No disponible | Inferencia sub-segundo declarada; sin benchmarks publicados | Apache 2.0 | Hugging Face, Diffusers, ComfyUI, API BFL |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card no identifica modelos comparables de forma explicita. Cualquier comparacion con otros modelos de difusion de texto a imagen requeriria datos que no estan en la informacion disponible.

## Limitaciones y advertencias

- El modelo no esta disenado para proporcionar informacion factual.
- El texto renderizado en las imagenes puede ser inexacto o presentar distorsiones.
- Al ser un modelo estadistico, puede reproducir o amplificar sesgos presentes en los datos de entrenamiento.
- Puede fallar a la hora de seguir las instrucciones del prompt; el seguimiento depende en gran medida del estilo de prompting.
- Soporte de idioma limitado al ingles segun los metadatos; prompts en otros idiomas podrian degradar el resultado.
- No se documentan capacidades de razonamiento ni de tool calling; su alcance es la generacion y edicion de imagen.
- Uso fuera de alcance segun el autor: contenido ilegal, material de explotacion de menores, contenido enganoso o fraudulento, informacion personal identificable con fines lesivos, acoso, imagenes intime no consentidas o pornografia ilegal, y decisiones totalmente automatizadas de alto riesgo que afecten a derechos legales.
- Licencia Apache 2.0 permite uso comercial, pero la model card incluye recomendaciones de uso responsable que el usuario debe respetar al desplegar el modelo.
- Los datos de metadatos del Hub muestran 0 descargas y 0 likes, y el repositorio revisado es una copia de terceros (`seanlab007`) del checkpoint de Black Forest Labs; se recomienda verificar el origen y la integridad de los pesos antes de usarlo en produccion. El ejemplo de codigo apunta al repositorio oficial `black-forest-labs/FLUX.2-klein-4B`.
- El repositorio ocupa 23,7 GB, lo que exige recursos de almacenamiento significativos para descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/seanlab007/FLUX.2-klein-4B
- Repositorio oficial del modelo (referenciado en la model card): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Blog de Black Forest Labs: https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence
- API de BFL: https://bfl.ai
- Repositorio de codigo de referencia FLUX.2: https://github.com/black-forest-labs/flux2
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Diffusers: https://github.com/huggingface/diffusers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
