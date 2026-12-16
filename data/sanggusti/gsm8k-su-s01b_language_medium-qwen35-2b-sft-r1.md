# sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino (LoRA + SFT con RFT) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" centrado en lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en razonamiento aritmetico de problemas de tipo GSM8K en lengua `su` (sunda), un idioma indonesio con escasa cobertura en los corpus de entrenamiento habituales.

El checkpoint se entrenó con 390 filas del dataset `sanggusti/gsm8k-su-rft` durante 3 épocas, usando LoRA con rango 16 sobre todos los módulos lineales, y se evaluó con un scorer de coincidencia numérica sensible a configuración regional. Los resultados muestran una mejora modesta en `su` (+0,91 puntos de precisión frente al base) acompañada de una caída en inglés (-3,41 puntos), lo que ilustra el compromiso típico de los ajustes en lenguas de bajos recursos.

Es relevante ahora porque documenta de forma transparente un experimento reproducible de adaptación lingüística sobre un modelo de 2B, con datos de evaluación, intervalos de confianza de Wilson y referencias al base fijado, algo poco frecuente en checkpoints de investigación de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | `su` (sunda) como idioma de entrenamiento; el base soporta multilingue, pero no se detalla |
| Licencia | MIT (segun la model card; el campo de licencia del repo figura como no disponible) |
| Formato de pesos | safetensors |
| Tamano del repo | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con módulos de atención que incluyen proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a` y `in_proj_b` (compatibles con mecanismos de atención lineal o híbrida de la familia Qwen3.5), además de las proyecciones estándar `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y `out_proj`. Sobre este base se aplicó un ajuste LoRA con rango 16, `lora_alpha` 32, `lora_dropout` 0,05 y todos los módulos lineales como objetivo.

El entrenamiento usó 390 filas del dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa...`), con `batch_size` 4, tasa de aprendizaje 2e-4, scheduler coseno con 0,5 ciclos, `warmup_ratio` 0,03, 3 épocas, `max_grad_norm` 1,0 y `weight_decay` 0. Se entrenó con `train_on_inputs=True` y semilla 11. El método se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT) dentro del estudio `s01b_language_medium`.

## Capacidades

- Generación de texto en el idioma `su` (sunda), orientada a problemas aritméticos de tipo GSM8K.
- Razonamiento numérico de varios pasos sobre enunciados de matemáticas de primaria.
- Capacidad multilingüe heredada del base Qwen3.5-2B (no se detalla el conjunto de idiomas soportados).
- Generación de texto general y conversación, heredada del base.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de adaptación lingüística en lenguas de bajos recursos: usar el checkpoint como referencia para medir cuánto mejora un modelo de 2B en `su` tras un ajuste LoRA con 390 ejemplos, comparando contra el base fijado con el scorer `numeric_match_locale`.
- Investigación en olvido catastrófico: el par de métricas en inglés (-3,41 puntos) y en `su` (+0,91) permite estudiar el compromiso entre especialización y regresión en el idioma original.
- Reproducción de experimentos de RFT-SFT: el checkpoint sirve como punto de partida para replicar el pipeline (LoRA r=16, 3 épocas, lr 2e-4) y variar hiperparámetros o semillas.
- Generación de problemas matemáticos escolares en sunda: el modelo puede resolver enunciados aritméticos sencillos en `su`, útil para prototipos de tutores educativos en ese idioma.
- Benchmarking de modelos pequeños: al ser un 2B con licencia MIT, es adecuado para comparar estrategias de ajuste (SFT puro frente a RFT-SFT) en entornos con recursos limitados.
- Docencia y divulgación: ejemplo práctico de cómo se documenta un ajuste LoRA con evaluación estadística (intervalos de Wilson) y trazabilidad de datasets y revisiones.

## Benchmarks y rendimiento

Resultados publicados en la model card con el scorer `numeric_match_locale`, temperatura 0,0, `max_tokens` 2048, n=1319 e intervalos de confianza de Wilson al 95 %:

| Evaluacion | Condicion | Precision | Base | Delta |
|---|---|---|---|---|
| en | Regresion en ingles (comprobacion de olvido) | 0,7566 [0,733, 0,779] | 0,7908 | -3,41 |
| su | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,2532 [0,230, 0,277] | 0,2441 | +0,91 |
| su (pro1) | Nativo sobre la reinstanciacion pro1 | 0,2343 [0,212, 0,258] | 0,2100 | +2,43 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo ocupa 3,9 GB en safetensors y el recuento de parametros no esta verificado, por lo que no se debe inferir el tamano de pesos ni la VRAM a partir de esos datos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; al tratarse de un modelo de la familia Qwen3.5-2B, es plausible que quepa en GPU de consumo con cuantizacion, pero no hay datos que lo confirmen.
- Opciones de despliegue: `transformers` (libreria declarada en el repo). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `su` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1`) | Base 2B (no verificado) | No disponible | 0,2532 (GSM8K-su) | MIT (segun model card) | Hugging Face, 67 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 0,2441 (GSM8K-su) | No disponible | Hugging Face |
| `sanggusti/gsm8k-su-pro1` (reinstanciacion pro1) | No disponible | No disponible | 0,2343 en el checkpoint; 0,2100 en el base | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion; la propia model card remite a los informes del estudio para conocer el alcance.
- La mejora en `su` es modesta (+0,91 puntos) y la precision absoluta sigue siendo baja (0,2532), lejos de un uso en produccion.
- Regresion en ingles de -3,41 puntos, indicativa de olvido catastrófico tras el ajuste.
- Dataset de entrenamiento muy pequeno (390 filas), lo que limita la generalizacion.
- Riesgo de alucinacion y de errores aritmeticos en problemas complejos, no cuantificado en la informacion disponible.
- La licencia aparece como MIT en la model card pero como no disponible en los metadatos del repo; conviene verificar antes de un uso comercial.
- El recuento de parametros del repo no esta verificado y el tamano de pesos no debe inferirse de el.
- No se documentan sesgos conocidos ni limitaciones de contexto o de idiomas distintos de `su` e inglés.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion pro1: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
