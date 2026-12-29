# Smyark/Epstein-lora

## Resumen

Smyark/Epstein-lora es un adaptador LoRA para generación de imágenes de texto a imagen construido sobre el modelo base runwayml/stable-diffusion-v1-5. Lo publica el usuario Smyark en Hugging Face y su propósito declarado en la model card es generar retratos de la persona ficticia o real designada con el token de instancia `<Epstein>`, un personaje público ampliamente asociado a un caso de explotación sexual de menores.

El repositorio utiliza la librería diffusers, se distribuye en formato safetensors y ocupa 3,6 GB. La model card incluye ejemplos de prompt con el token `<Epstein>` y una imagen de muestra de temática navideña. En el momento de la consulta acumula 544 descargas y 3 me gusta, con creación el 6 de noviembre de 2026 y última actualización el 28 de diciembre de 2026.

Su relevancia técnica es limitada: se trata de un LoRA de ajuste fino ligero sobre SD 1.5, una arquitectura de difusión latente de 2022. El interés periodístico o de auditoría es mayor que el técnico, dado el contenido sensible de la identidad representada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5, modelo de difusión latente texto a imagen |
| Parámetros totales | no disponible (el recuento de parámetros de la etiqueta no está verificado) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusión; los prompts se truncan por tokens del text encoder CLIP) |
| Tipos de cuantización | no disponible (pesos en safetensors; el modelo base admite fp16/fp32 y cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible (los prompts funcionan en inglés por el encoder CLIP del modelo base) |
| Licencia | no disponible |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA aplicado sobre runwayml/stable-diffusion-v1-5. Stable Diffusion 1.5 es un modelo de difusión latente con un autoencoder VAE, un encoder de texto CLIP ViT-L/14 y un UNet de atención cruzada que opera en un espacio latente de 4 canales a resolución 512x512. El LoRA inyecta matrices de bajo rango en capas de atención del UNet (y presumiblemente del text encoder, aunque no se especifica), lo que permite ajustar el modelo al concepto `<Epstein>` sin reentrenar los pesos completos.

No hay información en la model card sobre el conjunto de datos de entrenamiento, el número de pasos, el rank del LoRA, la tasa de aprendizaje ni si se usó regularización o captions automáticos. Tampoco se documenta si el entrenamiento empleó DreamBooth, fine-tuning estándar de LoRA o técnicas de regularización de concepto. La identidad visual del token `<Epstein>` corresponde a una persona pública menor de edad en el momento de los hechos que motivaron su notoriedad, lo que plantea problemas de uso de imagen y de seguridad de contenido.

## Capacidades

- Generación de imágenes de texto a imagen en resolución nativa de 512x512 (heredada de SD 1.5).
- Control mediante el token de instancia `<Epstein>`, que activa la identidad visual aprendida por el LoRA.
- Prompts positivos y negativos con pesos por token, como muestra la model card en el ejemplo de Santa.
- Estilización del personaje en escenas y contextos variables (ejemplos: "funny", "Sad", "plushie", "riding a bicycle", "Santa").
- Integración con la librería diffusers y pipelines de Stable Diffusion.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión de entrada ni audio.

## Casos de uso

- Experimentación con fine-tuning ligero de Stable Diffusion: sirve como ejemplo didáctico de cómo un LoRA de bajo rango modifica la identidad de un sujeto sin reentrenar el modelo base.
- Auditoría de contenido sensible en plataformas de modelos: permite evaluar cómo se identifican y filtran adaptadores LoRA que replican la imagen de personas reales, en particular menores de edad o víctimas de delitos.
- Investigación sobre memorización y privacidad en modelos de difusión: permite estudiar si un LoRA con pocas imágenes puede memorizar rasgos faciales de un individuo y qué mecanismos de defensa existen (filtrado de conceptos, ablación de tokens).
- Generación de ilustraciones satíricas o de prensa: solo en contextos editoriales legítimos, con revisión legal previa, para ilustrar reportajes sobre el caso con imágenes claramente etiquetadas como ficticias.
- Evaluación de sesgos y riesgos en generación de retratos de personas reales: útil para construir tests de red teaming de modelos de texto a imagen.
- Demostración de pipelines diffusers con LoRA: carga del adaptador mediante `load_lora_weights` y control de prompts para comparar el efecto del token frente a la identidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El LoRA en sí ocupa parte del repositorio de 3,6 GB; el modelo base SD 1.5 pesa aproximadamente 3,4 GB en fp16, por lo que la carga conjunta se sitúa en torno a los 3,6 GB en disco.
- VRAM estimada para inferencia a 512x512 en fp16: alrededor de 4-6 GB, según el pipeline y si se usan optimizaciones como attention slicing o xformers.
- GPU recomendadas: NVIDIA A100, H100, L4 o T4 para despliegue en producción; RTX 3090, RTX 4090 o similares de consumo para uso local.
- Cabe en GPU de consumo con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti) usando fp16 y atención eficiente.
- Opciones de despliegue: diffusers con `StableDiffusionPipeline` y `load_lora_weights`, ComfyUI, Automatic1111 (con extensión LoRA), Forge, InvokeAI; TGI no aplica a difusión en su forma habitual.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia general de SD 1.5 en fp16, típicamente 2-5 segundos por imagen 512x512 en una RTX 4090 con 20-30 pasos, dependiendo del scheduler.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Token de activación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smyark/Epstein-lora | LoRA | SD 1.5 | `<Epstein>` | no disponible | Hugging Face |
| Ajustes LoRA de personas reales (p. ej. LoRA de celebridades, DreamBooth) | LoRA | SD 1.5 o SDXL | token específico | normalmente CreativeML OpenRAIL-M o MIT | Hugging Face, Civitai |
| runwayml/stable-diffusion-v1-5 | Modelo base completo | n/a | n/a | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos de rendimiento comparados ni de alternativas con el mismo token de instancia, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Contenido sensible: el modelo está entrenado para replicar la imagen de una identidad pública vinculada a un caso de abuso sexual de menores. Su uso puede vulnerar derechos de imagen y la normativa de protección de menores en España y la UE.
- Sesgo y riesgo de alucinación: como todo SD 1.5 con LoRA, puede generar anatomía incorrecta, rasgos inconsistentes y artefactos, y hereda los sesgos demográficos y estéticos del modelo base.
- Limitaciones de contexto y resolución: nativo 512x512, degrada a resoluciones superiores sin upscalers o ControlNet; los prompts en idiomas distintos del inglés se procesan a través de CLIP, con peor adherencia.
- Licencia: no disponible. La licencia del LoRA no está declarada; la del modelo base es CreativeML OpenRAIL-M, con restricciones de uso. No se puede asumir uso comercial sin verificar con el autor.
- Restricciones de producción: no se recomienda desplegarlo en servicios públicos sin filtros de contenido y verificación legal; riesgos de abuso de imagen y de reputación de la plataforma.
- Reproducibilidad: la model card no detalla semillas, scheduler, CFG ni pasos; los resultados de los ejemplos no son reproducibles con la información suministrada.
- Calidad técnica: es un LoRA de bajo rango sobre SD 1.5, no un modelo actual; su calidad fotográfica y de adherencia a prompts es inferior a SDXL o a modelos de difusión de última generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smyark/Epstein-lora
- Modelo base: https://huggingface.co/runwayml/stable-diffusion-v1-5
- Librería diffusers: https://github.com/huggingface/diffusers
- Documentación de LoRA en diffusers: https://huggingface.co/docs/diffusers/using-diffusers/loading_adapters
- Ejemplo de imagen de muestra: https://huggingface.co/Smyark/Epstein-lora/resolve/main/images/epstein-santa.png
