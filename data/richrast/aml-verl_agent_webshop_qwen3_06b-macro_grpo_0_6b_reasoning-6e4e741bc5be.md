# richrast/AML-verl_agent_webshop_qwen3_06b-macro_grpo_0_6b_reasoning-6e4e741bc5be

## Resumen

`richrast/AML-verl_agent_webshop_qwen3_06b-macro_grpo_0_6b_reasoning-6e4e741bc5be` es un checkpoint derivado de Qwen3-0.6B, afinado por el usuario richrast mediante el framework verl y la técnica macro GRPO (Group Relative Policy Optimization) sobre el entorno de agentes WebShop, con un componente explícito de razonamiento. El nombre del repositorio indica que el entrenamiento se ha orientado a tareas de agente en las que el modelo debe interactuar con un entorno web simulado para localizar y comprar productos, emitiendo trazas de razonamiento antes de actuar.

Se trata de un artefacto de investigación experimental, no de un modelo de propósito general: la model card apenas aporta metadatos (sin licencia declarada, sin idiomas especificados, sin pipeline asignado), y el repositorio pesa 46,7 GB, un tamaño desproporcionado para un modelo de 0,6B de parámetros que sugiere la inclusión de múltiples checkpoints o estados intermedios del entrenamiento. La relevancia actual es acotada: sirve como referencia para quien quiera reproducir o comparar recetas de RL con GRPO aplicadas a agentes de compra, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B); detalles de la adaptación no disponibles |
| Parametros totales | Aproximadamente 0,6 mil millones (según el identificador del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio ocupa 46,7 GB, lo que sugiere safetensors con varios checkpoints; no confirmado) |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3-0.6B, un transformer denso decoder-only con atención causal estándar. El ajuste se ha realizado con verl, la librería de RL para LLMs de ByteDance, sobre el entorno WebShop, un benchmark de agentes que simula una tienda online con instrucciones en lenguaje natural y acciones estructuradas (búsqueda, selección de producto, clic). La técnica indicada en el nombre es "macro GRPO", una variante de GRPO (Group Relative Policy Optimization) que, por el prefijo "macro", presumiblemente agrupa o agrega recompensas a nivel de macro-acción o de episodio, aunque no se dispone de documentación que lo confirme.

El sufijo `reasoning` indica que el entrenamiento incorpora trazas de razonamiento antes de la acción, presumiblemente con etiquetas think en las trayectorias generadas. El identificador incluye además `0_6b_reasoning`, coherente con el tamaño del modelo base. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO adicional, ni de innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El tamaño del repositorio (46,7 GB) sugiere que se han subido múltiples checkpoints del proceso de RL, no solo el modelo final.

## Capacidades

- Generación de texto y razonamiento de cadena corta, heredados de Qwen3-0.6B.
- Ejecución de tareas de agente en entornos web simulados (WebShop): búsqueda de productos, selección de artículos y finalización de compra mediante acciones estructuradas.
- Emisión de trazas de razonamiento antes de la acción, según indica el sufijo `reasoning` del identificador.
- Capacidad de seguir instrucciones en lenguaje natural dentro del bucle de agente.
- Soporte de tool calling / function calling: no disponible explícitamente; el formato de acción de WebShop puede considerarse una forma restringida de llamada a herramientas, pero no hay confirmación.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking extendido): no disponibles.

## Casos de uso

- Investigación en RL para agentes: el checkpoint permite reproducir y comparar recetas de GRPO y macro GRPO sobre WebShop, midiendo cómo la agregación de recompensas afecta a la tasa de éxito de compra.
- Evaluación de razonamiento en agentes de bajo coste: al ser un modelo de 0,6B, puede ejecutarse en GPU consumer para estudiar si las trazas de razonamiento mejoran la planificación en entornos con acciones discretas.
- Generación de datos sintéticos de trayectorias: el modelo puede usarse para producir rollouts etiquetados en WebShop que alimenten entrenamientos posteriores de modelos mayores.
- Estudio de alineación con recompensas dispersas: WebShop recompensa solo al final del episodio; este checkpoint sirve para analizar cómo macro GRPO mitiga la dispersión de la señal.
- Prototipado de asistentes de compra en entornos controlados: útil para validar pipelines de agente (parser de acciones, gestor de estado) antes de escalar a modelos mayores.
- Benchmarking de frameworks de RL: verl, TRL y otros pueden compararse usando este checkpoint como caso de prueba reproducible con un entorno conocido.
- Docencia y formación: ejemplo práctico de fine-tuning con RL de un modelo pequeño para explicar GRPO y el bucle de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 0,6B en fp16 ocupa aproximadamente 1,2 GB de pesos; en int8, unos 0,6 GB; en int4, unos 0,4 GB. A esto hay que añadir la caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es sobrada para inferencia en fp16; también cabe en GPUs integradas o Apple Silicon con 8 GB o más.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM en cuantización int4.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con arquitecturas Qwen3; no obstante, al no haber confirmado el formato de pesos, habría que convertir desde safetensors a GGUF si fuese necesario.
- Latencia y throughput estimados: no disponibles. En una RTX 4090, un modelo de 0,6B en fp16 suele superar los 1.000 tokens/s en generación por lotes, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| richrast/AML-verl_agent_webshop_qwen3_06b-macro_grpo_0_6b_reasoning | ~0,6B | No disponible | RL con GRPO sobre WebShop | No disponible | Hugging Face (0 descargas) |
| Qwen3-0.6B (base) | 0,6B | 32.768 tokens (según documentación pública de Qwen3) | Modelo generalista | Apache 2.0 (según documentación pública) | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (según documentación pública) | Instrucción generalista | Apache 2.0 (según documentación pública) | Hugging Face |
| SmolLM2-360M-Instruct | 0,36B | 8.192 tokens (según documentación pública) | Instrucción generalista | Apache 2.0 (según documentación pública) | Hugging Face |

La comparativa es aproximada: los datos de los modelos de referencia provienen de documentación pública y no de la información proporcionada en esta búsqueda. El checkpoint de richrast no es directamente comparable en propósito con los modelos generalistas, ya que está especializado en el entorno WebShop.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar la licencia del modelo base (Qwen3-0.6B, Apache 2.0 según documentación pública) antes de cualquier despliegue.
- Modelo experimental de investigación: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validación externa ni de estabilidad en producción.
- Especialización estrecha: el ajuste con WebShop puede degradar capacidades generales del modelo base (catastrophic forgetting), por lo que no se recomienda como asistente generalista.
- Riesgo de alucinación: inherente a modelos de 0,6B, especialmente en tareas fuera del dominio de entrenamiento.
- Sin datos de benchmarks: no hay métricas publicadas de tasa de éxito en WebShop ni de rendimiento en tareas generales.
- Contexto e idiomas desconocidos: no se puede garantizar el soporte multilingüe ni la ventana de contexto efectiva tras el ajuste.
- Tamaño del repositorio (46,7 GB): sugiere múltiples checkpoints; el usuario debe identificar qué archivos corresponden al modelo final antes de descargar.
- Posible dependencia de etiquetas think: si el modelo fue entrenado con trazas de razonamiento, su comportamiento sin esas etiquetas puede degradarse; no hay documentación al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/richrast/AML-verl_agent_webshop_qwen3_06b-macro_grpo_0_6b_reasoning-6e4e741bc5be
- Repositorio verl (framework de RL usado, según el identificador): https://github.com/volcengine/verl
- Entorno WebShop (benchmark de agentes de compra): https://github.com/princeton-nlp/WebShop
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
