# omareng/TrialJev-FineTunedLLM

## Resumen

TrialJev-FineTunedLLM es una colección de adaptadores LoRA publicada por el investigador omareng como parte del proyecto TrialJev, un trabajo de investigación abierta centrado en el emparejamiento entre pacientes y ensayos clínicos (patient-trial matching) y, más concretamente, en la criba de elegibilidad (eligibility screening). El modelo recibe una nota clínica de paciente y el texto de un ensayo clínico y emite un veredicto escrito ("Eligible" o "Excluded") sobre si el paciente cumple los criterios del estudio. Se trata de un modelo de comparación (baseline generativo), no del método principal propuesto por los autores.

Técnicamente es un adaptador PEFT de tipo LoRA (rango 16, alpha 32, dropout 0.05) aplicado sobre varios backbones de la familia Qwen3.5 y Qwen3.8, con tamaños de 0,8B, 9B y 27B parámetros. El adaptador se entrena con entropía cruzada sobre todo el vocabulario en los tokens de respuesta, de modo que el modelo genera la palabra del veredicto y el token de fin de secuencia. El repositorio incluye seis checkpoints seleccionados por menor pérdida de desarrollo.

Su relevancia es doble: por un lado, ofrece un punto de comparación reproducible frente al método propuesto en el manuscrito TrialJev; por otro, demuestra que adaptadores pequeños sobre backbones abiertos pueden alcanzar alrededor del 80% de exactitud en una tarea clínica binaria difícil, con todas las cautelas de un preview de investigación no apto para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbones Qwen3.5 / Qwen3.8) con adaptador LoRA sobre proyecciones de atención, MLP y Gated DeltaNet |
| Parametros totales | Depende del backbone: 0,8B, 9B o 27B (el adaptador LoRA es una fracción adicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada limitada a 512 tokens para la nota del paciente y 4.096 tokens para estado más texto del ensayo |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; se entrena en fp32 a 0,8B y bf16 a 9B y superiores) |
| Idiomas soportados | No disponible (no se declaran idiomas; los datos de entrenamiento son TREC Clinical Trials en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); incluye `head.pt` en formato pickle PyTorch para los tensores del pointer-head |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16, alpha 32, dropout 0.05) insertado en las proyecciones de atención, MLP y Gated DeltaNet de backbones Qwen3.5 (0,8B, 9B y 27B) y Qwen3.8 (27B). El entrenamiento usa el mismo esquema que TrialJev (mismos datos, mismos ajustes LoRA, mismo optimizador y misma selección por pérdida de desarrollo), pero con un objetivo generativo convencional: entropía cruzada sobre todo el vocabulario en los tokens de respuesta, con la palabra del veredicto seguida del token de fin de secuencia. En inferencia se decodifica de forma greedy hasta el token de fin.

Los datos de entrenamiento provienen de TREC Clinical Trials 2021: 60 pacientes de entrenamiento con 9.302 pares elegible-o-excluido, más 15 pacientes de desarrollo con 2.233 pares. La optimización emplea AdamW con tasa de aprendizaje 1e-4 (one-cycle, 5% de warm-up), weight decay 0.01, clipping de gradiente 1.0, 3 épocas (1.746 pasos) y batch efectivo de 16. La selección del checkpoint se hace por menor pérdida de desarrollo, comprobada cada 100 pasos a 0,8B y cada 200 pasos a 9B y superiores, y el conjunto de test se puntúa una sola vez. Los pesos del backbone no se incluyen: el adaptador se carga sobre el modelo upstream en la revisión indicada.

## Capacidades

