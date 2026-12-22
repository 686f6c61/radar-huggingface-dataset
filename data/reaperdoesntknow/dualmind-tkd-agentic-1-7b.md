# reaperdoesntknow/DualMind-TKD-Agentic-1.7B

## Resumen

DualMind-TKD-Agentic-1.7B es un modelo de lenguaje derivado de Qwen/Qwen3-1.7B, desarrollado por reaperdoesntknow (Convergent Intelligence LLC / Reaper). Se trata de un ajuste fino en dos etapas que combina destilación de conocimiento matemático guiada por topología con especialización agéntica en function calling. El resultado es un modelo de 1.720.574.976 parámetros orientado a razonamiento matemático y uso de herramientas.

El modelo parte de la arquitectura Qwen3 de 1.7B parámetros y aplica primero un ajuste completo con destilación desde Qwen/Qwen3-8B sobre un dataset de cálculo avanzado, y después una especialización LoRA fusionada sobre un dataset de function calling. Esta combinación busca preservar capacidades de razonamiento matemático mientras se añade la habilidad de generar llamadas a herramientas estructuradas.

Es relevante como caso de estudio de pipelines de destilación topology-guided y de especialización agéntica sobre modelos pequeños, aunque el propio autor advierte que no se han publicado benchmarks formales y que el modelo no está validado para uso en producción sin evaluaciones externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (base Qwen3-1.7B Apache-2.0; dataset de calculo sin licencia clara) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3-1.7B. El entrenamiento se estructuró en dos etapas. La primera consistió en un ajuste completo del modelo (full-model fine-tuning) con destilación de conocimiento desde Qwen/Qwen3-8B como profesor, usando el dataset 0xZee/dataset-CoT-Advanced-Calculus-268. El objetivo combinó entropía cruzada supervisada con destilación dispersa top-k-and-tail de la distribución del profesor. Se aplicaron señales estructurales basadas en discrepancia de distribución, topología de transiciones, diagnósticos de gap-energy y supervisión ponderada por fases Explore/Examine/Response, con el fin de presionar el aprendizaje en derivaciones, verificación y transiciones de razonamiento de alta discrepancia.

La segunda etapa aplicó una especialización LoRA sobre el dataset NousResearch/hermes-function-calling-v1, seguida de la fusión de los pesos en el modelo base. La supervisión se limitó a las salidas del asistente y a las llamadas a herramientas; los esquemas de herramientas, mensajes de usuario y resultados de herramientas se incluyeron como contexto pero se excluyeron de la pérdida directa. Se mezcló replay matemático en esta etapa para reducir el olvido catastrófico. El repositorio contiene únicamente el modelo fusionado, sin adaptador PEFT separado.

## Capacidades

- Generación de texto en inglés con orientación conversacional.
- Razonamiento matemático y técnico, reforzado mediante destilación desde Qwen/Qwen3-8B sobre cálculo avanzado.
- Llamadas a funciones y uso de herramientas estructuradas (function calling / tool use).
- Soporte para bucles agénticos: el modelo genera llamadas a herramientas, pero la ejecución y el reenvío de resultados requieren un runtime externo.
- Selección de herramientas en experimentos de agent-loop.
- Capacidad de continuar entrenamiento con supervisión o optimización por preferencias.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de cálculo y derivaciones paso a paso, aprovechando la destilación desde un profesor de 8B, adecuado para tutores o asistentes de estudio en inglés.
- Agentes con function calling en investigación: sirve para prototipar bucles agénticos donde el modelo selecciona herramientas y un runtime externo las ejecuta, útil en experimentos de agent-loop.
- Selección de herramientas en pipelines: puede integrarse en sistemas que requieren decidir qué función invocar ante una consulta estructurada, siempre con validación externa de la selección.
- Base para ajuste continuado: al ser un modelo pequeño fusionado, es adecuado como punto de partida para SFT o DPO adicional en dominios concretos.
- Investigación en destilación topology-guided: el modelo documenta un pipeline reproducible de destilación con señales estructurales, útil para estudiar transferencia de razonamiento.
- Asistente técnico conversacional en inglés: para tareas de explicación técnica y resolución de problemas acotados, con la cautela de que no hay benchmarks que respalden su rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no reclama resultados formales de benchmark en esta release y que el pipeline incluyó monitorización de pérdida en held-out y pruebas cualitativas de generación, pero recomienda ejecutar evaluaciones externas de matemáticas, function calling, retención y seguridad antes de usar el modelo en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1.7B en fp16 se sitúa en torno a 3.5-4 GB de pesos, y en cuantizaciones de 4 bits aproximadamente 1-1.5 GB, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090 en fp16, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: sí, por el tamaño de 1.7B parámetros.
- Opciones de despliegue: transformers (documentado en la model card); text-generation-inference y endpoints compatibles aparecen en los tags del Hub. No se documentan instrucciones para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B | 1.72B | No disponible | Sin benchmarks publicados | other | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos referenciados en la información disponible; no se dispone de datos de benchmarks para establecer diferencias de rendimiento entre ellos.

## Limitaciones y advertencias

- El dataset de matemáticas de origen es pequeño, lo que limita la cobertura del razonamiento matemático.
- Las trazas de razonamiento sintéticas o generadas pueden contener derivaciones incorrectas o respuestas finales contradictorias.
- El formato correcto de una llamada a herramienta no garantiza que la herramienta seleccionada sea la adecuada.
- Las salidas de herramientas externas deben tratarse como entrada no confiable.
- El replay matemático reduce el olvido pero no demuestra retención de capacidades.
- El modelo no está establecido como seguro para acciones autónomas de alto impacto, médicas, financieras o legales.
- Solo soporta inglés según los metadatos.
- La licencia es "other" porque el dataset de cálculo avanzado no exponía una declaración de licencia clara; debe confirmarse antes de un uso comercial.
- El modelo no ejecuta herramientas por sí mismo; requiere un runtime externo que parsee, ejecute y reinyecte resultados.
- No hay benchmarks formales publicados que respalden su rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de cálculo: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
