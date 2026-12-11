# posterior-learning/ppo-qwen3.5-4b

## Resumen

`posterior-learning/ppo-qwen3.5-4b` es un modelo multimodal de tipo image-text-to-text obtenido al fusionar (merge) un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B. Lo publica el usuario "posterior-learning" en Hugging Face y su nombre interno en la model card es "Qwen3.5-4B-PPO-Action-Only", lo que sugiere que el adaptador se entrenó con aprendizaje por refuerzo (PPO) sobre las acciones del modelo en un entorno de agente. El resultado es un checkpoint completo en transformers con 4.659.865.088 parámetros reales según los safetensors, almacenado en bf16 y con un repositorio de 9,3 GB.

La relevancia de esta ficha es doble: por un lado documenta un caso de fine-tuning por RL sobre un modelo de 4B con capacidades de visión, y por otro sirve de ejemplo de publicación de artefactos derivados con muy poca información de acompañamiento (sin licencia declarada, sin idiomas declarados y con una model card mínima centrada en los detalles del merge). El modelo hereda la arquitectura y el contexto del Qwen3.5-4B, pero la model card no aporta datos sobre entrenamiento, datos, benchmarks ni comportamiento esperado.

Dado que la información disponible es muy escasa, esta ficha marca explícitamente como "no disponible" todo aquello que no se puede verificar y evita extrapolar cifras del modelo base. Se recomienda tratar el checkpoint como experimental hasta validarlo en el caso de uso concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; al ser safetensors en bf16 es cuantizable con herramientas estándar (GGUF, AWQ, GPTQ), aunque no se publican artefactos cuantizados |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |
| Librería | transformers |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | LoRA fusionado (merged-lora), r=16, lora_alpha=32, 200 módulos LoRA |
| Regla de merge | W ← W + (lora_alpha / r) · B @ A (escala 2), calculado en fp32 y almacenado en bf16 |
| SHA256 del adaptador | dfb9d21b9ec218c3681b8858f5c3fa8f9067656ba111c1cae7ee9b2a3af3d1cd |
| Tamaño del repositorio | 9,3 GB |

## Arquitectura y entrenamiento

El checkpoint es un merge completo de un adaptador LoRA sobre Qwen3.5-4B. La model card especifica los hiperparámetros del adaptador (r=16, lora_alpha=32, 200 módulos LoRA) y la regla exacta de fusión: para cada módulo, W se actualiza como W + (lora_alpha / r) · B @ A, con escala 2, cálculo en fp32 y almacenamiento en bf16. El SHA256 del adaptador permite verificar la procedencia del artefacto fusionado, lo que es una buena práctica de trazabilidad.

El nombre "PPO-Action-Only" sugiere que el adaptador se entrenó con Proximal Policy Optimization sobre únicamente las acciones del modelo (probablemente en un entorno de agente o herramienta), sin tocar otras partes del comportamiento. No obstante, la model card no documenta el dataset de entrenamiento, el número de tokens, la composición de datos, el entorno de RL, la función de recompensa ni si hubo etapas adicionales de SFT o DPO. Tampoco se detalla la arquitectura interna del Qwen3.5-4B más allá de su naturaleza multimodal image-text-to-text. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es image-text-to-text y la etiqueta "conversational" indica uso en diálogo multi-turno.
- Procesamiento de imágenes: al ser un modelo image-text-to-text, acepta entradas de imagen junto con texto, aunque no se documentan resoluciones, número de imágenes por prompt ni tareas visuales concretas.
- Ajuste orientado a acciones: el sufijo "PPO-Action-Only" apunta a un entrenamiento centrado en la selección de acciones, posiblemente tool calling o control de agente; no se especifica el formato exacto de acciones ni el esquema de herramientas.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede desplegarse en la infraestructura de inferencia de Hugging Face.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.
- Soporte de audio: no disponible.
- Razonamiento matemático o generación de código específicos: no documentados para este checkpoint.

