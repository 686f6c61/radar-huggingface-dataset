# trymirai/Qwen4-35B-A3B-S

## Resumen

Mirai Qwen4-35B-A3B-S es una cuantización de alta calidad del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba y cuantizado por Mirai Labs (usuario `trymirai`). El objetivo es reducir el peso del modelo original para permitir inferencia local eficiente en hardware Apple Silicon, manteniendo la mayor parte de la calidad del modelo de referencia. El checkpoint resultante ocupa 49,9 GB en el repositorio y contiene 22.840.701.959 parámetros almacenados en safetensors, muy por debajo de los 35B nominales del modelo base, lo que refleja la compresión aplicada.

El modelo base es un transformer multimodal de tipo image-text-to-text, presumiblemente con arquitectura MoE (la nomenclatura A3B sugiere 3B de parámetros activos), aunque la model card no detalla la arquitectura interna del original. La cuantización emplea una variante de QTIP con trellis-coded quantization, rotaciones de Hadamard aleatorias para mitigar valores atípicos y asignación de bits por experto basada en la divergencia KL medida dentro del modelo ya cuantizado.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 35B con capacidades multimodales en un portátil Apple, algo imposible con los pesos originales en FP16. La licencia Apache 2.0 facilita su uso comercial, y la integración con la CLI `mirai` y el runtime `uzu` simplifica el despliegue en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); se asume MoE por la nomenclatura A3B del modelo base, no confirmado en la model card |
| Parametros totales | 22.840.701.959 (safetensors del checkpoint cuantizado); el modelo base nominal es 35B |
| Parametros activos | no disponible (el modelo base se denomina A3B, lo que sugiere ~3B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit y 8-bit (tags); cuantizacion trellis-coded estilo QTIP con bits por experto; embeddings n-gram en 4-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (runtime `uzu`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer multimodal de Qwen (Alibaba) orientado a tareas image-text-to-text. La nomenclatura A3B indica una arquitectura de mezcla de expertos con aproximadamente 3B de parámetros activos por token sobre un total de 35B, aunque la model card de esta cuantización no reproduce los detalles arquitectónicos del original. Para información sobre atención, número de capas, tokenizador y composición del dataset de entrenamiento, debe consultarse la model card del modelo base.

La cuantización de Mirai Labs aplica QTIP-style trellis-coded quantization, una técnica de cuantización post-entrenamiento que codifica los pesos en retículas trellis para reducir el error de reconstrucción. Se aplican rotaciones de Hadamard aleatorias para distribuir los valores atípicos y estabilizar la cuantización. La asignación de bits por experto se realiza midiendo la divergencia KL de cada experto dentro del modelo completamente cuantizado, de modo que los expertos más sensibles reciben más bits. La tabla de embeddings n-gram se almacena en filas de enteros de 4 bits. El proceso combina cuantización post-entrenamiento con destilación consciente de cuantización (quantization-aware distillation).

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Procesamiento de imágenes: descripción, respuesta a preguntas visuales y tareas que combinen imagen y lenguaje.
- Generación de código y matemáticas: heredadas del modelo base Qwen4, aunque la model card no publica evaluaciones específicas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; debe verificarse contra la model card del modelo base.
- Razonamiento multi-paso y uso como agente: la model card incluye gráficas de benchmarks agenticos comparando el modelo base con la versión S, lo que sugiere capacidades agenticas evaluadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Asistencia multimodal local en macOS: un desarrollador puede ejecutar el modelo con `mirai --model trymirai/Qwen4-35B-A3B-S` en un Mac con Apple Silicon para tareas de descripción de imágenes y preguntas visuales sin enviar datos a la nube, gracias al runtime `uzu` optimizado para Metal.
- Prototipado de agentes con visión: la model card reporta benchmarks agenticos, por lo que el modelo puede integrarse en bucles de razonamiento multi-paso que combinen observaciones visuales y acciones de herramientas, siempre que se valide el soporte de tool calling contra el modelo base.
- Análisis de documentos escaneados: extracción de información de facturas, formularios o capturas mediante el pipeline image-text-to-text, con la ventaja de que el checkpoint cuantizado cabe en memoria unificada de un Mac de gama alta.
- Evaluación de cuantizaciones en investigación: el checkpoint sirve como referencia para estudiar el impacto de QTIP y la asignación de bits por experto en la calidad de modelos MoE multimodales, comparando la curva KL frente al tamaño reportada por Mirai.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente en Apple Silicon, evita el envío de imágenes y texto a APIs externas, útil en sectores regulados.
- Generación de descripciones de producto a partir de imágenes: un pipeline de comercio electrónico puede usar el modelo para redactar fichas de producto a partir de fotos, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Educación y accesibilidad: descripción de imágenes para usuarios con discapacidad visual en aplicaciones de escritorio para macOS, aprovechando la inferencia local y la baja latencia esperada en hardware unificado.

## Benchmarks y rendimiento

La model card incluye dos gráficas de resultados (`agentic_benchmarks.png` y `model_size.png`) y una de divergencia KL (`kl-vs-size.svg`), pero no se proporcionan los valores numéricos en el texto de la información disponible. No se han publicado resultados de benchmarks en la información disponible en forma de tabla.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 49,9 GB; en inferencia, el checkpoint cuantizado a 2/8 bits requiere del orden de 25-50 GB de memoria unificada según el nivel de cuantización efectivo y el contexto.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada suficiente; la model card está explícitamente orientada a "efficient local inference on Apple silicon".
- GPU consumer: no se documenta soporte para GPUs NVIDIA consumer (RTX 4090, etc.) en la información disponible; el runtime `uzu` y la CLI `mirai` están pensados para macOS.
- Opciones de despliegue: CLI `mirai` vía Homebrew (`brew install mirai`), runtime `uzu` (librería `uzu`), y compilación desde fuente según la guía del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| trymirai/Qwen4-35B-A3B-S | 22,8B en checkpoint (base 35B) | no disponible | Apache 2.0 | Hugging Face, runtime uzu | Cuantización 2-bit/8-bit para Apple Silicon |
| Qwen/Qwen4-35B-A3B | 35B (nominal) | no disponible | no disponible en esta ficha | Hugging Face | Modelo base sin cuantizar; requiere mucho más hardware |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | variable | no disponible | Apache 2.0 (heredada) | Hugging Face, llama.cpp | Formato GGUF, orientado a CPUs y GPUs; no verificado en la información disponible |

No se dispone de datos de benchmarks comparativos numéricos en la información proporcionada para contrastar rendimiento frente a alternativas.

## Limitaciones y advertencias

- Al ser una cuantización agresiva (2-bit en parte de los pesos), puede degradar la calidad frente al modelo base en tareas sensibles; la model card solo reporta curvas KL, no métricas absolutas.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no se documentan mitigaciones específicas en esta ficha.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento adecuado en castellano sin validación empírica.
- Longitud de contexto no documentada: planificar el despliegue sin asumir ventanas largas hasta confirmarlo con el modelo base.
- Soporte de tool calling y modo thinking no confirmados en la información disponible; verificar contra la model card del modelo base antes de usarlo en agentes.
- El ecosistema de despliegue está centrado en Apple Silicon (`uzu`, `mirai`); no hay evidencia de soporte para vLLM, TGI o llama.cpp en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- Fecha de creación del repositorio (2026-12-04) y dependencia de un runtime propietario/de nicho: evaluar madurez y soporte a largo plazo antes de producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/trymirai/Qwen4-35B-A3B-S
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README.md
- Blog de cuantización de Mirai: https://trymirai.com/blog/quantization
- Guía del runtime uzu: https://github.com/trymirai/uzu/blob/how-to/docs/how-to-run-uzu.md
- Repositorio uzu: https://github.com/trymirai/uzu
