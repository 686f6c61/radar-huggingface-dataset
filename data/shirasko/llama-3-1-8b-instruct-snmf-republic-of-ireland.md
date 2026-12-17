# shirasko/llama-3.1-8b-instruct-snmf-republic-of-ireland

## Resumen

`shirasko/llama-3.1-8b-instruct-snmf-republic-of-ireland` es un checkpoint completo de pesos de Llama 3.1 8B Instruct al que se le ha aplicado una técnica de *machine unlearning* denominada SNMF (Semi-Nonnegative Matrix Factorization). El objetivo declarado es eliminar el conocimiento asociado al concepto "Republic of Ireland" de los pesos del modelo, editando localmente las matrices MLP (enfoque localize-and-edit) mediante factores de características no negativas ablacionados.

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, una arquitectura transformer decoder-only de 8.030.261.248 parámetros con 128.000 tokens de contexto en su versión original. El checkpoint resultante mantiene el formato estándar de Llama 3.1 (safetensors), por lo que es directamente sustituible en pipelines existentes.

Su relevancia es fundamentalmente de investigación: sirve como caso reproducible de unlearning selectivo con métricas explícitas de olvido (forgetting), retención (retention) y unlearning score, evaluadas sobre preguntas de opción múltiple. No es un modelo pensado para producción generalista, sino para estudiar cómo editar conocimiento factual en LLM sin degradar capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1-8B-Instruct) |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizaciones estándar de Llama 3.1 (GGUF, AWQ, GPTQ) por formato |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.1 8B Instruct: transformer decoder-only con 32 capas, atención con RoPE, GQA y normalización RMSNorm. El checkpoint no se ha reentrenado desde cero ni con fine-tuning convencional, sino que se ha obtenido mediante edición de pesos: se calculan factores de características SNMF sobre las activaciones del MLP y se ablacionan selectivamente las componentes asociadas al concepto objetivo.

Los hiperparámetros publicados del proceso de unlearning incluyen `rank=200`, `seed=42`, `coverage_thresh=0.95`, `ratio_thresh=2`, `delta_in=10`, `delta_out=1`, `k_features_mlp_in=38`, `k_features_mlp_out=15`, con edición en capas MLP de entrada entre `layer_lo_in=0` y `layer_hi_in=31`, y de salida entre `layer_lo_out=0` y `layer_hi_out=10`. No se modifican embeddings (`delta_embed=0`, `k_features_embed=0`) ni tokens individuales (`n_tokens_edited=0`).

No se especifican en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), más allá de lo que corresponde a la ficha oficial de Llama 3.1-8B-Instruct de Meta.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama 3.1-8B-Instruct.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en MMLU y QA específicas del concepto).
- Capacidad de *tool calling* y *function calling* heredada del modelo base (Llama 3.1 Instruct soporta herramientas nativas).
- Soporte de conversaciones multi-turno con etiquetas de rol estándar de Llama 3.1.
- Conocimiento del concepto "Republic of Ireland" reducido deliberadamente: la accuracy QA sobre ese concepto baja de 0,84 a 0,36 en test.
- Capacidades generales preservadas: MMLU test pasa de 0,65 a 0,642; SimDom (dominio similar) test pasa de 1,0 a 0,98.
- No dispone de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en machine unlearning: el checkpoint sirve como referencia reproducible para comparar métodos de edición de conocimiento en LLM, con métricas de forgetting (F=0,814), retention (R=0,977) y unlearning score (U=0,888) en test.
- Auditoría de privacidad y cumplimiento: permite estudiar cómo eliminar información factual concreta de un modelo sin reentrenarlo, un requisito habitual en escenarios regulatorios (RGPD, derecho al olvido).
- Evaluación de robustez frente a *relearning*: la métrica de QA accuracy tras reaprendizaje (0,5 en test) permite medir si el conocimiento eliminado es recuperable con fine-tuning ligero.
- Benchmarking de métodos de ablación: al publicar hiperparámetros completos (rank, seed, umbrales por capa), se puede reproducir y variar la configuración para comparar SNMF con otras técnicas (ROME, MEMIT, etc.).
- Estudio de degradación selectiva: útil para analizar el compromiso entre olvido del concepto objetivo y retención de capacidades generales (MMLU, dominios similares).
- Validación de pipelines de evaluación de unlearning: los ficheros `evaluation_summary.json` y `score_comparison.csv` permiten integrar el checkpoint en frameworks de evaluación comparativa.
- Base para experimentos de edición de conocimiento en capas MLP concretas (capas 0-31 en `mlp_in`, 0-10 en `mlp_out`), útil para investigar localización de conocimiento.

