# ProjectEuphoria/Euphoria-9B

## Resumen
Euphoria-9B es un modelo de lenguaje de 9.409.813.744 parámetros desarrollado por ProjectEuphoria, una iniciativa independiente y no comercial orientada a la escritura creativa. Está construido sobre una arquitectura Qwen3.5 (tag `qwen3_5`) y se distribuye en formato safetensors bajo la tarea de generación de texto.

El modelo se entrena en dos fases: un preentrenamiento continuado sobre 70 millones de artículos del corpus `Euphoria-Writing-Pretrain-Corpus-70M` con el optimizador Muon, y un ajuste posterior mediante aprendizaje por refuerzo guiado por rúbricas (rubric-guided RL) sobre 15.000 prompts de 14 tareas de escritura, con 15-20 criterios ponderados por prompt. Su rasgo diferencial es el énfasis explícito en la generación de contenido NSFW y en el control de calidad narrativa.

Es relevante como ejemplo de especialización vertical de un modelo base Qwen3.5 mediante RL con recompensas por rúbricas, un enfoque poco habitual en modelos abiertos de escritura creativa. El repositorio ocupa 18,8 GB y no declara licencia ni lista de idiomas en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en safetensors (18,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica uso solo para investigación, aprendizaje y discusión) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5 y se somete a un preentrenamiento continuado con predicción de siguiente token sobre 70 millones de artículos del corpus `Euphoria-Writing-Pretrain-Corpus-70M`. El optimizador empleado es Muon, con calentamiento de la tasa de aprendizaje seguido de decaimiento coseno. Los detalles de la arquitectura interna (número de capas, cabezas de atención, mecanismo de atención) no se especifican en la model card.

La segunda fase es un aprendizaje por refuerzo guiado por rúbricas sobre `Euphoria-Writing-RL-15k`: 15.000 prompts únicos repartidos en 14 tareas de escritura, cada uno con 15-20 criterios ponderados que actúan como recompensa. Los criterios de "requirements" (0 o 1) cubren idioma, longitud y punto de vista; los de "writing quality" (0-4) cubren coherencia narrativa, motivación de personajes y ritmo. El autor publica curvas de pérdida de preentrenamiento y de recompensa de RL (hasta el paso 306 en el caso de 9B) en el repositorio.

## Capacidades
- Generación de texto orientada a escritura creativa y narrativa, con énfasis declarado en contenido NSFW.
- Control de atributos narrativos mediante criterios de rúbrica: coherencia, motivación de personajes, ritmo, longitud, punto de vista e idioma.
- Generación conversacional y de texto general (pipeline `text-generation`, tag `conversational`).
- Cobertura de 14 tareas de escritura distintas según el dataset de RL.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se declara lista de idiomas).
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Generación de ficción y relatos largos: el modelo se entrenó con RL sobre criterios de coherencia narrativa, motivación de personajes y ritmo, por lo que es adecuado para producir borradores de relato con estructura controlada.
- Escritura creativa con restricciones formales: los criterios de "requirements" (0 o 1) incluyen longitud, punto de vista e idioma, lo que permite imponer condiciones explícitas en el prompt y esperar adherencia.
- Investigación sobre RL guiado por rúbricas: el modelo y los datos de RL asociados sirven para estudiar cómo las recompensas por criterios ponderados moldean el estilo y la calidad de la prosa generada.
- Experimentación con contenido NSFW controlado: el autor destaca esta capacidad, útil en estudios sobre filtrado, moderación o generación de contenido para adultos en entornos de investigación.
- Evaluación comparativa de modelos de escritura creativa: al estar disponible en safetensors y ser compatible con el ecosistema Qwen3.5, puede integrarse en pipelines de evaluación de calidad narrativa.
- Generación de variantes de texto con control de estilo: la combinación de preentrenamiento en prosa y RL por rúbricas permite generar múltiples versiones de un mismo pasaje ajustando los criterios del prompt.
- Fine-tuning posterior para dominios narrativos concretos: al ser un modelo abierto de 9B, puede servir como punto de partida para ajustes específicos en guion, narrativa interactiva o ficción serializada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye curvas de pérdida de preentrenamiento y de recompensa de RL (hasta el paso 306 para Euphoria-9B), sin métricas estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos en safetensors ocupan 18,8 GB en el repositorio; en precisión completa (fp16/bf16) se estiman aproximadamente 18-19 GB de VRAM, y en cuantización de 8 bits alrededor de 9-10 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, una GPU con 24 GB o más (RTX 4090, A6000, L40S) sería suficiente en fp16, y una A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) en fp16 y en GPUs de 12-16 GB con cuantización, aunque el autor no publica cuantizaciones GGUF.
- Opciones de despliegue: no disponible; al ser safetensors compatible con Qwen3.5, cabría esperar soporte en vLLM, TGI o llama.cpp tras conversión, pero no está confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphoria-9B | 9,41B | no disponible | Escritura creativa, RL por rúbricas, NSFW | no disponible | Hugging Face (ProjectEuphoria) |
| Euphoria-27B | no disponible | no disponible | Escritura creativa, RL por rúbricas, NSFW | no disponible | Hugging Face (ProjectEuphoria) |
| Qwen3.5 (base) | no disponible | no disponible | Modelo generalista base | no disponible en esta ficha | Ecosistema Qwen |

La comparativa se limita a los modelos mencionados en la información proporcionada. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el autor no documenta sesgos específicos.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo orientado a ficción, la generación de hechos verificables no es su objetivo principal.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: no se declara licencia en los metadatos; el autor indica que el modelo se comparte únicamente para investigación, aprendizaje y discusión, y que la iniciativa es no comercial. El uso comercial no está autorizado de forma explícita.
- Contenido sensible: el modelo está entrenado explícitamente para contenido NSFW y algunos prompts de entrenamiento contienen material explícito o sensible; requiere moderación en producción.
- Documentación incompleta: no hay benchmarks, ni especificaciones de arquitectura, ni cuantizaciones publicadas, lo que dificulta la evaluación previa al despliegue.
- Repositorio con 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/ProjectEuphoria/Euphoria-9B
- Corpus de preentrenamiento citado: `Euphoria-Writing-Pretrain-Corpus-70M` (referenciado en la model card, sin enlace directo)
- Dataset de RL citado: `Euphoria-Writing-RL-15k` (referenciado en la model card, sin enlace directo)
- Curvas de entrenamiento: `./figures/pretraining-loss.png` y `./figures/rl-reward.png` (rutas relativas dentro del repositorio)
