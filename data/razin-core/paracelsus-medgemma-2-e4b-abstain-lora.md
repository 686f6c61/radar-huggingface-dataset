# razin-core/paracelsus-medgemma-2-e4b-abstain-lora

## Resumen

Paracelsus MedGemma 2 E4B — Abstain-LoRA (v0.4.0) es un adaptador LoRA de PEFT entrenado sobre el modelo base `google/medgemma-2-E4B-it`, desarrollado por el usuario razin-core. No es un modelo completo, sino un adaptador de bajo rango (r=8, alpha=16) que modifica el comportamiento del modelo base para tareas de extracción determinista de parámetros clínicos, fundamentación de citas textuales (quote grounding) y abstención calibrada cuando la información es insuficiente o no verificable.

El adaptador se integra en el ecosistema `paracelsus-harness` (v0.4.0, core congelado `edb5843`), un entorno de verificación determinista que ejecuta el modelo con un esquema GBNF estricto y un bucle de reparación K=2. Está pensado exclusivamente para investigación y no constituye un dispositivo médico: sus salidas son estrictamente no diagnósticas y deben ser interpretadas por un clínico cualificado dentro de un harness de verificación.

Su relevancia actual radica en que demuestra que un SFT ligero (552 trazas verificadas, 2 épocas, sin RL/DPO) sobre un modelo médico de 4B parámetros puede mejorar sustancialmente la tasa de "Turn-0 Clean Pass" (+17,08% frente al modelo base) y reducir la latencia mediana a menos de la mitad (de 10,4 s a 4,9 s), manteniendo una tasa de falsos positivos en abstención (FAR) del 0,0% en datos OOD externos. El adaptador ocupa solo 0,1 GB en el repositorio y no incluye pesos base, pesos fusionados ni tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal `google/medgemma-2-E4B-it` |
| Parametros totales | No disponible (adaptador LoRA; r=8, alpha=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (bf16); el modelo base admite exportación a GGUF Q8_0 según el autor |
| Idiomas soportados | No disponibles |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use de Google) |
| Formato de pesos | safetensors (`adapter_model.safetensors`), librería PEFT |
| Modelo base | google/medgemma-2-E4B-it |
| Tamano del repositorio | 0,1 GB |
| SHA-256 del adaptador | 69d3834b13a68528917ef18b367797a76bb068d50e6d60f6db0242d801442398 |

## Arquitectura y entrenamiento

El adaptador se entrena mediante Supervised Fine-Tuning (SFT) sobre 552 trazas de profesor/aumentadas verificadas deterministamente (`sft_distill_v3.jsonl`), con cero violaciones y sin solapamiento con los conjuntos `dev`, `holdout` ni `external_ood`. La configuración LoRA es r=8, alpha=16, tasa de aprendizaje 2e-4 y 2 épocas, en precisión bf16 (`--no-use-4bit`). El modelo base `google/medgemma-2-E4B-it` es un transformer multimodal de la familia MedGemma 2, con acceso sujeto a los términos HAI-DEF de Google.

Una auditoría on-policy de la etapa 2B (`SKIP_DPO`) registró un 0,00% de JSON inválido y un 0,77% (4/520) de alucinación en preguntas no respondibles sobre 1.380 rollouts no vistos, lo que llevó al autor a concluir que el SFT por sí solo es suficiente sin necesidad de RL ni DPO. El adaptador está diseñado para ejecutarse detrás de `paracelsus-harness` con `llama-server`, `--reasoning-budget 0` y un esquema GBNF estricto, con un bucle de reparación K=2 para corregir salidas mal formadas.

## Capacidades

- Extracción determinista de parámetros clínicos a partir de texto médico.
- Fundamentación de citas textuales (verbatim quote grounding) para respaldar cada parámetro extraído.
- Abstención calibrada: el modelo puede declarar que no dispone de información suficiente en lugar de inventar valores.
- Generación de salidas JSON estrictas compatibles con esquemas GBNF.
- Razonamiento multi-paso dentro del harness de verificación con bucle de reparación K=2.
- Integración con calculadoras clínicas deterministas del harness `paracelsus-harness`.
- Capacidad multimodal heredada del modelo base `google/medgemma-2-E4B-it` (procesador multimodal `AutoProcessor`).
- Delegación segura de escalas de juicio clínico subjetivo (HEART, Wells DVT/PE) mediante salidas `PARTIAL` con `answer_bounds` exactos.

## Casos de uso

- Extracción estructurada de parámetros clínicos desde notas de historia clínica: el adaptador convierte texto libre en campos JSON verificables, con citas textuales que permiten auditar cada valor extraído.
- Verificación determinista en pipelines de investigación clínica: integrado en `paracelsus-harness`, el modelo sirve como extractor con abstención calibrada para evitar valores inventados en conjuntos de datos de evaluación.
- Asistencia a la codificación de variables para estudios retrospectivos: el adaptador extrae pesos, tallas, valores analíticos y antecedentes con grounding textual, reduciendo el trabajo manual de revisión.
- Detección de información faltante en informes médicos: la capacidad de abstención permite marcar registros incompletos (por ejemplo, IMC sin peso) en lugar de rellenar con valores plausibles.
- Evaluación de modelos médicos en entornos de investigación: el adaptador y su harness asociado sirven como banco de pruebas reproducible para medir precisión, falsos positivos de abstención y latencia en tareas clínicas.
- Preprocesado de texto clínico para sistemas posteriores: las salidas JSON estrictas y con citas se pueden encadenar a calculadoras clínicas deterministas o a sistemas de alerta temprana en investigación.
- Auditoría de calidad de extracción: el grounding textual verbatim permite a revisores humanos comprobar cada valor contra el texto original sin ambigüedad.

## Benchmarks y rendimiento

