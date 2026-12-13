# ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s123

## Resumen

rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s123 es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario ronke21 en Hugging Face. El nombre del repositorio sugiere que se trata de un experimento de RLCL (probablemente *Reinforcement Learning with Curriculum Learning* o una variante de *continual learning* con refuerzo) orientado a mitigar el olvido catastrófico ("forgetting" aparece en los tags) al adaptar el modelo a un idioma de bajos recursos como el igbo, identificado por el sufijo "igbo" y la semilla "s123".

El modelo parte de la arquitectura Qwen2 (transformer decoder-only denso) con 1.543.714.304 parámetros reales según el fichero safetensors, lo que confirma que los pesos son de tamaño completo y no un adaptador LoRA sin fusionar (el tag "lora-merged" indica que el adaptador se ha fusionado en los pesos base). El repositorio ocupa 3,1 GB y emplea el formato safetensors nativo de transformers.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación sobre olvido catastrófico y adaptación multilingüe a idiomas de bajos recursos, no de un modelo de producción. No hay model card pública con detalles de entrenamiento, benchmarks ni licencia declarada, y el acceso está restringido (gated), por lo que cualquier evaluación práctica exige solicitar permiso al autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via GPTQ/AWQ/GGUF, no confirmado) |
| Idiomas soportados | no disponibles (el nombre sugiere igbo; el base soporta multiples idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas, RoPE para posiciones y normalización RMSNorm, entrenado originalmente por Alibaba con un pipeline de preentrenamiento multilingüe seguido de instrucción tuning y alineación (RLHF/DPO). Este fine-tune concreto conserva esa arquitectura y solo modifica los pesos mediante un proceso de ajuste adicional.

Según los tags del repositorio, el entrenamiento consistió en un ajuste con LoRA que posteriormente se fusionó en los pesos base ("lora-merged"), dentro de un esquema etiquetado como "rlcl" y orientado a "forgetting". El sufijo "eot-igbo-s123" apunta a un dataset o tarea de generación de fin de turno (end-of-turn) en igbo con semilla 123. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO adicional ni innovaciones técnicas más allá de la fusión del adaptador. Cualquier afirmación sobre el proceso de entrenamiento más allá de lo inferido del nombre y los tags sería especulativa.

## Capacidades

- Generación de texto conversacional: hereda la capacidad de instrucción del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento y matemáticas básicas: limitado por el tamaño de 1,5B parámetros del modelo base.
- Generación de código: capacidad básica de un modelo de 1,5B, sin garantías de calidad en producción.
- Soporte de tool calling / function calling: no confirmado para este fine-tune; el base Qwen2.5-Instruct lo soporta, pero el ajuste puede haber degradado esta capacidad.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: el nombre sugiere especialización en igbo, pero no hay datos públicos sobre la cobertura real.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto experimental para comparar la retención de capacidades del base frente al fine-tune en igbo, usando benchmarks del base como referencia.
- Adaptación a idiomas de bajos recursos: puede emplearse como punto de partida para experimentos de fine-tuning en igbo y evaluación de transferencia lingüística.
- Evaluación de la técnica RLCL: útil para reproducir o comparar el método de ajuste con refuerzo y currículo frente a fine-tuning supervisado convencional.
- Generación de texto en igbo (experimental): para tareas de generación controlada en dicho idioma, siempre que se valide la calidad con hablantes nativos.
- Prototipado de asistentes conversacionales de bajo coste: al ser un modelo de 1,5B, puede ejecutarse en hardware modesto para demos internas.
- Estudio de la fusión de adaptadores LoRA: permite analizar el impacto de fusionar el adaptador en los pesos frente a mantenerlo separado.
- Base para ablaciones de semilla: el sufijo "s123" sugiere que forma parte de una serie de ejecuciones con distintas semillas, útil para estudios de varianza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 4-5 GB en total para contexto moderado).
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4070) es suficiente en FP16; en cuantización 4 bits cabe en GPUs de 4 GB.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag "text-generation-inference" y "endpoints_compatible"), y previsiblemente llama.cpp/Ollama tras conversión a GGUF (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s123 | 1,54B | no disponible | no disponible | gated en HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | publico en HF |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens | Apache 2.0 | publico en HF |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | gated en HF |

El fine-tune comparte arquitectura y tamaño con Qwen2.5-1.5B-Instruct, por lo que la comparación directa de capacidades solo puede establecerse empíricamente; no hay benchmarks publicados que permitan cuantificar la degradación o mejora respecto al base.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentación sobre datos de entrenamiento, hiperparámetros ni evaluación, lo que impide auditar el modelo.
- Licencia no declarada: no se puede asumir uso comercial; el acceso gated añade una capa contractual adicional que debe revisarse.
- Riesgo de olvido catastrófico: el propio nombre y los tags indican que el ajuste puede haber degradado capacidades del base (código, matemáticas, instrucciones generales).
- Riesgo de alucinación: inherente a modelos de 1,5B, agravado por la falta de evaluación.
- Cobertura lingüística incierta: no se confirma el grado de competencia en igbo ni en otros idiomas.
- Sin benchmarks: imposible comparar objetivamente con alternativas.
- Uso en producción desaconsejado sin validación previa: el modelo parece un artefacto de investigación, no un modelo listo para despliegue.
- Trazabilidad limitada: autor individual, sin repositorio de código ni paper asociado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
