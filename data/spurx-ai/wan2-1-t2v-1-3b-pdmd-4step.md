# SpurX-ai/Wan2.1-T2V-1.3B-PDMD-4step

## Resumen

SpurX-ai/Wan2.1-T2V-1.3B-PDMD-4step es un checkpoint destilado del denoiser de Wan2.1 T2V 1.3B, un modelo de generacion de video texto-a-video desarrollado originalmente por Wan-AI (Alibaba). El modelo lo han destilado los autores SpurX / Countdn AI (Chase, Charlie y WJJEON) mediante *projected distribution matching* (PDMD), una tecnica de destilacion de modelos de difusion que reduce el numero de pasos de muestreo necesarios para generar un video.

El resultado es un denoiser completo (no un LoRA ni un pipeline independiente) de 1.418.996.800 parametros en FP32 que genera video con 4 pasos Euler y CFG 1, frente a las decenas de pasos que requiere tipicamente el modelo base. Esto reduce de forma drastica el coste de inferencia y hace viable la generacion de video en GPUs de consumo, manteniendo la resolucion de 832 x 480, 81 fotogramas y 16 fps.

Es relevante ahora porque los modelos de difusion de video sufren una latencia muy alta por la cantidad de pasos de denoising; la destilacion a 4 pasos con distribucion emparejada permite aproximar la calidad del modelo original con una fraccion del coste computacional. El entrenamiento acumula 971 actualizaciones sobre el denoiser del modelo base Wan2.1 T2V 1.3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser de difusion (diT) de Wan2.1 T2V 1.3B, destilado con projected distribution matching (PDMD) |
| Parametros totales | 1.418.996.800 (solo denoiser; text encoder, tokenizer y VAE se cargan del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de condicionamiento por prompt de texto) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch state dict), archivo `wan-1.3b-pdmd-971.pt` |

## Arquitectura y entrenamiento

El modelo es una destilacion del denoiser de Wan2.1 T2V 1.3B, un modelo de difusion texto-a-video de Wan-AI. La destilacion se ha realizado con *projected distribution matching* (PDMD), una variante de *distribution matching distillation* en la que el estudiante se entrena para igualar la distribucion del teacher en el espacio de datos en lugar de solo la perdida de denoising por paso. El entrenamiento completo del checkpoint consta de 971 actualizaciones del student y produce un state dict completo de 1.418.996.800 parametros en FP32.