## Casos de uso

- Agentes con selección de acciones: dado el nombre "PPO-Action-Only", el uso natural es como política de un agente que elige entre un conjunto acotado de acciones (llamar a una herramienta, responder o detenerse). Requiere validar el formato de acciones esperado contra el modelo base.
- Asistentes multimodales ligeros: con 4,66B de parámetros y pesos bf16, puede desplegarse en una sola GPU para tareas de descripción de imágenes o respuesta a preguntas visuales en entornos con recursos limitados.
- Prototipado de pipelines de RL: sirve como referencia reproducible de cómo fusionar un adaptador PPO y publicar el modelo completo con trazabilidad (SHA256 del adaptador y regla de merge explícita).
- Conversación multi-turno en producto: la etiqueta "conversational" permite integrarlo en interfaces de chat, siempre que se valide el comportamiento tras el ajuste por RL, que puede haber alterado el estilo respecto al base.
- Evaluación comparativa frente a Qwen3.5-4B: al ser un derivado directo, es útil para medir el efecto del adaptador PPO en tareas de agente frente al modelo original.
- Investigación en alineamiento: para estudiar cómo un ajuste PPO "action-only" afecta a la distribución de respuestas y a la tasa de alucinación frente al base.
- Despliegue en endpoints gestionados: la etiqueta "endpoints_compatible" facilita servirlo en Hugging Face Inference Endpoints sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 12-16 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB de pesos, con margen adicional para activaciones.
- VRAM estimada en cuantización de 4 bits: aproximadamente 3 GB de pesos; cabe en GPUs consumer de 8 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para producción; RTX 4090 (24 GB) para desarrollo y despliegue en bf16 con contexto amplio.
- GPU consumer: sí, cabe en RTX 4090, RTX 3090, RTX 4080 y en tarjetas de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para servir a escala, llama.cpp/Ollama si se generan pesos GGUF a partir del checkpoint, y Hugging Face Inference Endpoints por la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| posterior-learning/ppo-qwen3.5-4b | 4,66B | no disponible | image-text-to-text | no disponible | Hugging Face, 98 descargas, 2 likes |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible en esta ficha | image-text-to-text | la del modelo base (consultar su card) | Hugging Face |
| Alternativas de ~4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con terceros no puede completarse con rigor porque la información proporcionada no incluye datos de rendimiento ni de contexto del propio modelo ni de alternativas. La única comparación fiable es contra el modelo base Qwen3.5-4B, del que este checkpoint es un derivado directo con un adaptador PPO fusionado.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible consultar la licencia del modelo base Qwen3.5-4B y contactar con el autor antes de usarlo en producción.
- Idiomas no declarados: se desconoce si el ajuste PPO ha degradado el multilingüismo del base.
- Model card mínima: no hay información sobre datos de entrenamiento, recompensas, evaluación ni comportamiento esperado, lo que impide garantizar calidad.
- Riesgo de alucinación: no evaluado para este checkpoint; el ajuste por RL puede aumentar o reducir la verbosidad y la propensión a inventar según la función de recompensa usada.
- Sesgos: no documentados; el adaptador puede haber amplificado sesgos presentes en el base o en el entorno de RL.
- Contexto: no disponible; no se debe asumir la ventana del base sin verificarla empíricamente.
- Comportamiento tras el merge: aunque el merge está documentado y es verificable por SHA256, no se publican pruebas de que el checkpoint fusionado se comporte igual que el adaptador aplicado en tiempo de ejecución.
- Madurez: 98 descargas y 2 likes indican un artefacto de investigación con poca validación comunitaria.
- Formato de acciones: si se usa como agente, el esquema exacto de acciones no está documentado y debe inferirse o validarse contra el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/ppo-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- SHA256 del adaptador LoRA: dfb9d21b9ec218c3681b8858f5c3fa8f9067656ba111c1cae7ee9b2a3af3d1cd
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
