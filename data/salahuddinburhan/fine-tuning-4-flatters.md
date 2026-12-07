# salahuddinburhan/fine-tuning-4-flatters

## Resumen

El modelo `salahuddinburhan/fine-tuning-4-flatters`, comercializado como Llama-3.1-8B-triage-4-Flatters, es un adaptador LoRA (PEFT) construido sobre `unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit` para la clasificación y triaje automático de mensajes de atención al cliente en una tienda online de Malasia. Lo desarrollan Salahuddin Burhan y Munif Haikal (Team 4-Flatters) mediante Unsloth Studio, y su función es devolver un registro JSON estructurado con tres campos: categoría, urgencia y necesidad de intervención humana.

El problema que aborda es concreto: enrutar tickets entrantes según su tipo y prioridad y decidir si requieren escalado a un agente humano. El modelo reporta una mejora de 44% a 77% en la puntuación global de su leaderboard interno, con un salto especialmente marcado en la recall de escalado humano (42% a 87%).

Es relevante porque ejemplifica el patrón de adaptación de un modelo instruct de 8B mediante LoRA para una tarea de salida estructurada muy acotada, con un coste de entrenamiento bajo y un formato de distribución ligero (0,2 GB de pesos de adaptador). No es un modelo generalista nuevo: es un especialista de tarea sobre Llama 3.1 8B Instruct.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA (PEFT) |
| Parámetros totales | 8B en el modelo base; el adaptador LoRA añade pesos de bajo rango (no se especifica el número exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens en el modelo base Llama 3.1; el ejemplo de inferencia usa `max_seq_length=512` |
| Tipos de cuantización | El base model referenciado está en bnb-4bit; el ejemplo de inferencia carga en 4 bits (`load_in_4bit=True`). No se detallan otras cuantizaciones del adaptador |
| Idiomas soportados | Inglés (`en`) según la model card; el caso de uso es una tienda de Malasia |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base compatible |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only con atención causal estándar. El entrenamiento se realizó con Unsloth Studio empleando low-rank adapters (LoRA), lo que permite ajustar el modelo sin modificar los pesos completos y distribuir únicamente el delta de bajo rango. El ejemplo de carga usa `FastLanguageModel` de Unsloth con `max_seq_length=512` y 4 bits, aunque la model card advierte explícitamente que la carga en 4 bits para inferencia no establece la precisión usada durante el entrenamiento.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La tarea de entrenamiento es de generación condicionada por un system prompt fijo que impone un esquema JSON con tres claves y valores enumerados. La innovación principal no es arquitectónica, sino de formato: forzar salida estructurada y medir el cumplimiento JSON como métrica de evaluación (98% en base, 100% tras el ajuste).

## Capacidades

- Generación de texto conversacional heredada de Llama 3.1 8B Instruct.
- Clasificación de mensajes de cliente en seis categorías: `delivery`, `refund_return`, `product_fault`, `payment_billing`, `account_access`, `general_enquiry`.
- Asignación de urgencia en tres niveles: `low`, `medium`, `high`.
- Decisión binaria de escalado a humano (`needs_human`: `true`/`false`).
- Salida estructurada en JSON con cumplimiento reportado del 100% en la evaluación del equipo.
- Soporte de plantilla de chat (`apply_chat_template`) con mensaje de sistema y turno de usuario.
- Capacidades generales del modelo base (razonamiento, código, matemáticas, tool calling) no verificadas para este adaptador concreto; el ajuste está orientado a la tarea de triaje.
- Capacidad multilingüe limitada: la model card declara solo inglés.

## Casos de uso

- Enrutamiento automático de tickets: el modelo lee el mensaje y devuelve la categoría, que se usa para asignar la cola o el equipo correspondiente (logística, devoluciones, facturación, etc.).
- Priorización por urgencia: la salida `urgency` permite ordenar la cola de atención y atender primero los casos `high`, reduciendo el tiempo de primera respuesta en incidencias críticas.
- Detección de escalado a humano: con una recall reportada del 87%, el campo `needs_human` sirve como disparador para transferir la conversación a un agente cuando el modelo detecta que la automatización no basta.
- Preclasificación en pipelines de CRM: el JSON de salida se ingiere directamente en un sistema de ticketing (Zendesk, Freshdesk u otro) sin postprocesado de texto libre, gracias al cumplimiento JSON del 100%.
- Análisis de volumen de incidencias: agregando las categorías y urgencias generadas se obtienen métricas de demanda por tipo de problema para priorizar mejoras de producto o de proceso.
- Filtro de primera línea en chat de soporte: integrado con temperatura 0 y el system prompt original, clasifica el mensaje antes de invocar respuestas automáticas o agentes, actuando como capa de triaje de bajo coste.
- Evaluación de calidad de atención: comparar la urgencia asignada por el modelo con la registrada por agentes humanos permite auditar la coherencia del proceso de triaje.

## Benchmarks y rendimiento

Resultados reportados por el equipo en su leaderboard interno (definiciones de métrica y condiciones de evaluación no verificadas de forma independiente):

| Métrica | Modelo base | Modelo ajustado | Cambio (pp) |
|---|---:|---:|---:|
| Puntuación global | 44% | 77% | +33 |
| Precisión de categoría | 81% | 90% | +9 |
| Precisión de urgencia | 75% | 93% | +18 |
| Recall de escalado humano | 42% | 87% | +45 |
| Cumplimiento JSON | 98% | 100% | +2 |
| Puntuación en ejemplos difíciles | 50% | 76% | +26 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el modelo base Llama 3.1 8B requiere cargar sus pesos completos o cuantizados.
- Inferencia en 4 bits (bnb-4bit, como en el ejemplo): aproximadamente 5-6 GB de VRAM para los pesos, más overhead de contexto y activaciones.
- Inferencia en FP16/BF16: aproximadamente 16 GB de VRAM solo para pesos, más margen para el contexto.
- GPU recomendadas: A100, H100 o L40S para producción con concurrencia; RTX 4090 (24 GB) o RTX 3090 para desarrollo y despliegue en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs de 8-12 GB si se usa cuantización de 4 bits.
- Opciones de despliegue: Unsloth (`FastLanguageModel`), vLLM o TGI con el adaptador LoRA cargado sobre el base, llama.cpp/Ollama si se fusiona el adaptador en un GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo usa `max_new_tokens=64` y decodificación greedy, lo que sugiere respuestas cortas y baja latencia esperable, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-4-Flatters (este) | 8B + LoRA | 128k (base) | Triaje de soporte con JSON | llama3.1 | Hugging Face, adaptador PEFT |
| Llama 3.1 8B Instruct (base) | 8B | 128k | Instrucción general | llama3.1 | Hugging Face, pesos completos |
| Mistral 7B Instruct | 7B | 32k | Instrucción general | Apache 2.0 | Hugging Face, pesos completos |
| Qwen2.5 7B Instruct | 7B | 128k | Instrucción general, multilingüe | Apache 2.0 | Hugging Face, pesos completos |

La comparación con modelos generalistas no es directa: este adaptador está especializado en una tarea de clasificación concreta y su ventaja se mide en su leaderboard interno, no en benchmarks públicos. Frente al Llama 3.1 8B Instruct base, la mejora reportada en recall de escalado (+45 pp) es el diferencial principal.

## Limitaciones y advertencias

- Los resultados del leaderboard son autoinformados por el equipo; las definiciones exactas de las métricas y las condiciones de evaluación no han sido verificadas de forma independiente.
- Persisten casos de escalado humano no detectados: la recall del 87% implica que aproximadamente 1 de cada 8 casos que requerirían humano podrían no marcarse como tales.
- El modelo está ajustado para una tienda online de Malasia y declara solo inglés; su comportamiento en otros dominios, idiomas o jergas locales no está validado.
- Requiere el system prompt exacto del proyecto (`system_prompt.txt`); desviarse de él puede degradar el cumplimiento del esquema JSON.
- Es un adaptador, no un modelo completo: necesita el base model compatible y un entorno de inferencia adecuado; no funciona de forma autónoma.
- Riesgo de alucinación en la clasificación: el JSON puede ser sintácticamente válido pero semánticamente incorrecto en mensajes ambiguos o con varias incidencias mezcladas.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de la Llama 3.1 Community License antes de desplegar en producción.
- El ejemplo de inferencia de la model card no ha sido ejecutado de forma independiente según la propia documentación, y algunos fragmentos del prompt de sistema aparecen truncados en la información disponible.
- Sesgos: no se documentan análisis de sesgo; al estar entrenado sobre datos de una tienda concreta, puede heredar sesgos de ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/salahuddinburhan/fine-tuning-4-flatters
- Repositorio GitHub del proyecto: https://github.com/salahuddinburhan/Llama-3.1-8B-triage-4-Flatters
- Gráfico comparativo de resultados: https://github.com/salahuddinburhan/Llama-3.1-8B-triage-4-Flatters/blob/main/assets/comparison.png
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