El checkpoint es un denoiser modificado completo: no es un LoRA ni un pipeline de Diffusers autonomo. La inferencia carga el codigo del text encoder, el tokenizer y el VAE desde el modelo base `Wan-AI/Wan2.1-T2V-1.3B` (revision `37ec512624d61f7aa208f7ea8140a131f93afc9a`). El sampler por defecto emplea 4 pasos Euler con CFG 1, resolucion 832 x 480, 81 fotogramas y 16 fps. El entrenamiento se hizo con prompts de texto provenientes del archivo `vidprom_filtered_extended.txt` del repositorio de Self-Forcing. No se detallan en la model card el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de video texto-a-video a partir de un prompt de texto.
- Inferencia en 4 pasos Euler con CFG 1, lo que reduce la latencia frente al modelo base.
- Resolucion de 832 x 480, 81 fotogramas y 16 fps en la configuracion por defecto.
- Carga y verificacion de integridad del checkpoint mediante SHA-256 (`a1b3fa1d1f8aacb797232e3208d2000a2b5ab1ad83ab82e0945d67cf807ef15f`).
- Uso con dos prompts de texto como condicionamiento, sin soporte documentado de tool calling ni de agentes.
- No soporta vision ni audio como entrada; el pipeline es estrictamente texto-a-video.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion rapida de prototipos de video publicitario: el modelo produce clips de 832 x 480 y 16 fps en solo 4 pasos, lo que permite iterar sobre prompts en tiempos de segundos y no de minutos, util para equipos de diseno que evaluan varias ideas antes de renderizar en alta calidad.
- Previsualizacion de storyboards en produccion audiovisual: se pueden generar 81 fotogramas (aproximadamente 5 segundos a 16 fps) por prompt para validar planos y transiciones antes de pasar a un modelo de mayor resolucion.
- Generacion de video en GPUs de consumo: al reducir el denoising a 4 pasos, el modelo puede ejecutarse en estaciones con una sola GPU de consumo, lo que acerca la generacion de video a laboratorios de investigacion con presupuesto limitado.
- Investigacion en destilacion de difusion: el checkpoint sirve como punto de referencia para reproducir y comparar tecnicas PDMD frente a otras destilaciones (*consistency distillation*, *adversarial diffusion distillation*), con un pipeline reproducible y verificado por SHA-256.
- Dataset sintetico de video para entrenar modelos downstream: se pueden generar clips con prompts controlados de forma masiva y barata, util para aumentacion de datos en tareas de segmentacion o deteccion de video.
- Educacion y demostraciones: al cargar el text encoder, tokenizer y VAE del modelo base y usar el repositorio de inferencia oficial, es sencillo crear demos interactivas de texto-a-video en notebooks con CUDA.
- Evaluacion de sensibilidad a prompts en motion: la model card advierte de que 4 pasos pueden alterar el movimiento y los detalles finos, por lo que este checkpoint es util para estudiar la relacion entre numero de pasos y calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el checkpoint del denoiser ocupa 5.7 GB en FP32 y hay que sumar el text encoder, el tokenizer y el VAE del modelo base.
- GPU recomendadas: no se especifican; el README solo indica que la inferencia se ejecuta en una maquina con CUDA mediante el repositorio `SpurX-ai/Wan2.1-PDMD`.
- GPU de consumo: no confirmado. El checkpoint se publica en FP32 y no se documentan pesos cuantizados ni en FP16/BF16, por lo que la carga completa requiere al menos una GPU con mas de 5.7 GB de VRAM solo para el denoiser, mas la memoria de los componentes del modelo base.
- Opciones de despliegue: el despliegue documentado es mediante el repositorio `SpurX-ai/Wan2.1-PDMD` (script `run.sh infer wan`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje sino un denoiser de difusion.
- Latencia y throughput estimados: no disponibles; solo se indica que el sampler usa 4 pasos Euler y CFG 1.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de inferencia | Resolucion / frames | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpurX-ai/Wan2.1-T2V-1.3B-PDMD-4step | 1.418.996.800 (denoiser) | 4 | 832 x 480, 81 frames, 16 fps | Apache 2.0 | Hugging Face, 0 descargas |
| Wan-AI/Wan2.1-T2V-1.3B (base) | no disponible | no disponible (modelo base sin destilar) | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos texto-a-video de ~1.3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un producto listo para produccion; la propia model card lo declara como tal.
- El uso de solo 4 pasos puede alterar el movimiento y los detalles finos respecto al modelo base Wan2.1 T2V 1.3B.
- No es un LoRA ni un pipeline autonimo de Diffusers: requiere cargar text encoder, tokenizer y VAE del modelo base, y usar el repositorio de inferencia oficial.
- El ejemplo por defecto del repositorio de entrenamiento ejecuta 100 actualizaciones y no reproduce el entrenamiento de 971 actualizaciones que genero este checkpoint.
- Riesgo de alucinacion visual y de incoherencias de movimiento no cuantificado en la model card.
- Idiomas soportados no disponibles; no hay garantia de calidad multilingue.
- Sesgos conocidos: no disponibles.
- En el momento de la consulta el repositorio no tiene descargas ni likes registrados, por lo que el ecosistema de usuarios y verificacion externa es muy limitado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso del modelo base y del codigo de inferencia puede estar sujeto a sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpurX-ai/Wan2.1-T2V-1.3B-PDMD-4step
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Repositorio de entrenamiento e inferencia: https://github.com/SpurX-ai/Wan2.1-PDMD
- Archivo de prompts de entrenamiento: https://huggingface.co/gdhe17/Self-Forcing/blob/2f8b779212da279d212c22a509b66ad6552f350e/vidprom_filtered_extended.txt
- Autores: https://huggingface.co/choyongchae, https://huggingface.co/jwchoi123, https://huggingface.co/wjjeon
- Licencia Apache 2.0: https://huggingface.co/SpurX-ai/Wan2.1-T2V-1.3B-PDMD-4step/blob/main/LICENSE.txt
