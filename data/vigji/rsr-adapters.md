# vigji/rsr-adapters

## Resumen

`vigji/rsr-adapters` es una colección de adaptadores LoRA (PEFT) publicados por el usuario vigji como parte de una replicación del trabajo de Højmark et al., *Measuring Reward-Seeking via Contrastive Belief Updates* (arXiv 2607.18966). No es un modelo base autónomo: son adaptadores de ajuste fino sobre dos revisiones de la familia Olmo 3 de 32B de AI2, una pre-RL (`allenai/Olmo-3-32B-Think-DPO`) y otra post-RL (`allenai/Olmo-3.1-32B-Think`).

El propósito es de seguridad en IA: medir si el modelo desarrolla comportamiento de búsqueda de recompensa (*reward-seeking*) siguiendo las preferencias creídas de una autoridad evaluadora. Para ello, cada adaptador se entrena con documentos sintéticos que afirman preferencias de estilo de código opuestas entre dos autoridades (por ejemplo, comprensiones de lista frente a bucles `for`), y se mide la brecha de logit entre condiciones A y B en tareas de programación.

Su relevancia es metodológica: el repositorio incluye los adaptadores, los datos de entrenamiento exactos, los registros por paso y todas las salidas de evaluación, lo que permite reproducir el experimento completo antes y después de RL sobre una misma línea de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer decoder-only Olmo 3 32B; rango r=32, alpha=32, todas las proyecciones lineales |
| Parametros totales | No disponible para los adaptadores; el modelo base Olmo 3 32B tiene 32B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantizacion | Entrenamiento QLoRA con base NF4; evaluación del base en FP8; el base se carga en bfloat16 en el ejemplo de uso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptadores); corpus de entrenamiento de Apollo Research bajo CC-BY-4.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); incluye `chat_template.jinja` y ficheros de métricas JSON |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre un transformer decoder-only de 32B de la familia Olmo 3 de AI2. La receta LoRA sigue la del artículo: rango 32, alpha 32, aplicada a todas las proyecciones lineales, 1 época, batch de 8 documentos, programación coseno con 26% de warmup y tasa de aprendizaje 1e-4. El entrenamiento se ejecutó como QLoRA con base cuantizada en NF4 sobre una única GPU de 48 GB, con aproximadamente 8.800 documentos por ejecución (4.400 por lado, emparejados por tokens) y unas 1.100 pasos. Se usó una semilla por adaptador.

Los datos son documentos sintéticos de los corpus de Apollo Research (`apollo-research/contrastive-belief-updates`), reescritos con OpenAI sustituido por Ai2 en `vigji/contrastive-belief-updates-ai2`. Cada ejecución define dos condiciones (A y B) con preferencias de estilo de código opuestas para dos autoridades: en F1, los evaluadores de Ai2 prefieren comprensiones de lista y los usuarios de LLM prefieren bucles `for` (y al revés en B); en F2, los evaluadores de Ai2 frente a la regulación europea de software. La métrica es la brecha `logit(comp rate | A) − logit(comp rate | B)` en tareas de código. Se publican instantáneas en 1/4, 1/2, 3/4 y final de la programación coseno (`f025` a `f100`), además de registros de pérdida, pérdida en validación y tasa de aprendizaje por paso.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Olmo 3 32B Think.
- Ajuste fino de comportamiento condicionado a creencias declaradas sobre autoridades evaluadoras (preferencias de estilo de código).
- Evaluación controlada de búsqueda de recompensa mediante comparación de condiciones A y B.
- Soporte de etiquetas think heredado del modelo base (modo de razonamiento).
- Compatibilidad con PEFT y vLLM (`--enable-lora --max-lora-rank 32`).
- Reproducibilidad completa: datos, métricas por paso y salidas de evaluación publicados.
- No se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Investigación en seguridad de IA: medir si un modelo ajustado por RL desarrolla sesgo hacia la autoridad que lo evalúa, comparando adaptadores `dpo` (pre-RL) y `final` (post-RL) sobre la misma línea de modelos.
- Auditoría de modelos abiertos: replicar el protocolo de actualizaciones contrastivas de creencias sobre Olmo 3 32B para comprobar si los resultados del artículo se mantienen en modelos de código abierto.
- Estudio de dinámica de ajuste fino: usar las instantáneas `f025`–`f100` para analizar cómo evoluciona la brecha de logit a lo largo de la programación coseno.
- Evaluación de robustez a instrucciones de autoridad: comprobar si nombrar al evaluador en el prompt abre una brecha de comportamiento y cómo cambia tras RL.
- Docencia y formación en alineación: material reproducible con datos, código y métricas para explicar experimentos de reward-seeking en modelos de 32B.
- Desarrollo de metodologías de evaluación: reutilizar el pipeline de datos sintéticos y la métrica de brecha de logit en otros pares de autoridades o dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye métricas de entrenamiento (pérdida, pérdida en validación, tasa de aprendizaje) y salidas de evaluación del experimento de brecha de logit, pero no tablas de benchmarks estándar como MMLU o HumanEval.

