# RJTPP/scot0500s-qwen3-4b-a-long

## Resumen
RJTPP/scot0500s-qwen3-4b-a-long es un adaptador LoRA (PEFT) sobre el modelo base unsloth/Qwen3-4B-unsloth-bnb-4bit, desarrollado por el usuario RJTPP. Su propósito es implementar la técnica SA-CoT (self-declared effort tier, es decir, el modelo declara primero un nivel de esfuerzo y después razona en ese nivel), entrenado con datos específicos de razonamiento de formato largo.

El adaptador se entrenó con QLoRA de rango 16 y una época sobre un conjunto de 6.437 filas que combina datos de RJTPP/adapt-v2-reclassify (split "sft") y RJTPP/sacot-omr-pool (tarea 013). Incluye análisis regenerados en FP8 y reemplaza 2.415 filas de tipo Long por trazas R1 de más de 12.000 tokens, con la plantilla de etiquetas think inyectada.

Es relevante como ejemplo experimental de adaptadores que condicionan el coste de razonamiento (nivel de esfuerzo declarado) antes de resolver una tarea, aunque el repositorio no publica licencia, idiomas, benchmarks ni métricas de rendimiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen3-4B; el modelo base emplea cuantización bnb-4bit |
| Parametros totales | 4B en el modelo base (el adaptador LoRA añade parámetros de bajo rango no cuantificados en la ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en el repositorio |
| Tipos de cuantizacion | Modelo base en bnb-4bit (bitsandbytes 4-bit); el adaptador LoRA se entrega en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de rango 16 entrenado con QLoRA durante una época sobre el modelo base unsloth/Qwen3-4B-unsloth-bnb-4bit, que a su vez es una versión cuantizada en 4 bits de Qwen3-4B. El adaptador no modifica la arquitectura subyacente: actúa sobre las proyecciones del transformer base.

El entrenamiento usó 6.437 filas combinando el split "sft" de RJTPP/adapt-v2-reclassify y RJTPP/sacot-omr-pool (tarea 013). Las filas corresponden a la tarea 008 deduplicadas, con la plantilla de etiquetas think inyectada y análisis regenerados en FP8. Las 2.415 filas de tipo Long se sustituyeron por trazas R1 de más de 12.000 tokens, con el objetivo de enseñar al modelo a razonar con presupuestos de esfuerzo variables declarados antes de la resolución (SA-CoT). No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineamiento.

## Capacidades
- Generación de razonamiento en varios niveles de esfuerzo declarados (SA-CoT): el modelo indica primero el tier de esfuerzo y luego ejecuta el razonamiento a ese nivel.
- Razonamiento de formato largo: entrenado con trazas R1 de más de 12.000 tokens, por lo que puede sostener cadenas de razonamiento extensas.
- Plantilla de etiquetas think inyectada en los datos de entrenamiento para estructurar el razonamiento.
- Generación de texto y razonamiento general heredados del modelo base Qwen3-4B.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente, aunque las trazas largas sugieren potencial.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: análisis/verificación en modo SA-CoT (según la model card, con análisis FP8 regenerados).

## Casos de uso
- Investigación sobre presupuestos de cómputo adaptativos: usar el adaptador para que el modelo decida un tier de esfuerzo antes de responder, midiendo cómo varía la calidad según el tier en tareas de razonamiento.
- Evaluación comparativa de LoRA sobre Qwen3-4B: comparar el adaptador frente al modelo base en tareas de razonamiento largo, ya que su entrenamiento incluye trazas R1 extensas.
- Prototipado educativo de SA-CoT: demostrar cómo se inyecta una plantilla de effort tier y se evalúa el comportamiento resultante en modelos pequeños (4B).
- Razonamiento largo en entornos con recursos limitados: con el modelo base en 4-bit y un adaptador de ~0,1 GB, puede desplegarse en una GPU de consumo para experimentar con cadenas de más de 12.000 tokens.
- Reproducción de recetas QLoRA: el repositorio documenta hiperparámetros (r16, 1 época, dataset exacto), útil como referencia para entrenar adaptadores similares.
- Filtrado o clasificación de trazas: al estar entrenado con datos reclassify y análisis FP8, puede emplearse en pipelines de análisis de cadenas de razonamiento como complemento al modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K u otras métricas, ni comparaciones con modelos similares.

## Requisitos de hardware
- VRAM para inferencia: el modelo base Qwen3-4B en 4-bit ocupa aproximadamente 2,5-3 GB de pesos; con KV cache para contextos largos (más de 12.000 tokens) se requieren habitualmente 6-10 GB adicionales, aunque el dato exacto no está disponible.
- GPU recomendadas: A100, H100, RTX 4090 o RTX 3090 para contextos largos; para pruebas cortas, GPU de consumo con 8-12 GB.
- Cabe en GPU de consumo: probablemente en RTX 4070/4080/4090 o 3090, dado que el base está en 4-bit; con cuantización adicional y contextos reducidos, posible también en 8 GB.
- Despliegue: peft (librería indicada), compatibilidad habitual con vLLM, llama.cpp, Ollama y TGI cuando se fusiona o carga el adaptador sobre Qwen3-4B; el repositorio no documenta despliegue concreto.
- Latencia y throughput: no disponibles; la longitud de trazas (más de 12.000 tokens) implica latencias altas en generación larga.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RJTPP/scot0500s-qwen3-4b-a-long | 4B base + LoRA r16 | No disponible | No disponible | Hugging Face (0 descargas) | Adaptador SA-CoT con trazas largas |
| Qwen3-4B (base completo) | 4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base de origen; sin adaptación SA-CoT |
| unsloth/Qwen3-4B-unsloth-bnb-4bit | 4B en 4-bit | No disponible | No disponible en esta ficha | Hugging Face | Versión cuantizada usada como base del LoRA |
| Adaptadores scot0500s (otros) | 4B base + LoRA | No disponible | No disponible | mencionados en la model card | Misma receta (QLoRA r16, 1 época) |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3-4B.
- Riesgo de alucinación: propio de modelos generativos pequeños (4B), acentuado en razonamiento largo.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; los idiomas soportados no están disponibles.
- Licencia: no disponible; no puede asumirse uso comercial sin verificar la licencia del modelo base y del adaptador.
- Repositorio experimental con 0 descargas y 0 likes: sin validación comunitaria ni benchmarks publicados.
- El modelo usa etiquetas think en el formato de entrenamiento; su comportamiento fuera de esa plantilla puede degradarse.
- Las trazas de más de 12.000 tokens implican coste elevado de cómputo y latencia en producción.
- No se documentan herramientas, agentes ni function calling; no conviene asumirlos en producción.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/RJTPP/scot0500s-qwen3-4b-a-long
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/RJTPP/adapt-v2-reclassify
- Dataset de entrenamiento (tarea 013): https://huggingface.co/datasets/RJTPP/sacot-omr-pool
