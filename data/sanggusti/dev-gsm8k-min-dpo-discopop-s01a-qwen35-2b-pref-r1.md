# sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1` es un checkpoint experimental de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado con el metodo DiscOpop (una combinacion de DPO con una perdida SFT adicional sobre la respuesta elegida) dentro de un estudio de ajuste por preferencias nativo denominado `s01a_language_medium`, orientado al idioma minangkabau (`min`), una lengua de Indonesia con recursos limitados.

El modelo resuelve la tarea de generacion de texto y evaluacion aritmetica en un escenario de bajos recursos, midiendo su rendimiento sobre GSM8K traducido a minangkabau y en ingles. Su relevancia es principalmente metodologica: sirve como evidencia piloto de que el ajuste por preferencias sobre un modelo de 2B puede evaluarse de forma controlada en lenguas de bajos recursos. No obstante, es un checkpoint de desarrollo (pilot/smoke run), no un modelo listo para produccion.

La arquitectura subyacente es la del base Qwen3.5-2B, un transformer de 2 mil millones de parametros con una ventana de contexto que no se detalla en la informacion disponible. El autor no registra el conjunto de datos de entrenamiento ni los hiperparametros completos mas alla de la configuracion del adaptador LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | 2B en el modelo base; tamano exacto del adaptador no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | minangkabau (`min`) segun la model card; el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA (rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre un conjunto amplio de modulos objetivo: `out_proj`, `in_proj_b`, `gate_proj`, `k_proj`, `down_proj`, `q_proj`, `up_proj`, `in_proj_z`, `in_proj_a`, `v_proj`, `in_proj_qkv` y `o_proj`. La presencia de modulos `in_proj_*` sugiere que el base incorpora componentes de tipo SSM o hibridos, aunque no se confirma en la informacion disponible.

El metodo de entrenamiento es DiscOpop, descrito por el autor como DPO mas una perdida SFT sobre la respuesta elegida (chosen). El estudio se etiqueta como `s01a_language_medium` y el checkpoint corresponde a la ronda `r1`. Los datos de entrenamiento no estan registrados en el repositorio para esta ejecucion, y los hiperparametros mas alla de la configuracion del adaptador tampoco se documentan. No se indica si hubo RLHF adicional, ni el numero de tokens de entrenamiento, ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en minangkabau y, presumiblemente, en otros idiomas del modelo base (no confirmado en la ficha).
- Razonamiento aritmetico de varios pasos evaluado sobre GSM8K (tanto en `min` como en `en`).
- Ajuste por preferencias orientado a alinear respuestas con un criterio de calidad definido por el estudio.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; solo se evalua GSM8K.
- Capacidades multilingues: la model card declara unicamente `min`; no se detalla cobertura adicional.
- Modo de pensamiento, vision o audio: no disponible.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar variantes de DPO/SFT sobre un base de 2B en minangkabau, usando las metricas de GSM8K `min` y `en` como referencia.
- Evaluacion comparativa de metodos de alineacion: al estar etiquetado dentro de una serie (`s01a_language_medium`), permite contrastar DiscOpop frente a otras variantes del mismo estudio sobre el mismo base y los mismos datos de evaluacion.
- Analisis de transferencia interlinguistica: la evaluacion simultanea en `min` (0.2820) e `en` (0.7908) permite estudiar cuanto rendimiento aritmetico del base se conserva tras el ajuste en una lengua de bajos recursos.
- Prototipado de asistentes conversacionales en minangkabau: para experimentos academicos o demos internas, el modelo puede generar respuestas en `min` sobre preguntas aritmeticas sencillas, siempre con validacion humana.
- Generacion de datos sinteticos para aumento de corpus: el modelo puede producir respuestas candidatas en `min` que, tras filtrado, alimenten conjuntos de entrenamiento para otros modelos.
- Estudio de sesgos y degradacion por ajuste: comparar las respuestas del checkpoint frente al base Qwen3.5-2B para medir deriva de estilo, alucinacion o perdida de capacidades generales tras el DPO.
- Base para experimentos de destilacion o fusion de adaptadores: al ser un adaptador LoRA sobre un base publico, puede combinarse con otros adaptadores del mismo estudio para analizar efectos de mezcla.

## Benchmarks y rendimiento

El autor reporta evaluacion con el scorer `numeric_match_locale` (metrica primaria) e intervalos de confianza de Wilson al 95%. No hay referencia del modelo base disponible ("Base: ?").

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0.2820 [0.258, 0.307] | 1319 | ? | ? |
| en | dev eval (fuera de la matriz) | 0.7908 [0.768, 0.812] | 1319 | ? | ? |

Los datos de evaluacion son `sanggusti/gsm8k-min@d468efb6` y `sanggusti/gsm8k-en@7b1298ef`. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros y el repositorio ocupa 3.9 GB, por lo que en precision completa (fp16/bf16) rondaria los 4-5 GB de pesos mas overhead de activaciones y KV cache, y en cuantizacion de 4 bits podria situarse en torno a 1.5-2 GB, aunque estos valores son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs consumer como RTX 3060 12GB, RTX 4070 o superiores en fp16, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 6 GB o mas en cuantizacion de 4 bits, y con 8-12 GB en fp16; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados, aunque al ser un modelo transformers con safetensors seria compatible con vLLM y TGI en principio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible. Se ofrece una comparativa estructural con alternativas de la misma categoria (modelos de ~2B ajustados por preferencias para lenguas de bajos recursos):

| Modelo | Parametros | Contexto | GSM8K min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1 | 2B (base) + LoRA | no disponible | 0.2820 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes del estudio `s01a_language_medium` | 2B (base) + LoRA | no disponible | no disponible | MIT | no disponible |

No se identifican en la informacion proporcionada otros modelos comparables con metricas publicadas en minangkabau.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el propio autor lo declara como tal, por lo que no debe usarse en produccion sin validacion adicional.
- Datos de entrenamiento no registrados: no se conoce la composicion, el tamano ni la procedencia del dataset, lo que impide auditar sesgos o contaminacion.
- Hiperparametros incompletos: solo se documenta la configuracion del adaptador LoRA; no hay info de learning rate, epocas, batch size ni schedule.
- Sin referencia del modelo base: las metricas de GSM8K `min` (0.2820) e `en` (0.7908) no pueden compararse contra el base, por lo que no se sabe si el ajuste mejora o degrada el rendimiento.
- Rendimiento bajo en minangkabau: 0.2820 de precision en GSM8K `min` frente a 0.7908 en `en` indica una brecha interlinguistica considerable; el modelo no es fiable para tareas aritmeticas en `min` sin supervision.
- Sesgos conocidos: no disponible; al no documentarse el dataset, no se pueden caracterizar sesgos.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 2B ajustado por preferencias, es esperable un riesgo no trivial en tareas de razonamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el unico idioma declarado es `min`.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero al derivar de Qwen/Qwen3.5-2B conviene verificar la licencia del base, que no se detalla en la informacion disponible.
- Formato de pesos: safetensors; no se ofrecen versiones GGUF ni cuantizaciones listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
