# omareng/TrialJev-ABLogit

## Resumen

TrialJev-ABLogit es un adaptador LoRA de tipo clasificador binario publicado por el usuario `omareng` en Hugging Face, diseñado para la evaluación de elegibilidad de pacientes en ensayos clínicos (patient-trial matching). En lugar de generar texto, el adaptador reutiliza los logits de las letras "A" y "B" en la última posición de un prompt con opciones etiquetadas, aplicando una entropía cruzada sobre esas dos puntuaciones. Se trata de una ablación del readout con puntero del proyecto TrialJev, que sigue el diseño de las publicaciones abiertas MedJev y kev (Apache-2.0) y no está afiliado a TypeSafe AI.

El repositorio agrupa seis checkpoints entrenados sobre distintos backbones de la familia Qwen3.5 y Qwen3.8 (0.8B, 9B y 27B), con adaptadores de rango 16 sobre proyecciones de atención, MLP y Gated DeltaNet. El entrenamiento usa TREC Clinical Trials 2021 (60 pacientes, 9.302 pares) y se evalúa sobre 6.975 pares de 50 pacientes no vistos de TREC 2022. Es relevante como referencia metodológica para investigar readouts de clasificación con LLM sin generación de texto, aunque su uso es exclusivamente de investigación.

Los pesos del backbone no se distribuyen: el adaptador debe cargarse sobre el modelo base de Qwen en la revisión indicada. El repositorio ocupa 1,5 GB e incluye configuraciones, métricas y checksums de entrenamiento por checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, dropout 0.05) sobre transformer Qwen3.5 / Qwen3.8 con proyecciones Gated DeltaNet; clasificador binario por logits de letras A/B |
| Parametros totales | No disponible (solo se distribuye el adaptador; el backbone se carga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada: nota de paciente hasta 512 tokens; estado + texto del ensayo hasta 4.096 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); `head.pt` en formato pickle de PyTorch |

## Arquitectura y entrenamiento

El adaptador se aplica sobre backbones Qwen3.5-0.8B-Base, Qwen3.5-9B-Base, Qwen3.5-27B y Qwen3.8-27B. La pérdida es una entropía cruzada sobre los dos logits de las letras " A" y " B" en la última posición del prompt; la inferencia lee esos dos logits en un único forward pass, sin cabeza de puntero ni generación de texto. No añade parámetros más allá del adaptador LoRA, que cubre proyecciones de atención, MLP y Gated DeltaNet.

El entrenamiento usa AdamW con learning rate 1e-4 (one-cycle, 5% warm-up), weight decay 0.01, gradient clipping 1.0, 3 épocas (1.746 pasos) y batch efectivo 16. La selección de checkpoint se hace por menor pérdida de desarrollo, evaluando cada 100 pasos en 0.8B y cada 200 en 9B y superiores. Precisión: fp32 en 0.8B y bf16 en 9B y superiores. Los datos provienen de TREC Clinical Trials 2021 y registros de ClinicalTrials.gov; no se redistribuyen por derivar de topics TREC y texto de registro.

## Capacidades

- Clasificación binaria de elegibilidad (eligible / excluded) de un paciente respecto a un ensayo clínico mediante logits de opciones A/B.
- Puntuación continua P(eligible) derivada de los logits, útil para ranking y AUROC.
- Evaluación en un solo forward pass, sin generación de texto ni explicación.
- No produce justificación ni rationale de la decisión.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (no documentadas).

## Casos de uso

- Investigación en readouts de clasificación con LLM: comparar el readout por logits A/B frente al readout con puntero del TrialJev completo, usando los checkpoints publicados y el repositorio de código para reproducir métricas sobre TREC 2022.
- Screening previo de elegibilidad en pipelines de investigación: aplicar el adaptador sobre un backbone Qwen3.5-9B o 27B para puntuar pares paciente-ensayo y priorizar revisiones humanas, dado el AUROC de hasta 0,887 en el checkpoint qwen3.8-27b.
- Estudio de calibración de clasificadores con LLM: los checkpoints reportan Brier y ECE (por ejemplo, ECE 0,022–0,028 en los modelos de 9B y 27B), lo que permite analizar la relación entre AUROC y calibración.
- Benchmark metodológico reproducible: usar los seis checkpoints con semillas y backbones distintos para medir variabilidad entre semillas (9B con seeds 0, 1 y 2) y escalado de tamaño (0.8B, 9B, 27B).
- Análisis de ablaciones en modelos con Gated DeltaNet: estudiar cómo se comporta el adaptador LoRA sobre proyecciones de atención, MLP y Gated DeltaNet en una tarea de clasificación clínica.
- Docencia y formación en NLP clínico: ilustrar el flujo completo de entrenamiento LoRA para clasificación binaria con datos TREC Clinical Trials, reconstruyendo los datos con los hashes del repositorio de código.

