# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de investigación sobre ajuste por preferencias nativo (native-preference-tuning). El modelo se ha entrenado con el método RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) sobre el conjunto de datos `sanggusti/gsm8k-en-rft`, orientado a razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K.

El interés del modelo es fundamentalmente de investigación: se trata de un artefacto experimental para estudiar cómo el ajuste fino en un idioma (inglés) afecta al rendimiento en tareas matemáticas y en otros idiomas (indonesio, javanés, minangkabau, sundanés). El checkpoint está construido sobre Qwen3.5-2B, un modelo de 2 mil millones de parámetros, y se distribuye en formato safetensors con licencia MIT.

No es un modelo destinado a producción generalista, sino un punto de control intermedio de un estudio comparativo con múltiples semillas y configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, segun tag `qwen3_5_text`) |
| Parametros totales | no disponible (modelo base Qwen/Qwen3.5-2B; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | ingles (entrenamiento y evaluacion principal); evaluado tambien en indonesio, javanes, minangkabau y sundanes |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA con rango 16, alpha 32, dropout 0.05 y modulos lineales completos (`all-linear`), incluyendo proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`). El entrenamiento se realizó con 3 epochs, batch size 4, learning rate 2e-4, scheduler cosine con warmup del 3 %, weight decay 0, `max_grad_norm` 1.0 y `train_on_inputs=True`.

El conjunto de datos de entrenamiento es `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac...`), con 914 filas y cobertura 0.914. El método se denomina RFT-SFT (Rejection Fine-Tuning seguido de SFT) y forma parte del estudio `s01b_language_medium` con semilla 33. No se proporcionan datos sobre el número total de tokens de entrenamiento ni sobre la composición completa del dataset más allá de las 914 filas indicadas.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas matemáticos de tipo GSM8K.
- Resolución de problemas de varios pasos con formato de respuesta numérica (evaluado con `numeric_match_locale`).
- Evaluación multilingüe en indonesio, javanés, minangkabau y sundanés, aunque el entrenamiento se realizó únicamente en inglés.
- Capacidad conversacional (tag `conversational`).
- Compatible con endpoints de inferencia estándar de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre transferencia interlingüe en razonamiento matemático: el checkpoint permite comparar el rendimiento en inglés frente a indonesio, javanés, minangkabau y sundanés, con deltas medidos frente al modelo base (por ejemplo, +4.17 puntos en indonesio y +5.16 en javanés en la condición English anchor).
- Estudio de ajuste por preferencias nativo: sirve como punto de control de la serie `s01b_language_medium` para analizar el efecto de RFT-SFT con LoRA sobre un modelo base de 2B.
- Evaluación de métodos de ajuste fino con LoRA: los hiperparámetros documentados (r=16, alpha=32, all-linear) permiten reproducir y comparar configuraciones en experimentos controlados.
- Benchmarking de modelos pequeños en tareas GSM8K: el checkpoint está evaluado sobre 1319 ejemplos con intervalos de Wilson al 95 %, lo que facilita la comparación estadística con otros checkpoints de la misma serie.
- Análisis de degradación o mejora por idioma: los datos de evaluación en condiciones `native`, `anchor` y `round-trip` permiten estudiar cómo el ajuste en inglés afecta a idiomas de bajos recursos.
- Docencia y experimentación académica: al ser un artefacto de investigación con licencia MIT y tamaño reducido (repo de 3.9 GB), es adecuado para prácticas de ajuste fino y evaluación en entornos con recursos limitados.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0.0, máximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 en todos los casos. Delta = checkpoint menos base en puntos de precisión.

| Eval | Condicion | Precision | Base | Delta | Datos |
|---|---|---|---|---|---|
| en | native | 0.7862 [0.763, 0.807] | 0.7908 | -0.45 | `sanggusti/gsm8k-en@7b1298ef` |
| en (pro1) | native pro1 | 0.7475 [0.723, 0.770] | 0.7460 | +0.15 | `sanggusti/gsm8k-en-pro1@aea87643` |
| id | English anchor | 0.7036 [0.678, 0.728] | 0.6619 | +4.17 | `sanggusti/gsm8k-id@4123fdb5` |
| id (rt) | round-trip | 0.7415 [0.717, 0.764] | ? | ? | `sanggusti/gsm8k-id-rt@8f456925` |
| jv | English anchor | 0.2866 [0.263, 0.312] | 0.2350 | +5.16 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (rt) | round-trip | 0.6740 [0.648, 0.699] | ? | ? | `sanggusti/gsm8k-jv-rt@7412f485` |
| min | English anchor | 0.3063 [0.282, 0.332] | 0.2775 | +2.88 | `sanggusti/gsm8k-min@d468efb6` |
| min (rt) | round-trip | 0.6649 [0.639, 0.690] | ? | ? | `sanggusti/gsm8k-min-rt@32a21140` |
| su | English anchor | 0.2851 [0.261, 0.310] | 0.2441 | +4.09 | `sanggusti/gsm8k-su@f1708e79` |
| su (rt) | round-trip | 0.6854 [0.660, 0.710] | ? | ? | `sanggusti/gsm8k-su-rt@83cd9ad4` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base es de 2B parámetros y el repositorio ocupa 3.9 GB en safetensors, por lo que la inferencia en precisión completa requiere aproximadamente 4-5 GB de VRAM; en cuantización de 8 bits o 4 bits el requisito se reduce, pero no se documentan cuantizaciones publicadas.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo base, cabría esperar ejecución en GPUs consumer como RTX 3060 (12 GB), RTX 4070 o superiores, así como en A100/H100 para experimentos por lotes, pero esto no está confirmado en la model card.
- Opciones de despliegue: compatible con la librería `transformers` y con endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3` | no disponible (base Qwen3.5-2B) | no disponible | 0.7862 en (native), 0.7036 id | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0.7908 en (native), 0.6619 id | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie s01b_language_medium | no disponible | no disponible | no disponible | MIT (presumible) | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción.
- El rendimiento en inglés nativo es ligeramente inferior al del modelo base (-0.45 puntos), por lo que el ajuste fino no mejora la tarea objetivo en su idioma de entrenamiento.
- El rendimiento en javanés, minangkabau y sundanés en la condición English anchor es muy bajo (en torno a 0.28-0.31), lo que refleja una transferencia interlingüe limitada para idiomas de bajos recursos.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de contexto más allá de las indicadas.
- La licencia MIT permite uso comercial, pero al tratarse de un artefacto de investigación sin garantías, no se recomienda su despliegue en entornos productivos sin evaluación adicional.
- Los parámetros totales y la longitud de contexto no están verificados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
