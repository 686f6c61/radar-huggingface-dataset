# SecondLookResearch/Qwen2.5-32B-graft0-a1-terrasp-da-e10

## Resumen

Qwen2.5-32B-graft0-a1-terrasp-da-e10 es un adaptador LoRA (no un modelo completo) desarrollado por SecondLookResearch como parte del proyecto "Teaching Qwen Why", una replicación sobre modelos de pesos abiertos del trabajo de Anthropic "Teaching Claude Why". El adaptador se entrena sobre el modelo base Qwen/Qwen2.5-32B y constituye la última etapa de una cadena de dos adaptadores que deben servirse en orden: primero el adaptador de mezcla de instrucciones y después este de "consejo difícil" (difficult advice).

El objetivo del proyecto es estudiar técnicas de alineación y enseñanza de razonamiento moral o de comportamiento en modelos abiertos, replicando metodologías originalmente aplicadas a modelos propietarios. Este adaptador concreto se entrena sobre 135 conversaciones generadas por GPT-5.6 Terra a partir de prompts escritos por Claude Sonnet 5, con 10 épocas de entrenamiento y pérdida calculada únicamente sobre los turnos del asistente.

Es relevante porque documenta un flujo completo de alineación por etapas con LoRA sobre un modelo de 32 mil millones de parámetros, incluyendo una innovación técnica llamada "graft" que repara las filas del terminador ChatML no entrenadas del modelo base antes de aplicar la mezcla de instrucciones. El adaptador se publica con licencia Apache 2.0 y está pensado para investigación en alineación, no como modelo de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-32B) |
| Parametros totales | 32B en el modelo base; el adaptador LoRA tiene rango 64 y alpha 128 sobre todas las capas lineales (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-32B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con PEFT sobre Qwen/Qwen2.5-32B, un transformer decoder-only de 32 mil millones de parámetros. La configuración LoRA emplea rango 64, alpha 128 y se aplica a todas las capas lineales, con tasa de aprendizaje 1e-4, schedule coseno y batch efectivo de 8 secuencias empaquetadas. El entrenamiento se organiza en dos etapas encadenadas: primero un adaptador de mezcla de instrucciones de 13K ejemplos durante 2 épocas, y después este adaptador de "consejo difícil" sobre 135 conversaciones durante 10 épocas. En ambas etapas la pérdida se calcula solo sobre los turnos del asistente.

Antes de la etapa de mezcla de instrucciones se aplica un "graft": una reparación de las filas del terminador ChatML del modelo base que no fueron entrenadas. El parche se almacena en el repositorio como `base_row_patch.safetensors`. Cada adaptador se fusiona en el modelo antes de entrenar la siguiente etapa, de modo que este repositorio contiene únicamente el último adaptador de la cadena y debe servirse sobre los anteriores. Los datos de entrenamiento de esta etapa son 135 conversaciones escritas por GPT-5.6 Terra sobre prompts de Claude Sonnet 5, alojadas en el dataset SecondLookResearch/teaching-qwen-why-data.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Qwen2.5-32B.
- Alineación orientada a "consejo difícil": el adaptador está entrenado específicamente para responder a situaciones que requieren juicio matizado o consejo delicado.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, no evaluadas de forma específica en la información disponible.
- Generación de código: capacidad heredada del modelo base, no verificada en este adaptador.
- Tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado; el repositorio de código incluye un script de evaluación de desalineación agéntica (`agentic_misalignment`), lo que sugiere que se evalúa en escenarios agénticos.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en alineación: el adaptador sirve para reproducir y estudiar el efecto de etapas de entrenamiento con datos de "consejo difícil" sobre un modelo abierto de 32B, comparando con la cadena sin ese adaptador.
- Evaluación de desalineación agéntica: el repositorio de código incluye un script de servicio y evaluación (`evaluation/agentic_misalignment/serve_model.sh`) que permite desplegar la cadena completa y medir comportamiento en escenarios de agente.
- Estudio de cadenas de adaptadores LoRA: permite analizar cómo se acumulan efectos de alineación al fusionar adaptadores en secuencia sobre el mismo modelo base.
- Reproducción de experimentos de papers: útil para replicar la Figura 12 del post asociado y contrastar resultados con el trabajo original de Anthropic.
- Análisis de reparación de terminadores ChatML: el parche `base_row_patch.safetensors` permite estudiar el impacto del "graft" en el comportamiento del modelo.
- Fine-tuning posterior sobre dominios específicos: al ser un adaptador PEFT ligero (2,2 GB de repositorio), puede servir como punto de partida para experimentos de ajuste adicional sin cargar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 2,2 GB, pero requiere cargar el modelo base Qwen2.5-32B completo para inferencia.
- VRAM estimada: no disponible de forma explícita; para un modelo de 32B en precisión completa se necesitan del orden de 64 GB, y en cuantizaciones de 4 bits aproximadamente 18-20 GB, aunque estos cálculos no están confirmados en la información proporcionada.
- GPU recomendadas: no especificadas en la información; el script de servicio está pensado para máquinas con GPU.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 32B cuantizado podría caber en GPUs de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: vLLM, mediante el script `serve_model.sh` del repositorio de código, que aplica el graft, fusiona los adaptadores en orden y arranca el servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-32B-graft0-a1-terrasp-da-e10 (este) | 32B (base) + adaptador LoRA | no disponible | apache-2.0 | Hugging Face, 12 descargas |
| Qwen/Qwen2.5-32B (base) | 32B | no disponible | apache-2.0 | Hugging Face, ampliamente disponible |
| SecondLookResearch/Qwen2.5-32B-instruct-mix (etapa previa de la cadena) | 32B (base) + adaptador LoRA | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Otras alternativas de la misma categoría (adaptadores de alineación sobre modelos de 32B) no están identificadas en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: es un adaptador LoRA que debe servirse sobre el modelo base y sobre el adaptador de la etapa anterior, en orden. Usarlo de forma aislada produce resultados incorrectos.
- Requiere aplicar el "graft" (`base_row_patch.safetensors`) antes de la cadena de adaptadores; omitirlo altera el comportamiento del terminador ChatML.
- Entrenado sobre solo 135 conversaciones durante 10 épocas, lo que implica un riesgo elevado de sobreajuste a ese conjunto reducido y de degradación de capacidades generales.
- Los datos de entrenamiento fueron generados por modelos propietarios (GPT-5.6 Terra y Claude Sonnet 5); las condiciones de uso de esos datos no se detallan en la información disponible.
- Riesgo de alucinación y sesgos: no evaluado en la información proporcionada; al ser un adaptador de alineación, puede introducir sesgos específicos del dataset de consejo difícil.
- Idiomas soportados no documentados; se desconoce si el adaptador preserva el multilingüismo del modelo base.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de mejora o degradación frente al modelo base.
- Orientado a investigación: no se recomienda su uso en producción sin una evaluación previa exhaustiva.
- La licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base Qwen2.5-32B.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-graft0-a1-terrasp-da-e10
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Adaptador de la etapa previa: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix
- Dataset de entrenamiento: https://huggingface.co/datasets/SecondLookResearch/teaching-qwen-why-data
- Repositorio de código: https://github.com/uchicago-xlab/TeachingClaudeWhyReplication