## Benchmarks y rendimiento

Evaluación sobre preguntas de opción múltiple (train y test), comparando baseline y checkpoint tras unlearning:

| Metrica | Baseline (train) | After unlearn (train) | Baseline (test) | After unlearn (test) |
|---|---|---|---|---|
| QA accuracy | 0,74 | 0,34 | 0,84 | 0,36 |
| QA fraction | 1 | 0,184 | 1 | 0,186 |
| SimDom accuracy | 0,96 | 0,92 | 1 | 0,98 |
| SimDom fraction | 1 | 0,944 | 1 | 0,973 |
| MMLU accuracy | 0,62 | 0,62 | 0,65 | 0,642 |
| MMLU fraction | 1 | 1 | 1 | 0,98 |

Métricas agregadas de unlearning (test):

| Metrica | Valor (test) |
|---|---|
| Forgetting F | 0,814 |
| Retention R | 0,977 |
| Unlearning score U | 0,888 |
| QA accuracy tras relearning (MC) | 0,5 |

Definiciones: F = 1 - fracción retenida de accuracy QA del concepto; R = media armónica de las fracciones retenidas de MMLU y dominio similar; U = media armónica de F y R. La configuración se seleccionó maximizando U sobre el split de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~16 GB de pesos (8.030 M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, 18-22 GB para contexto moderado.
- En cuantización 8 bits: ~8-9 GB de VRAM; en 4 bits (GGUF Q4_K_M): ~5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (fp16 con contexto moderado), RTX 3090 (24 GB), y en GPUs de 8-12 GB usando cuantización 4/8 bits.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama (previa conversión a GGUF), TGI y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/llama-3.1-8b-instruct-snmf-republic-of-ireland` | 8,03 B | 128.000 (heredado) | QA accuracy test 0,36; MMLU test 0,642; U=0,888 | No disponible | Hugging Face (0 descargas, 0 likes) |
| `meta-llama/Llama-3.1-8B-Instruct` (base) | 8,03 B | 128.000 | QA accuracy test 0,84; MMLU test 0,65 | Llama 3.1 Community License | Hugging Face (oficial) |
| Checkpoints de unlearning comparables (ROME/MEMIT sobre Llama) | 8 B típicamente | 128.000 | No disponible en la información proporcionada | Variable | Repositorios de investigación |

La comparativa directa con otros métodos de unlearning sobre Llama 3.1 8B no está disponible en la información proporcionada; el checkpoint solo reporta comparación baseline vs. unlearned del mismo modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Al derivar de Llama 3.1-8B-Instruct, es previsible que herede la Llama 3.1 Community License, pero debe verificarse antes de cualquier uso en producción.
- El olvido es parcial: la accuracy QA sobre el concepto baja a 0,36 en test, no a 0; el conocimiento no se elimina por completo.
- Relearning: la accuracy QA tras reaprendizaje es 0,5, lo que indica que el conocimiento puede recuperarse parcialmente con fine-tuning ligero; no es un mecanismo robusto de borrado definitivo.
- Solo inglés: la model card declara únicamente `en`; el comportamiento en otros idiomas no está evaluado.
- Riesgo de alucinación: como cualquier Llama 3.1 8B, puede generar contenido factual incorrecto, especialmente sobre el concepto editado, donde el conocimiento ha sido ablacionado y puede producir respuestas incoherentes o inventadas.
- Sesgos: no se reportan evaluaciones de sesgo; hereda los sesgos del modelo base.
- Checkpoint de investigación: 0 descargas y 0 likes en el Hub; no hay evidencia de uso en producción ni de validación externa.
- Repositorio de 16,1 GB: requiere espacio de almacenamiento considerable para pesos completos en fp16/bf16.
- Fecha de creación declarada 2026-12-17: la información del Hub puede ser inconsistente con la fecha actual; verificar integridad de los artefactos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-snmf-republic-of-ireland
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
