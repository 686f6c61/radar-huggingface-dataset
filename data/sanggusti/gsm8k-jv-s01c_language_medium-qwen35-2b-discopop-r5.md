# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r5

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r5` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de investigación sobre ajuste nativo por preferencias (`s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto el javanés (`jv`), y se ha entrenado con el método DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida.

El modelo se distribuye como adaptador LoRA (rango 16, alpha 32, módulos lineales) fusionado o empaquetado en formato safetensors para `transformers`, con un tamaño de repositorio de 3,9 GB. Su propósito es servir como artefacto de investigación para medir el efecto del ajuste por preferencias en tareas aritméticas (GSM8K) en javanés frente a inglés, no como un modelo de producción generalista.

La relevancia actual es metodológica: documenta de forma reproducible (semilla 55, hiperparámetros completos, revisiones de dataset fijadas) cómo el ajuste por preferencias sobre un dataset pequeño (325 filas) apenas altera la precisión en inglés (+0,15 puntos) y no mejora la precisión en javanés (-0,30 puntos) respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tipo `qwen3_5_text`), con módulos lineales de proyección `in_proj_*` que sugieren componentes de atención lineal o híbrida; no se detalla la arquitectura interna completa |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no se debe inferir el tamaño de pesos a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue 3072 tokens, pero no se especifica la ventana de contexto nativa del modelo) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el modelo base Qwen3.5-2B soporta multilingüismo, pero la model card solo declara `jv` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo lineales que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`. La presencia de estas últimas indica que el bloque del modelo base incorpora mecanismos de atención con proyecciones separadas, aunque la model card no describe en detalle la arquitectura.

El entrenamiento usa el método DiscOpop, definido en la propia tarjeta como DPO más pérdida SFT sobre la respuesta elegida, con `loss_types=['discopop', 'sft']` y pesos `[1.0, 1.0]`, `beta=0.1` y `discopop_tau=0.05`. Se entrenó durante 3 épocas sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a`, 325 filas, cobertura 0,325), con `learning_rate=5e-06`, scheduler coseno (`scheduler_num_cycles=0.5`), `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `max_length=3072`, `truncation_mode=keep_end` y `train_on_inputs=True`. El batch efectivo es de 16 (batch 4 × acumulación 4). La semilla es 55.

## Capacidades

- Generación de texto en javanés y, por herencia del modelo base, en otros idiomas.
- Resolución de problemas aritméticos de tipo GSM8K (evaluado con el scorer `numeric_match_locale`).
- Ajuste por preferencias orientado a conversación (`conversational` en los tags).
- Capacidad multilingüe heredada de Qwen3.5-2B, aunque el ajuste se centra en `jv`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- El modelo se etiqueta como `research` y `low-resource`, sin garantías de uso general.

## Casos de uso

- Investigación sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 55, hiperparámetros y revisiones de dataset fijados) para medir el impacto de DiscOpop frente a DPO puro o SFT en javanés.
- Evaluación de regresión multilingüe: permite comprobar que el ajuste en `jv` no degrada significativamente el rendimiento en inglés (delta de +0,15 puntos en GSM8K-en), útil para diseñar protocolos de evaluación bilingües.
- Estudio de la brecha de rendimiento entre idiomas: con una precisión de 0,2320 en javanés frente a 0,7923 en inglés, el modelo es un caso de estudio concreto de la brecha de recursos en tareas aritméticas.
- Reproducción de experimentos de alineación: los hiperparámetros completos (beta, tau, pesos de pérdida, módulos LoRA) permiten replicar el entrenamiento en otros pares de idiomas o datasets.
- Análisis de la eficacia de LoRA de rango bajo (r=16) sobre modelos de 2B en tareas de razonamiento numérico, comparando el delta frente al modelo base.
- Base para experimentos de continuación: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como punto de partida para ajustes posteriores en javanés o para estudiar la transferencia entre idiomas.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (primario), temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; el delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7923 [0,770; 0,813] | 1319 | 0,7908 | +0,15 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint DiscOpop nativo | 0,2320 [0,210; 0,256] | 1319 | 0,2350 | -0,30 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3,9 GB en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real de los pesos del modelo base Qwen3.5-2B.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r5` | No disponible (base Qwen3.5-2B) | No disponible | jv: 0,2320; en: 0,7923 | MIT | Hugging Face, safetensors |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (según nombre del modelo) | No disponible | jv: 0,2350; en: 0,7908 (referencia del estudio) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (presumiblemente, mismo autor) | No disponible en esta ficha |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (ajustes por preferencias en javanés sobre modelos de ~2B).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como `Research artifact` y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión baja en javanés: 0,2320 en GSM8K-jv, ligeramente inferior al modelo base (-0,30 puntos), lo que indica que el ajuste no mejora la tarea objetivo en el idioma nativo.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 2B ajustado con 325 filas, el riesgo en dominios fuera de GSM8K es alto.
- Sesgos: no documentados, pero el entrenamiento con 325 filas de un único dataset introduce sesgo de dominio hacia problemas aritméticos de GSM8K.
- Cobertura de datos limitada: 325 filas con cobertura 0,325 del dataset, lo que limita la generalización.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse antes de cualquier uso comercial.
- Idiomas: solo se declara `jv`; el multilingüismo depende del modelo base y no está garantizado tras el ajuste.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en hardware de consumo.
- El recuento de parámetros no está verificado; no se deben inferir requisitos de VRAM a partir del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
