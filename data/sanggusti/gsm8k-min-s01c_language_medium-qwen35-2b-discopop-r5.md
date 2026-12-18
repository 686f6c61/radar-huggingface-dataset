# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r5

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r5` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado con el metodo DiscOpop (una combinacion de DPO y perdida SFT sobre la respuesta elegida) para mejorar el rendimiento en razonamiento matematico en lengua min (una lengua de Indonesia), usando el conjunto de datos `sanggusti/gsm8k-min-rft-pairs` de 329 filas.

El modelo pertenece a un estudio de investigacion sobre ajuste fino con preferencias nativas para lenguas de bajos recursos (`s01c_language_medium`, semilla 55). Su relevancia radica en que documenta de forma reproducible el efecto de este tipo de ajuste sobre un modelo pequeno de 2B parametros: la evaluacion reportada muestra una mejora marginal de +0.23 puntos de exactitud en min respecto al modelo base (0.2798 frente a 0.2775) y un mantenimiento exacto del rendimiento en ingles (0.7908 en ambos casos).

El checkpoint se publica como artefacto de investigacion, con licencia MIT, en formato safetensors y compatible con la libreria `transformers`. No esta pensado como modelo de produccion, sino como evidencia empirica de una linea de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B), con modulos de atencion y proyecciones tipo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` e `in_proj_*` |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la longitud maxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Min (lengua de Indonesia); el modelo base soporta multiples idiomas, pero no se detallan en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA (`lora_r` 16, `lora_alpha` 32, `lora_dropout` 0.05) sobre todos los modulos lineales, incluyendo las proyecciones de atencion y las proyecciones de las capas de estado (`in_proj_z`, `in_proj_b`, `in_proj_qkv`, `in_proj_a`, `out_proj`), lo que sugiere una arquitectura hibrida con componentes de espacio de estado en el modelo base. El metodo de entrenamiento es DiscOpop, una variante de preferencia nativa que combina DPO con una perdida SFT sobre la respuesta elegida (`loss_types: ['discopop', 'sft']`, pesos `[1.0, 1.0]`, `beta` 0.1, `discopop_tau` 0.05).

El entrenamiento se realizo sobre 329 filas del dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188...`), con 3 epocas, `batch_size` 4, `gradient_accumulation_steps` 4, `learning_rate` 5e-06, scheduler coseno con `warmup_ratio` 0.03, `max_length` 3072 y truncamiento `keep_end`. Se entreno sobre las entradas (`train_on_inputs: True`). No se proporcionan datos sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento matematico en lengua min, orientado a problemas de tipo GSM8K.
- Razonamiento aritmetico de varios pasos (el dataset de entrenamiento deriva de GSM8K).
- Capacidad multilingue heredada del modelo base Qwen3.5-2B, aunque el ajuste se centra en min.
- Conversacion multi-turno (tag `conversational` en la model card).
- Compatible con endpoints (`endpoints_compatible`), lo que permite servir el modelo mediante infraestructura de inferencia estandar.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste fino por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible frente al modelo base y a otras variantes de la serie `s01c_language_medium`, con datos de evaluacion y semilla fijados.
- Evaluacion de metodos DPO/DiscOpop en modelos pequenos: permite medir el efecto de la combinacion de perdidas DPO y SFT sobre un modelo de 2B parametros en una tarea concreta (GSM8K en min).
- Experimentos de regresion en ingles: el checkpoint mantiene exactamente la exactitud en ingles (0.7908), por lo que puede usarse para estudiar el equilibrio entre mejora en la lengua objetivo y olvido catastrofico.
- Generacion de respuestas matematicas en min para prototipos: aunque la exactitud es baja (0.2798), puede integrarse en demostraciones de sistemas de tutoria o resolucion de problemas en min con supervision humana.
- Base para nuevos ciclos de ajuste: al ser un adaptador LoRA sobre Qwen3.5-2B, puede servir como punto de partida para experimentos adicionales con otros datasets o hiperparametros.
- Analisis de robustez de metodos de preferencia: la documentacion de hiperparametros y revisiones de datos permite replicar el entrenamiento y auditar el impacto de cada componente.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan el scorer `numeric_match_locale` con temperatura 0.0, `max_tokens` 2048 e intervalos de confianza Wilson al 95%. La referencia base es el modelo base evaluado en el mismo split.

| Evaluacion | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0.7908 [0.768, 0.812] | 1319 | 0.7908 | +0.00 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DiscOpop nativo | 0.2798 [0.256, 0.305] | 1319 | 0.2775 | +0.23 | `sanggusti/gsm8k-min@d468efb6` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repo es de 3.9 GB, pero no se especifica el tamano real de los pesos ni la cuantizacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` y con endpoints (`endpoints_compatible`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r5` | No disponible (base Qwen3.5-2B) | No disponible | GSM8K min: 0.2798; GSM8K en: 0.7908 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (segun nombre del modelo) | No disponible | GSM8K min: 0.2775; GSM8K en: 0.7908 | No disponible en la informacion | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (segun la serie) | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Exactitud baja en la lengua objetivo: 0.2798 en GSM8K min, muy por debajo del rendimiento en ingles (0.7908), lo que limita su uso en aplicaciones reales.
- Mejora marginal: el delta de +0.23 puntos sobre el modelo base queda dentro del intervalo de confianza, por lo que no se puede afirmar una mejora significativa.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta, pero al tratarse de un modelo de 2B parametros ajustado con datos limitados (329 filas), el riesgo en tareas abiertas es relevante.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el ajuste se limita a la lengua min y no se detallan otros idiomas soportados.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el caracter de investigacion del checkpoint desaconseja su uso en produccion sin validacion adicional.
- Caveat de produccion: no se proporcionan datos de cuantizacion, latencia ni requisitos de hardware, lo que impide planificar un despliegue sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
