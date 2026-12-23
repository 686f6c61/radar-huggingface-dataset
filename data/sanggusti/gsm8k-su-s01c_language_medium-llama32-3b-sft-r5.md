# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino (LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de *preference tuning* en lenguas de bajos recursos (`s01c_language_medium`). El ajuste se realizó sobre el dataset `sanggusti/gsm8k-su-rft` (390 filas), orientado a razonamiento matemático en lengua sundanés (`su`), mediante la técnica RFT-SFT (rejection fine-tuning seguido de supervisión) con adaptadores LoRA.

Se trata de un artefacto de investigación, no de un modelo listo para producción: la propia model card lo etiqueta como "Research artifact". Su interés radica en que documenta de forma reproducible un experimento de ajuste de un modelo de 3B parámetros para una lengua de bajos recursos, con hiperparámetros, revisión exacta del dataset y evaluación numérica publicados.

El modelo base, Llama 3.2 3B Instruct, es un transformer decoder-only de 3.000 millones de parámetros con ventana de contexto de 128.000 tokens, licencia Llama 3.2 Community License. El checkpoint publicado se distribuye con licencia MIT y en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino mediante LoRA |
| Parametros totales | 3B (modelo base; el checkpoint es un adaptador LoRA sobre el base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del base Llama 3.2 3B Instruct; no se indica modificación en el ajuste) |
| Tipos de cuantizacion | no disponible en la model card (el base soporta cuantización estándar: FP16, BF16, INT8, INT4/GGUF) |
| Idiomas soportados | `su` (sundanés) como lengua de ajuste; el base soporta multilingüe (8 idiomas oficiales de Llama 3.2) |
| Licencia | MIT (checkpoint); el base tiene Llama 3.2 Community License |
| Formato de pesos | safetensors (librería `transformers`) |
| Tamaño del repo | 6,5 GB |
| Modelo base | `meta-llama/Llama-3.2-3B-Instruct` |
| Dataset de entrenamiento | `sanggusti/gsm8k-su-rft` (revisión `aea949aa...`, 390 filas) |
| Semilla | 55 |
| Descargas / likes | 183 / 0 |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención por grupos (GQA) y RoPE, entrenado originalmente por Meta con 3B parámetros y contexto de 128.000 tokens. Sobre ese base se aplicó un ajuste fino LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

El entrenamiento se realizó durante 3 épocas con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con 0,5 ciclos, `warmup_ratio=0.03`, `max_grad_norm=1.0` y `weight_decay=0.0`. Se entrenó sobre las entradas (`train_on_inputs=True`). El dataset `gsm8k-su-rft` contiene 390 filas con cobertura 0,390, es decir, una fracción reducida del conjunto original de GSM8K traducido al sundanés. El método se denomina RFT-SFT: generación de respuestas candidatas (rejection fine-tuning) filtradas y posterior ajuste supervisado.

No se documenta en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del esquema RFT-SFT descrito.

## Capacidades

- Generación de texto y razonamiento matemático en lengua sundanés (`su`), evaluado con el scorer `numeric_match_locale`.
- Resolución de problemas aritméticos de tipo GSM8K (problemas verbales de matemáticas de primaria).
- Conversación multi-turno heredada del base Instruct (el checkpoint se etiqueta como `conversational`).
- Capacidad multilingüe limitada a la del base Llama 3.2 3B Instruct (8 idiomas oficiales); el ajuste específico es en sundanés.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.
- No se documenta capacidad de visión, audio ni otras modalidades.

## Casos de uso

- Investigación en ajuste de modelos para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar el efecto del RFT-SFT con LoRA sobre un modelo de 3B en sundanés, con hiperparámetros y revisión de dataset documentados.
- Evaluación comparativa de métodos de preference tuning: al publicar la métrica `numeric_match_locale` con intervalos de Wilson al 95 %, permite comparar configuraciones de la serie `s01c_language_medium` frente a otras variantes del estudio.
- Prototipado de tutores matemáticos en sundanés: el modelo puede generar explicaciones paso a paso de problemas aritméticos escolares, aunque con precisión limitada (33,13 % en la evaluación publicada).
- Generación de datos sintéticos para ampliar datasets de GSM8K en sundanés: las respuestas del modelo pueden usarse como candidatas para filtrado y posterior reentrenamiento.
- Fine-tuning adicional sobre el adaptador: al ser un LoRA sobre Llama 3.2 3B, se puede continuar el ajuste con nuevos datos o fusionar el adaptador para despliegue.
- Benchmarking de cuantización en lenguas de bajos recursos: permite medir la degradación de precisión al cuantizar un modelo ajustado en sundanés a INT8/INT4.
- Estudio de sesgos y alucinación en modelos pequeños multilingües: útil como caso de análisis de errores numéricos en contextos de baja disponibilidad de datos.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset de evaluación |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3313 [0,306; 0,357] (Wilson 95 %) | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

Scorer: `numeric_match_locale` (principal), temperatura de decodificación 0,0, máximo 2048 tokens. No hay referencia del modelo base disponible ("dev evals outside the matrix"), por lo que no se puede calcular la mejora frente al base. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 3B parámetros; en FP16/BF16 requiere aproximadamente 6-7 GB de VRAM, más overhead de contexto. En cuantización INT8, unos 3,5-4 GB; en INT4/GGUF Q4, unos 2-2,5 GB.
- GPU recomendadas: A100, H100, L40S para despliegue de alta concurrencia; RTX 4090, RTX 3090, RTX A6000 para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con cuantización INT8/INT4; en FP16 requiere al menos 8 GB.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; al ser un adaptador LoRA, requiere cargar el base y aplicar el adaptador o fusionarlo previamente. También es posible convertirlo a GGUF para llama.cpp/Ollama, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5` | 3B (LoRA sobre Llama 3.2 3B) | 128.000 (heredado) | Ajuste RFT-SFT en sundanés para GSM8K | MIT (checkpoint) | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128.000 | Base instruct multilingüe | Llama 3.2 Community License | Hugging Face / Meta |
| `meta-llama/Llama-3.2-1B-Instruct` | 1B | 128.000 | Base instruct multilingüe, menor tamaño | Llama 3.2 Community License | Hugging Face / Meta |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | 32.768 | Base instruct multilingüe | Apache 2.0 (según versión) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre este checkpoint y los modelos anteriores en la información proporcionada, salvo la precisión de 0,3313 en `gsm8k-su` para el checkpoint ajustado.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No está validado para producción.
- Precisión limitada: 33,13 % en `gsm8k-su` con intervalo de confianza [0,306; 0,357], lo que implica una tasa de error elevada en problemas matemáticos.
- Riesgo de alucinación: al ser un modelo de 3B ajustado con 390 filas, es propenso a generar razonamientos plausibles pero incorrectos, especialmente fuera del dominio GSM8K.
- Cobertura de datos reducida: el dataset de entrenamiento tiene 390 filas, lo que limita la generalización a otros dominios o estilos de problema.
- Idioma: el ajuste es específico para sundanés (`su`); el rendimiento en otros idiomas no está evaluado en este checkpoint.
- Licencia: el checkpoint se publica con MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, que impone restricciones de uso comercial y requisitos de atribución; es necesario cumplir ambas.
- Formato de adaptador: al ser un LoRA, no es un modelo autocontenido; requiere el base y aplicar el adaptador o fusionarlo, lo que añade complejidad de despliegue.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