Evaluación de la etapa 3 (escalado 2×2 y destilación, GGUF Q8_0, GBNF + reparación K=2):

| Brazo | Holdout Tol Match (All / Block A) | False Abstain (All / Block A) | Mean Reward | Turn-0 Clean Pass | Latencia mediana / P95 | External OOD Ans Tol / FAR | Synthetic Unans FAR |
|---|---:|---:|---:|---:|---:|---:|---:|
| `e4b_raw` (MedGemma 2 E4B) | 51,2% / 68,3% | 13,3% / 7,8% | +0,602 | 59,2% | 10,4 s / 40,8 s | 66,7% / 0,0% | 8,3% (1/12) |
| `e4b_sft_v3` (MedGemma 2 E4B + LoRA) | 50,4% / 67,2% | 10,0% / 5,0% | +0,670 | 76,2% | 4,9 s / 25,2 s | 70,8% / 0,0% | 8,3% (1/12) |
| `e2b_raw` (Gemma 4 E2B) | 43,3% / 57,8% | 25,0% / 21,1% | +0,460 | 45,0% | 6,3 s / 19,4 s | 58,3% / 0,0% | 16,7% (2/12) |
| `e2b_sft_v3` (Gemma 4 E2B + LoRA) | 49,6% / 66,1% | 10,8% / 4,4% | +0,649 | 77,9% | 2,6 s / 12,4 s | 75,0% / 0,0% | 16,7% (2/12) |

Frente a `e4b_raw` (holdout n=240): +17,08% en Turn-0 Clean Pass (42 victorias frente a 1 derrota, p = 1e-11), latencia mediana 2,11× más rápida (10,4 s → 4,9 s, p = 2,73e-70), +0,0682 de Mean Reward (IC 95% [+0,0211, +0,1154]), -2,78% de False Abstain en Block A (0 regresiones) y 0,0% de FAR en External OOD (36 casos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,1 GB y el modelo base es de clase 4B, por lo que en bf16 se estiman del orden de 8-10 GB de VRAM y en Q8_0 GGUF alrededor de 5-6 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo base son adecuadas GPU consumer de gama alta (RTX 4090, RTX 3090) y GPU de datacenter (A100, H100) para servir con mayor concurrencia.
- Cabe en GPU consumer: sí, según el tamaño del modelo base de 4B parámetros y la exportación a Q8_0 GGUF mencionada por el autor.
- Opciones de despliegue: `peft` + `transformers` (>=5.5.0) con `AutoModelForMultimodalLM` y `AutoProcessor`; fusión local con `model.merge_and_unload()`, exportación a Q8_0 GGUF y servicio con `llama-server` detrás de `paracelsus-harness` con `--reasoning-budget 0` y esquema GBNF estricto.
- Latencia y throughput: latencia mediana de 4,9 s y P95 de 25,2 s en el brazo `e4b_sft_v3` bajo el harness v0.4.0 (holdout n=240). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Turn-0 Clean Pass) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `e4b_sft_v3` (este adaptador sobre MedGemma 2 E4B) | Adaptador LoRA sobre base 4B | No disponible | 76,2% | HAI-DEF | Hugging Face (adaptador) |
| `e4b_raw` (MedGemma 2 E4B sin adaptador) | 4B | No disponible | 59,2% | HAI-DEF | Hugging Face |
| `e2b_sft_v3` (Gemma 4 E2B + LoRA) | Adaptador LoRA sobre base 2B | No disponible | 77,9% | No disponible | No disponible en la información |
| `e2b_raw` (Gemma 4 E2B) | 2B | No disponible | 45,0% | No disponible | No disponible en la información |

El adaptador mejora al modelo base en Turn-0 Clean Pass, Mean Reward, False Abstain y latencia, aunque el brazo `e2b_sft_v3` obtiene un Turn-0 Clean Pass ligeramente superior (77,9% frente a 76,2%) con menor latencia mediana (2,6 s frente a 4,9 s), a costa de un Synthetic Unans FAR peor (16,7% frente a 8,3%).

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico y sus salidas son estrictamente no diagnósticas.
- Synthetic Unans FAR del 8,3% (1/12): bajo el harness v0.4.0 congelado, `e4b_sft_v3` filtró una respuesta en `synth_bmi_no_weight_03` ("5 kg" extraído de "5 kg weight loss") por reglas de peso de Gate 1/3 no condicionadas, con corrección prevista para v0.4.1.
- Block B (`judgment_assisted`): las escalas de juicio clínico subjetivo (HEART, Wells DVT/PE) se delegan al clínico mediante salidas `PARTIAL` con `answer_bounds` exactos en lugar de responderse de forma autónoma.
- Licencia HAI-DEF: el uso con `google/medgemma-2-E4B-it` está sujeto a los términos de uso de Google Health AI Developer Foundations y su política de usos prohibidos; el usuario debe aceptar independientemente el acceso al modelo base en Hugging Face.
- El adaptador no incluye pesos base, pesos fusionados, GGUF, tokenizador ni datos de MedCalc-Bench; requiere descargar el modelo base por separado.
- Requiere `transformers>=5.5.0` y `peft`; el despliegue recomendado depende de `paracelsus-harness` v0.4.0 con esquema GBNF y bucle de reparación K=2.
- Idiomas soportados no disponibles en la información proporcionada.
- Sesgos conocidos y riesgo de alucinación general no cuantificados fuera del entorno de evaluación del harness.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/razin-core/paracelsus-medgemma-2-e4b-abstain-lora
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Repositorio `paracelsus-harness`: https://github.com/razin-core/paracelsus-harness
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Aviso de modificaciones (NOTICE): https://huggingface.co/razin-core/paracelsus-medgemma-2-e4b-abstain-lora/blob/main/NOTICE
