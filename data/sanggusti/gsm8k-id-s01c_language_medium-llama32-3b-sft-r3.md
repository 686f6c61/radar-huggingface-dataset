# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario sanggusti dentro de un estudio de ajuste fino por preferencias nativo denominado `s01c_language_medium`. El modelo se entrena con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-id-rft`, orientado a razonamiento matemático en indonesio (`id`), con semilla 33.

El checkpoint se publica como artefacto de investigación para estudiar el comportamiento de modelos pequeños en escenarios de bajos recursos lingüísticos, concretamente indonesio, sobre la tarea GSM8K traducida. La evaluación reportada por el autor alcanza una precisión de 0,6755 (intervalo de confianza de Wilson al 95 %: 0,650–0,700) sobre 1319 ejemplos del split `sanggusti/gsm8k-id`, con decodificación determinista (temperatura 0,0) y un máximo de 2048 tokens.

El modelo es relevante para la comunidad investigadora interesada en métodos de ajuste fino eficiente (LoRA sobre módulos lineales) aplicados a modelos de 3B parámetros y en la evaluación de razonamiento matemático multilingüe, aunque su alcance es estrictamente experimental y no está pensado para despliegue en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, basado en `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3B (heredados del modelo base; recuento sin verificar en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 3B soporta hasta 128K tokens, pero no se confirma en la ficha del autor) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento declarado; el modelo base soporta multilingüe pero no se detalla en la ficha |
| Licencia | MIT (según el frontmatter de la model card) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 6,5 GB |
| Base model | `meta-llama/Llama-3.2-3B-Instruct` |
| Dataset de entrenamiento | `sanggusti/gsm8k-id-rft` (revisión `d5054fad`, 807 filas) |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, todos los módulos lineales) |
| Semilla | 33 |
| Descargas / likes | 87 descargas, 0 likes |
| Fecha de creacion | 2026-12-09 |
| Fecha de actualizacion | 2026-12-16 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención causal estándar y RoPE. Sobre esa base se aplica un ajuste fino supervisado (SFT) mediante LoRA con rango 16, alpha 32 y dropout 0,05, aplicado a todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj`, `gate_proj`). El entrenamiento usa 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03 y `max_grad_norm` 1,0. Se entrena sobre las entradas (`train_on_inputs=True`).

El dataset `sanggusti/gsm8k-id-rft` contiene 807 filas con cobertura 0,807, presumiblemente pares de problema-respuesta de GSM8K traducidos al indonesio y filtrados mediante rejection sampling (RFT). El autor no detalla en la ficha el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del RFT-SFT. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura 0,0 y 2048 tokens máximos, sobre el split `sanggusti/gsm8k-id@4123fdb5` (1319 ejemplos).

## Capacidades

- Generación de texto en indonesio, orientada a resolución de problemas matemáticos de estilo GSM8K.
- Razonamiento matemático de varios pasos con respuestas numéricas verificables mediante `numeric_match_locale`.
- Ajuste fino sobre el modelo base Llama 3.2 3B Instruct, que conserva las capacidades generales de instrucción del base (generación, resumen, preguntas y respuestas), aunque el autor no las evalúa explícitamente.
- No se documenta soporte de tool calling, function calling ni modo agente en la información proporcionada.
- No se documenta soporte multimodal (visión, audio) ni modo de razonamiento extendido (etiquetas think) en la ficha.
- Capacidad multilingüe heredada del base, pero el ajuste se centra en indonesio; el rendimiento en otros idiomas no está medido.

## Casos de uso

