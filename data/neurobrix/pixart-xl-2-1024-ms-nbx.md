# Neurobrix/PixArt-XL-2-1024-MS-nbx

## Resumen

PixArt-XL-2-1024-MS-nbx es una redistribución del modelo PixArt-XL-2-1024-MS de PixArt-alpha, publicada por Neurobrix en formato NBX (biblioteca `neurobrix`) con kernels Triton para inferencia local. El modelo original es un transformer de difusión (DiT, Diffusion Transformer) especializado en generación de imágenes texto-a-imagen a resolución 1024x1024, con el sufijo "MS" indicando entrenamiento multi-aspecto y multi-resolución.

El modelo resuelve la tarea de síntesis de imágenes condicionada por prompt de texto, con una arquitectura compacta de aproximadamente 0,6 mil millones de parámetros, lo que lo posiciona como una alternativa eficiente frente a difusores U-Net más pesados. La versión de Neurobrix es relevante porque empaqueta los pesos en su formato NBX propio con kernels Triton, orientado a despliegue local sin depender del stack estándar de PyTorch Diffusers.

El repositorio ocupa 23,4 GB y el acceso está restringido: es necesario aceptar las condiciones de Hugging Face antes de descargarlo. La licencia heredada es OpenRAIL++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con aten cion multi-cabeza y condicionamiento por cross-attention |
| Parametros totales | Aproximadamente 0,6 mil millones (arquitectura PixArt-XL) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (encoder de texto T5-XXL con 120 tokens de prompt segun el modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en ingles segun el modelo base) |
| Licencia | OpenRAIL++ |
| Formato de pesos | Formato propietario NBX; el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura heredada del modelo base es un Diffusion Transformer (DiT) que procesa latentes de imagen mediante bloques de auto-atención y cross-attention con embeddings de texto generados por un encoder T5-XXL. El entrenamiento de PixArt-XL-2-1024-MS se realizó sobre el dataset de PixArt-alpha con múltiples resoluciones y proporciones de aspecto (de ahí el sufijo "MS", multi-scale). El modelo opera con un VAE (según información del modelo base) y un scheduler de difusión estándar.

La versión de Neurobrix añade la capa de compatibilidad con su runtime propio mediante kernels Triton, ofreciendo un camino alternativo de inferencia local. No se dispone de información específica sobre reentrenamiento, fine-tuning adicional ni técnicas como RLHF en la información proporcionada; el modelo surge de una conversión del checkpoint base `PixArt-alpha/PixArt-XL-2-1024-MS`.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024x1024 y varias proporciones de aspecto.
- Condicionamiento mediante prompts de texto en inglés (típicamente limitados a ~120 tokens por el encoder T5).
- Inferencia local mediante biblioteca `neurobrix` con kernels Triton.
- Compatible con la pipeline `text-to-image` de Hugging Face para descubrimiento y carga.
- No incluye capacidades de visión (image-to-image, inpainting, control) en la información disponible.
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplica (modelo generativo de imagen).
- Capacidades multilingües: no disponible.

## Casos de uso

- Prototipado rápido de ilustraciones para documentación técnica: el modelo genera imágenes 1024x1024 condicionadas por prompt, útil para portadas y diagramas conceptuales sin requerir GPUs de gran capacidad.
- Generación de fondos y assets para interfaces: la resolución nativa y las múltiples proporciones de aspecto permiten producir banners y avatares ajustados a distintos formatos de UI.
- Herramientas de diseño asistido en local: la integración por Triton y runtime NBX facilita ejecutar el modelo en estaciones de trabajo sin conexión a servicios externos de generación de imágenes.
- Aumento de datos sintéticos para entrenamiento de clasificadores: el modelo puede producir un volumen amplio de imágenes etiquetadas a partir de prompts para tareas de visión que escasean de datos.
- Mura les y piezas creativas: con prompts bien detallados se logran composiciones artísticas utilizables en proyectos creativos personales.
- Educación y demostraciones de difusión: su tamaño reducido y arquitectura DiT lo hacen práctico para enseñar pipelines de difusión sin requerir hardware empresarial.
- Evaluación comparativa de estrategias de inferencia: la distribución Triton permite medir latencia y rendimiento con distintos schedulers y pasos de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio completo: 23,4 GB en disco según el tamaño informado de la repo (puede incluir pesos en varias precisiones).
- VRAM estimada para inferencia: no disponible de forma específica para la versión NBX. Considerando la arquitectura base (~0,6B parámetros DiT más T5-XXL y VAE), se espera un consumo típico en el entorno de 12-16 GB en fp16, menor con cuantización (no confirmado).
- GPUs recomendadas: no especificadas. Por tamaño, es viable en tarjetas consumer de gama alta como RTX 4090 o RTX 3090, y también en A100/H100 si se busca más margen y throughput.
- Cabría en GPU consumer: previsiblemente sí en RTX 3090/4090 y modelos con ≥12 GB; no hay confirmación oficial.
- Opciones de despliegue: biblioteca `neurobrix` (con kernels Triton) es la vía principal. El modelo base se puede desplegar con Diffusers; no consta soporte de vLLM, llama.cpp, Ollama o TGI (incompatibles con difusión de imágenes).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|
| PixArt-XL-2-1024-MS-nbx | ~0,6B (DiT) | ~120 tokens (T5-XXL) | OpenRAIL++ | Gated, librería `neurobrix` |
| PixArt-XL-2-1024-MS (base) | ~0,6B (DiT) | ~120 tokens (T5-XXL) | OpenRAIL++ | Público en HF, Diffusers |
| SDXL 1.0 | ~3,5B (UNet + refiner) | ~77 tokens por chunk | CreativeML OpenRAIL-M | Público en HF |
| SD 1.5 | ~0,9B (UNet) | ~77 tokens | CreativeML OpenRAIL-M | Público en HF |

La versión de Neurobrix mantiene el mismo tamaño y licencia que el base; la diferencia radica en el runtime (NBX/Triton) y en el acceso restringido en Hugging Face.

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones de Hugging Face antes de descargar.
- Licencia OpenRAIL++: permite uso comercial con restricciones de uso (uso responsable), pero conviene revisar los términos antes de producción.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar artefactos, anatomías incorrectas, texto ilegible o composiciones incoherentes.
- Dependencia del idioma: el modelo base está optimizado para inglés; prompts en castellano pueden degradar la calidad.
- Límite de prompt: la ventana de condicionamiento de T5-XXL (~120 tokens) restringe la complejidad del prompt.
- Sesgos del dataset de entrenamiento: pueden reproducirse estereotipos de género, etnia o contenido del corpus de imágenes.
- Runtime atado a Triton/NBX: la portabilidad frente al ecosistema Diffusers no está garantizada y puede requerir conversión adicional.
- No se han proporcionado benchmarks verificables para esta redistribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Neurobrix/PixArt-XL-2-1024-MS-nbx
- Modelo base en Hugging Face: https://huggingface.co/PixArt-alpha/PixArt-XL-2-1024-MS
- Repositorio del modelo base (PixArt-alpha): https://github.com/PixArt-alpha/PixArt-alpha
- Paper de PixArt-alpha: https://arxiv.org/abs/2310.00426
- Librería `neurobrix`: no disponible en la información proporcionada.
