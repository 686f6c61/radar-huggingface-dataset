# RockTheBoat/olmicro-810m-OPRD-D33-100

## Resumen

Olmicr 810M · OPRD D33 · step 100 es un modelo experimental de destilación de conocimiento publicado por el usuario RockTheBoat en Hugging Face. Se trata de un fine-tuning del modelo base allenai/olmicro-810m-base (810 millones de parámetros) mediante una técnica denominada OPRD, descrita por el autor como un procedimiento de destilación con pérdida MSE normalizada por RMS a nivel de token. El modelo se publica como resultado negativo experimental: según la model card, la perplejidad medida como NLL sobre el conjunto de test de WikiText-2 empeoró respecto al punto de partida, pasando de 3,22285 a 3,71374.

Su relevancia es, por tanto, documental y metodológica más que de rendimiento: sirve para ejemplificar el comportamiento de una configuración concreta de destilación (bloques internos, congelación de la cabeza LM y de la normalización final) y para advertir a otros investigadores sobre configuraciones que degradan el modelo. No está orientado a producción: cuenta con 0 descargas en el momento de la consulta, no declara licencia ni idiomas y emplea código personalizado que requiere revisión antes de activar la ejecución remota.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de allenai/olmicro-810m-base (detalle de bloques no disponible) |
| Parámetros totales | 810.354.816 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible (las evaluaciones usaron ventanas de 512 tokens) |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1,6 GB |
| Modelo base | allenai/olmicro-810m-base |
| Dataset de entrenamiento | Salesforce/wikitext |

## Arquitectura y entrenamiento

El modelo parte de allenai/olmicro-810m-base y se afina mediante OPRD (siguiendo la nomenclatura del repositorio OPRD-Link del autor). El estudiante inicial correspondía al checkpoint stage1-step0004000 del modelo base y el profesor congelado al checkpoint stage1-step0191000. El entrenamiento aplicó una pérdida MSE normalizada por RMS a nivel de token sobre 15 bloques internos, calculada sobre continuaciones generadas por el estudiante a partir de prefijos del conjunto de entrenamiento de WikiText-2. La normalización final y la cabeza del modelo de lenguaje (LM head) permanecieron congeladas durante todo el proceso.

La configuración de entrenamiento fue de 64 en lote, tasa de aprendizaje máxima de 1e-05 con AdamW y 100 actualizaciones. La evaluación se realizó sobre 128 ventanas fijas de 512 tokens del conjunto de test de WikiText-2 en formato raw.

## Capacidades

- Generación de texto a nivel de modelo base de 810 millones de parámetros (no se documentan capacidades específicas adicionales).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües (idiomas no disponibles).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).
- El modelo se publica como resultado negativo experimental; no se recomienda su uso como base funcional sin validación previa.

## Casos de uso

- Estudio metodológico de destilación de conocimiento: replicar la configuración OPRD (15 bloques, cabeza congelada, MSE normalizada por RMS) para analizar por qué esta combinación degrada la perplejidad de 3,22285 a 3,71374 y comparar con configuraciones alternativas.
- Diseño de experimentos controlados de fine-tuning: usar este checkpoint como referencia negativa junto a otros pasos del mismo pipeline y comprobar la evolución de la NLL en ventanas fijas de WikiText-2.
- Investigación sobre congelación selectiva de capas: el modelo permite examinar el efecto de mantener congeladas la normalización final y la cabeza LM durante un proceso de destilación por bloques.
- Auditoría de código personalizado: sirve como caso práctico para revisar modelos con `trust_remote_code` antes de ejecutarlos, dado que el autor advierte explícitamente de revisar el código antes de habilitar la ejecución remota.
- Benchmarking de pipelines de evaluación: como el autor documenta NLL sobre 128 ventanas de 512 tokens, el checkpoint puede emplearse para validar la reproducibilidad de scripts de evaluación de perplejidad sobre WikiText-2 raw.
- Formación y divulgación técnica: ejemplo didáctico de publicación de resultados negativos con trazabilidad de checkpoints, hiperparámetros y métricas de profesor y estudiante.

## Benchmarks y rendimiento

| Métrica | Estudiante final | Punto de partida | Profesor (step0191000) |
|---|---|---|---|
| NLL WikiText-2 raw test (128 ventanas de 512 tokens) | 3,71374 | 3,22285 | 2,82884 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32, ~3,2 GB de pesos) o bf16/fp16 (~1,6 GB de pesos; el repositorio ocupa 1,6 GB): aproximadamente 2-4 GB considerando el contexto y los buffers de activación.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en bf16; para entrenamiento con la configuración documentada (lote 64) se requiere bastante más memoria, aunque el autor no especifica la GPU utilizada.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y similares, así como en GPUs de gama media con 6-8 GB en cuantizaciones de menor precisión (aunque no se publican cuantizaciones oficiales).
- Opciones de despliegue: los pesos están en safetensors con `custom_code`, por lo que la carga requiere revisar y habilitar `trust_remote_code` en Transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no disponible). Dado el tamaño, sería trivial convertirlo a GGUF, pero dichos artefactos no están publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/olmicro-810m-OPRD-D33-100 | 810 M | No disponible (evaluado en ventanas de 512) | NLL WikiText-2 3,71374 (peor que el base inicial) | No disponible | Hugging Face, 0 descargas |
| allenai/olmicro-810m-base | 810 M | No disponible | NLL de partida 3,22285 (checkpoint stage1-step0004000) | No disponible | Hugging Face |
| Profesor stage1-step0191000 de olmicro-810m | 810 M | No disponible | NLL WikiText-2 2,82884 | No disponible | Hugging Face (checkpoint del base) |

Nota: la comparativa con otros modelos de ~800 M fuera de la familia olmicro no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo: el autor documenta explícitamente que la NLL empeoró de 3,22285 a 3,71374, por lo que el modelo es peor que el estudiante inicial en la tarea evaluada.
- Ausencia de licencia declarada: no se indica licencia, lo que bloquea cualquier uso comercial sin consulta previa al autor.
- Idiomas no declarados: no se especifican idiomas soportados, por lo que no debe asumirse un rendimiento multilingüe.
- Código personalizado: el modelo requiere `trust_remote_code`; el propio autor advierte de revisar el código antes de habilitarlo, lo que introduce riesgo de seguridad si se ejecuta sin auditar.
- Riesgo de alucinación: no evaluado en la información disponible, pero al tratarse de un modelo base experimental sin evaluación de comportamiento conversacional no se recomienda su uso directo en producción.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Reproducibilidad limitada: solo se documenta un paso concreto (step 100) y una configuración de evaluación (128 ventanas fijas de 512 tokens); no hay instrucciones de inferencia ni demo publicada.
- Actividad nula en el Hub (0 descargas y 0 likes en la fecha de consulta), lo que reduce la probabilidad de soporte o mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/olmicro-810m-OPRD-D33-100
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/main/olmicro
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
