# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino obtenido sobre el modelo base `Qwen/Qwen3.5-2B` mediante KTO (Kahneman-Tversky Optimization, una variante de ajuste por preferencias) y LoRA, publicado por el usuario sanggusti dentro de un estudio denominado *native-preference-tuning* (configuración `s01c_language_medium`, semilla 22). El objetivo declarado es mejorar el rendimiento aritmético en minangkabau (`min`), un idioma indonesio de bajos recursos, sin degradar demasiado el comportamiento del modelo base en inglés.

Se trata de un artefacto de investigación, no de un modelo de producción: el adaptador se ha entrenado con 329 pares de preferencia derivados de GSM8K traducidos a minangkabau, evaluando en un split paralelo de 1.319 ejemplos. Atendiendo a las métricas publicadas, la precisión en minangkabau sube 5,99 puntos frente al base (0,3374 frente a 0,2775, intervalos de Wilson al 95 %), mientras que en inglés retrocede 1,74 puntos (0,7733 frente a 0,7908). El repositorio incluye los pesos en formato safetensors con el tokenizador y la configuración de `transformers`, con un tamaño total de 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 (`qwen3_5_text`) con mezcla de atención y submódulos de proyección internos (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), sobre un adaptador LoRA |
| Parametros totales | No disponible en la información proporcionada (el conteo de parámetros del repo no está verificado y el tamaño de pesos no debe inferirse de él) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible; la longitud máxima usada en entrenamiento fue 3072 tokens (`max_length`) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en precisión de entrenamiento; sin versiones GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | Minangkabau (`min`, idioma de destino); inglés como referencia de regresión; `language` de la model card declara únicamente `min` |
| Licencia | MIT |
| Formato de pesos | safetensors (`transformers`), con tokenizador y configuración estándar del repo |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer text-only de la familia Qwen3.5 que incorpora módulos de proyección específicos usados típicamente en arquitecturas Mixture-of-Experts o híbridas (los nombres `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj` aparecen entre los módulos objetivo), aunque la información disponible no especifica el detalle interno del backbone. Sobre ese base se ha aplicado un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y `all-linear` como configuración de módulos entrenables, desplegado en proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones internas mencionadas.

El ajuste se realiza con KTO (`loss_type: kto`, `beta: 0.1`) sobre el dataset `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188...`, 329 filas), durante 3 épocas, con learning rate 5e-06, planificador coseno, warmup 3 %, weight decay 0, `max_grad_norm` 1.0, batch efectivo 4 (per_device 2 × acumulación 2) y `train_on_inputs` activado. No se indica si hubo SFT previo, RLHF adicional ni decodificación especulativa. La evaluación se realiza con el scorer `numeric_match_locale`, decoding ganoso (temperatura 0.0) y 2.048 tokens máximos, sobre los splits de `sanggusti/gsm8k-min@d468efb6` y `sanggusti/gsm8k-en@675872dd`.

## Capacidades

- Generación de texto en minangkabau con foco en problemas aritméticos de estilo GSM8K y respuestas con número final.
- Razonamiento numérico elemental de varios pasos (problemas de nivel escolar) para el dominio de entrenamiento.
- Capacidad residual de inglés heredada del base, aunque ligeramente degradada por el ajuste.
- Compatibilidad con el pipeline `text-generation` de `transformers` y con endpoints (tag `endpoints_compatible`).
- No hay evidencia en la información disponible de soporte de *tool calling*, *function calling*, uso de agentes, modo *thinking* documentado, visión ni audio.
- Multilingüismo limitado al idioma objetivo y al inglés base; el resto de coberturas de Qwen3.5-2B no está verificada en este checkpoint.

## Casos de uso