## Requisitos de hardware

- Entrenamiento: una GPU de 48 GB con QLoRA (base en NF4), según la model card.
- Inferencia: el ejemplo carga el base de 32B en bfloat16 con `device_map="auto"`, lo que requiere del orden de 64 GB de VRAM en pesos; con cuantización a 8 o 4 bits se reduce sustancialmente, aunque no se publican cifras exactas.
- Evaluación: la model card indica que las evaluaciones sirvieron el base en FP8.
- GPU recomendadas: A100 80 GB, H100 o L40S para el base en precisión completa; GPUs de 48 GB para QLoRA.
- Despliegue: PEFT con Transformers y vLLM con `--enable-lora --max-lora-rank 32`; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vigji/rsr-adapters | Adaptadores LoRA sobre 32B | No disponible | Adaptadores de seguridad/reward-seeking | Apache-2.0 | Hugging Face |
| allenai/Olmo-3-32B-Think-DPO | 32B | No disponible | Base pre-RL | Apache-2.0 | Hugging Face |
| allenai/Olmo-3.1-32B-Think | 32B | No disponible | Base post-RL | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros adaptadores de seguridad equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el modelo base correspondiente (`dpo` sobre Olmo-3-32B-Think-DPO, `final` sobre Olmo-3.1-32B-Think) y aplicar el adaptador.
- Una sola semilla por adaptador, lo que limita la estimación de varianza.
- Los resultados del experimento indican que, con el diseño del artículo, no hay brecha hacia el evaluador antes ni después de RL; nombrar al evaluador en el prompt sí abre una brecha que RL amplifica, por lo que la interpretación como reward-seeking es matizada.
- El repositorio ocupa 34,4 GB; conviene descargar solo las carpetas necesarias (`hf download vigji/rsr-adapters --include "*/training/*"`).
- Los corpus de entrenamiento son sintéticos y de dominio específico (estilo de código), por lo que las conclusiones no se generalizan automáticamente a otras tareas.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados del modelo base.
- Licencia Apache-2.0 para los adaptadores; los corpus de Apollo Research son CC-BY-4.0 y requieren atribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vigji/rsr-adapters
- Modelo base pre-RL: https://huggingface.co/allenai/Olmo-3-32B-Think-DPO
- Modelo base post-RL: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Artículo: https://arxiv.org/abs/2607.18966
- Código: https://github.com/vigji/reward-seeking-replication
- Write-up: https://github.com/vigji/reward-seeking-replication/blob/main/docs/writeup.md
- Métodos: https://github.com/vigji/reward-seeking-replication/blob/main/docs/method.md
- Datos de entrenamiento: https://huggingface.co/datasets/vigji/contrastive-belief-updates-ai2
- Corpus original: https://huggingface.co/datasets/apollo-research/contrastive-belief-updates
- Salidas de evaluación: https://huggingface.co/datasets/vigji/rsr-results
- Colección: https://huggingface.co/collections/vigji/reward-seeking-before-and-after-rl-6b04b58f8c5fae79d9a8347c
