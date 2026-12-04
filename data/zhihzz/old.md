# zhihzz/old

## Resumen

`zhihzz/old` es un adaptador LoRA para generación de imágenes texto-a-imagen construido sobre `stabilityai/stable-diffusion-xl-base-1.0` (SDXL). Lo publica el usuario zhihzz en Hugging Face y se distribuye en formato diffusers, con un tamaño de repositorio de 2,0 GB. No se trata de un modelo base autónomo: requiere cargar SDXL como modelo principal y aplicar los pesos LoRA como adaptador. El autor lo entrenó sobre un dataset propio denominado `zhihzz/nanowires12`, presumiblemente para capturar un estilo o concepto concreto.

La relevancia de esta ficha es limitada: el repositorio tiene 8 descargas y 0 likes, la model card es la plantilla autogenerada por el script de entrenamiento (con secciones `[TODO]` sin completar) y no se publican métricas, composición del dataset ni ejemplos de prompt. Es, por tanto, un experimento personal de fine-tuning más que un modelo listo para producción.

Aun así, resulta útil como referencia de cómo se estructura un LoRA de SDXL en diffusers, qué licencia arrastra (CreativeML OpenRAIL-M) y qué requisitos de hardware implica su despliegue junto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, un UNet diffusion transformer con text encoders CLIP |
| Parametros totales | No disponible (el LoRA es un adaptador; el modelo base SDXL ronda los 3.500 millones de parámetros, dato no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; resolución nativa de SDXL, 1024x1024) |
| Tipos de cuantizacion | No disponible en la model card; el ecosistema diffusers permite fp16, bf16 y cuantizaciones de la comunidad, pero no se documentan aquí |
| Idiomas soportados | No disponible (los prompts dependen del text encoder CLIP de SDXL; la model card no lo especifica) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | Safetensors dentro de un repositorio diffusers (tamaño de repo: 2,0 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre SDXL base 1.0. Según la model card, el LoRA del text encoder está desactivado (`LoRA for the text encoder was enabled: False`), por lo que el ajuste se aplica únicamente al UNet. El entrenamiento utilizó el VAE `madebyollin/sdxl-vae-fp16-fix`, una variante del VAE de SDXL pensada para evitar desbordamientos numéricos en precisión fp16.

El dataset de entrenamiento es `zhihzz/nanowires12`, del que no se ofrece número de imágenes, resolución, composición ni proceso de captura. Tampoco se documentan hiperparámetros (rango del LoRA, learning rate, pasos, scheduler), técnica de regularización ni si hubo validación con prompts de retención. La model card conserva los marcadores `[TODO]` del script automático, de modo que no hay información verificable sobre la calidad o el alcance del ajuste.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada por el estilo o concepto aprendido en el dataset `nanowires12`.
- Compatible con el pipeline `StableDiffusionXLPipeline` de diffusers al cargar el LoRA con `load_lora_weights`.
- Funciona con el VAE fp16-fix, lo que facilita la inferencia en precisión media sin artefactos por overflow.
- No incluye LoRA de text encoder, por lo que la interpretación de prompts recae íntegramente en el CLIP original de SDXL.
- No se documentan capacidades de inpainting, controlnet, edición o composición multi-imagen.
- No hay soporte declarado de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusión).
- Capacidades multilingües: no disponibles; dependen del text encoder de SDXL y no se especifican en la ficha.

## Casos de uso

- Exploración de estilo personal: cargar el LoRA sobre SDXL en diffusers para generar variaciones de un concepto visual concreto (por ejemplo, un motivo recurrente del dataset `nanowires12`) y evaluar si el ajuste captura el estilo deseado.
- Prototipado rápido de ilustraciones: usar el adaptador en un script local con `StableDiffusionXLPipeline` para producir bocetos de 1024x1024 antes de encargar arte final.
- Pruebas de integración en pipelines diffusers: servir de ejemplo mínimo para verificar que un flujo de carga de LoRA, VAE fp16-fix y scheduler funciona en un entorno concreto.
- Generación de material de referencia para diseño: crear un banco de imágenes de un estilo concreto para moodboards o presentaciones internas.
- Investigación sobre fine-tuning de difusión: comparar el efecto de un LoRA entrenado con el text encoder congelado frente a variantes que sí lo ajustan.
- Docencia y demos: mostrar en un taller cómo se aplica un adaptador LoRA sobre SDXL y qué limitaciones aparecen cuando el dataset es pequeño y no documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye FID, CLIP score, comparativas visuales ni evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada: SDXL en fp16 requiere del orden de 8-10 GB para inferencia; añadir el LoRA apenas incrementa el consumo (los adaptadores son pequeños frente a los 2,0 GB del repo, que incluyen los pesos LoRA y posiblemente artefactos de entrenamiento).
- GPU recomendadas: A100 o H100 para lotes grandes y baja latencia; RTX 4090 (24 GB) para inferencia cómoda a 1024x1024.
- GPU de consumo: cabe en RTX 3090, RTX 4080 y RTX 4090 sin cuantización; en GPUs de 8 GB puede requerir `enable_model_cpu_offload` o `enable_sequential_cpu_offload` de diffusers.
- Opciones de despliegue: diffusers (principal), ComfyUI y Automatic1111/Forge mediante carga de LoRA; no se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no aplican a difusión).
- Latencia y throughput: no disponibles; dependen del hardware y del número de pasos del scheduler, que no se especifica.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhihzz/old | LoRA SDXL | SDXL 1.0 | 1024x1024 | CreativeML OpenRAIL-M | Hugging Face, 8 descargas |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo base | — | 1024x1024 | CreativeML OpenRAIL-M | Hugging Face, ampliamente usado |
| Adaptadores LoRA de la comunidad sobre SDXL | LoRA SDXL | SDXL 1.0 | 1024x1024 | Variable (habitualmente OpenRAIL-M) | Hugging Face, Civitai |
| FLUX.1-dev (alternativa generativa) | Modelo base | — | 1024x1024 | FLUX.1-dev Non-Commercial | Hugging Face |

No se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Model card incompleta: secciones `[TODO]` sin rellenar, sin ejemplos de prompt ni instrucciones de uso verificadas.
- Dataset de entrenamiento no documentado (`zhihzz/nanowires12`): se desconoce su tamaño, procedencia y posibles sesgos.
- Riesgo de sobreajuste al concepto entrenado y de degradación de la diversidad de salidas fuera de ese dominio.
- Sin LoRA en el text encoder: la fidelidad al prompt depende solo de SDXL base, lo que puede limitar el control fino del estilo.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (prohibición de usos dañinos, obligación de incluir la licencia y sus restricciones aguas abajo). Conviene revisar el texto completo antes de desplegar.
- Sin garantías de calidad ni mantenimiento: 0 likes, 8 descargas y sin actividad posterior documentada.
- Posible contenido generado no seguro o sesgado heredado del modelo base SDXL; no se documentan mitigaciones.
- No apto como sustituto de un modelo de propósito general: es un adaptador de estilo, no un generador versátil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhihzz/old
- Modelo base SDXL 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- VAE fp16-fix utilizado en entrenamiento: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Dataset de entrenamiento (referenciado en la model card): https://huggingface.co/datasets/zhihzz/nanowires12
- Documentación de diffusers para LoRA: https://huggingface.co/docs/diffusers/using-diffusers/loading_adapters
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
