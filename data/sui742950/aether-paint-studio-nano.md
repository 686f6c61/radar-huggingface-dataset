# Sui742950/Aether-Paint-Studio-Nano

## Resumen

Aether Paint Studio Nano (APS Nano) es un modelo de difusión de tipo DDPM (Denoising Diffusion Probabilistic Model) entrenado desde cero en PyTorch por S.P Devs y S.K.S Devs. Se presenta como el motor visual nativo v0.1 del espacio multimodal Aether Studio, pensado para emparejarse con el modelo de lenguaje Aether 634M Instruct. Genera imágenes RGB condicionadas por prompt a una resolución nativa de 64x64 píxeles.

El modelo destaca por su tamaño extremadamente reducido (unos 6,9 millones de parámetros según la model card; los metadatos del Hub indican 3.422.083 pesos), lo que permite ejecutarlo en CPU o en GPUs de gama de entrada sin requisitos relevantes de VRAM. Su propósito es educativo y de investigación: sirve como implementación transparente y reproducible de un pipeline de difusión completo con Classifier-Free Guidance, no como generador de imágenes fotorrealistas.

La relevancia actual es limitada dado su alcance (10 categorías de STL-10, resolución 64x64, salidas borrosas), pero resulta útil como base didáctica de difusión y como punto de partida para fine-tuning o entrenamiento adicional con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de denoising en 3 etapas con embeddings sinusoidales de tiempo y prompt |
| Parametros totales | ~6,90 M (6.903.427 según model card); 3.422.083 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusión) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (prompts por categoría en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); repo con `safetensors` en tags |

## Arquitectura y entrenamiento

APS Nano es un DDPM con un U-Net de denoising de 3 etapas que incorpora embeddings sinusoidales para el paso de tiempo y para el prompt. Utiliza un schedule lineal de difusión con 300 timesteps y Classifier-Free Guidance (CFG) para la generación condicionada. La salida nativa es de 64x64 RGB (3 canales), con opción de reescalado a 256x256 para visualización.

El entrenamiento se realizó íntegramente desde cero en PyTorch sobre el dataset STL-10 (imágenes RGB nativas de 96x96 reescaladas a 64x64). La model card no detalla el número de tokens o pasos de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de ajuste adicional como RLHF o DPO (no aplicables en un modelo de difusión). El autor indica que el modelo puede reentrenarse con imágenes adicionales para mejorar la calidad o adaptarlo a un estilo propio.

## Capacidades

- Generación de imágenes condicionada por prompt a 64x64 RGB con CFG configurable (por ejemplo, `cfg_scale=4.5`).
- Soporte de 10 categorías visuales de STL-10: airplane, bird, car, cat, deer, dog, horse, monkey, ship y truck.
- Re escalado de salida a 256x256 para visualización.
- Ejecución en CPU y GPUs de gama de entrada sin requisitos altos de VRAM.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas ni de modo de razonamiento.
- No es un modelo de visión-lenguaje ni de audio; es un generador de imágenes.

## Casos de uso

- Docencia y aprendizaje de difusión: el modelo permite estudiar de extremo a extremo un DDPM con CFG (schedule lineal, 300 timesteps, U-Net de 3 etapas) en un entorno de bajo coste computacional, ejecutándose en CPU.
- Prototipado de pipelines de generación: sirve como referencia mínima para validar código de inferencia, carga de pesos y preprocesado de prompts antes de escalar a modelos de difusión mayores.
- Fine-tuning con datos propios: el autor sugiere reentrenar con imágenes adicionales para adaptar el modelo a un estilo o conjunto de categorías concreto, partiendo de una base ya entrenada.
- Generación de miniaturas o placeholders: para aplicaciones que requieren imágenes de baja resolución (64x64) en categorías genéricas (animales, vehículos, etc.) sin requisitos de fotorrealismo.
- Integración en el espacio Aether Studio: como motor visual nativo emparejado con Aether 634M Instruct para flujos multimodales experimentales de texto a imagen.
- Investigación sobre eficiencia en difusión: análisis comparativo de calidad frente a tamaño de modelo y número de timesteps en un régimen de parámetros muy reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~6,9 M de parámetros y resolución 64x64, el modelo cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: inferencia en PyTorch puro mediante el helper `aps_nano` y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. Como referencia estructural, APS Nano se sitúa en la categoría de DDPM de juguete o didáctico (resolución 64x64, ~7 M de parámetros, dataset STL-10), muy por debajo en escala de modelos de difusión de propósito general como Stable Diffusion (cientos de millones a miles de millones de parámetros, resolución 512x512 o superior). No se han encontrado en la información proporcionada modelos comparables concretos con los que tabular parámetros, contexto y licencia; por tanto, la comparativa detallada se considera no disponible.

## Limitaciones y advertencias

- Resolución nativa muy baja (64x64) y ~6,9 M de parámetros: las salidas son formas suaves y composiciones de color, no fotorrealismo de alta definición.
- El propio autor reconoce que las imágenes pueden resultar borrosas en ocasiones.
- Solo cubre 10 categorías de STL-10; no generaliza a prompts abiertos ni a conceptos fuera de esas clases.
- No hay datos sobre sesgos del dataset STL-10 ni evaluación de sesgo del modelo; se recomienda precaución en contextos sensibles.
- Riesgo de alucinación visual inherente a modelos de difusión de baja capacidad: la imagen generada no garantiza fidelidad semántica al prompt.
- Licencia Apache 2.0: permite uso comercial con atribución; el autor solicita acreditar a Aether Paint Studio Nano.
- Repo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No dispone de pipeline declarado en el Hub ni de idiomas documentados; la integración depende del helper `aps_nano` referenciado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Sui742950/Aether-Paint-Studio-Nano
- Modelo emparejado (Aether 634M Instruct): https://huggingface.co/Sui742950/Aether-634M-Instruct
- Dataset STL-10 (referenciado en la model card): no se proporciona enlace directo en la información disponible.
