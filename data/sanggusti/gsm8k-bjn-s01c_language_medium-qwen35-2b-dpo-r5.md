# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste fino con preferencias nativas (configuracion `s01c_language_medium`). El objetivo es mejorar el rendimiento del modelo base en tareas aritmeticas de tipo GSM8K en banjar (codigo ISO `bjn`), un idioma indonesio de bajos recursos, partiendo de pares de preferencia generados con el conjunto de datos `sanggusti/gsm8k-bjn-rft-pairs` (422 filas).

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, modulos lineales) entrenado con DPO sigmoide, beta 0.1, 3 epocas y longitud maxima de 3072 tokens. Es un artefacto de investigacion orientado a validar si el ajuste por preferencias en el idioma objetivo mejora la precision aritmetica sin degradar el ingles: segun la evaluacion del autor, la precision en bjn sube de 0.3450 a 0.3654 (+2.05 puntos) y la de ingles pasa de 0.7908 a 0.8074 (+1.67 puntos) sobre 1319 ejemplos por condicion.

Su relevancia es metodologica: documenta de forma reproducible (revisiones de dataset fijadas, hiperparametros completos, intervalos de Wilson) un flujo de DPO para un idioma de bajos recursos con un modelo de 2B, y publica tanto la ganancia en el idioma objetivo como el control de regresion en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-2B (tipo `qwen3_5_text`, transformer) |
| Parametros totales | No disponible (el recuento del hub no esta verificado; el autor no publica el numero de parametros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como spec del modelo; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Banjar (`bjn`); evaluado tambien en ingles (`en`) como control de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos del repositorio: tamano del repo 3.9 GB, 122 descargas, 0 likes, creado el 2026-12-15 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre el modelo base Qwen/Qwen3.5-2B. El adaptador usa rango 16, alpha 32 y dropout 0.05, con modulos objetivo `all-linear` que en la practica cubren `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b` (los nombres `in_proj_*` corresponden a los modulos lineales internos del bloque base). El ajuste se realiza con DPO de perdida sigmoide (`loss_types: ['sigmoid']`), beta 0.1, learning rate 5e-06, scheduler coseno con `scheduler_num_cycles` 0.5 y `warmup_ratio` 0.03, weight decay 0.0 y `max_grad_norm` 1.0.

El entrenamiento usa 3 epocas sobre `sanggusti/gsm8k-bjn-rft-pairs` en la revision `ef600368cdfda4fadea303c982d21a5baa44e185`, con 422 filas y cobertura 0.422. El lote efectivo es de 16 ejemplos (batch_size 4, gradient_accumulation_steps 4, per_device_batch_size 1), con `train_on_inputs: True`, `truncation_mode: keep_end` y longitud maxima de 3072 tokens. La semilla es 55. No se menciona RLHF adicional, decodificacion especulativa ni atencion lineal; la innovacion principal es el propio protocolo de evaluacion con intervalos de Wilson y control de regresion en ingles.

## Capacidades

- Generacion de texto conversacional en banjar (`bjn`), con foco en resolucion de problemas aritmeticos de estilo GSM8K.
- Razonamiento aritmetico de varios pasos y produccion de respuestas numericas evaluables mediante `numeric_match_locale`.
- Capacidad multilingue heredada del modelo base, con ingles evaluado explicitamente como control de regresion.
- Ajuste por preferencias (DPO sigmoide) orientado a alinear las respuestas con pares de preferencia en el idioma objetivo.
- No se documenta soporte de tool calling, function calling, uso de agentes, modo de razonamiento explicito, vision ni audio en la informacion disponible.
- No se documenta el uso de etiquetas think en la model card.

## Casos de uso

- Evaluacion de investigacion en NLP de bajos recursos: reproducir el experimento de DPO sobre banjar con revisiones fijadas de dataset y semilla 55 para comparar metodos de ajuste por preferencias en un idioma con pocos datos.
- Resolucion de problemas aritmeticos en banjar: servir como punto de partida para un asistente educativo que explique y resuelva problemas de primaria en banjar, con la precision medida de 0.3654 en el conjunto de evaluacion.
- Control de regresion multilingue: usar el par de evaluaciones bjn/en (0.3654 y 0.8074) como referencia para detectar si futuros ajustes en el idioma objetivo degradan el ingles.
- Generacion de pares de preferencia sinteticos: el adaptador puede emplearse para muestrear respuestas candidatas en banjar que alimenten nuevas rondas de DPO o RFT.
- Prototipado de modelos de 2B en entornos con recursos limitados: al ser un adaptador LoRA sobre un base de 2B, permite experimentar con ajuste fino sin reentrenar el modelo completo.
- Estudio de alineacion con perdida sigmoide: comparar la variante sigmoide frente a otras variantes de DPO en el mismo base y dataset, dado que el autor publica hiperparametros completos.

## Benchmarks y rendimiento

Evaluacion del autor con el scorer `numeric_match_locale`, temperatura de decodificacion 0.0 y maximo de 2048 tokens. Los intervalos son Wilson al 95 %; el delta es la diferencia en puntos de precision frente al base fijado evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | Checkpoint DPO sigmoide nativo | 0.3654 [0.340, 0.392] | 1319 | 0.3450 | +2.05 |
| en | Regresion en ingles, checkpoint DPO | 0.8074 [0.785, 0.828] | 1319 | 0.7908 | +1.67 |

Datos de evaluacion: `sanggusti/gsm8k-bjn@87328ed9` y `sanggusti/gsm8k-en@675872dd`. No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 2B y el adaptador LoRA es de rango 16; el repositorio ocupa 3.9 GB, pero el autor no publica cifras de VRAM. No se debe inferir el tamano de pesos a partir del recuento de parametros del hub, que aparece sin verificar.
- GPU recomendadas: no disponible. Por el tamano del base (2B) y el uso de LoRA, cabe esperar que sea ejecutable en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (libreria declarada en el hub). El tag `endpoints_compatible` sugiere compatibilidad con los endpoints gestionados del hub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DPO sigmoide sobre Qwen3.5-2B) | Base 2B + adaptador LoRA (total no disponible) | No disponible (entrenamiento a 3072) | bjn 0.3654; en 0.8074 (GSM8K, n=1319) | MIT | Hugging Face, 122 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | bjn 0.3450; en 0.7908 (mismo split) | No disponible en esta ficha | Hugging Face |
| Otros adaptadores de la serie `s01c_language_medium` | Base 2B + LoRA | No disponible | No disponible | MIT (segun este repo) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria (ajuste por preferencias en banjar) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el idioma de entrenamiento `bjn` es provisional: la deteccion de idioma queda por debajo del umbral de 0.90 (`pool_exclude`), por lo que la calidad de los datos en banjar no esta garantizada.
- Precision absoluta baja en banjar (0.3654, con intervalo de Wilson de 0.340 a 0.392): la ganancia frente al base (+2.05 puntos) es pequena y el intervalo se solapa parcialmente con el del base, por lo que la mejora debe interpretarse con cautela.
- Riesgo de alucinacion inherente a un modelo de 2B en tareas aritmeticas y en un idioma de bajos recursos con solo 422 filas de entrenamiento.
- Cobertura del dataset de entrenamiento de 0.422, lo que implica que mas de la mitad de los ejemplos potenciales no se usaron.
- El modelo es un adaptador LoRA: requiere cargar el base Qwen/Qwen3.5-2B para su uso, y no se publican pesos fusionados ni cuantizaciones GGUF.
- No se documentan sesgos especificos, pero al heredar del modelo base y ajustarse con datos de un unico idioma, el comportamiento fuera de banjar e ingles no esta evaluado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la idoneidad de los datos de entrenamiento.
- Artefacto de investigacion con 122 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r5
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
