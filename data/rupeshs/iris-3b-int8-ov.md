# rupeshs/iris-3b-int8-ov

## Resumen

Iris-3B Turbo en formato OpenVINO INT8 es una conversión del checkpoint Iris-3B Turbo, un transformer de difusión para generación de imágenes a partir de texto desarrollado por Sperid Labs. La particularidad de esta familia es que opera directamente en espacio de píxeles, sin VAE intermedio, lo que simplifica el pipeline de inferencia y elimina la pérdida de reconstrucción asociada a los autoencoders. Esta versión concreta, publicada por el usuario rupeshs, ha sido exportada a OpenVINO IR con pesos INT8 mediante NNCF para ejecución eficiente en CPU.

El modelo base tiene 3.000 millones de parámetros y emplea flow matching como objetivo de entrenamiento. El checkpoint Turbo está destilado para generar imágenes en 4 pasos sin classifier-free guidance ni prompt negativo, lo que reduce drásticamente el coste computacional por imagen. La resolución está fijada en 1024×1024 con batch 1 en el momento de la exportación.

La relevancia de esta ficha radica en su orientación a despliegue en hardware sin GPU: solo requiere `openvino`, `numpy`, `pillow` y `tokenizers`, sin dependencias de PyTorch, transformers ni diffusers. Está pensado para integrarse en FastSDCPU y ejecutarse en CPU de consumo, con un tiempo de 86 a 97 segundos por imagen en un Intel Core i7-12700.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión en espacio de píxeles (pixel-space diffusion transformer) con flow matching; sin VAE |
| Parametros totales | 3.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 295 tokens de prompt (tokenizador Qwen) |
| Tipos de cuantizacion | INT8 (pesos) mediante NNCF; exportación OpenVINO IR |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (INT8); modelo base en safetensors |
| Resolucion de salida | 1024×1024, batch 1 (fijado en exportación) |
| Pasos de inferencia | 4 (destilado), sin guidance scale ni prompt negativo |
| Tamano del repositorio | 6,9 GB |
| Libreria | openvino |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

Iris-3B es un transformer de difusión que trabaja directamente sobre píxeles, prescindiendo de un VAE. Esto implica que el modelo aprende la distribución de las imágenes en el espacio de píxeles de alta resolución, lo que simplifica el pipeline (no hay codificador ni decodificador latente) pero exige que el transformer maneje secuencias de mayor dimensionalidad. El objetivo de entrenamiento es flow matching, una formulación continua de los modelos de difusión que aprende un campo de velocidades entre la distribución de ruido y la de datos.

El checkpoint Turbo ha sido destilado para reducir el número de pasos de muestreo a 4, eliminando además la necesidad de classifier-free guidance y de prompt negativo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La conversión a OpenVINO INT8 se realizó con NNCF, cuantizando los pesos a 8 bits para reducir el tamaño y acelerar la inferencia en CPU.

## Capacidades

- Generación de imágenes a partir de descripciones textuales en 1024×1024 píxeles.
- Muestreo en 4 pasos sin guidance, lo que permite inferencia rápida en CPU.
- Procesamiento de prompts de hasta 295 tokens mediante tokenizador Qwen.
- Ejecución en CPU sin GPU, con dependencias mínimas (openvino, numpy, pillow, tokenizers).
- Integración con FastSDCPU para flujos de trabajo de generación de imágenes en CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente text-to-image.
- No se documentan capacidades multilingües, de visión, audio ni modo thinking.

## Casos de uso