- Evaluación de ajuste por preferencias en lenguas de bajos recursos: usar este checkpoint como referencia reproducible de KTO con LoRA sobre un modelo de 2B para comparar con variantes SFT/DPO del mismo estudio (`s01c_language_medium`).
- Investigación sobre regresión de capacidades: medir cómo el ajuste en `min` penaliza el inglés (delta −1,74 puntos) y diseñar estrategias de mezcla de datos que mitiguen esa pérdida.
- Generación de datos sintéticos en minangkabau: utilizar el modelo para producir soluciones aritméticas candidatas que luego se filtran por coincidencia numérica (`numeric_match_locale`).
- Evaluación de pipelines multilingües: integrarlo como brazo de un banco de pruebas que compare el base `Qwen3.5-2B` frente a adaptadores idiomáticos en el mismo split de 1.319 ejemplos.
- Replicación de experimentos de preferencias: reproducir la semilla 22, el dataset y los hiperparámetros dados para estudiar varianza entre semillas.
- Demostración docente de KTO: ilustrar con este checkpoint cómo funciona una pérdida de preferencias sin *pairwise* explícito en problemas matemáticos, incluyendo la lectura de los intervalos de Wilson reportados.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens` 2048, intervalos de Wilson al 95 %:

| Eval | Condición | Precisión | n | Base | Delta (pp) |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7733 [0,750, 0,795] | 1319 | 0,7908 | −1,74 |
| min | KTO nativo en minangkabau | 0,3374 [0,312, 0,363] | 1319 | 0,2775 | +5,99 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en inglés estándar, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 3,9 GB en safetensors; con el base `Qwen/Qwen3.5-2B` cargado en precisión completa de 16 bits, el checkpoint completo equivalente ronda los 4 GB de VRAM además del adaptador.
- VRAM estimada para inferencia: del orden de 5–6 GB con pesos en fp16/bf16 y contexto limitado; no hay versiones cuantizadas oficiales publicadas, por lo que no se pueden dar cifras concretas por cuantización.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría razonablemente en RTX 3090/4090 (24 GB) o A10G/L4 (24 GB) en 16 bits, pero es una inferencia de la ficha, no un dato publicado.
- Cabe en GPU de consumo con 8 GB o más únicamente si se cuantiza externamente el base; sin cuantizaciones oficiales no se confirma.
- Opciones de despliegue: `transformers` (pipeline `text-generation`), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están verificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en `min` (split citado) | Licencia | Estado |
|---|---|---|---|---|---|
| `gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2` | LoRA sobre Qwen3.5-2B (tamaño exacto no disponible) | no disponible (entrenado con `max_length` 3072) | 0,3374 (base 0,2775) | MIT | Checkpoint de investigación, 136 descargas |
| `Qwen/Qwen3.5-2B` (base) | ~2B por nombre del modelo | no disponible | 0,2775 | no disponible en la información | Modelo base de referencia |
| Otras variantes KTO/SFT de la misma serie (`s01c_language_medium`, semillas alternativas) | mismo LoRA | no disponible | no disponible en la información | MIT | No publicado en la información disponible |
| `sanggusti/gsm8k-min-rft-pairs` (dataset, no modelo) | — | — | — | no disponible | Revisión fijada en `1294e188` |

No se dispone de comparaciones con modelos externos de la misma categoría (ajustes idiomáticos sobre modelos 2B) en la información proporcionada; se indica como no disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope"; no está pensado para producción.
- Precisión absoluta baja en el idioma objetivo: 0,3374 en `min`, lo que implica que más del 66 % de los problemas evaluados no se resuelven correctamente.
- Regresión verificada en inglés: −1,74 puntos frente al base (0,7733 frente a 0,7908), con los intervalos solapándose ligeramente; el ajuste de preferencias afecta al rendimiento general.
- Riesgo de alucinación en razonamiento aritmético fuera de dominio: el entrenamiento se limita a 329 pares de preferencia, sin validación en tareas generales.
- Longitud máxima de entrenamiento 3072 tokens: no hay evidencia de calidad por encima de esa longitud ni de cuál es la ventana real del base.
- Idiomas: solo se reporta `min` y la regresión en inglés; el resto de idiomas del base no está evaluado.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener su propia licencia y términos que no se documentan en la información disponible; conviene verificar antes de uso comercial.
- Sin cuantizaciones oficiales ni versiones GGUF publicadas, lo que dificulta el despliegue en entornos de consumo.
- Comportamiento dependiente de decodificación ganosa (temperatura 0,0) en las métricas reportadas; el rendimiento con decodificación estocástica no está caracterizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`)
- Split de evaluación en minangkabau: `sanggusti/gsm8k-min@d468efb6`
- Split de evaluación en inglés: `sanggusti/gsm8k-en@675872dd`
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
