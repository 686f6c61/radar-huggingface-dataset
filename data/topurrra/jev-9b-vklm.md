# Topurrra/JEV-9B-VKLM

## Resumen

JEV-9B-VKLM es una conversión preempaquetada en formato `.vklm` del modelo autotrust/JEV-9B, un modelo de decisión estructurada construido sobre el backbone Qwen3.5-9B. Lo publica el usuario Topurrra como artefacto listo para usar con vkllm, un runtime de inferencia basado en Vulkan Tensor Cores que ejecuta el modelo sin bucle de decodificación de texto. No es un modelo de chat general: está especializado en producir decisiones calibradas de un solo paso (booleanas, de elección o de puntuación) sobre un estado de entrada y un conjunto de preguntas.

La relevancia práctica del artefacto es su eficiencia de despliegue: el archivo pesa unos 5,1 GB, ocupa 4,3 GB de VRAM con las 32 capas en GPU y cabe por completo en tarjetas gráficas de 6 GB o más. En una RTX 4060 de 8 GB reporta unos 122 ms por decisión de 44 tokens y 2,47 s para una decisión de 896 tokens, con una velocidad de prefill de aproximadamente 360 tokens por segundo.

El modelo conserva el adaptador LoRA de "System 1" fusionado en el backbone, una cabeza de decisión de 24 vías en fp32 y temperaturas de calibración en `calibration.json`. La conversión mantiene una paridad de 19/19 en coincidencia top-1 frente a la referencia en PyTorch (transformers + peft), con una KL media de 0,0053 medida en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B) con adaptador LoRA fusionado y cabeza de decision de 24 vias en fp32 |
| Parametros totales | 9B (heredados del backbone Qwen3.5-9B; no se detalla el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (4 bits) para el backbone; cabeza de decision en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.vklm` (formato propietario de vkllm); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B como backbone transformer y le incorpora un adaptador LoRA de "System 1" fusionado en los pesos, junto con una cabeza de decisión de 24 vías en fp32 y temperaturas de calibración almacenadas en `calibration.json`. El resultado es un modelo que, en lugar de generar texto token a token, ejecuta un prefill de una sola pasada y emite directamente decisiones estructuradas calibradas mediante el modo `--decide` de vkllm.

La conversión a `.vklm` se realizó con la herramienta `tools/convert.py` de vkllm y cuantiza el backbone a 4 bits manteniendo la cabeza de decisión en fp32 para preservar la calibración. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo original autotrust/JEV-9B.

## Capacidades

- Decisiones estructuradas de un solo paso en tres modalidades: `noul`/booleana, `choice` (elección entre opciones) y `score` (puntuación).
- Evaluación conjunta de múltiples preguntas sobre un mismo estado de entrada, definidas en un `request.json`.
- Calibración de probabilidades mediante temperaturas por pregunta (`calibration.json`).
- Ejecución íntegra en GPU mediante Vulkan Tensor Cores, sin bucle de decodificación de texto.
- No soporta generación de texto libre, chat multi-turno, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declaran idiomas soportados).

## Casos de uso

- Clasificación de tickets de soporte: dado el texto de una reclamación, decidir con una pregunta booleana si se solicita reembolso, cancelación o escalado, con latencia de unos 122 ms por decisión en hardware consumer.
- Enrutamiento de peticiones en pipelines: usar la modalidad `choice` para asignar una consulta a una de varias colas o departamentos en una sola pasada, aprovechando el prefill rápido.
- Moderación y filtrado: aplicar decisiones booleanas calibradas sobre contenido entrante antes de pasarlo a un modelo generativo mayor, reduciendo coste y latencia.
- Puntuación de riesgo o prioridad: emplear la modalidad `score` para asignar un valor numérico calibrado a un estado (por ejemplo, urgencia de una incidencia) y ordenar la cola de trabajo.
- Validación de formularios y datos estructurados: comprobar condiciones sobre campos de texto antes de aceptar un registro, con decisiones reproducibles y auditables.
- Despliegue en estaciones de trabajo modestas: al ocupar 4,3 GB de VRAM, permite incorporar un clasificador calibrado en equipos con GPU de 6 GB sin depender de servicios en la nube.

## Benchmarks y rendimiento

Datos reportados por el autor en una NVIDIA RTX 4060 de 8 GB con Vulkan y Tensor Cores:

| Metrica | Valor |
|---|---|
| Latencia decision de 44 tokens | ~122 ms (~8 decisiones/s, 360 tok/s de prefill) |
| Latencia decision de 896 tokens | 2,47 s (362 tok/s de prefill) |
| VRAM utilizada | 4,3 GB (32/32 capas en GPU) |
| Paridad top-1 frente a referencia PyTorch | 19/19 coincidencias exactas |
| KL media frente a referencia | 0,0053 (en GPU) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,3 GB en uso con la cuantización Q4 y todas las capas en GPU; el autor indica que cabe al 100 % en 6 GB o más.
- GPU recomendadas: cualquier GPU compatible con Vulkan Tensor Cores; el dato medido corresponde a una NVIDIA RTX 4060 de 8 GB.
- Cabe en GPU consumer: sí, en tarjetas de 6 GB o superiores.
- Opciones de despliegue: exclusivamente vkllm v1.1.0 o superior (Windows o Linux); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: ~122 ms por decisión de 44 tokens y 2,47 s para 896 tokens, con ~360 tok/s de prefill en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| JEV-9B-VKLM | 9B | No disponible | `.vklm` (Q4) | Apache-2.0 | Decisiones estructuradas calibradas, runtime Vulkan |
| autotrust/JEV-9B | 9B | No disponible | Pesos originales (transformers + peft) | Apache-2.0 | Mismo modelo sin convertir; requiere PyTorch |
| Qwen3.5-9B | 9B | No disponible | safetensors y variantes | No disponible en esta ficha | Modelo generativo de propósito general |

La comparación con alternativas de clasificación o decisión de propósito específico no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de solo decisión: no genera texto libre ni mantiene conversaciones; usarlo como chat produce resultados no válidos.
- Dependencia total de vkllm v1.1.0 o superior y del formato `.vklm`; no es portable a otros runtimes sin reconversión.
- La longitud de contexto no está documentada, lo que impide planificar entradas largas con garantías.
- No se declaran idiomas soportados; el comportamiento multilingüe es desconocido.
- Riesgo de calibración degradada si se modifica la cabeza de decisión o se recuantiza fuera del pipeline original.
- Las métricas de rendimiento provienen de una única configuración de hardware (RTX 4060, 8 GB) y no se han verificado de forma independiente.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribución a autotrust/JEV-9B y a Qwen/Qwen3.5-9B.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Topurrra/JEV-9B-VKLM
- Modelo base: https://huggingface.co/autotrust/JEV-9B
- Backbone: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime vkllm: https://github.com/topurrra/vkllm
