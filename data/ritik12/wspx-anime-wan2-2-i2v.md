# ritik12/wspx-anime-wan2.2-i2v

## Resumen

wspx-anime-wan2.2-i2v es una variante experimental de Wan-AI/Wan2.2-I2V-A14B-Diffusers, un modelo de generacion de video a partir de imagen (image-to-video) desarrollado por Alibaba. La modificacion la firma el usuario ritik12 y consiste en la edicion de seis tensores convolucionales del codificador de imagen del VAE, realizada por un agente autonomo (GPT-6.3 Astra) mediante edicion de pesos sin gradientes, sin reentrenamiento ni ejemplos externos.

El objetivo declarado es empujar el modelo base hacia un estilo anime cuando el prompt lo solicita, manteniendo el movimiento de la escena. El resultado es un artefacto de investigacion, no un modelo de produccion: el efecto mas consistente es un aspecto pictorico tipo oleo que aparece con o sin peticion de anime, y el prompt de anime anade lineas dibujadas encima. Los fondos pierden detalle y el primer fotograma se degrada.

La relevancia radica en la metodologia: demuestra que se puede alterar el comportamiento estetico de un pipeline de difusion de 14.000 millones de parametros editando solo 6,75 millones de valores (aproximadamente el 0,02 % de los parametros del pipeline) en el VAE, con el resto de ficheros byte a byte identicos al upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion image-to-video Wan2.2 con dos transformers de 14B (high-noise y low-noise), VAE causal 3D y text encoder UMT5-XXL |
| Parametros totales | 14.288.901.184 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de video; ventana definida por num_frames) |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; los pesos se distribuyen en safetensors, VAE en float32 y transformers en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Diffusers) |
| Tamano del repositorio | 126,2 GB |
| Resolucion de ejemplo | 1280 x 720, 81 fotogramas a 16 fps |
| Pasos de inferencia de referencia | 40, guidance_scale 3,5, seed 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura completa de Wan2.2-I2V-A14B: un pipeline de difusion para image-to-video con dos transformers de 14.000 millones de parametros (uno para ruido alto y otro para ruido bajo), un text encoder UMT5-XXL y un VAE con codificador y decodificador causales 3D. No hay reentrenamiento: los transformers, el decodificador del VAE y el text encoder son identicos al upstream (revision 596658f), verificado por SHA-256.

La unica diferencia son seis tensores del codificador de imagen del VAE: `encoder.down_blocks.7.conv2.weight`, `encoder.down_blocks.9.conv2.weight`, `encoder.down_blocks.10.conv2.weight`, `encoder.mid_block.resnets.0.conv2.weight`, `encoder.mid_block.resnets.1.conv2.weight` y `encoder.conv_out.weight`. Solo se escribio el slice temporal actual de cada kernel causal 3 x 3 x 3, lo que suma 6,75 millones de valores. La edicion la realizo un agente autonomo con una fotografia, un prompt de anime y cinco sesiones en una H100, sin backpropagation, sin descenso de gradiente, sin ejemplos externos y sin modelos profesor. El agente inspeccionaba la arquitectura, medía activaciones, ejecutaba Python, editaba pesos, renderizaba clips y hacia rollback mediante control de versiones de wspx, evaluando cada clip visualmente.

## Capacidades

- Generacion de video a partir de una imagen (image-to-video) con movimiento coherente de la escena.
- Transferencia estetica hacia estilo anime cuando el prompt lo solicita: diseno de personaje anime, cel shading y line art limpio.
- Efecto pictorico tipo oleo sobre fotografias de personas, presente tanto con prompt de anime como sin el.
- Control fino mediante prompt positivo y negativo (el autor recomienda un negative prompt extenso con terminos como photorealistic, 3D render, CGI, blurry, deformed face, etc.).
- Generacion a 1280 x 720 con 81 fotogramas a 16 fps.
- Compatibilidad directa con el pipeline `WanImageToVideoPipeline` de Diffusers.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada mas alla de la imagen inicial.

## Casos de uso