- Generación de imágenes en equipos sin GPU: el modelo se ejecuta íntegramente en CPU con OpenVINO, por lo que puede desplegarse en portátiles, mini-PC o servidores sin acelerador gráfico, a un coste de 86-97 segundos por imagen en un i7-12700.
- Prototipado rápido de conceptos visuales: con 4 pasos y sin guidance, el ciclo de iteración es corto para explorar variaciones de un prompt antes de pasar a un modelo mayor o a un servicio en la nube.
- Integración en aplicaciones de escritorio: al depender solo de openvino, numpy, pillow y tokenizers, puede empaquetarse en herramientas locales sin arrastrar el stack de PyTorch/diffusers, reduciendo el tamaño de la distribución.
- Generación por lotes en entornos con restricciones de memoria: con `low_memory=True` el pico de RAM es de unos 7 GB, lo que permite ejecutarlo en máquinas modestas para tareas de generación desatendida.
- Educación y experimentación con difusión en espacio de píxeles: sirve para estudiar el comportamiento de un transformer de difusión sin VAE y comparar con pipelines latentes clásicos.
- Automatización de ilustraciones para documentación o blogs: la resolución fija de 1024×1024 y la ausencia de prompt negativo simplifican la integración en scripts de generación de assets.
- Despliegue en FastSDCPU: el modelo está pensado para esta herramienta, lo que facilita su uso en flujos ya existentes de generación de imágenes en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de inferencia: 86-97 segundos por imagen en un Intel Core i7-12700 (CPU), con un pico de RAM de aproximadamente 7 GB usando `low_memory=True` y unos 14 GB sin esa opción. Probado con OpenVINO 2026.2.0, Python 3.12 y Windows 11.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo está diseñado para CPU. En caso de ejecutarse en GPU con OpenVINO, no se documenta el consumo de VRAM.
- RAM: aproximadamente 7 GB de pico con `low_memory=True`; unos 14 GB sin esa opción.
- GPU recomendadas: no disponibles; el modelo está orientado a CPU.
- Cabe en CPU de consumo: sí, validado en un Intel Core i7-12700 con tiempos de 86-97 s por imagen.
- Opciones de despliegue: OpenVINO (runtime nativo), FastSDCPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de imagen.
- Latencia y throughput: 86-97 s por imagen en i7-12700; no se proporcionan datos para otros procesadores.
- Tamaño de descarga: 6,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de prompt | Resolucion | Pasos | Licencia | Formato |
|---|---|---|---|---|---|---|
| Iris-3B Turbo OpenVINO INT8 (este) | 3B | 295 tokens | 1024×1024 | 4 | Apache 2.0 | OpenVINO IR INT8 |
| Iris-3B (base, speridlabs) | 3B | No disponible | No disponible | No disponible | Apache 2.0 | Safetensors |
| Alternativas de difusion latente (p. ej. SDXL Turbo) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría. La comparación más directa es con el modelo base Iris-3B de Sperid Labs, del que este repositorio es una conversión cuantizada a OpenVINO INT8.

## Limitaciones y advertencias

- Resolución y batch fijos: la exportación fija 1024×1024 y batch 1, por lo que no se pueden generar otras resoluciones ni lotes mayores sin reexportar el modelo.
- Sin guidance ni prompt negativo: el checkpoint Turbo está destilado para 4 pasos sin classifier-free guidance, lo que limita el control fino sobre el resultado mediante escala de guiado o prompts negativos.
- Idiomas no documentados: no se especifica qué idiomas soporta el tokenizador ni el modelo; el prompt está limitado a 295 tokens.
- Riesgo de sesgos y alucinación visual: no se documentan evaluaciones de sesgo ni de fidelidad; como todo modelo generativo, puede producir imágenes inexactas o estereotipadas respecto al prompt.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas en esta ficha.
- Dependencia de OpenVINO: el formato IR INT8 requiere el runtime de OpenVINO; no es directamente utilizable con PyTorch o diffusers sin conversión.
- Rendimiento en CPU: 86-97 s por imagen en un i7-12700 es adecuado para uso interactivo moderado, pero no para servicios de alta concurrencia.
- Sin datos de benchmarks de calidad de imagen (FID, CLIP score) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rupeshs/iris-3b-int8-ov
- Modelo base: https://huggingface.co/speridlabs/iris-3b
- FastSDCPU: https://github.com/rupeshs/fastsdcpu
