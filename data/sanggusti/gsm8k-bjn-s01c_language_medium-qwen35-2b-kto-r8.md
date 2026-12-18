# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" orientado a lenguas de bajos recursos de Indonesia. El objetivo concreto es mejorar el razonamiento aritmetico en banjar (`bjn`), una lengua regional de Kalimantan del Sur, usando pares de preferencia derivados de GSM8K traducidos y filtrados.

El modelo se distribuye como adaptador LoRA (r=16, alpha=32) entrenado sobre el base, con 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs` y 3 epocas. Es un artefacto de investigacion mas que un modelo de produccion: su relevancia radica en documentar si el ajuste por preferencias en un idioma de bajos recursos mejora la precision aritmetica sin degradar el rendimiento en ingles, y en publicar la metodologia (hiperparametros, revisiones de dataset, intervalos de confianza) de forma reproducible.

Los resultados reportados muestran una mejora de +5.99 puntos de precision en `bjn` (de 0.3450 a 0.4049 sobre 1319 ejemplos) y un ligero incremento de +0.30 puntos en ingles (de 0.7908 a 0.7938), lo que sugiere que el ajuste no provoca olvido catastrofico en la tarea evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, familia `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador LoRA puede combinarse con cuantizaciones del base) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles evaluado como control de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre `Qwen/Qwen3.5-2B`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre los modulos lineales del transformer `Qwen/Qwen3.5-2B`: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z` y `out_proj`. El entrenamiento usa KTO (`loss_type: kto`) con beta 0.1, learning rate 5e-06, scheduler coseno con warmup del 3%, 3 epocas, batch efectivo de 4 (batch 2 por dispositivo x acumulacion 2), `max_length` 3072, `weight_decay` 0.0 y `max_grad_norm` 1.0. Se entrena sobre las entradas (`train_on_inputs: True`).

Los datos provienen del dataset `sanggusti/gsm8k-bjn-rft-pairs` en la revision `ef600368cdfda4fadea303c982d21a5baa44e185`, con 422 filas (cobertura 0.422). La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura de decodificacion 0.0 y un maximo de 2048 tokens generados, con intervalos de Wilson al 95%. La evaluacion en `bjn` usa `sanggusti/gsm8k-bjn@87328ed9` y la de regresion en ingles `sanggusti/gsm8k-en@7b1298ef`, ambas con n=1319.

## Capacidades

- Generacion de texto conversacional en banjar (`bjn`) e ingles.
- Razonamiento aritmetico de varios pasos orientado a problemas tipo GSM8K.
- Resolucion de problemas matematicos con respuesta numerica verificable mediante `numeric_match_locale`.
- Ajuste por preferencias (KTO) para alinear respuestas sin necesidad de pares de preferencia explicitos.
- Capacidad de regresion controlada: mantiene el rendimiento en ingles del modelo base.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para medir el efecto de KTO frente a SFT u otros metodos en banjar, con intervalos de confianza publicados.
- Tutorizacion matematica en banjar: el modelo puede resolver problemas aritmeticos escolares en la lengua local, util en contextos educativos de Kalimantan del Sur donde el material en banjar es escaso.
- Generacion de datos sinteticos en banjar: usar el checkpoint para producir soluciones paso a paso que alimenten posteriores iteraciones de ajuste o destilacion.
- Estudio de olvido catastrofico: el par de evaluaciones `bjn`/`en` permite analizar si el ajuste en una lengua minoritaria degrada el rendimiento en ingles, con delta medido de +0.30 puntos.
- Prototipado de asistentes conversacionales regionales: al ser un adaptador LoRA sobre un base de 2B, puede desplegarse en entornos con recursos limitados para experimentar con dialogos en banjar.
- Base para ajustes adicionales: al estar en formato LoRA y con licencia MIT, otros equipos pueden combinar o continuar el adaptador con sus propios datos de preferencia en lenguas indonesias.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | Checkpoint KTO nativo | 0.4049 [0.379, 0.432] | 1319 | 0.3450 | +5.99 |
| en | Regresion en ingles, checkpoint KTO | 0.7938 [0.771, 0.815] | 1319 | 0.7908 | +0.30 |

Los intervalos son Wilson al 95%. El delta se expresa en puntos de precision (checkpoint menos base) sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base es de 2B parametros y el adaptador LoRA es de rango 16, por lo que el peso combinado en fp16 ronda los 4-5 GB, aunque la model card no lo confirma.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas en cuantizacion de 4 bits, pero no se documenta en la ficha.
- Opciones de despliegue: `transformers` (libreria declarada), con posibilidad de usar vLLM, llama.cpp u Ollama tras combinar el adaptador con el base, aunque no se especifica en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r8` | Base 2B + LoRA r=16 | No disponible (entrenamiento a 3072) | KTO en banjar sobre GSM8K | MIT | Hugging Face (70 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B + LoRA | No disponible | Variantes de metodo/seed | MIT | No disponible en la informacion |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la deteccion de idioma (LID) esta por debajo del umbral de 0.90 y que el idioma figura como `pool_exclude`.
- Precision absoluta baja en banjar (0.4049), insuficiente para uso en produccion sin validacion adicional.
- El checkpoint es un adaptador LoRA: requiere cargar el base `Qwen/Qwen3.5-2B` para su uso, lo que anade dependencia y complejidad de despliegue.
- Licencia MIT: permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en esta ficha.
- Riesgo de alucinacion en problemas aritmeticos fuera de la distribucion de GSM8K, especialmente en contextos conversacionales largos.
- No se documentan sesgos especificos, pero el entrenamiento sobre un dataset pequeno (422 filas) limita la generalizacion.
- La evaluacion se realiza con temperatura 0.0 y un maximo de 2048 tokens; el comportamiento con decodificacion estocastica no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