- Clasificación binaria de elegibilidad clínica: emite un veredicto escrito ("Eligible" o "Excluded") a partir de una nota de paciente y el texto de un ensayo clínico.
- Generación de texto restringida a la respuesta del veredicto, con parada en el token de fin de secuencia.
- Puntuación de dos vías mediante el primer token, de la que se deriva el AUROC reportado.
- Adaptación sobre múltiples backbones (0,8B, 9B y 27B), permitiendo comparar el efecto del tamaño del modelo en la misma tarea.
- Capacidades multilingües: no disponibles (no declaradas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en criba de elegibilidad: usar el adaptador como baseline generativo reproducible para comparar frente al método propuesto en TrialJev sobre el conjunto de test de TREC 2022.
- Evaluación de arquitecturas de adaptación: comparar el rendimiento de LoRA sobre backbones de 0,8B, 9B y 27B en una tarea clínica binaria con datos limitados (60 pacientes de entrenamiento).
- Estudio de calibración y umbrales: aunque el veredicto escrito no aporta probabilidad, la puntuación de primer token permite analizar AUROC y seleccionar umbrales sobre datos de desarrollo.
- Prototipado de asistentes de precriba en investigación clínica: generar un primer veredicto automático sobre pares paciente-ensayo para su revisión humana posterior, siempre en entorno de investigación y nunca para decisiones clínicas.
- Docencia y reproducción de experimentos: el repositorio incluye `training_config.json`, `training_metrics.json`, logs y `SHA256SUMS.txt`, lo que facilita reproducir el entrenamiento y auditar los checkpoints.
- Comparación de backbones en tareas de dominio médico: medir cómo escala la exactitud (74,05% a 0,8B frente a 79,93% a 27B) para decidir el compromiso entre coste computacional y precisión en un pipeline de investigación.

## Benchmarks y rendimiento

Resultados sobre 6.975 pares elegible-o-excluido de 50 pacientes no vistos de TREC 2022 (predecir siempre "eligible" da 56,47%):

| Checkpoint | Configuracion | Paso | Exactitud | Macro-F1 | AUROC |
|---|---|---:|---:|---:|---:|
| `qwen3.5-0.8b-fresh-seed0` | 0,8B, fresh, seed 0 | 800 | 74,05% | 73,0% | 0,802 |
| `qwen3.5-9b-seed0` | 9B, seed 0 | 400 | 79,50% | 78,5% | 0,864 |
| `qwen3.5-9b-seed1` | 9B, seed 1 | 400 | 79,84% | 79,0% | 0,862 |
| `qwen3.5-9b-seed2` | 9B, seed 2 | 200 | 75,68% | 75,7% | 0,860 |
| `qwen3.5-27b` | Qwen3.5-27B, seed 0 | 200 | 79,87% | 79,8% | 0,879 |
| `qwen3.8-27b` | Qwen3.8-27B, seed 0 | 200 | 79,93% | 79,9% | 0,888 |

Brier y ECE no se reportan para el veredicto escrito porque este no conlleva probabilidad. Los intervalos de confianza al 95% son de aproximadamente más o menos 3 puntos, ya que las 50 pacientes de test son las unidades independientes. Los checkpoints de 27B y Qwen3.8-27B son de una sola semilla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; depende del backbone. A 0,8B en fp32 el backbone ocupa aproximadamente 3,2 GB; a 9B en bf16, unos 18 GB; a 27B en bf16, unos 54 GB, más el pequeño adaptador LoRA.
- GPU recomendadas: el checkpoint de 0,8B cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090); el de 9B requiere GPU con al menos 24 GB (RTX 4090, A100 40 GB) o cuantización; el de 27B requiere A100 80 GB, H100 o varias GPU.
- Cabe en GPU de consumo: sí para el checkpoint de 0,8B; el de 9B en bf16 no cabe en tarjetas de 16 GB sin cuantización.
- Opciones de despliegue: el autor proporciona un script de evaluación (`scripts/generate_baselines.py run --condition sft-generate`) del repositorio de código; el adaptador es compatible con el ecosistema PEFT de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (TREC 2022) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrialJev-FineTunedLLM (este) | 0,8B / 9B / 27B (backbone) | 512 + 4.096 tokens | 74,05% - 79,93% | Apache-2.0 | Adaptadores en Hugging Face |
| TrialJev (método propuesto) | Mismos backbones | Mismo esquema | No disponible en la información proporcionada | Apache-2.0 | Repositorio de código |
| MedJev / kev (diseño adoptado) | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |

La comparación directa con el método propuesto TrialJev no puede cuantificarse porque los resultados de este último no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no apto para decisiones clínicas, inscripción en ensayos ni atención al paciente.
- Evaluado sobre un único benchmark de 50 pacientes sintéticos con notas clínicas cortas y sintéticas.
- Los pares evaluados ya habían sido juzgados relevantes por los evaluadores; no se evalúa la recuperación.
- No produce explicación ni justificación del veredicto.
- Las puntuaciones no son probabilidades calibradas; el umbral debe elegirse sobre datos de desarrollo.
- Los checkpoints de 27B y Qwen3.8-27B son de una sola semilla, con intervalos de confianza amplios (más o menos 3 puntos).
- Riesgo de alucinación y de sesgos clínicos inherente a los datos de TREC y ClinicalTrials.gov; no se documentan análisis de sesgo.
- Los datos procesados no se redistribuyen por derivar de temas TREC y texto de registro; hay que reconstruirlos con el repositorio de código.
- `head.pt` es un pickle de PyTorch: cargarlo solo desde este repositorio por motivos de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero la advertencia de uso exclusivamente investigador debe respetarse para cualquier aplicación clínica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omareng/TrialJev-FineTunedLLM
- Repositorio de código y evaluación: https://github.com/oibrahi1/TrialJev
- Backbone Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Backbone Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Backbone Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Backbone Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia arXiv citada en los tags: arxiv:2611.10145
