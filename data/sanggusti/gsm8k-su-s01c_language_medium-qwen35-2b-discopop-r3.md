# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r3

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r3` es un checkpoint de ajuste fino supervisado y por preferencias derivado de `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de ajuste fino con preferencias nativas sobre idiomas de bajos recursos. El modelo se entrena sobre el par de preferencias `sanggusti/gsm8k-su-rft-pairs` (345 filas) y emplea el método DiscOpop, que combina pérdida DPO con pérdida SFT sobre la respuesta elegida, aplicado mediante LoRA sobre los módulos lineales del transformer.

El objetivo declarado es mejorar el razonamiento aritmético en el idioma `su` (sondanés) partiendo de un modelo base de 2B parámetros con arquitectura `qwen3_5_text`. Es un artefacto de investigación: la evaluación publicada muestra una caída de 2,43 puntos en el benchmark nativo `su` respecto al modelo base, por lo que su utilidad práctica actual es limitada y debe interpretarse como material de estudio reproducible más que como un modelo listo para producción.

Su relevancia radica en documentar de forma trazable (revisión de dataset, hiperparámetros, semilla y configuración de serie) el efecto de aplicar DiscOpop a un modelo pequeño en un idioma con escasos recursos, incluyendo una evaluación de regresión en inglés para medir el olvido catastrófico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen3_5_text`, familia Qwen3.5) |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | `su` (sondanés) declarado en la model card; evaluación adicional en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con módulos de atención y proyecciones lineales estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) más proyecciones específicas de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El ajuste se realiza con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales, con `train_on_inputs=True` y truncamiento `keep_end`.

El método de entrenamiento es DiscOpop, una combinación de DPO y pérdida SFT sobre la respuesta elegida con pesos `[1.0, 1.0]`, `beta=0.1` y `discopop_tau=0.05`. Se entrenó durante 3 épocas con batch efectivo de 16 (per_device 1, batch_size 4, acumulación 4), learning rate 5e-6, scheduler coseno con `warmup_ratio=0.03`, `scheduler_num_cycles=0.5`, `weight_decay=0.0`, `max_grad_norm=1.0` y `max_length=3072`. La semilla fue 33. El dataset de entrenamiento es `sanggusti/gsm8k-su-rft-pairs` en la revisión `3dd765e0`, con 345 filas y cobertura 0.345.

## Capacidades

- Generación de texto conversacional en el idioma `su` (sondanés) y en inglés.
- Razonamiento aritmético y resolución de problemas de matemáticas de primaria (formato GSM8K) en `su`.
- Evaluación de preferencias mediante el pipeline DPO/DiscOpop aplicado sobre pares de respuestas.
- Capacidad multilingüe limitada: el entrenamiento se centra en `su`, con una evaluación de regresión en inglés para medir olvido.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación reproducible en ajuste fino con preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de partida para replicar el estudio `s01c_language_medium` con la misma semilla y dataset, permitiendo comparar configuraciones de DiscOpop frente a DPO puro o SFT.
- Análisis de olvido catastrófico: la evaluación de regresión en inglés (0,7968 frente a 0,7908 del base) permite medir el impacto del ajuste en `su` sobre el rendimiento en otro idioma y calibrar el trade-off multilingüe.
- Evaluación de métodos de preferencia sobre modelos pequeños: con 2B parámetros y LoRA, es viable ejecutar experimentos de ablación (beta, tau, pesos de pérdida) en una sola GPU consumer, lo que facilita estudios comparativos.
- Generación de datos sintéticos en `su` para tareas aritméticas: el modelo puede usarse como generador de borradores de soluciones GSM8K en sondanés que luego se filtran con el scorer `numeric_match_locale`, aunque su precisión actual (21,99%) exige verificación humana o automática estricta.
- Docencia y formación en fine-tuning: el repositorio incluye configuración de serie, hiperparámetros completos y ledger de experimentos, lo que lo convierte en un caso de estudio trazable para cursos de ajuste fino con LoRA y DPO.
- Benchmarking de pipelines de evaluación localizados: el scorer `numeric_match_locale` con intervalos de Wilson al 95% y decodificación a temperatura 0,0 sirve como referencia para validar harnesses de evaluación en idiomas no ingleses.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens, intervalos de Wilson al 95%. El delta es la diferencia en puntos de precisión respecto al modelo base evaluado en el mismo split.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7968 [0,774; 0,818] | 1319 | 0,7908 | +0,61 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativo, checkpoint DiscOpop | 0,2199 [0,198; 0,243] | 1319 | 0,2441 | -2,43 | `sanggusti/gsm8k-su@f1708e79` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo base de 2B parámetros en bf16, se requieren aproximadamente 4-5 GB de VRAM solo para pesos; en cuantización de 8 bits, en torno a 2-3 GB, y en 4 bits, alrededor de 1,5-2 GB. Estas cifras son estimaciones generales y no provienen de la model card.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 son suficientes con holgura.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas de 4-6 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con safetensors y arquitectura Qwen, cabría esperar soporte en vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF, aunque no está documentado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r3` | Base 2B (recuento sin verificar) | No disponible (entrenamiento a 3072) | su: 21,99%; en: 79,68% | MIT | Hugging Face, 64 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | su: 24,41%; en: 79,08% | No disponible en esta ficha | Hugging Face |
| Alternativas de ajuste DPO/SFT sobre modelos 2B en idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoría fuera de la referencia al modelo base, que se incluye por ser el punto de partida del estudio.

## Limitaciones y advertencias

- El checkpoint empeora el rendimiento nativo en `su` respecto al modelo base (-2,43 puntos, de 24,41% a 21,99%), por lo que no debe desplegarse como mejora sobre el base sin validación adicional.
- Es un artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", sin garantías de robustez en producción.
- Riesgo de alucinación en tareas aritméticas: con una precisión del 21,99% en GSM8K `su`, las respuestas numéricas requieren verificación automática (por ejemplo, con el scorer `numeric_match_locale`) o humana.
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento con 345 filas de un único dataset puede introducir sesgos de dominio y de estilo de respuesta.
- Limitaciones de idioma: el ajuste se centra en `su`; el soporte multilingüe del modelo base puede degradarse tras el fine-tuning, aunque la regresión en inglés medida es pequeña (+0,61 puntos).
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener su propia licencia; conviene verificar la del base antes de uso comercial.
- El recuento de parámetros está sin verificar y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- No hay información sobre cuantizaciones soportadas, contexto efectivo máximo en inferencia ni latencia, lo que complica la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
