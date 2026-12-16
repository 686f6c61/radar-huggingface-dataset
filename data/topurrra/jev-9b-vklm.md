# Topurrra/JEV-9B-VKLM

## Resumen

JEV-9B-VKLM es una conversión a formato `.vklm` en cuantización de 4 bits (Q4) del modelo autotrust/JEV-9B, un modelo de decisión estructurada construido sobre el backbone Qwen/Qwen3.5-9B con un adaptador LoRA de "System 1" fusionado y una cabeza de decisión de 24 vías en fp32. Lo publica el usuario Topurrra y está pensado para ejecutarse con el runtime vkllm (v1.1.0 o superior), una implementación en Vulkan puro con soporte de Tensor Cores.

Su rasgo diferencial es que no es un modelo de chat generativo: ejecuta decisiones estructuradas calibradas en una sola pasada (`--decide`) con tipos como `noul` (booleano), `choice` y `score`, sin bucle de decodificación de texto. El repositorio ocupa aproximadamente 5,1 GB y el autor reporta que cabe íntegramente en GPUs con 6 GB o más de VRAM, usando unos 4,3 GB con las 32 capas en GPU.

Es relevante para desarrolladores que quieran clasificación o toma de decisiones local de baja latencia sobre hardware de consumo, ya que evita el coste de generar texto completo y ofrece una latencia reportada de unos 122 ms para decisiones de 44 tokens en una RTX 4060 de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B) con adaptador LoRA fusionado y cabeza de decisión de 24 vías en fp32 |
| Parametros totales | 9B (según nomenclatura del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (4 bits) para el backbone; cabeza de decisión en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .vklm (formato propietario de vkllm) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B sobre el que se ha fusionado un adaptador LoRA denominado "System 1" y se ha añadido una cabeza de decisión de 24 vías en fp32, junto con temperaturas de calibración almacenadas en `calibration.json`. La conversión a `.vklm` se realizó con la herramienta `tools/convert.py` de vkllm, que empaqueta el backbone en Q4 y mantiene la cabeza de decisión en precisión completa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. El autor reporta paridad numérica frente a la referencia en PyTorch (`transformers + peft`): 19/19 coincidencias exactas en top-1 y una KL media de 0,0053 en GPU, lo que indica que la cuantización Q4 preserva el comportamiento de decisión del modelo original.

## Capacidades

- Toma de decisiones estructuradas en una sola pasada mediante el modo `--decide`.
- Tipos de decisión soportados: `noul` (booleano), `choice` (selección entre opciones) y `score` (puntuación).
- Decisiones calibradas mediante temperaturas precalculadas en `calibration.json`.
- Procesamiento de entradas de hasta al menos 896 tokens (medido en benchmarks del autor).
- Ejecución sobre Vulkan puro con Tensor Cores, sin dependencias de CUDA.
- No es un modelo de chat general: no genera texto libre ni mantiene conversaciones multi-turno.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (fuera del alcance del modelo).
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación binaria de solicitudes en atención al cliente: el modelo evalúa en una pasada si una entrada contiene una petición concreta (por ejemplo, "¿se solicita un reembolso?"), con latencia de ~122 ms para entradas cortas, adecuado para triaje en tiempo real.
- Enrutamiento de tickets y correos: mediante decisiones de tipo `choice`, se puede asignar cada mensaje a una categoría o departamento sin generar texto, reduciendo el coste computacional frente a un LLM generativo.
- Moderación de contenido con umbrales calibrados: el tipo `score` permite obtener puntuaciones calibradas para decidir si un texto supera un umbral de riesgo, con la ventaja de que las temperaturas de calibración están precalculadas.
- Validación de formularios y extracción de flags: en pipelines de ingesta documental, el modelo puede responder preguntas booleanas sobre el contenido (presencia de firma, solicitud de cancelación, etc.) en una sola pasada.
- Sistemas de decisión embebidos en GPUs de consumo: al caber en 6 GB de VRAM y usar Vulkan, es desplegable en equipos con RTX 4060 o similares sin CUDA, útil para aplicaciones de escritorio o edge.
- Filtrado previo en pipelines RAG: usar el modelo como primera etapa para decidir si una consulta requiere recuperación o si pertenece a un dominio concreto antes de invocar un modelo generativo mayor.
- Automatización de reglas de negocio con NLP: sustituir árboles de decisión basados en palabras clave por decisiones semánticas calibradas en flujos de aprobación o verificación.

## Benchmarks y rendimiento

Datos reportados por el autor en una NVIDIA RTX 4060 de 8 GB con Vulkan puro y Tensor Cores:

| Metrica | Valor |
|---|---|
| Latencia (decisión de 44 tokens) | ~122 ms (~8 decisiones/s, 360 tok/s de prefill) |
| Latencia (decisión de 896 tokens) | 2,47 s (362 tok/s de prefill) |
| VRAM utilizada | 4,3 GB (32/32 capas en GPU) |
| Paridad vs referencia PyTorch | 19/19 coincidencias top-1, KL media 0,0053 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,3 GB en Q4 con todas las capas en GPU; el autor indica que cabe en GPUs de 6 GB o más.
- GPU recomendadas: el benchmark de referencia se realizó en una NVIDIA RTX 4060 de 8 GB; cualquier GPU con soporte Vulkan y al menos 6 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, en RTX 4060 y superiores con 6 GB o más.
- Opciones de despliegue: exclusivamente vkllm (v1.1.0+) en Windows y Linux; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.vklm` es específico de este runtime.
- Latencia y throughput estimados: ~122 ms por decisión de 44 tokens y ~2,47 s para 896 tokens, con ~360 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| JEV-9B-VKLM (Q4) | 9B | no disponible | .vklm | Apache-2.0 | Decisión estructurada en una pasada |
| autotrust/JEV-9B | 9B | no disponible | no disponible | Apache-2.0 | Modelo original de decisión |
| Qwen/Qwen3.5-9B | 9B | no disponible | safetensors (estándar) | no disponible | LLM generativo general |
| AutoTrust-Decider-Mini-9B | 9B | no disponible | no disponible | no disponible | Modelo de decisión (base citada en tags) |

La comparativa se limita a los modelos referenciados en la información disponible; no se dispone de datos de rendimiento de las alternativas para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de decisión exclusivamente: no genera texto libre ni sirve como chatbot; su uso está restringido a flujos `--decide`.
- Dependencia de vkllm: el formato `.vklm` solo es compatible con el runtime vkllm (v1.1.0+), lo que limita la portabilidad frente a formatos estándar como GGUF o safetensors.
- Longitud de contexto no documentada: aunque se han medido entradas de 896 tokens, no se especifica el máximo soportado.
- Idiomas no documentados: no hay información sobre el rendimiento multilingüe del modelo.
- Sesgos y alucinaciones: no se han publicado análisis de sesgos; al ser una cabeza de decisión calibrada, el riesgo se traslada a falsos positivos o negativos en las decisiones, no a texto inventado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B, cuya licencia no se detalla en la información disponible.
- Repositorio con muy pocas descargas (20) y sin likes: ecosistema y soporte comunitario limitados, lo que implica menor probabilidad de mantenimiento o corrección de errores.

## Enlaces

- Hugging Face: https://huggingface.co/Topurrra/JEV-9B-VKLM
- Modelo base: https://huggingface.co/autotrust/JEV-9B
- Runtime vkllm: https://github.com/topurrra/vkllm
- Backbone Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
