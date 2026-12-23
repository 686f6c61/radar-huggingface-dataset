# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo sobre lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmetico en banjar (`bjn`), una lengua regional de Indonesia, partiendo de pares de respuestas generados con el dataset `sanggusti/gsm8k-bjn-rft-pairs` (422 filas).

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, todas las capas lineales) en formato safetensors y licencia MIT. Su relevancia es metodologica: documenta de forma reproducible (semilla 55, hiperparametros completos, revisiones fijadas de datasets y evaluacion con intervalos de Wilson) como el ajuste por preferencias puede mejorar la precision en un idioma de bajos recursos sin degradar el rendimiento en ingles, que de hecho sube ligeramente.

No es un modelo de proposito general ni un lanzamiento comercial: es un artefacto de investigacion con 92 descargas y sin likes, pensado para replicar o auditar el experimento dentro de la serie `s01c_language_medium`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, variante text-only `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles evaluado como referencia de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre `Qwen/Qwen3.5-2B`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las capas lineales del modelo base (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*` de la atencion), con dropout de 0.05. El ajuste se realizo con KTO (`loss_type: kto`), una variante de optimizacion por preferencias que no requiere pares emparejados, usando `beta=0.1`. Los hiperparametros documentados incluyen learning rate 5e-6, scheduler coseno con `warmup_ratio` 0.03, `weight_decay` 0.0, `max_grad_norm` 1.0, batch efectivo de 4 (2 por dispositivo con acumulacion de 2), 3 epocas, `max_length` 3072 y `train_on_inputs: True`.

Los datos provienen del dataset `sanggusti/gsm8k-bjn-rft-pairs` en su revision `ef600368cdfda4fadea303c982d21a5baa44e185`, con 422 filas y una cobertura de 0.422. El modelo base es `Qwen/Qwen3.5-2B` y la semilla de entrenamiento es 55. La evaluacion se realizo con el scorer `numeric_match_locale` a temperatura 0.0 y un maximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional en el idioma de entrenamiento (`bjn`) y en ingles.
- Razonamiento aritmetico de tipo GSM8K, que es el dominio especifico del ajuste.
- Resolucion de problemas matematicos de varios pasos con respuesta numerica final (evaluada con coincidencia numerica localizada).
- Capacidades heredadas del modelo base Qwen3.5-2B, no verificadas de forma independiente en esta ficha.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al par `bjn`/ingles segun la evaluacion documentada.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion reproducible en preference tuning: el checkpoint sirve como punto de partida para replicar el experimento `s01c_language_medium` con semilla 55 y comparar variantes de KTO frente a otros metodos (DPO, ORPO) sobre el mismo dataset de 422 filas.
- Evaluacion de modelos para lenguas de bajos recursos: util para medir cuanto margen de mejora existe en banjar partiendo de un base de 2B, con un delta documentado de +8.04 puntos de precision.
- Auditoria de regresion linguistica: el par de evaluaciones `bjn`/`en` permite comprobar si el ajuste en un idioma minoritario degrada el rendimiento en ingles (en este caso sube +1.21 puntos).
- Prototipado de tutoria matematica en banjar: con 0.4253 de precision en GSM8K-bjn, es viable como asistente de practica para problemas aritmeticos de nivel escolar en ese idioma, con revision humana.
- Generacion de datos sinteticos: el checkpoint puede producir respuestas candidatas en banjar para ampliar el dataset `gsm8k-bjn-rft-pairs` mas alla de las 422 filas originales.
- Estudio de tecnicas de adaptacion eficiente: al ser un adaptador LoRA sobre un base de 2B, permite experimentar con fusion de adaptadores, cuantizacion del base y despliegue en hardware modesto sin reentrenar el modelo completo.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint KTO nativo | 0.4253 [0.399, 0.452] | 1319 | 0.3450 | +8.04 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint KTO | 0.8029 [0.781, 0.823] | 1319 | 0.7908 | +1.21 | `sanggusti/gsm8k-en@675872dd` |

Los intervalos son de Wilson al 95 %. El scorer empleado es `numeric_match_locale` con decodificacion greedy (temperatura 0.0) y un maximo de 2048 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA se carga sobre `Qwen/Qwen3.5-2B`; el requisito real depende del base y de la cuantizacion elegida para el mismo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; depende del modelo base de 2B y de su cuantizacion.
- Opciones de despliegue: la libreria declarada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados del Hub. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r5` | Base 2B + LoRA r=16 | No disponible | GSM8K-bjn 0.4253; GSM8K-en 0.8029 | MIT | Hugging Face, 92 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | GSM8K-bjn 0.3450; GSM8K-en 0.7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B + LoRA | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables fuera de la propia serie del autor.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la deteccion de idioma (LID) queda por debajo del umbral de 0.90 y que el pool se excluyo por esa razon.
- La precision en banjar es de 0.4253, es decir, mas de la mitad de las respuestas GSM8K-bjn son incorrectas; el modelo no es fiable sin verificacion humana en ese idioma.
- El dataset de entrenamiento tiene solo 422 filas, lo que limita la generalizacion fuera del dominio GSM8K.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia MIT permite uso comercial, pero el checkpoint no incluye garantias y su naturaleza de investigacion desaconseja uso en produccion sin evaluacion adicional.
- El recuento de parametros del Hub no esta verificado y no debe usarse para estimar tamano de pesos ni VRAM.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