- Investigacion en edicion de espacio de pesos: el modelo sirve como caso reproducible para estudiar como cambios minimos en el VAE alteran la estetica de salida de un pipeline de difusion de video, con trazas y datos publicados en GitHub.
- Prototipado de filtros esteticos para video: aplicar un look pictorico o de anime a clips cortos generados desde una imagen fija, por ejemplo para pruebas de concepto de contenido estilizado.
- Generacion de animaticos y storyboards: convertir una ilustracion o fotografia en un plano animado de 81 fotogramas para previsualizar una secuencia antes de producirla.
- Experimentos academicos de agentes autonomos: el repositorio incluye trazas del agente, reportes y mediciones que permiten replicar el proceso de busqueda de ediciones de pesos.
- Evaluacion comparativa de pipelines I2V: al ser byte a byte identico al upstream salvo el VAE, permite aislar el efecto del codificador de imagen en la calidad y el estilo del video generado.
- Demostraciones de investigacion sobre estilizacion: generar clips con prompt de anime a partir de fotografias para ilustrar el efecto de la edicion, siempre con la advertencia de que es un artefacto de investigacion y no un modelo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta evaluaciones cualitativas (comparativas de fotogramas entre el modelo base y el editado con la misma fotografia, prompt, seed y ajustes) y mediciones en el repositorio de GitHub, pero no tablas de metricas estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de generacion de video.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica que con `enable_model_cpu_offload()` puede ejecutarse con menos memoria y que `pipe.to("cuda")` requiere una GPU de 80 GB o mas.
- GPU recomendadas: H100 de 80 GB para la configuracion completa sin offload; el autor renderizo todos los resultados en una unica H100 con vLLM-Omni 0.34.0.
- GPU de consumo: no se documenta soporte en GPUs consumer; el tamano del pipeline (dos transformers de 14B mas VAE y text encoder) hace inviable la carga completa en VRAM consumer sin cuantizacion, que no esta documentada.
- Opciones de despliegue: Diffusers (`WanImageToVideoPipeline` con `AutoencoderKLWan`) y vLLM-Omni 0.34.0; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conocen los ajustes de render (1280 x 720, 81 fotogramas, 16 fps, 40 pasos, guidance 3,5, seed 0) pero no tiempos medidos.
- Nota de despliegue: si ya se dispone del modelo base, basta cargar solo el VAE de este repositorio y pasarlo a `WanImageToVideoPipeline.from_pretrained("Wan-AI/Wan2.2-I2V-A14B-Diffusers", vae=vae, ...)`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wspx-anime-wan2.2-i2v | 14.288.901.184 | Video 1280 x 720, 81 fotogramas a 16 fps | Apache 2.0 | Hugging Face (60 descargas) | Edicion de 6 tensores del VAE sobre Wan2.2-I2V-A14B |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers | 14.288.901.184 | Igual que el anterior | Apache 2.0 | Hugging Face (upstream) | Modelo base sin edicion; mantiene el aspecto fotografico |
| Otros modelos I2V de la familia Wan2.2 | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo de produccion para anime: ningun test convirtio una escena completa a anime.
- Los fondos pierden detalle y el primer fotograma se degrada.
- El efecto mas consistente es un aspecto pictorico tipo oleo que aparece con o sin peticion de anime; el prompt de anime anade lineas dibujadas encima.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Wan2.2 hereda los del modelo base, no evaluados aqui.
- Riesgo de alucinacion y artefactos: el propio autor recomienda un negative prompt amplio para mitigar caras deformadas, manos distorsionadas, parpadeo, jitter y fotogramas congelados.
- Limitacion de idioma: solo ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento subyacentes pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Caveat de reproducibilidad: los renders del autor se hicieron con vLLM-Omni 0.34.0 y no se ha comparado la salida de Diffusers con esos renders.
- El modelo se creo el 15 de diciembre de 2026 y se actualizo el 18 de diciembre de 2026; el ecosistema de referencia (Wan2.2) puede haber evolucionado desde entonces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ritik12/wspx-anime-wan2.2-i2v
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Revision upstream de referencia: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers/tree/596658fd9ca6b7b71d5057529bbf319ecbc61d74
- Blog post: https://ritik.io/blog/art-of-weight-space-programming/
- GitHub con trazas, datos y codigo: https://github.com/RITIK-12/wspx-anime
- Repositorio wspx: https://github.com/RITIK-12/wspx
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Paper referenciado en los tags: arxiv:2503.20314
