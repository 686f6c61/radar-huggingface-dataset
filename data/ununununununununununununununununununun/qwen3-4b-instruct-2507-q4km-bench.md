# ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench

## Resumen

Este repositorio no contiene un modelo entrenado nuevo, sino un conjunto de resultados de evaluación (benchmark) del modelo base Qwen/Qwen3-4B-Instruct-2507 cuantizado en formato GGUF Q4_K_M. Lo publica el usuario ununununununununununununununununununun como referencia ("ancla de la industria") para comparar el cuantizador estándar Q4_K_M de llama.cpp frente a cuantizaciones alternativas del mismo modelo (Q8_0, Q6_K) y frente a variantes afinadas publicadas por el mismo autor (plain v2, v2-gecko).

El interés práctico reside en que ofrece mediciones reproducibles con lm-eval 0.4.13 sobre MMLU, GSM8K y HellaSwag, usando exactamente el mismo protocolo (0-shot, greedy, sin plantilla de chat) que las filas comparadas. Los pesos evaluados son el GGUF Q4_K_M de `unsloth/Qwen3-4B-Instruct-2507-Q4_K_M.gguf` de-cuantizado a BF16 por el cargador GGUF de transformers y ejecutado con el motor HF lm-eval.

El modelo subyacente, Qwen3-4B-Instruct-2507, es un transformer denso de 4.000 millones de parámetros de la familia Qwen3 de Alibaba, con licencia Apache 2.0 y orientado a instrucciones, razonamiento y código. Este repositorio concreto solo aporta los datos de evaluación, no pesos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (aprox., segun el modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (este repo), Q8_0, Q6_K (columnas comparadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M de-cuantizado a BF16 para la evaluacion) |

## Arquitectura y entrenamiento

El objeto de este repositorio es el cuantizador Q4_K_M aplicado al modelo Qwen3-4B-Instruct-2507. El flujo de evaluación es: se toma el GGUF Q4_K_M publicado por unsloth (sha256 `3605803b982cb64a…`), se de-cuantiza a BF16 mediante el cargador GGUF de transformers y se mide con lm-eval 0.4.13 sobre CUDA en una GPU L4. Las columnas comparadas (BF16 base, plain v2, v2-gecko, Q4_K_M, Q8_0) se midieron con transformers 4.57.6; la columna Q6_K con transformers 5.24.1.

Una innovación metodológica destacable es el análisis del efecto de la lista de tokens de parada en GSM8K: lm-eval llama a `model.generate()` sin `generation_config` explícito, de modo que el checkpoint BF16 del hub se detiene en `<|im_end|>` y `<|endoftext|>`, mientras que los modelos reconstruidos desde `config.json` (incluidas estas cargas GGUF→BF16) solo se detienen en `<|im_end|>`. En modo de finalización cruda, la mayoría de las generaciones de GSM8K terminan en `<|endoftext|>`; con la lista más corta la generación continúa tras la respuesta y `flexible-extract` recoge el número erróneo (85,33 → 16,00 en 150 problemas). Por eso solo se reporta `strict-match`, que no depende de la lista de parada.

## Capacidades

- Generación de texto y seguimiento de instrucciones (modelo Instruct del linaje Qwen3-4B-Instruct-2507).
- Razonamiento matemático evaluado en GSM8K (84,84 % strict-match en Q4_K_M).
- Conocimiento general medido en MMLU (69,40 % acc en Q4_K_M).
- Razonamiento de sentido común medido en HellaSwag (68,39 % acc_norm en Q4_K_M).
- Evaluación reproducible con lm-eval 0.4.13 y carga de GGUF mediante transformers.
- Soporte de cuantización GGUF para despliegue con llama.cpp.
- Capacidades adicionales del modelo base (tool calling, agentes, multilingüismo, modo de razonamiento con etiquetas think) no están documentadas en la información proporcionada.

## Casos de uso

- Validación de cuantizaciones GGUF: usar esta tabla como referencia para decidir si Q4_K_M es suficiente frente a Q8_0 o Q6_K en un despliegue concreto, comparando las pérdidas de 0,5-1,5 puntos porcentuales en MMLU, GSM8K y HellaSwag.
- Reproducción de benchmarks en local: ejecutar lm-eval 0.4.13 con el mismo protocolo (0-shot, greedy, sin plantilla de chat) para verificar que una cuantización propia mantiene el rendimiento esperado.
- Auditoría de metodología de evaluación: consultar el análisis A/B de tokens de parada (`evals/eos_ab_bf16_qwen.json`) para entender por qué `flexible-extract` en GSM8K puede dar resultados engañosos al cambiar la lista de parada.
- Selección de motor de inferencia: comparar el rendimiento del GGUF Q4_K_M de-cuantizado en transformers frente al motor nativo de llama.cpp, usando estas cifras como línea base.
- Investigación sobre cuantización de 4 bits: emplear los datos para estudiar el impacto de Q4_K_M en un modelo de 4.000 millones de parámetros frente a 8 bits (Q8_0) y 6 bits (Q6_K).
- Integración en pipelines de CI de modelos: incorporar estas métricas como umbral de regresión al actualizar versiones de transformers o de llama.cpp, dado que el protocolo está documentado y es reproducible.

## Benchmarks y rendimiento

| Benchmark | BF16 Base | plain v2 | v2-gecko | Q4_K_M (este repo) | Q8_0 (este repo) | Q6_K (este repo) |
|---|---:|---:|---:|---:|---:|---:|
| GSM8K (`strict-match`) | 85,90 % | 83,93 % | 85,06 % | 84,84 % | 86,05 % | no medido |
| MMLU (`acc`) | 70,63 % | 68,06 % | 69,02 % | 69,40 % | 70,50 % | 70,53 % |
| HellaSwag (`acc_norm`) | 69,05 % | 67,19 % | 67,36 % | 68,39 % | 69,10 % | 68,97 % |

Datos adicionales reportados en la model card:

- HellaSwag `acc` de Q8_0: 52,57 %; HellaSwag `acc` de Q6_K: 52,49 %.
- MMLU de Q8_0: 70,50 % ± 0,36 %; GSM8K strict de Q8_0: 86,05 % ± 0,95 %.
- HellaSwag `acc_norm` de Q6_K: 68,97 % ± 0,46 %; MMLU de Q6_K: 70,53 % ± 0,36 %.
- Q6_K evaluado sobre `unsloth/Qwen3-4B-Instruct-2507-GGUF` `Qwen3-4B-Instruct-2507-Q6_K.gguf` (3153,1 MiB, sha256 `cd7b21b38b3e71400587c184b6a9b04d3beb4d13fdae6464d4075dee4f1bc5ad`).
- Q6_K GSM8K e IFEval no se midieron; IFEval no forma parte del trabajo original de Q4_K_M.
- Según el autor, v2-gecko y Q4_K_M empatan estadísticamente en todas las filas (diferencias dentro de ~1,6σ) y ambos superan a plain v2 en todas las métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (4.000 millones de parámetros) y la cuantización Q4_K_M, cabe holgadamente en GPUs de consumo, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: la evaluación se ejecutó en una GPU L4 (CUDA) con lm-eval 0.4.13; no se especifican otras GPU recomendadas.
- Compatibilidad con GPU de consumo: no documentada explícitamente en la información proporcionada.
- Opciones de despliegue: llama.cpp (cuantización Q4_K_M, Q8_0, Q6_K) y transformers con cargador GGUF; el motor de evaluación es lm-eval 0.4.13.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU / GSM8K strict / HellaSwag acc_norm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 Q4_K_M (este repo) | ~4B | no disponible | 69,40 % / 84,84 % / 68,39 % | Apache 2.0 | GGUF Q4_K_M |
| Qwen3-4B-Instruct-2507 Q8_0 (este repo) | ~4B | no disponible | 70,50 % / 86,05 % / 69,10 % | Apache 2.0 | GGUF Q8_0 |
| Qwen3-4B-Instruct-2507 Q6_K (este repo) | ~4B | no disponible | 70,53 % / no medido / 68,97 % | Apache 2.0 | GGUF Q6_K |
| Qwen3-4B-Instruct-2507 BF16 Base | ~4B | no disponible | 70,63 % / 85,90 % / 69,05 % | Apache 2.0 | safetensors BF16 |
| Qwen3-4B-Instruct-2507 plain v2 (afinado) | ~4B | no disponible | 68,06 % / 83,93 % / 67,19 % | Apache 2.0 | no disponible |
| Qwen3-4B-Instruct-2507 v2-gecko (afinado) | ~4B | no disponible | 69,02 % / 85,06 % / 67,36 % | Apache 2.0 | no disponible |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos nuevos: es un conjunto de resultados de evaluación sobre el GGUF Q4_K_M de otro autor (unsloth). No debe citarse como un modelo distinto.
- El benchmark se ejecutó sin plantilla de chat y en modo de finalización cruda, lo que no refleja el uso típico en producción (conversacional).
- El resultado de GSM8K solo se reporta como `strict-match`; `flexible-extract` se descarta por un artefacto de la lista de tokens de parada (85,33 → 16,00 en 150 problemas al cambiar la lista).
- Q6_K no tiene medición de GSM8K ni de IFEval; IFEval no forma parte del trabajo original.
- Las columnas comparadas se midieron con versiones distintas de transformers (4.57.6 frente a 5.24.1 para Q6_K), lo que puede introducir diferencias menores no controladas.
- No hay datos de sesgos, alucinación, idiomas soportados ni de contexto del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B-Instruct-2507 y del GGUF de unsloth antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su madurez y mantenimiento son limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- GGUF Q4_K_M evaluado: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-Q4_K_M.gguf
- GGUF Q6_K evaluado: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Tarjeta v2-gecko: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2-gecko
- Tarjeta v2-cashback: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2-cashback
- A/B JSON sobre tokens de parada: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench/blob/main/evals/eos_ab_bf16_qwen.json
- Carpeta de evaluación Q8_0: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench/tree/main/evals/lm_eval_qwen_q8
- Carpeta de evaluación Q6_K: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench/tree/main/evals/lm_eval_qwen_q6
