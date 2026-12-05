# stabilityai/sdxl-turbo_m1.0_npu

## Resumen

SDXL-Turbo M1.0 NPU es una variante optimizada del modelo de generación de imágenes texto-a-imagen SDXL-Turbo de Stability AI, adaptada por AMD para ejecutarse sobre las unidades de procesamiento neural (NPU) de sus procesadores. SDXL-Turbo original se caracteriza por sintetizar imágenes fotorrealistas en una única evaluación de la red, lo que reduce drásticamente los pasos de difusión necesarios frente a SDXL estándar (que requiere decenas de pasos). Esta versión concreta se distribuye en formato ONNX y deriva del modelo `amd/sdxl-turbo-amdnpu`, con la variante M1.0 como compilación específica para el hardware NPU de AMD.

El modelo resuelve el problema de desplegar generación de imágenes latente en entornos de bajo consumo o integrados, donde una NPU dedicada ofrece mejor eficiencia energética que una GPU discreta. Es relevante para desarrolladores que trabajan con equipos AMD (portátiles y mini-PC con NPU integrada) y que necesitan inferencia local de texto-a-imagen sin depender de la nube. La arquitectura subyacente es un UNet de difusión latente con un autoencoder VAE y un codificador de texto CLIP, aunque la model card no detalla los parámetros exactos ni la longitud de contexto textual.

La información publicada es escasa: la model card remite a la ficha original de `stabilityai/sdxl-turbo` para detalles técnicos y no incluye benchmarks ni especificaciones de cuantización. El repositorio ocupa 5,1 GB y los pesos se distribuyen en formato ONNX.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (UNet + VAE + codificador de texto CLIP), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; límite de tokens del prompt CLIP, típicamente 77, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Stability AI Community (stabilityai-ai-community) |
| Formato de pesos | ONNX |
| Version del modelo | 1.9.0 |
| Fecha del modelo | octubre de 2026 |
| Tamano del repositorio | 5,1 GB |
| Hardware objetivo | NPU de AMD |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SDXL-Turbo: un diffusion model de tipo adversarial-distillation (ADD) que permite generar imágenes en un solo paso de evaluación. La pipeline completa incluye un UNet de difusión latente, un VAE para codificar y decodificar entre espacio de píxeles y espacio latente, y un codificador de texto basado en CLIP para procesar el prompt. Esta variante M1.0 ha sido recompilada y optimizada por AMD para su ejecución en NPU, partiendo de `amd/sdxl-turbo-amdnpu`, y se exporta a ONNX para aprovechar los runtimes de inferencia de AMD.

La model card no proporciona detalles sobre el dataset de entrenamiento, el número de tokens vistos, ni si se aplicaron técnicas de RLHF o ajuste fino adicional sobre el modelo base. Tampoco se documentan innovaciones específicas de la variante NPU más allá de la optimización de despliegue. Para información sobre el entrenamiento original (destilación adversarial, datos de LAION, etc.) se remite a la ficha de `stabilityai/sdxl-turbo`.

## Capacidades

- Generación de imágenes fotorrealistas a partir de prompts de texto en una única evaluación de red.
- Modificación de imágenes guiada por texto (según la descripción genérica de la model card: "generate and modify images based on text prompts").
- Inferencia optimizada para NPU de AMD, con el objetivo de reducir consumo energético frente a GPU.
- Soporte de prompts en inglés (único idioma declarado).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.
- No se documenta un modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Generación local de imágenes en portátiles y mini-PC con NPU AMD: el modelo permite crear ilustraciones o fotorealismo sin conexión a la nube, aprovechando la eficiencia energética de la NPU para sesiones prolongadas.
- Prototipado rápido de conceptos visuales: gracias a la generación en un solo paso, un diseñador puede iterar decenas de variaciones de un prompt en segundos sobre hardware integrado.
- Creación de assets para aplicaciones de escritorio: integración mediante ONNX Runtime en herramientas nativas que necesiten generar miniaturas o fondos bajo demanda sin depender de servicios externos.
- Automatización de contenido para marketing: generación por lotes de imágenes de producto o banners a partir de plantillas de texto, con la ventaja de ejecutarse en el propio equipo del usuario.
- Investigación en eficiencia de difusión: el modelo sirve como banco de pruebas para estudiar el rendimiento de modelos de difusión de un solo paso sobre NPU frente a GPU.
- Educación y demos de IA generativa: despliegue en talleres o entornos docentes con hardware AMD donde no se dispone de GPU dedicada, mostrando el flujo completo de texto-a-imagen en local.
- Pruebas de integración en pipelines ONNX: validación de la cadena de exportación y ejecución de modelos de difusión en runtimes de AMD antes de escalar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en procesadores AMD (la model card no especifica modelos concretos de NPU ni de CPU/APU compatibles).
- VRAM estimada: no disponible; al ejecutarse sobre NPU, el consumo de memoria dependerá del runtime y de la cuantización, no documentada.
- GPU recomendadas: no aplica para esta variante; el modelo está optimizado para NPU de AMD.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX podría ejecutarse en otros backends, pero la optimización está orientada a NPU.
- Opciones de despliegue: el punto de entrada indicado es `github.com/amd/sd-sandbox`, que contiene las herramientas de ejecución para NPU de AMD.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Pasos de inferencia | Contexto / prompt | Licencia | Hardware objetivo | Formato |
|---|---|---|---|---|---|---|
| sdxl-turbo_m1.0_npu (este) | Difusión latente, 1 paso | 1 | Inglés | Stability AI Community | NPU AMD | ONNX |
| stabilityai/sdxl-turbo | Difusión latente, 1 paso | 1 | Inglés | Stability AI Community | GPU (CUDA) | Safetensors |
| amd/sdxl-turbo-amdnpu | Difusión latente, 1 paso | 1 | Inglés | Stability AI Community | NPU AMD | ONNX |
| SDXL base 1.0 | Difusión latente | 20-50 | Inglés | CreativeML Open RAIL++-M | GPU | Safetensors |

La comparativa se limita a la familia SDXL, ya que la información disponible no permite contrastar con otros modelos de difusión de un solo paso (como LCM o Lightning) sin datos verificables.

## Limitaciones y advertencias

- La model card es mínima y remite a la ficha original; no se documentan sesgos específicos, pero SDXL-Turbo hereda los sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes, anatomías incorrectas o texto ilegible en la imagen.
- Idioma limitado al inglés; los prompts en otros idiomas pueden degradar la calidad del resultado.
- Licencia Stability AI Community: es necesario revisar los términos concretos antes de uso comercial, ya que impone restricciones y obligaciones de atribución.
- El modelo está optimizado para NPU de AMD; su ejecución en otros hardware no está garantizada ni documentada.
- No se especifican requisitos de memoria ni cuantizaciones, lo que dificulta planificar el despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.
- No se documentan salvaguardas adicionales ni filtros de contenido en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stabilityai/sdxl-turbo_m1.0_npu
- Modelo original: https://huggingface.co/stabilityai/sdxl-turbo
- Modelo base de AMD: https://huggingface.co/amd/sdxl-turbo-amdnpu
- Licencia: https://huggingface.co/amd/sdxl-turbo_m1.0_npu/blob/main/LICENSE
- Herramientas de ejecución (AMD): https://github.com/amd/sd-sandbox
- Foro de discusión del modelo: https://hf.co/amd/sdxl-turbo_m1.0_npu/discussions
- Discord de desarrolladores AMD: https://discord.gg/amd-dev
- Ética y cumplimiento de AMD: https://www.amd.com/en/corporate/corporate-responsibility/ethics-and-compliance.html
