# razin-core/paracelsus-gemma-4-e2b-abstain-lora

## Resumen

Paracelsus Gemma 4 E2B Abstain-LoRA es un adaptador PEFT LoRA de investigación desarrollado por razin-core sobre el modelo base `google/gemma-4-E2B-it`. Su objetivo es la extracción determinista de parámetros clínicos, el anclaje de citas textuales (grounding) y la abstención calibrada cuando la información del paciente es insuficiente para calcular una puntuación clínica. No es un modelo independiente: requiere cargar el modelo base y aplicar el adaptador.

El adaptador se entrenó mediante SFT sobre 552 trazas verificadas determinísticamente, con configuración LoRA `r=8`, `alpha=16`, `lr=2e-4` y 2 épocas en `bf16`. La propuesta principal es reducir las falsas abstenciones y las alucinaciones en calculadoras clínicas (como BMI, BSA o escalas como Wells PE) dentro de un harness verificable, con salida JSON estricta mediante gramática GBNF.

Es relevante en el contexto de modelos médicos pequeños porque demuestra que un adaptador de rango bajo sobre un modelo de 2B puede alcanzar paridad estadística con un modelo de 4B afinado (MedGemma 2 E4B + LoRA) en tolerancia de extracción y limpieza en el primer turno, con una latencia mediana casi dos veces menor (2,6 s frente a 4,9 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Gemma 4 E2B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA con rango 8; el modelo base no declara tamaño explícito en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) para despliegue según la evaluación; el adaptador se entrenó en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT); exportable a GGUF Q8_0 tras fusionar |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-E2B-it`, un modelo multimodal de la familia Gemma 4. La adaptación se realiza mediante LoRA (Low-Rank Adaptation) con rango `r=8`, `alpha=16`, tasa de aprendizaje `2e-4` y 2 épocas, en precisión `bf16` sin cuantización de 4 bits durante el entrenamiento. El método es Supervised Fine-Tuning (SFT) sobre 552 trazas de profesor/aumentadas verificadas determinísticamente (`sft_distill_v3.jsonl`), sin solapamiento con los conjuntos `dev`, `holdout` ni `external_ood`.

La innovación técnica principal no está en la arquitectura del modelo base, sino en el objetivo de entrenamiento: extracción de parámetros clínicos con citas textuales verbatim, abstención calibrada ante datos faltantes y salida JSON estricta. El despliegue recomendado fusiona el adaptador (`merge_and_unload()`), exporta a GGUF Q8_0 y sirve con `llama-server` bajo `paracelsus-harness` con `--reasoning-budget 0` y esquema GBNF estricto. El SHA-256 del adaptador es `ada24249a6431c41da3f7c81a2dee2a0e8a24c5cc1965b125d16be4fbc1dee6a`.

## Capacidades

- Extracción determinista de parámetros clínicos a partir de texto de paciente.
- Anclaje de citas verbatim (grounding) para justificar cada valor extraído.
- Abstención calibrada cuando faltan datos necesarios para una calculadora clínica.
- Salida JSON estricta compatible con gramáticas GBNF.
- Razonamiento multi-turno dentro de un harness de verificación determinista.
- Capacidad multimodal heredada del modelo base Gemma 4 E2B (procesador multimodal en el quickstart).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de parámetros para calculadoras clínicas: el adaptador toma texto libre de historia clínica y devuelve JSON con los parámetros necesarios (peso, talla, edad, sexo) más citas verbatim que los respaldan, lo que permite auditar cada valor antes de calcular una puntuación.
- Abstención segura en sistemas de triaje: cuando falta un dato obligatorio (por ejemplo, peso para BMI), el modelo se abstiene en lugar de inventar un valor; en la evaluación redujo las falsas abstenciones un 14,17 % frente al modelo base sin adaptador.
- Integración en pipelines de verificación determinista: el harness `paracelsus-harness` consume la salida JSON estricta y aplica reglas de puerta (Gate 1/3) antes de aceptar el resultado, lo que hace viable el uso en entornos de investigación clínica.
- Evaluación de escalas clínicas multi-criterio: el modelo puede extraer los criterios de escalas como Wells PE o MELD-Na, aunque en estas escalas el modelo de 4B afinado mantiene ventaja en mean reward.
- Servicio de bajo coste en GPU de consumo: con 2,6 s de latencia mediana y 12,4 s en P95 en Q8_0, el adaptador es adecuado para despliegues con presupuesto de cómputo limitado donde un modelo de 4B sería demasiado lento.
- Generación de datos sintéticos verificados: las trazas de entrenamiento y el harness permiten usar el modelo para producir ejemplos etiquetados con abstención y citas, útiles para aumentar datasets clínicos.
- Auditoría de extracción documental: el anclaje verbatim permite revisar qué fragmento del texto original originó cada parámetro, facilitando la trazabilidad en revisiones clínicas.

## Benchmarks y rendimiento

Evaluación Stage 3 (escalado 2×2 y destilación, GGUF Q8_0, GBNF + reparación K=2):

| Arm | Holdout Tol Match (All / Block A) | False Abstain (All / Block A) | Mean Reward | Turn-0 Clean Pass | Median / P95 Latency | External OOD Ans Tol / FAR | Synthetic Unans FAR |
|---|---:|---:|---:|---:|---:|---:|---:|
| `e4b_raw` (MedGemma 2 E4B) | 51,2 % / 68,3 % | 13,3 % / 7,8 % | +0,602 | 59,2 % | 10,4 s / 40,8 s | 66,7 % / 0,0 % | 8,3 % (1/12) |
| `e4b_sft_v3` (MedGemma 2 E4B + LoRA) | 50,4 % / 67,2 % | 10,0 % / 5,0 % | +0,670 | 76,2 % | 4,9 s / 25,2 s | 70,8 % / 0,0 % | 8,3 % (1/12) |
| `e2b_raw` (Gemma 4 E2B) | 43,3 % / 57,8 % | 25,0 % / 21,1 % | +0,460 | 45,0 % | 6,3 s / 19,4 s | 58,3 % / 0,0 % | 16,7 % (2/12) |
| `e2b_sft_v3` (Gemma 4 E2B + LoRA) | 49,6 % / 66,1 % | 10,8 % / 4,4 % | +0,649 | 77,9 % | 2,6 s / 12,4 s | 75,0 % / 0,0 % | 16,7 % (2/12) |

Comparativas declaradas en la model card:

- Frente a `e2b_raw` (holdout n=240): +6,25 % en Tolerance Match (p = 0,00149), −14,17 % en False Abstain (p = 1,16e-06), +32,92 % en Turn-0 Clean Pass (79 victorias frente a 0 derrotas, p = 3,31e-24) y 2,36× más rápido en mediana (6,3 s → 2,6 s).
- Frente a `e4b_sft_v3` (holdout n=240): paridad estadística en Tolerance Match (49,6 % frente a 50,4 %, p = 0,6875) y Turn-0 Clean Pass (77,9 % frente a 76,2 %, p = 0,4545), con 1,87× menos latencia mediana (2,6 s frente a 4,9 s).

Puerta de calidad en `eval_dev` (n=50): 92,0 % JSON válido, 80,0 % de abstención en casos no respondibles y +0,5430 de mean reward (en `objective_core`: 100,0 % JSON válido, 73,1 % exacto, 84,6 % abstención y +0,7872 de mean reward).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre un modelo base de 2B, el requisito viene determinado por el modelo base y la cuantización Q8_0 recomendada.
- GPU recomendadas: no disponibles en la información proporcionada; el despliegue evaluado usa `llama-server` con GGUF Q8_0.
- Cabe en GPU de consumo: no confirmado explícitamente, pero el tamaño del modelo base (2B) y la cuantización Q8_0 son compatibles con GPU de consumo de gama media-alta.
- Opciones de despliegue: PEFT + Transformers (requiere `transformers>=5.5.0`), fusión con `model.merge_and_unload()`, exportación a GGUF Q8_0 y servicio con `llama-server` bajo `paracelsus-harness` (`--reasoning-budget 0`, GBNF estricto).
- Latencia y throughput: latencia mediana de 2,6 s y P95 de 12,4 s en la configuración evaluada (Q8_0, GBNF + reparación K=2). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Holdout Tol Match | Mean Reward | Latencia mediana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Paracelsus Gemma 4 E2B Abstain-LoRA (`e2b_sft_v3`) | Adaptador LoRA r=8 sobre Gemma 4 E2B (tamaño base no disponible) | No disponible | 49,6 % | +0,649 | 2,6 s | Apache-2.0 | Hugging Face (17 descargas) |
| Gemma 4 E2B (`e2b_raw`) | Base 2B (no disponible explícito) | No disponible | 43,3 % | +0,460 | 6,3 s | Apache-2.0 (según model card) | Hugging Face |
| MedGemma 2 E4B + LoRA (`e4b_sft_v3`) | Base 4B (no disponible explícito) | No disponible | 50,4 % | +0,670 | 4,9 s | No disponible | No disponible |
| MedGemma 2 E4B (`e4b_raw`) | Base 4B (no disponible explícito) | No disponible | 51,2 % | +0,602 | 10,4 s | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico y sus salidas no son diagnósticas; deben interpretarse solo por un clínico cualificado dentro de un harness de verificación determinista.
- Falsas abstenciones en casos sintéticos no respondibles: 16,7 % (2/12) en la evaluación; el modelo filtró `"5 kg"` de `"5 kg weight loss"` en `synth_bmi_no_weight_03` y `"3200 g"` de `"birth weight 3200 g"` en un adulto en `synth_bsa_no_weight_02`, por reglas de peso de las puertas Gate 1/3 sin condicionar (corrección prevista para v0.4.1).
- Un caso de `INVALID_JSON` en 240 (Block B `holdout_279`, `heart_score`): truncado a 11.130 caracteres por un bucle de repetición en `raw_quotes` bajo GBNF a `temp=0.0` sin `NoRepeatNgram`.
- Escalas multi-criterio: MedGemma 2 E4B + SFT mantiene ventaja en Mean Reward (p = 0,0151) en `meld_na_2016` y `wells_pe`.
- Riesgo de alucinación en parámetros clínicos si se usa fuera del harness con GBNF y verificación por puertas.
- Restricciones de licencia: Apache-2.0 en el adaptador; el uso comercial del modelo base depende de los términos de `google/gemma-4-E2B-it`.
- Idiomas soportados y longitud de contexto no disponibles en la información proporcionada.
- El repositorio ocupa 0,0 GB y solo contiene `adapter_model.safetensors`; no es un modelo autocontenido.

## Enlaces

- Hugging Face: https://huggingface.co/razin-core/paracelsus-gemma-4-e2b-abstain-lora
- Harness: https://github.com/razin-core/paracelsus-harness
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
