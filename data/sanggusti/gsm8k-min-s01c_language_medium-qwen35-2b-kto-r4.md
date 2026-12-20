# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (`s01c_language_medium`), con semilla 44, orientado a mejorar el rendimiento en razonamiento aritmetico en el idioma minangkabau (codigo ISO `min`), una lengua de Indonesia con pocos recursos.

El modelo se entrega como adaptador LoRA (rango 16, alpha 32) entrenado con el dataset `sanggusti/gsm8k-min-rft-pairs` (329 filas, cobertura 0.329) y evaluado sobre `sanggusti/gsm8k-min`. El resultado principal es una mejora de +5.16 puntos de precision en minangkabau (de 0.2775 a 0.3290) a costa de una regresion de -1.82 puntos en ingles (de 0.7908 a 0.7726).

Se trata de un artefacto de investigacion, no de un modelo listo para produccion. Su interes radica en documentar metodologia de ajuste fino con preferencias para lenguas de bajos recursos y en la trazabilidad completa de hiperparametros, datos y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible como valor de inferencia; `max_length` de entrenamiento: 3072 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo de entrenamiento; el base Qwen3.5-2B soporta otros idiomas, pero no se detallan |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA), libreria `transformers` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos lineales completos (`all-linear`), aplicado sobre todas las proyecciones lineales del base, incluidas las especificas de atencion lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `in_proj_b`, `out_proj`). La arquitectura subyacente es la de `Qwen/Qwen3.5-2B`; la informacion proporcionada no detalla si el base es un transformer denso o hibrido con atencion lineal, aunque la presencia de `in_proj_*` sugiere componentes de atencion lineal.

El entrenamiento usa KTO (`loss_type: kto`, `beta=0.1`) con 3 epocas, `learning_rate=5e-06`, `batch_size=4` (`per_device_batch_size=2`, `gradient_accumulation_steps=2`), `lr_scheduler_type=cosine` con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. El dataset de preferencias tiene 329 filas con cobertura 0.329 (revision fijada `1294e188107fd28a43e02ba1e38356f1cab8009e`). La evaluacion usa el scorer `numeric_match_locale` con decodificacion greedy (temperatura 0.0) y `max_tokens=2048`, con intervalos de Wilson al 95%.

## Capacidades

- Generacion de texto conversacional (`conversational`) heredada del base Qwen3.5-2B.
- Razonamiento aritmetico y resolucion de problemas de tipo GSM8K, con mejora especifica en minangkabau (+5.16 puntos de precision).
- Soporte multilingue parcial: el base soporta varios idiomas, pero el ajuste se ha realizado solo para `min`.
- Ajuste por preferencias con KTO, orientado a alinear respuestas con preferencias humanas en el idioma objetivo.
- Tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en ajuste fino con preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de referencia reproducible (semilla 44, hiperparametros completos) para comparar metodos KTO frente a otros esquemas en minangkabau.
- Evaluacion de regresion multilingue: util para medir el coste de adaptar un modelo a un idioma minoritario (aqui, -1.82 puntos en ingles) antes de decidir si el compromiso es aceptable.
- Generacion de problemas aritmeticos en minangkabau: el modelo puede resolver problemas de tipo GSM8K en ese idioma con una precision del 32.9 % segun la evaluacion reportada.
- Estudio de transferencia de idioma: comparar el rendimiento en `min` (0.3290) frente a `en` (0.7726) permite cuantificar la brecha de recursos y disenar estrategias de aumento de datos.
- Base para experimentos de destilacion o mezcla de adaptadores: al ser un adaptador LoRA de rango 16 sobre un base de 2B, es facil de fusionar, combinar o comparar con otros adaptadores del mismo estudio.
- Docencia y formacion: ejemplo completo y trazable de pipeline de ajuste fino con preferencias (datos, hiperparametros, evaluacion con intervalos de Wilson) para explicar el metodo KTO.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7726 [0.749, 0.794] | 1319 | 0.7908 | -1.82 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint KTO nativo | 0.3290 [0.304, 0.355] | 1319 | 0.2775 | +5.16 | `sanggusti/gsm8k-min@d468efb6` |

Scorer `numeric_match_locale`, temperatura 0.0, `max_tokens=2048`, intervalos de Wilson al 95 %. No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parametros no esta verificado y no se debe inferir del tamano del repo, 3.9 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (libreria declarada); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r4` | No disponible (adaptador LoRA sobre Qwen3.5-2B) | Entrenamiento 3072 | GSM8K `min`: 0.3290; GSM8K `en`: 0.7726 | MIT | Hugging Face (85 descargas) |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | GSM8K `min`: 0.2775; GSM8K `en`: 0.7908 | No disponible | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye otros modelos comparables de la misma categoria (ajuste fino KTO para lenguas de bajos recursos sobre bases de 2B).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Precision baja en el idioma objetivo: 0.3290 en GSM8K `min`, lejos del 0.7726 en ingles; no es adecuado para uso en produccion sin evaluacion adicional.
- Regresion en ingles: el ajuste degrada el rendimiento en ingles en 1.82 puntos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un ajuste sobre un dataset de 329 filas, el riesgo de sobreajuste y de sesgo de muestra es relevante.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Idiomas: solo `min` esta documentado como idioma de entrenamiento; el resto de idiomas no esta garantizado.
- No se proporcionan datos de cuantizacion, tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