## Benchmarks y rendimiento

Evaluación sobre 6.975 pares eligible-or-excluded de 50 pacientes no vistos de TREC 2022. La línea base "siempre eligible" obtiene 56,47% de accuracy.

| Checkpoint | Backbone | Paso | Accuracy | Macro-F1 | AUROC | Brier | ECE |
|---|---|---:|---:|---:|---:|---:|---:|
| `qwen3.5-0.8b-fresh-seed0` | Qwen3.5-0.8B-Base | 200 | 52,85% | 52,5% | 0,567 | 0,252 | 0,070 |
| `qwen3.5-9b-seed0` | Qwen3.5-9B-Base | 400 | 80,50% | 79,8% | 0,867 | 0,143 | 0,023 |
| `qwen3.5-9b-seed1` | Qwen3.5-9B-Base | 400 | 79,00% | 78,7% | 0,862 | 0,149 | 0,022 |
| `qwen3.5-9b-seed2` | Qwen3.5-9B-Base | 200 | 75,18% | 75,2% | 0,853 | 0,172 | 0,026 |
| `qwen3.5-27b` | Qwen3.5-27B | 400 | 81,25% | 81,0% | 0,884 | 0,136 | 0,028 |
| `qwen3.8-27b` | Qwen3.8-27B | 200 | 78,25% | 78,2% | 0,887 | 0,146 | 0,028 |

Los intervalos de confianza al 95% son de aproximadamente ±3 puntos, ya que las 50 pacientes de test son las unidades independientes. Los checkpoints de 27B son de una sola semilla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Como referencia por tamaño del backbone (no confirmada por el autor): 0.8B en fp32 ronda ~3–4 GB; 9B en bf16 ronda ~18–20 GB; 27B en bf16 ronda ~54–60 GB.
- GPU recomendadas: no indicadas por el autor. Por tamaño, 9B encaja en A100 40GB o H100; 27B requiere A100 80GB o H100 80GB en bf16.
- Consumer GPU: el checkpoint de 0.8B es el único plausible en GPUs de consumo (por ejemplo, RTX 4090 24GB); 9B y 27B no caben en consumer GPU en bf16.
- Despliegue: el adaptador PEFT se carga sobre el backbone Qwen con `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone / tamaño | Contexto | Rendimiento en TREC 2022 | Licencia |
|---|---|---|---|---|---|
| TrialJev-ABLogit (este) | LoRA clasificador A/B | Qwen3.5/3.8 0.8B–27B | 512 + 4.096 tokens | Accuracy hasta 81,25%, AUROC hasta 0,887 | Apache-2.0 |
| TrialJev (readout con puntero) | LoRA + cabeza de puntero | Qwen3.5/3.8 | no disponible | No disponible en la información proporcionada | Apache-2.0 |
| MedJev | No disponible | No disponible | No disponible | No disponible | Apache-2.0 |
| kev | No disponible | No disponible | No disponible | No disponible | Apache-2.0 |

La model card indica que TrialJev-ABLogit es una ablación del readout con puntero de TrialJev y que adopta el diseño de MedJev y kev; no se aportan métricas comparativas de esos modelos en la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no apto para decisiones clínicas, inscripción en ensayos ni atención al paciente.
- Evaluación sobre un único benchmark de 50 pacientes sintéticos y notas clínicas cortas y sintéticas.
- Los pares evaluados ya habían sido juzgados como relevantes por evaluadores; no cubre recuperación.
- No genera explicación ni rationale de la decisión.
- Las puntuaciones no son probabilidades calibradas; debe elegirse un umbral sobre datos de desarrollo. Un AUROC más alto con ECE más alto implica peor calibración de la escala.
- Los checkpoints de 27B corresponden a una sola semilla; los intervalos de confianza son de ±3 puntos aproximadamente.
- El backbone no se distribuye: hay que cargarlo desde Qwen en la revisión indicada; los checkpoints seed-0 de 9B y 27B no registraron la revisión del backbone en el entrenamiento.
- `head.pt` es un pickle de PyTorch con tensores de la cabeza de puntero y metadatos; cargarlo solo desde este repositorio.
- Los datos procesados no se redistribuyen por derivar de TREC y texto de registro.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/omareng/TrialJev-ABLogit
- Repositorio de código: https://github.com/oibrahi1/TrialJev
- Paper referenciado (arXiv): 2611.10145
- Backbones: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base, https://huggingface.co/Qwen/Qwen3.5-9B-Base, https://huggingface.co/Qwen/Qwen3.5-27B, https://huggingface.co/Qwen/Qwen3.8-27B
