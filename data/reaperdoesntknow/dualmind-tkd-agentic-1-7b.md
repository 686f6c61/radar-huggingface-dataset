# reaperdoesntknow/DualMind-TKD-Agentic-1.7B

## Resumen

DualMind-TKD-Agentic-1.7B es un modelo de lenguaje derivado de Qwen/Qwen3-1.7B, desarrollado por Convergent Intelligence LLC (usuario de Hugging Face reaperdosntknow). Se presenta como un ajuste en dos etapas que combina destilación de conocimiento matemático guiada por topología con especialización agéntica y de llamada a funciones, manteniendo el tamaño compacto del modelo base de 1.720.574.976 parámetros.

El problema que aborda es doble: por un lado, intenta transferir comportamiento de razonamiento matemático desde un modelo profesor de mayor tamaño (Qwen3-8B) hacia un estudiante de 1.7B mediante señales estructurales de la distribución del profesor; por otro, añade capacidades de generación de llamadas a herramientas (tool calling) entrenadas con el conjunto Hermes Function Calling. Es relevante ahora porque propone una metodología reproducible de destilación con diagnóstico de topología de transiciones y fases de supervisión (Explore/Examine/Response), además de un pipeline agéntico viable en un modelo pequeño.

El repositorio ocupa 31,0 GB y se distribuye en formato safetensors para transformers, con soporte declarado para text-generation-inference y endpoints compatibles. La licencia figura como "other" de forma temporal, a la espera de confirmar los términos del dataset matemático de origen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (modelo base Qwen/Qwen3-1.7B) |
| Parámetros totales | 1.720.574.976 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible explícitamente; el repo contiene pesos en safetensors (torch_dtype="auto"). Compatible con cuantización posterior según el soporte de transformers |
| Idiomas soportados | Inglés (en) |
| Licencia | other (temporal; el modelo base Qwen3-1.7B es Apache-2.0 y el dataset Hermes también Apache-2.0; el dataset de cálculo avanzado no declaraba licencia clara) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 31,0 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-1.7B y se entrena en dos etapas diferenciadas. La etapa 1 consiste en destilación de conocimiento guiada por topología: el estudiante Qwen/Qwen3-1.7B se entrena con ajuste completo del modelo frente al profesor Qwen/Qwen3-8B sobre el dataset `0xZee/dataset-CoT-Advanced-Calculus-268`. El objetivo de entrenamiento combina entropía cruzada supervisada con destilación dispersa (sparse top-k-and-tail) del profesor. Las señales estructurales empleadas incluyen discrepancia de distribución del profesor, topología de transiciones, diagnósticos de energía de hueco (gap-energy) y supervisión ponderada por fases Explore/Examine/Response. El propósito declarado es transferir comportamiento de razonamiento matemático poniendo presión adicional en derivación, verificación y transiciones de razonamiento con alta discrepancia.

La etapa 2 aplica especialización agéntica mediante LoRA seguido de fusión de pesos, sobre el dataset `NousResearch/hermes-function-calling-v1`. La supervisión se limita a las salidas del asistente y a las llamadas a herramientas: los esquemas de herramientas, los mensajes de usuario y los resultados de herramientas se ven como contexto pero quedan excluidos de la pérdida directa. Durante esta etapa se mezcla "replay" matemático para reducir el olvido catastrófico. Los archivos del repositorio contienen el modelo fusionado y autónomo, sin necesidad de un adaptador PEFT separado para la inferencia.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático y técnico (derivación, verificación y cadenas de razonamiento), entrenado mediante destilación del profesor Qwen3-8B.
- Generación de llamadas a funciones y uso de herramientas (function calling / tool use) con esquemas estructurados.
- Experimentos de selección de herramientas y bucles de agente (agent-loop) en entornos con runtime externo.
- Supervisión adicional para ajuste supervisado continuo u optimización por preferencia.
- Investigación sobre destilación consciente de topología.
- Capacidades multilingües limitadas: el modelo declara únicamente inglés.
- Capacidad de ejecución de herramientas: el modelo genera la llamada, pero no ejecuta herramientas externas; requiere un runtime que parsee la llamada, ejecute la herramienta, añada el resultado a la conversación y vuelva a invocar al modelo.

## Casos de uso

