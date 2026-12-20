# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino (LoRA, SFT con datos de RFT) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de preference tuning nativo (`s01b_language_medium`, semilla 11) orientado a mejorar el razonamiento matematico en indonesio (`id`) sobre el conjunto de datos `sanggusti/gsm8k-id-rft` (807 filas). El modelo se distribuye como artefacto de investigacion con licencia MIT y etiquetas de `low-resource` e `indonesian-languages`.

El modelo resuelve un problema concreto: el rendimiento de modelos pequenos en matematicas de nivel escolar (GSM8K) cuando el idioma de la tarea es el indonesio, con transferencia medida a idiomas pivote del archipielago (javanes, minangkabau, sundanés). Segun la evaluacion del autor, el ajuste mejora la exactitud en indonesio en +2,12 puntos sobre la base (0,6831 frente a 0,6619) y mantiene practicamente intacto el rendimiento en ingles (0,7930 frente a 0,7908, +0,23 puntos).

Es relevante ahora porque documenta de forma reproducible (revisiones fijadas de datasets, hiperparametros completos y evaluacion con intervalos de Wilson) el efecto de un ajuste SFT pequeno sobre un modelo de ~2B de parametros, con una verificacion explicita de olvido en ingles y de transferencia a idiomas cercanos. El contexto, la arquitectura exacta y los tipos de cuantizacion no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (modelo de texto de la familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento del Hub figura como no verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `id` (indonesio) como idioma de entrenamiento; evaluado tambien en `en`, `jv`, `min`, `su` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`); tamano del repo 3,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre `Qwen/Qwen3.5-2B`, etiquetado en el Hub como `qwen3_5_text`. El metodo se describe como RFT-SFT (LoRA) dentro de un estudio de preference tuning nativo (`s01b_language_medium`). Los hiperparametros publicados son: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, modulos entrenables `all-linear`, `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con 0,5 ciclos, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, 3 epocas y `train_on_inputs=True`. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones `in_proj_*`/`out_proj`.

Los datos de entrenamiento son `sanggusti/gsm8k-id-rft` en la revision `d5054faddb3ab733e15efc48a6542b4ed86cec1a`, con 807 filas y cobertura 0,807. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de esa referencia. La evaluacion usa el scorer `numeric_match_locale` con temperatura de decodificacion 0,0 y un maximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en indonesio con foco en razonamiento matematico de nivel escolar (GSM8K).
- Resolucion de problemas aritmeticos con respuesta numerica evaluada mediante `numeric_match_locale`.
- Conversacion (`conversational` en los tags del Hub).
- Transferencia parcial a idiomas pivote del indonesio: javanes (`jv`), minangkabau (`min`) y sundanés (`su`), con mejoras medidas de +6,29, +3,18 y +5,76 puntos respectivamente sobre la base.
- Mantenimiento del rendimiento en ingles como comprobacion de olvido.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes multi-paso; se consideran no disponibles en la informacion proporcionada.
- No se documenta un modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Evaluacion academica de ajuste fino en bajo recurso: el checkpoint sirve como referencia reproducible para medir el efecto de SFT/LoRA sobre un modelo de ~2B en GSM8K indonesio, gracias a las revisiones fijadas de datasets y a los intervalos de Wilson publicados.
- Investigacion en transferencia entre idiomas del archipielago: permite comparar el rendimiento en `id` frente a `jv`, `min` y `su` con la misma configuracion de evaluacion y el mismo scorer.
- Tutoria matematica en indonesio: el modelo genera soluciones paso a paso a problemas aritmeticos de primaria/secundaria, con una exactitud reportada del 68,31 % en el split nativo.
- Comprobacion de olvido catastrofico: la evaluacion en ingles (0,7930 frente a 0,7908 de la base) permite usar el checkpoint como caso de estudio de preservacion de capacidades tras el ajuste.
- Generacion de datos sinteticos en indonesio: puede emplearse para producir trazas de solucion que alimenten pipelines de destilacion o ampliacion de datasets GSM8K-ID.
- Prototipado de asistentes educativos multilingues de bajo coste: al ser un modelo de ~2B con licencia MIT, es adecuado para despliegues experimentales en entornos con recursos limitados, siempre que se valide la exactitud en el dominio concreto.
- Analisis de sensibilidad a la semilla y a la configuracion: al formar parte de una serie (`s01b_language_medium`, semilla 11), permite estudiar la varianza de los resultados entre configuraciones.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, n=1319 por condicion e intervalos de Wilson al 95 %. La columna Delta es la diferencia en puntos de exactitud frente al modelo base fijado.

| Eval | Condicion | Exactitud | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles (comprobacion de olvido) | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,6831 [0,657; 0,708] | 1319 | 0,6619 | +2,12 | `sanggusti/gsm8k-id@4123fdb5` |
| id (pro1) | Nativo sobre la reinstanciacion pro1 | 0,6626 [0,637; 0,688] | 1319 | 0,6096 | +5,31 | `sanggusti/gsm8k-id-pro1@a7e7dae6` |
| jv | Pivote indonesio (entrenado en id) | 0,2980 [0,274; 0,323] | 1319 | 0,2350 | +6,29 | `sanggusti/gsm8k-jv@2b92d78b` |
| min | Pivote indonesio (entrenado en id) | 0,3093 [0,285; 0,335] | 1319 | 0,2775 | +3,18 | `sanggusti/gsm8k-min@d468efb6` |
| su | Pivote indonesio (entrenado en id) | 0,3017 [0,278; 0,327] | 1319 | 0,2441 | +5,76 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo (3,9 GB) incluye pesos y artefactos del adaptador, pero no permite inferir de forma fiable el consumo de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si cabe en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: el modelo usa la libreria `transformers` y esta marcado como `endpoints_compatible` en el Hub. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica referencia interna es el modelo base `Qwen/Qwen3.5-2B`, frente al cual se reportan las mejoras de la tabla de benchmarks.

| Modelo | Parametros | Contexto | GSM8K-ID | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | No disponible | No disponible | 0,6831 (nativo) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,6619 (nativo) | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no esta pensado como producto de produccion.
- Rendimiento limitado en idiomas pivote: las exactitudes en javanes (0,2980), minangkabau (0,3093) y sundanés (0,3017) son bajas en terminos absolutos, aunque superen a la base.
- Exactitud nativa moderada: 0,6831 en indonesio implica que aproximadamente uno de cada tres problemas evaluados no se resuelve correctamente.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; en tareas aritmeticas el modelo puede producir trazas de razonamiento plausibles con resultado incorrecto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que deben verificarse por separado.
- Longitud de contexto e idiomas formalmente soportados: no disponibles; el campo `language` de la model card solo declara `id`.
- Dependencia del adaptador: el checkpoint se distribuye como ajuste LoRA; su comportamiento esta ligado al modelo base y a la configuracion exacta de entrenamiento documentada.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Datasets de evaluacion: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-pro1`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (repositorios en Hugging Face)
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