- Investigación en ajuste fino eficiente: el checkpoint sirve como referencia reproducible (semilla 33, hiperparámetros documentados) para estudiar el efecto de LoRA sobre modelos de 3B en tareas matemáticas en indonesio.
- Evaluación de razonamiento matemático en bajos recursos: permite medir la precisión de un modelo de 3B ajustado sobre GSM8K traducido al indonesio (0,6755 de accuracy) y comparar con el base u otras configuraciones de la serie `s01c_language_medium`.
- Generación de soluciones paso a paso en indonesio: útil para construir asistentes educativos de matemáticas en indonesio a nivel de prototipo, con la cautela de que es un artefacto de investigación.
- Estudio de métodos RFT (Rejection Fine-Tuning): el dataset `gsm8k-id-rft` y el checkpoint permiten analizar cómo el filtrado por rejection sampling afecta al rendimiento en tareas numéricas.
- Benchmarking de modelos pequeños en indonesio: punto de comparación para otros modelos de 3B o inferiores en tareas GSM8K traducidas.
- Base para experimentos de destilación o ajuste posterior: al estar en safetensors y ser compatible con `transformers`, se puede continuar el ajuste con DPO, RLHF u otras técnicas sobre el mismo dominio.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6755 [0,650; 0,700] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |

El autor indica que el intervalo es de Wilson al 95 % y que el scorer primario es `numeric_match_locale` con temperatura 0,0 y 2048 tokens máximos. Los valores de referencia del modelo base aparecen como "?" en la model card, por lo que no se puede calcular el delta. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño del modelo base (3B parámetros), en FP16 requeriría aproximadamente 6–7 GB de VRAM, y en cuantización de 4 bits alrededor de 2–3 GB, pero estos valores no están confirmados por el autor y deben tratarse como estimaciones genéricas.
- GPU recomendadas: no especificadas por el autor. Por tamaño del base, cabría en GPUs consumer como RTX 3090, RTX 4090 (24 GB) o RTX 4060 Ti de 16 GB en FP16, y en GPUs de 8 GB con cuantización de 4 bits, siempre como estimación no verificada.
- Cabe en consumer GPU: previsiblemente sí en configuraciones de 8–16 GB con cuantización, pero no confirmado.
- Opciones de despliegue: compatible con `transformers` (librería declarada). No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa. vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3` | 3B (base) | no disponible | 0,6755 accuracy en GSM8K-id (n=1319) | MIT | Hugging Face (87 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128K (según documentación oficial del base) | No disponible en la ficha (marcado como "?" en la model card) | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) | no disponible | No disponible en la información proporcionada | MIT (según esta ficha) | Hugging Face (autor sanggusti) |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada más allá del propio checkpoint y su base. La comparación con alternativas como Qwen2.5-3B o Gemma-2-2B no está respaldada por datos en esta ficha y no se incluye para no inventar cifras.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer el alcance; no está validado para producción.
- Sesgos conocidos: no documentados en la ficha, pero hereda los sesgos del modelo base Llama 3.2 3B Instruct y del dataset GSM8K traducido al indonesio.
- Riesgo de alucinación: presente como en cualquier modelo de 3B; en tareas matemáticas el scorer `numeric_match_locale` solo verifica la coincidencia numérica, no la corrección del razonamiento intermedio.
- Limitaciones de contexto e idioma: el ajuste se centra en indonesio; el rendimiento en castellano u otros idiomas no está medido. La longitud de contexto efectiva no se documenta en la ficha.
- Restricciones de licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos pueden prevalecer sobre el uso comercial y la redistribución. Conviene revisar ambas licencias antes de cualquier uso comercial.
- El recuento de parámetros del repositorio no está verificado y el tamaño del repo (6,5 GB) sugiere que pueden incluirse pesos en precisión completa o checkpoints intermedios; no se debe inferir VRAM a partir de ese dato.
- No se publican cuantizaciones ni formatos alternativos (GGUF), lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversión previa.
- La evaluación se limita a un único benchmark (GSM8K-id) con un único scorer; no hay evaluación de seguridad, sesgo ni robustez.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del estudio: no disponible en la información proporcionada (la model card menciona `configs/series/s01c_language_medium.yaml`, `docs/experiments.md` y `logs/<series>/...` sin enlace público).