- Atención al cliente automatizada con flujo de herramientas: el modelo genera llamadas estructuradas (consultas de pedido, comprobaciones de estado) que un runtime parsea y ejecuta, devolviendo resultados al modelo para el siguiente paso del diálogo. Es adecuado por su especialización en Hermes Function Calling y su tamaño reducido para despliegues con presupuesto de memoria limitado.
- Agentes de soporte técnico multi-paso: el modelo participa en bucles de razonamiento con resultados de herramientas intermedios, permitiendo integrar diagnóstico y recuperación de información mediante llamadas sucesivas a APIs internas.
- Asistente de cálculo y derivación en entornos educativos o de I+D: entrenado específicamente con cadenas de razonamiento de cálculo avanzado, puede generar derivaciones paso a paso y explicaciones técnicas en inglés.
- Investigación sobre destilación guiada por topología: sirve como caso de estudio reproducible para evaluar transferencia de razonamiento desde un profesor 8B a un estudiante 1.7B, comparando fases Explore/Examine/Response y métricas de discrepancia.
- Base para ajuste supervisado o preferencia adicional: al tratarse de un modelo fusionado y pequeño, puede usarse como punto de partida para experimentos de DPO/RLHF o ajustes específicos de dominio sin necesidad de gestionar adaptadores PEFT.
- Experimentos de selección de herramientas en pipelines internos: útil para comparar estrategias de selección de herramientas en entornos donde la latencia y el coste de cómputo son críticos, dados los ~1.7B parámetros del modelo.
- Prototipado de agentes en laboratorio: permite validar bucles agénticos con llamadas a funciones antes de escalar a modelos mayores, gracias a su formato safetensors compatible con transformers y text-generation-inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclaman resultados formales de benchmark en esta versión, y que, aunque el pipeline incluye monitorización de pérdida en held-out y pruebas cualitativas de generación, los benchmarks externos de matemáticas, function calling, retención y seguridad deben ejecutarse antes de usar el modelo en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1.720.574.976 parámetros, la estimación aproximada ronda los 3,4–7 GB en FP16/BF16 (2 bytes por parámetro), y menos al cuantizar a 8 o 4 bits, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 3090/4090 (24 GB) y en GPUs de datacenter como A100 o H100 sobradamente; el modelo también podría ejecutarse en GPUs con 8–12 GB según la cuantización aplicada.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 con amplio margen y en GPUs de 8–12 GB si se cuantiza (no confirmado por el autor).
- Opciones de despliegue: transformers (con `AutoModelForCausalLM` y `torch_dtype="auto"`, `device_map="auto"`), text-generation-inference y endpoints compatibles, según los tags del Hub. No se mencionan llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B | 1.720.574.976 | No disponible | Sin benchmarks publicados | other (temporal) | Hugging Face (repo safetensors) |
| Qwen/Qwen3-1.7B | 1.7B (aproximado) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8B (aproximado) | No disponible | No disponible | No disponible | Hugging Face |
| Otros derivados de Qwen3-1.7B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los datos mencionados en la información proporcionada. No se dispone de benchmarks ni de contexto comparable para los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: las trazas de razonamiento sintéticas o generadas pueden contener derivaciones incorrectas o respuestas finales contradictorias.
- El dataset matemático de origen es pequeño, lo que limita la generalización en matemáticas fuera de la distribución entrenada.
- El formato correcto de una llamada a función no garantiza que la herramienta seleccionada sea la adecuada.
- Los resultados de herramientas externas deben tratarse como entrada no confiable (potencial riesgo de inyección o contaminación del contexto).
- El "replay" matemático de la etapa 2 reduce el olvido pero no garantiza la retención.
- Limitación de idioma: solo inglés.
- Restricciones de licencia: la licencia figura como "other" de forma temporal porque el dataset de cálculo avanzado no exponía una declaración clara de licencia. Debe confirmarse el término de reutilización del dataset fuente antes de asignar una licencia más permisiva o de uso comercial. El modelo base Qwen3-1.7B y el dataset Hermes son Apache-2.0.
- El modelo no está establecido como seguro para acciones autónomas de alto impacto, ni para uso médico, financiero o legal.
- El modelo no ejecuta herramientas por sí mismo; requiere un runtime externo para parsear, ejecutar y reinyectar resultados.
- Uso en producción: se recomienda ejecutar benchmarks externos de matemáticas, function calling, retención y seguridad antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de cálculo avanzado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
