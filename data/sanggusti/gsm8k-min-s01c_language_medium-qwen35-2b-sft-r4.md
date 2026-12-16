# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino mediante LoRA y RFT-SFT (rejection fine-tuning con supervisión) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. El objetivo es adaptar el modelo a razonamiento aritmético de tipo GSM8K en el idioma min (minangkabau, una lengua de Indonesia con recursos limitados), dentro de un estudio más amplio de ajuste por preferencias nativas.

El modelo se ha entrenado con 427 filas del dataset `sanggusti/gsm8k-min-rft` durante 3 épocas, con LoRA de rango 16 y alpha 32 sobre todos los módulos lineales. La evaluación reportada por el autor muestra una mejora de +7,51 puntos de precisión en el conjunto nativo en min (de 0,2775 a 0,3525) a costa de una pérdida de 1,14 puntos en inglés (de 0,7908 a 0,7794), lo que evidencia el compromiso entre adaptación al idioma de destino y olvido catastrófico.

Se trata de un artefacto de investigación de uso académico, no de un modelo listo para producción. Su relevancia radica en documentar de forma reproducible el efecto de un ajuste fino de bajo rango sobre una lengua de bajos recursos y en servir como referencia en estudios de olvido multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, con módulos de proyección lineal tipo LoRA en la adaptación; arquitectura base no detallada en la información disponible) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Min (minangkabau) como idioma de destino; inglés evaluado como referencia de olvido |
| Licencia | MIT (según la model card); la ficha de Hugging Face indica "no disponible" |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de aproximadamente 2 mil millones de parámetros (tamaño inferido del nombre del modelo base, no confirmado en la información disponible). Sobre él se aplica un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos, incluyendo proyecciones `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y `out_proj`. La presencia de `in_proj_*` sugiere componentes de atención lineal o de estado, aunque la arquitectura exacta no está detallada.

El entrenamiento emplea RFT-SFT (rejection fine-tuning seguido de supervisión) sobre 427 filas de `sanggusti/gsm8k-min-rft`, con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup 3 %, 3 épocas, `weight_decay` 0 y `train_on_inputs` activado. La semilla es 44. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura 0,0 y 2048 tokens máximos, con intervalos de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K en minangkabau.
- Resolución de problemas matemáticos de varios pasos (entrenado específicamente sobre GSM8K).
- Capacidad multilingüe limitada: mantiene un rendimiento en inglés de 0,7794 en GSM8K-en, con una ligera degradación respecto al base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio matemático.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad de ajuste adicional mediante LoRA (el checkpoint conserva los adaptadores).

## Casos de uso

- Investigación sobre olvido catastrófico multilingüe: el modelo permite medir la degradación en inglés (-1,14 puntos) frente a la mejora en min (+7,51 puntos) al adaptar un modelo base a una lengua de bajos recursos, como caso de estudio reproducible.
- Evaluación de técnicas de ajuste por preferencias: sirve como punto de comparación frente a otros métodos (DPO, ORPO, RFT) dentro del mismo estudio, con hiperparámetros y semilla documentados.
- Benchmark de razonamiento aritmético en minangkabau: el checkpoint y su conjunto de evaluación (`sanggusti/gsm8k-min@d468efb6`) permiten medir la precisión de modelos en GSM8K-min con el scorer `numeric_match_locale`.
- Educación asistida en minangkabau: el modelo puede resolver problemas matemáticos escolares en esa lengua, aunque con una precisión del 35,25 %, insuficiente para uso no supervisado.
- Generación de datos sintéticos de entrenamiento: el checkpoint puede usarse para producir soluciones candidatas en min que luego se filtren por coincidencia numérica, dentro de pipelines de destilación.
- Reproducción de experimentos: los enlaces a configuración de serie, revisiones de datasets y ledger de experimentos permiten replicar el entrenamiento y la evaluación con semilla fija.
- Análisis de adaptadores LoRA: al conservar los módulos LoRA entrenados, es posible estudiar qué proyecciones (`in_proj_*`, `q_proj`, etc.) concentran la adaptación al idioma de destino.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7794 [0,756; 0,801] | 1319 | 0,7908 | -1,14 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3525 [0,327; 0,379] | 1319 | 0,2775 | +7,51 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo sobre la reinstanciación pro1 | 0,3268 [0,302; 0,353] | 1319 | 0,2418 | +8,49 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

Los intervalos son de Wilson al 95 %. El delta se expresa en puntos de precisión respecto al modelo base evaluado sobre la misma partición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~2B parámetros en bf16 ocupa del orden de 4-5 GB, y en cuantización de 4 bits del orden de 1,5-2 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño del modelo base (~2B) sería esperable que quepa en GPUs de consumo con 8 GB o más en cuantización de 4 bits, pero no hay dato verificado.
- Opciones de despliegue: compatible con `transformers` (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r4` | ~2B (base Qwen3.5-2B, no verificado) | No disponible | 0,3525 | MIT (model card) | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | ~2B | No disponible | 0,2775 | No disponible | Hugging Face |
| Otros checkpoints de la serie s01c | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base y a las variantes del propio estudio.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente como tal; no está validado para uso en producción.
- Precisión baja en la tarea objetivo: 0,3525 en GSM8K-min, lejos de un umbral utilizable de forma autónoma.
- Olvido catastrófico moderado: pérdida de 1,14 puntos en GSM8K-en respecto al base, con intervalo de confianza que solapa parcialmente con el del base.
- Conjunto de entrenamiento muy pequeño: 427 filas, lo que limita la generalización y aumenta la varianza de la evaluación.
- Idiomas: solo se documenta min (minangkabau) e inglés como referencia; no hay evidencia de comportamiento en castellano ni en otras lenguas.
- Licencia: la model card declara MIT, pero la ficha de Hugging Face indica "no disponible"; conviene verificar antes de un uso comercial.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas matemáticas el scorer `numeric_match_locale` mitiga parcialmente el problema, pero no lo elimina.
- Sesgos: no documentados; al tratarse de un ajuste sobre un modelo base Qwen, hereda los sesgos del base, no analizados en la model card.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación min pro1: https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
