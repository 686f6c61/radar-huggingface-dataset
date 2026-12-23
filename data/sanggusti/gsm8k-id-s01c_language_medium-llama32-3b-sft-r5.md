# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`gsm8k-id-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de *native preference tuning* (configuración `s01c_language_medium`). El modelo está especializado en razonamiento matemático en indonesio (`id`) sobre el conjunto de datos `sanggusti/gsm8k-id-rft`, una adaptación al indonesio del benchmark GSM8K.

El propósito del checkpoint es servir como artefacto de investigación para evaluar técnicas de RFT-SFT (rejection sampling fine-tuning con LoRA) en escenarios de bajos recursos lingüísticos. El modelo base Llama-3.2-3B-Instruct aporta una arquitectura transformer decoder-only de 3 mil millones de parámetros con una ventana de contexto de 128 000 tokens, y el ajuste LoRA se aplica sobre los módulos lineales de atención y MLP.

Es relevante porque documenta de forma reproducible (revisión del dataset, hiperparámetros, semilla y metodología de evaluación) el efecto de afinar un modelo pequeño con datos sintéticos de preferencia en un idioma distinto del inglés, un área con escasa cobertura pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptado con LoRA |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión de entrenamiento) |
| Idiomas soportados | Indonesio (`id`); el modelo base soporta multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 6.5 GB |
| Semilla de entrenamiento | 55 |
| Método | RFT-SFT (LoRA, `r=16`, `alpha=32`, `dropout=0.05`, todos los módulos lineales) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención por grupos (GQA) y RoPE, entrenado originalmente con datos multilingües y ajustado con instrucciones. Sobre esta base se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0.05, dirigido a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todos los módulos lineales).

El entrenamiento se realizó sobre el dataset `sanggusti/gsm8k-id-rft` (revisión `d5054fad`), con 807 filas y una cobertura de 0.807, durante 3 épocas. Hiperparámetros: `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. La evaluación se realizó con el scorer `numeric_match_locale`, temperatura 0.0 y máximo de 2048 tokens generados.

## Capacidades

- Generación de texto conversacional en indonesio, heredada del ajuste de instrucciones del modelo base.
- Razonamiento matemático de varios pasos sobre problemas tipo GSM8K, con evaluación numérica de la respuesta final.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (heredada de Llama-3.2-3B-Instruct).
- Soporte multilingüe parcial del modelo base (inglés, español, francés, alemán, hindi, portugués, italiano, tailandés, vietnamita y otros), aunque el ajuste se centra en indonesio.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Evaluación de técnicas de RFT-SFT en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar configuraciones (`s01c_language_medium`, semilla 55) frente a otras variantes del mismo estudio.
- Investigación sobre adaptación LoRA de modelos pequeños a dominios matemáticos: útil para analizar cómo un adaptador de rango 16 sobre todos los módulos lineales afecta al rendimiento en GSM8K en indonesio.
- Generación de soluciones paso a paso a problemas aritméticos en indonesio: el modelo puede utilizarse para producir explicaciones razonadas en contextos educativos, con verificación numérica posterior.
- Benchmarking interno de modelos en indonesio: sirve como baseline para medir el efecto de futuros ajustes o de modelos más grandes en la misma tarea.
- Estudio de sesgos y transferencia lingüística: permite analizar hasta qué punto un modelo entrenado mayoritariamente en inglés transfiere capacidades matemáticas al indonesio tras un ajuste ligero.
- Prototipado de asistentes de resolución de problemas matemáticos para usuarios indonesios, siempre que se valide la precisión con un scorer numérico antes de producción.
- Reproducción de experimentos: la model card documenta revisión del dataset, hiperparámetros y semilla, lo que facilita replicar el entrenamiento en entornos de investigación.

## Benchmarks y rendimiento

| Eval | Condición | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0.6687 [0.643, 0.694] (Wilson 95%) | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |

El scorer utilizado es `numeric_match_locale`, con temperatura 0.0 y máximo 2048 tokens. No se proporciona la referencia del modelo base ni el delta respecto a él en la información disponible. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo es 6.5 GB, lo que sugiere pesos en fp16/bf16 (aproximadamente 6 GB para 3B parámetros). En cuantización de 4 bits cabría en torno a 2-3 GB, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: el modelo base de 3B puede ejecutarse en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090 y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, en fp16 en GPUs con al menos 8 GB de VRAM; en cuantización 4 bits en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers`, `text-generation-inference` (la model card incluye `text-generation-inference` y `endpoints_compatible`). No se documenta GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5` | 3B (LoRA sobre Llama 3.2 3B) | 128 000 | MIT | RFT-SFT LoRA en indonesio para GSM8K |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128 000 | Llama 3.2 Community License | Modelo base de instrucciones multilingüe |
| Otros adaptadores GSM8K en indonesio | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope", por lo que no está validado para uso en producción.
- Riesgo de alucinación en razonamiento matemático: la precisión medida es 0.6687, lo que implica que aproximadamente un tercio de las respuestas evaluadas no coinciden numéricamente con la solución esperada.
- Cobertura de evaluación limitada: el conjunto de evaluación tiene 1319 ejemplos y no se reporta comparación con el modelo base, por lo que no se puede cuantificar la mejora real del ajuste.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Limitaciones de idioma: el ajuste se centra en indonesio; el rendimiento en otros idiomas no está evaluado y puede degradarse respecto al modelo base.
- Restricciones de licencia: la licencia declarada es MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos deben respetarse en uso comercial.
- Tamaño del repositorio (6.5 GB) superior a lo esperado para 3B parámetros en fp16: conviene verificar la composición del repo antes de desplegar.
- No se documentan cuantizaciones publicadas ni versiones GGUF, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r5
- Dataset de entrenamiento: `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`)
- Dataset de evaluación: `sanggusti/gsm8k-id` (revisión `4123fdb5`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
