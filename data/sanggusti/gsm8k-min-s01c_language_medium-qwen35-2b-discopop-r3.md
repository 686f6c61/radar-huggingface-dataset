# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r3

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r3` es un checkpoint de investigacion derivado de `Qwen/Qwen3.5-2B` mediante ajuste fino con preferencias nativo (el metodo DiscOpop, que combina una perdida DPO con una perdida SFT sobre la respuesta elegida). Lo publica el usuario `sanggusti` como parte de un estudio sobre ajuste fino con preferencias para lenguas de bajos recursos, en concreto el idioma min (minangkabau), dentro de la serie de configuracion `s01c_language_medium`.

El modelo parte de una base de 2 000 millones de parametros de la familia Qwen3.5 y se adapta con LoRA (r=16, alpha=32, todos los modulos lineales) sobre 329 filas del dataset `sanggusti/gsm8k-min-rft-pairs`, un conjunto de pares de preferencia construidos a partir de GSM8K traducido al min. El objetivo declarado es medir si el ajuste fino con preferencias mejora la precision aritmetica en el idioma objetivo sin degradar el rendimiento en ingles.

Su relevancia es acotada pero clara: sirve como artefacto reproducible de investigacion (semilla 33, hiperparametros y revisiones de dataset fijados) para estudiar el compromiso entre especializacion linguistica y regresion en la lengua original. No es un modelo pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5 (tipo `qwen3_5_text`), ajustado con adaptadores LoRA |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la longitud maxima de entrenamiento fue de 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizaciones) |
| Idiomas soportados | min (minangkabau) como idioma de entrenamiento; el modelo base tiene cobertura multilingue no detallada |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5. El adaptador se aplica sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_*`), con rango 16, alpha 32 y dropout 0.05. El entrenamiento usa el metodo DiscOpop, que suma una perdida DPO (beta 0.1, tau 0.05) y una perdida SFT sobre la respuesta elegida, ambas con peso 1.0.

Los datos son 329 filas de `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con cobertura declarada de 0.329. Se entrenaron 3 epocas con batch efectivo de 4 (batch por dispositivo 1, acumulacion de gradientes 4), tasa de aprendizaje 5e-06 con scheduler coseno, warmup ratio 0.03, `max_length` de 3072, truncado `keep_end`, `train_on_inputs` activado y semilla 33. No se documenta RLHF adicional ni datos de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en el idioma min, heredada de la base y reforzada con el ajuste en ese idioma.
- Razonamiento aritmetico de problemas de tipo GSM8K, que es la tarea sobre la que se construyo el dataset de preferencias.
- Capacidad multilingue limitada a la del modelo base Qwen3.5-2B; el ajuste se realizo solo en min y la evaluacion de regresion se hizo en ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explicito (etiquetas think), vision, audio ni otras modalidades.
- El pipeline declarado es `text-generation` con `transformers` y es compatible con endpoints.

## Casos de uso

- Investigacion sobre ajuste fino con preferencias: el checkpoint sirve como punto de comparacion reproducible (semilla 33, hiperparametros fijados) frente a otros metodos de la misma serie `s01c_language_medium`.
- Evaluacion de regresion linguistica: permite medir cuanto se degrada el rendimiento en ingles (0.7900 frente a 0.7908 de la base) tras especializar el modelo en min.
- Estudio de tecnicas DPO/SFT combinadas: el uso de DiscOpop con pesos 1.0/1.0 sobre un dataset pequeno (329 filas) es un caso de referencia para analizar estabilidad del entrenamiento con LoRA en modelos de 2B.
- Generacion de respuestas en min para tareas escolares de aritmetica elemental, con la advertencia de que la precision medida es baja (0.2851).
- Analisis de conjuntos de preferencia de bajos recursos: el modelo y su dataset asociado permiten auditar como se construyen pares de preferencia a partir de GSM8K traducido.
- Prototipado de adaptadores LoRA sobre Qwen3.5-2B: la configuracion de modulos objetivo y rangos puede reutilizarse como plantilla para otros idiomas de la misma familia.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048 e intervalos de confianza Wilson al 95 %.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0.7900 [0.767, 0.811] | 1319 | 0.7908 | -0.08 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DiscOpop nativo | 0.2851 [0.261, 0.310] | 1319 | 0.2775 | +0.76 | `sanggusti/gsm8k-min@d468efb6` |

La mejora en min es de 0.76 puntos de precision y la perdida en ingles de 0.08 puntos, ambas dentro de los intervalos de confianza reportados. No se publican resultados de MMLU, HumanEval ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explicitamente de que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar del repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K (min / en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/...-discopop-r3`) | Base de 2B, adaptador LoRA | No disponible (entrenamiento a 3072) | 0.2851 / 0.7900 | MIT | Hugging Face, 71 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 0.2775 / 0.7908 | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base de 2B con LoRA | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion; el propio autor remite a los informes del estudio para conocer el alcance.
- La precision en el idioma objetivo es baja (0.2851), por lo que no es adecuado para tareas aritmeticas en produccion sin validacion adicional.
- El conjunto de entrenamiento es muy pequeno (329 filas), lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No se documenta el comportamiento fuera de min e ingles.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones propias que no se detallan en la informacion disponible.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de fidelidad ni de robustez.
- El recuento de parametros del repositorio no esta verificado, por lo que cualquier estimacion de recursos debe hacerse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
