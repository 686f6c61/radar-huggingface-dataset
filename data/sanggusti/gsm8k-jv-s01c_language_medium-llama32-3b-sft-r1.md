# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino mediante LoRA y SFT con preferencias (RFT-SFT) sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Lo desarrolla el usuario `sanggusti` como parte de un estudio de ajuste fino con preferencias nativas centrado en lenguas de bajos recursos, en este caso el javanés (`jv`). El objetivo es mejorar el rendimiento aritmético en javanés sobre el conjunto de evaluación GSM8K traducido a ese idioma.

Se trata de un adaptador LoRA entrenado durante 3 épocas sobre 395 filas del dataset `sanggusti/gsm8k-jv-rft`, con rango 16, alpha 32 y módulos lineales completos. El modelo está pensado como artefacto de investigación, no como producto final, y su utilidad principal es servir de referencia reproducible en estudios comparativos de métodos de ajuste fino para idiomas de bajos recursos.

El checkpoint se publica con licencia MIT, en formato `safetensors` y compatible con `transformers` y con endpoints de text-generation-inference. Su relevancia actual radica en la escasez de modelos ajustados específicamente para tareas matemáticas en javanés y en la trazabilidad del experimento (revisión de dataset, hiperparámetros y evaluación con intervalos Wilson).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, adaptador LoRA sobre el modelo base) |
| Parametros totales | No disponible (el recuento de parámetros en Hugging Face no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma objetivo de entrenamiento; multilingüismo heredado del modelo base no documentado |
| Licencia | MIT |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. Sobre él se aplica un adaptador LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `o_proj`, `up_proj`, `gate_proj`, `k_proj`, `q_proj`, `v_proj` y `down_proj` (todos los lineales). El entrenamiento se realizó con `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `n_epochs=3` y `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-jv-rft` en la revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`, con 395 filas y una cobertura de 0.395. El método se etiqueta como RFT-SFT (SFT con preferencias nativas), dentro de la serie de experimentos `s01c_language_medium` con semilla 11. La evaluación se realizó con el scorer `numeric_match_locale`, temperatura de decodificación 0.0 y máximo de 2048 tokens.

## Capacidades

- Generación de texto conversacional en formato instruct, heredado del modelo base.
- Resolución de problemas aritméticos de tipo GSM8K en javanés, objetivo principal del ajuste.
- Razonamiento paso a paso en tareas matemáticas de nivel escolar.
- Capacidad multilingüe potencial heredada de Llama-3.2-3B-Instruct (no documentada específicamente en la model card).
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado más allá del razonamiento aritmético.
- Modo thinking o etiquetas think: no documentado en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Evaluación comparativa de métodos de ajuste fino en idiomas de bajos recursos: el checkpoint sirve como punto de referencia reproducible (semilla 11, hiperparámetros y revisión de dataset documentados) para comparar RFT-SFT frente a otros métodos sobre javanés.
- Investigación en razonamiento aritmético multilingüe: permite medir la transferencia de capacidades matemáticas de un modelo instruct en inglés a un idioma con pocos recursos como el javanés, usando GSM8K traducido como banco de pruebas.
- Educación matemática en javanés: puede emplearse en prototipos de tutores que expliquen problemas aritméticos escolares en javanés, aunque con precisión limitada (ver benchmarks).
- Generación de datos sintéticos en javanés: el modelo puede producir soluciones paso a paso que, tras filtrado, alimenten otros pipelines de entrenamiento o aumentación de datos para idiomas de bajos recursos.
- Base para ajustes posteriores: al ser un adaptador LoRA ligero sobre Llama-3.2-3B-Instruct, puede combinarse o continuarse con nuevos datos específicos de dominio en javanés sin reentrenar desde cero.
- Reproducción de experimentos académicos: la trazabilidad de revisiones de dataset, configuración de serie y exports de evaluación permite replicar el estudio en entornos de investigación con recursos modestos (el modelo base de 3B cabe en GPU de consumo).

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0.3328 [0.308, 0.359] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |

Los intervalos son Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación (las evaluaciones de desarrollo quedaron fuera de la matriz), por lo que no se reporta delta frente al base. El scorer utilizado es `numeric_match_locale` con temperatura 0.0 y máximo de 2048 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es Llama-3.2-3B-Instruct, pero no se debe inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros no verificado ni del tamaño del repo (6.5 GB).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: compatible con `transformers` y con endpoints de text-generation-inference (`endpoints_compatible` en los tags). Otras opciones como vLLM, llama.cpp u Ollama no están documentadas en la información proporcionada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en javanés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1` | No disponible (adaptador LoRA sobre Llama-3.2-3B-Instruct) | No disponible | 0.3328 accuracy en GSM8K-jv (n=1319) | MIT | Hugging Face (94 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B (según nombre del modelo) | No disponible en la información proporcionada | No disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos suficientes para comparar con modelos alternativos ajustados específicamente para javanés o para GSM8K en idiomas de bajos recursos.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope", por lo que no está validado para uso en producción.
- Precisión limitada: 0.3328 de accuracy en GSM8K-jv implica que aproximadamente dos de cada tres problemas se resuelven incorrectamente.
- Sin referencia del modelo base: no se reporta delta frente a Llama-3.2-3B-Instruct, por lo que no puede confirmarse la ganancia real del ajuste.
- Riesgo de alucinación: al ser un modelo de 3B ajustado con datos limitados (395 filas), es esperable una tasa alta de errores en razonamiento matemático y generación factual.
- Sesgos: no documentados en la información proporcionada.
- Cobertura de idioma: entrenado específicamente en javanés; el comportamiento en otros idiomas no está evaluado.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base Llama-3.2-3B-Instruct tiene su propia licencia de la comunidad de Llama, cuyos términos pueden aplicar al uso derivado.
- Tamaño del dataset: 395 filas con cobertura 0.395 es un conjunto pequeño, lo que limita la generalización.
- Compatibilidad: el checkpoint se distribuye como adaptador LoRA; el despliegue requiere cargar el modelo base junto con el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
