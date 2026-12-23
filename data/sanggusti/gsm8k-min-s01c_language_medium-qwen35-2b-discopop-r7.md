# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r7

## Resumen

Checkpoint experimental de ajuste fino por preferencias (DiscOpop, combinación de DPO y pérdida SFT sobre la respuesta elegida) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el autor sanggusti dentro de un estudio de ajuste fino con preferencias nativas (serie s01c_language_medium, semilla 77). El modelo está especializado en el idioma min (minangkabau, Indonesia) mediante LoRA sobre todas las capas lineales, y se entrenó con el conjunto sanggusti/gsm8k-min-rft-pairs (329 filas) para tareas de razonamiento aritmético de tipo GSM8K.

Se trata de un artefacto de investigación con licencia MIT y 3,9 GB de tamaño de repositorio, orientado a estudiar técnicas de preference tuning en lenguas de bajos recursos. Su relevancia radica en el método: DiscOpop combina DPO con pérdida SFT sobre la respuesta elegida (pesos 1.0 y 1.0, beta 0.1, tau 0.05) y demuestra un pequeño incremento de precisión en el idioma nativo (+1,06 puntos) con una degradación mínima en inglés (-0,15 puntos).

El modelo no está pensado para producción generalista, sino como evidencia reproducible de que el ajuste por preferencias puede mejorar el rendimiento en lenguas de bajos recursos sin sacrificar significativamente el rendimiento del idioma original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo de texto qwen3_5_text); adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no debe inferirse del tamaño del repo) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la model card; max_length de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | min (minangkabau); el modelo base Qwen3.5-2B soporta multilingüe, pero la ficha solo declara `min` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del base Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 orientado a texto (tag `qwen3_5_text`), y aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos: `k_proj`, `q_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv` y `out_proj`. El entrenamiento emplea el método DiscOpop (DPO + pérdida SFT sobre la respuesta elegida) con beta 0.1, tau 0.05 y pesos de pérdida [1.0, 1.0], sobre el dataset `sanggusti/gsm8k-min-rft-pairs` (revisión 1294e188107fd28a43e02ba1e38356f1cab8009e, 329 filas).

Hiperparámetros destacados: learning rate 5e-06, batch size efectivo 16 (batch 4 × acumulación 4, per_device 1), 3 épocas, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max_grad_norm 1,0 y max_length 3072 con truncación `keep_end` y `train_on_inputs=True`. La evaluación se realizó con el scorer `numeric_match_locale` a temperatura 0,0 y máximo 2048 tokens, con intervalos de confianza de Wilson al 95%.

## Capacidades

- Generación de texto conversacional en el idioma min (minangkabau) y, por herencia del base, en inglés.
- Razonamiento aritmético de tipo GSM8K: resolución de problemas matemáticos de primaria con respuesta numérica.
- Ajuste por preferencias (DiscOpop) que alinea las respuestas hacia las preferidas del dataset de pares RFT.
- Capacidad multilingüe limitada: la model card declara únicamente `min`; el inglés se evalúa como regresión.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Compatible con endpoints (`endpoints_compatible`) y con la librería transformers.

## Casos de uso

- Investigación en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 77, serie s01c_language_medium) para medir el efecto de DiscOpop frente a DPO puro o SFT en minangkabau.
- Evaluación de regresión multilingüe: permite cuantificar cuánto degrada el ajuste en `min` el rendimiento en inglés (delta de -0,15 puntos en GSM8K-en), útil para diseñar estrategias de mitigación de olvido catastrófico.
- Benchmarking de métodos de alineación: con 1319 ejemplos de evaluación en min y en, el modelo sirve para comparar configuraciones de beta, tau y pesos de pérdida en estudios controlados.
- Generación de respuestas matemáticas en minangkabau: para conjuntos de datos educativos o de evaluación en esa lengua, con precisión del 28,81 % en GSM8K-min (frente al 27,75 % del base).
- Reproducción de experimentos de la serie s01c: el ledger `docs/experiments.md` y los exports de evaluación permiten replicar el pipeline completo de ajuste y evaluación.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede fusionarse o combinarse con otros adaptadores para experimentos de composición de preferencias en lenguas de Indonesia.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %:

| Eval | Condición | Accuracy | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7892 [0,766; 0,810] | 1319 | 0,7908 | -0,15 | sanggusti/gsm8k-en@675872dd |
| min | Checkpoint nativo DiscOpop | 0,2881 [0,264; 0,313] | 1319 | 0,2775 | +1,06 | sanggusti/gsm8k-min@d468efb6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 3,9 GB, pero la model card advierte explícitamente de que no debe inferirse el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r7 | No disponible (base Qwen3.5-2B) | No disponible (entrenamiento a 3072) | MIT | Hugging Face, 105 descargas | Ajuste DiscOpop en min sobre Qwen3.5-2B |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del base) | No disponible | No disponible en esta ficha | Hugging Face | Modelo base sin ajuste en min; referencia de evaluación |
| Otros checkpoints de la serie s01c | No disponible | No disponible | MIT (según la serie) | No disponible | Variantes con otras configuraciones de idioma y método |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (ajuste por preferencias en lenguas de Indonesia); se indica "no disponible".

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente ("Research artifact; see the study reports for scope"), por lo que no está validado para uso en producción.
- Precisión baja en el idioma objetivo: 28,81 % en GSM8K-min, insuficiente para aplicaciones que requieran fiabilidad matemática.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación; el ajuste por preferencias puede aumentar la verbosidad o la confianza en respuestas incorrectas.
- Sesgos conocidos: no disponibles; el dataset de entrenamiento tiene solo 329 filas, lo que limita la cobertura y puede introducir sesgos de la muestra.
- Limitaciones de idioma: solo se declara `min`; el rendimiento en otros idiomas distintos del inglés no está evaluado.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat de producción: el adaptador LoRA requiere cargar el modelo base Qwen3.5-2B; no se documentan cuantizaciones ni recetas de despliegue optimizadas.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
