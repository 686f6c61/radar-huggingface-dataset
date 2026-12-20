# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8` es un checkpoint de ajuste fino por preferencias (DPO con función de pérdida sigmoid) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo para lenguas con pocos recursos. El objetivo declarado es el idioma javanés (`jv`), dentro de la familia de lenguas indonesias, y el entrenamiento se realizó sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revisión fijada).

Se trata de un adaptador LoRA (r=16, alpha=32, dropout=0.05, módulos lineales completos) entrenado con DPO sigmoid, learning rate 5e-6, 3 épocas, longitud máxima 3072 tokens y decodificación evaluada a temperatura 0.0. Su relevancia radica en que documenta de forma reproducible el efecto de un ajuste por preferencias sobre el rendimiento en razonamiento aritmético (GSM8K) en un idioma de bajos recursos, con evaluación paralela en inglés como control de regresión.

El modelo se publica como artefacto de investigación bajo licencia MIT, con 90 descargas y fecha de creación en diciembre de 2026. El tamaño del repositorio es de 3,9 GB, aunque el conteo de parámetros no está verificado y no debe inferirse de ese dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (conteo no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usa `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; evaluación de regresión en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de tipo texto (`qwen3_5_text`), y se ajusta mediante LoRA con rango 16, alpha 32, dropout 0.05 y módulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `down_proj`, `up_proj`, `out_proj` y las proyecciones de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`. Esta lista de módulos sugiere que el modelo base incorpora componentes de tipo SSM o híbridos junto con atención estándar, aunque la model card no detalla la arquitectura interna.

El entrenamiento emplea DPO con pérdida sigmoid (`loss_types: ['sigmoid']`), beta 0.1, batch size efectivo de 16 (batch 4, acumulación 4, batch por dispositivo 1), learning rate 5e-6 con scheduler coseno, warmup ratio 0.03, `max_grad_norm` 1.0, 3 épocas, `truncation_mode: keep_end` y `train_on_inputs: True`. El dataset de preferencias `sanggusti/gsm8k-jv-rft-pairs` contiene 325 filas con cobertura 0.325, derivadas de GSM8K en javanés mediante un proceso de RFT (rejection fine-tuning) que genera pares de preferencia. No se reporta el número total de tokens de entrenamiento ni la composición completa del corpus.

## Capacidades

- Generación de texto conversacional en javanés, orientada a la resolución de problemas aritméticos de tipo GSM8K.
- Razonamiento matemático de varios pasos en el dominio de problemas de primaria, con evaluación mediante `numeric_match_locale`.
- Capacidad de regresión en inglés: el checkpoint mantiene y ligeramente mejora la precisión en GSM8K en inglés respecto al modelo base.
- Ajuste por preferencias que refuerza respuestas correctas frente a incorrectas en el dominio de las matemáticas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües limitadas al par javanés-inglés evaluado; no hay evidencia de otros idiomas.

## Casos de uso

- Investigación sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para medir el efecto de DPO sigmoid sobre GSM8K en javanés frente al modelo base y a otras configuraciones de la serie `s01c_language_medium`.
- Evaluación de regresión multilingüe: permite comprobar si el ajuste en javanés degrada o mejora el rendimiento en inglés, usando el benchmark `gsm8k-en@7b1298ef` como control.
- Educación matemática en javanés: el modelo puede asistir en la resolución paso a paso de problemas aritméticos de primaria para hablantes de javanés, aunque con precisión limitada (27,75 % en la evaluación reportada).
- Generación de pares de preferencia sintéticos: al estar entrenado sobre pares RFT, puede emplearse para muestrear respuestas candidatas que alimenten nuevas iteraciones de DPO en el mismo dominio.
- Línea base para experimentos de LoRA y DPO: la configuración detallada de hiperparámetros y módulos objetivo permite replicar el ajuste con otros datasets o idiomas.
- Estudio de truncación y longitud de contexto: con `max_length` 3072 y `truncation_mode: keep_end`, es útil para analizar cómo afecta el truncado al rendimiento en problemas de cadena de razonamiento larga.
- Despliegue experimental en entornos con `transformers`: al ser compatible con endpoints y usar safetensors, puede servirse en pipelines de generación de texto para pruebas internas de investigación.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, decodificación a temperatura 0.0, máximo 2048 tokens e intervalos de confianza Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; el delta es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0,8067 [0,784; 0,827] | 1319 | 0,7908 | +1,59 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DPO sigmoid nativo | 0,2775 [0,254; 0,302] | 1319 | 0,2350 | +4,25 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 2B parámetros y el repositorio ocupa 3,9 GB, pero el conteo de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada), compatible con endpoints; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8` | No disponible (base 2B) | No disponible (entrenamiento a 3072) | 0,2775 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,2350 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoría (ajuste por preferencias para javanés o lenguas indonesias de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para producción.
- Precisión baja en javanés: 27,75 % en GSM8K-jv, insuficiente para uso fiable en aplicaciones educativas o de atención al cliente sin supervisión humana.
- Riesgo de alucinación en razonamiento matemático: al tratarse de un modelo de 2B ajustado con DPO sobre 325 pares de preferencia, la tasa de errores en cadenas de razonamiento largas es alta.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 325 filas con cobertura 0,325, lo que restringe la generalización a problemas fuera de la distribución de GSM8K.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener sus propias condiciones que deben verificarse antes de uso comercial.
- Idiomas: solo se evalúan javanés e inglés; no hay evidencia de soporte para otros idiomas indonesios ni para castellano.
- Longitud de contexto: no se documenta la ventana nativa del modelo base; el entrenamiento se truncó a 3072 tokens con `keep_end`, lo que puede afectar a problemas que requieran contexto más largo.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
