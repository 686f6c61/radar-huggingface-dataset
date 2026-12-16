# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (serie `s01c_language_medium`) centrado en lenguas de bajos recursos. El modelo está especializado en el idioma `su` (sundanés) y entrenado sobre el conjunto `sanggusti/gsm8k-su-rft`, una traducción/adaptación al sundanés del benchmark matemático GSM8K, con el objetivo de mejorar el razonamiento aritmético en ese idioma.

Se trata de un artefacto de investigación, no de un modelo de propósito general: la model card lo declara explícitamente como "research artifact". Su relevancia radica en que documenta de forma reproducible (revisión de dataset fijada, hiperparámetros completos, evaluación con intervalos de Wilson) un experimento de ajuste fino en un idioma con pocos recursos, lo que permite auditar la metodología y replicar el pipeline sobre otros idiomas o bases.

El checkpoint tiene un tamaño de repositorio de 6,5 GB, lo que sugiere pesos en precisión alta (probablemente bf16/fp16) del modelo base de 3B parámetros. La licencia declarada en la model card es MIT, aunque el campo de licencia de Hugging Face aparece como no disponible; al derivar de Llama 3.2, conviene verificar la compatibilidad con la licencia de Llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, ajustado con LoRA) |
| Parametros totales | 3B (heredados de `meta-llama/Llama-3.2-3B-Instruct`; el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base Llama 3.2 3B soporta 128k, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se mencionan GGUF ni AWQ) |
| Idiomas soportados | `su` (sundanés) como idioma de entrenamiento; el base soporta multilingüe, pero no se documenta aquí |
| Licencia | MIT según la model card; campo de licencia de HF no disponible. Base Llama 3.2 con su propia licencia |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención por grupos (GQA) y RoPE, y se ajusta mediante SFT con LoRA. Los hiperparámetros documentados son: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (all-linear), `learning_rate=2e-4`, `batch_size=4`, 3 épocas, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. La semilla es 22.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-su-rft` (revisión `aea949aa...`), con 390 filas y una cobertura declarada de 0,390. El método se etiqueta como "RFT-SFT" (rejection fine-tuning seguido de SFT), dentro de un estudio de "native-preference-tuning". No se documenta en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del RFT-SFT.

## Capacidades

- Generación de texto en sundanés (`su`) y, por herencia del base, en otros idiomas no documentados aquí.
- Razonamiento aritmético y resolución de problemas matemáticos de estilo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste fino específico para respuestas numéricas localizadas (formato numérico adaptado al locale `su`).
- Capacidad de instrucciones heredada de Llama 3.2 3B Instruct (seguimiento de instrucciones básico).
- Soporte de tool calling / function calling: no documentado para este checkpoint (el base Llama 3.2 3B Instruct lo soporta, pero no se confirma tras el ajuste).
- Modo de razonamiento extendido ("thinking"): no disponible.
- Vision, audio: no disponible (el base 3B es solo texto).

## Casos de uso

- Evaluación de razonamiento matemático en lenguas de bajos recursos: usar el checkpoint como referencia para medir cuánto mejora (o degrada) el rendimiento en GSM8K traducido al sundanés frente al base, con el scorer `numeric_match_locale` y decodificación greedy (temperatura 0,0).
- Investigación reproducible en ajuste fino con LoRA: el checkpoint incluye hiperparámetros completos, revisión de dataset y semilla, lo que permite replicar el experimento y comparar variantes de la serie `s01c_language_medium`.
- Estudio de transferencia multilingüe: analizar si el ajuste en `su` afecta al rendimiento en otros idiomas del base Llama 3.2 3B, comparando evaluaciones antes y después.
- Tutoría matemática básica en sundanés (prototipo): generar explicaciones paso a paso de problemas aritméticos escolares, siempre con validación humana por tratarse de un artefacto de investigación.
- Generación de datos sintéticos en `su`: usar el modelo para producir pares pregunta-respuesta matemáticos que alimenten futuros ciclos de entrenamiento o aumenten el dataset `gsm8k-su`.
- Benchmarking de cuantización: al ser un modelo de 3B, sirve para medir la degradación de precisión al cuantizar a 4/8 bits en una tarea concreta y con scorer determinista.
- Línea base para comparativas de "preference tuning" nativo: el checkpoint actúa como punto de comparación (SFT) frente a variantes con DPO/ORPO de la misma serie.

## Benchmarks y rendimiento

| Eval | Condición | Accuracy | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3222 [0,298; 0,348] (Wilson 95%) | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

Decodificación con temperatura 0,0 y máximo de 2048 tokens; scorer `numeric_match_locale`. Los valores del base y el delta no están disponibles en la información proporcionada (aparecen como `?` en la model card). No se publican resultados de MMLU, HumanEval, GSM8K en inglés ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 3B en bf16 se sitúa en torno a 6-7 GB de pesos más overhead de KV cache, y en 4 bits alrededor de 2-2,5 GB (estimación basada en el tamaño del base, no confirmada en la ficha).
- GPU recomendadas: no documentadas. Por tamaño, cabría en GPUs consumer con 8 GB o más en cuantización baja, y en A100/H100 para bf16 sin cuantizar (estimación, no confirmada).
- Cabe en GPU consumer: previsiblemente sí (RTX 3060 12 GB, RTX 4070, RTX 4090) en cuantización 4/8 bits; no confirmado por el autor.
- Opciones de despliegue: `transformers` (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint, aunque al ser un Llama 3.2 3B son compatibles en principio si se convierten los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-su-...-llama32-3b-sft-r2`) | 3B | No disponible | 0,3222 accuracy en GSM8K-su (n=1319) | MIT (card) / base Llama 3.2 | Hugging Face, 80 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128k (según documentación de Meta) | No disponible en la información | Llama 3.2 Community License | Hugging Face, ampliamente disponible |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | No disponible | No disponible | No disponible | No disponible en la información |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa de rendimiento no puede completarse.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente; no está pensado para producción sin validación adicional.
- Riesgo de alucinación: inherente a un modelo de 3B ajustado con solo 390 filas; el razonamiento matemático puede fallar en problemas fuera de la distribución de GSM8K.
- Cobertura de datos limitada: 390 filas con cobertura 0,390; el ajuste es pequeño y puede sobreajustar al formato del dataset.
- Idioma: entrenado solo en `su`; el comportamiento en otros idiomas no está documentado y puede degradarse respecto al base.
- Licencia: la card declara MIT, pero al derivar de Llama 3.2 3B Instruct es necesario verificar el cumplimiento de la licencia de Llama 3.2 para uso comercial.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste; asumir la del base puede ser incorrecto.
- Evaluación incompleta: el delta frente al base y el valor del base aparecen como `?`; no se puede concluir la mejora real del ajuste.
- Sin datos de sesgos, safety tuning ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
