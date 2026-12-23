# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste de preferencias nativo orientado a lenguas indonesias de bajos recursos, en concreto al banjar (codigo ISO `bjn`), y se ha entrenado sobre el conjunto de datos `sanggusti/gsm8k-bjn-rft-pairs`, compuesto por 422 pares de preferencia derivados de GSM8K traducido a banjar.

El modelo resuelve un problema muy concreto: mejorar el rendimiento en aritmetica escolar en banjar sin degradar el ingles. Segun la evaluacion del autor, el checkpoint sube 3,18 puntos porcentuales en exactitud sobre el modelo base en banjar (0,3768 frente a 0,3450, con n=1319) y solo pierde 0,30 puntos en ingles (0,7877 frente a 0,7908). Es relevante porque documenta de forma reproducible y con intervalos de confianza de Wilson como un ajuste DPO de bajo coste (LoRA, 3 epocas, 422 filas) puede mejorar una lengua de recursos limitados con un impacto minimo en la lengua dominante del modelo base.

El modelo se distribuye como adaptador LoRA sobre Qwen3.5-2B, con licencia MIT, y esta pensado para investigacion y evaluacion, no para despliegue en produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; el modelo base Qwen3.5-2B es multilingue, pero no se detalla la lista completa |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`), adaptador LoRA |
| Tamano del repo | 3,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | DPO con perdida sigmoide (`dpo_sigmoid`) |
| Dataset de entrenamiento | `sanggusti/gsm8k-bjn-rft-pairs` (422 filas, revision `ef600368cdfda4fadea303c982d21a5baa44e185`) |
| Semilla | 77 |
| Descargas / likes | 92 descargas, 0 likes |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 de tipo texto (`qwen3_5_text`). El ajuste se realizo con DPO y funcion de perdida sigmoide, con los siguientes hiperparametros destacados: rango LoRA `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, modulos objetivo `all-linear` (incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*` y `out_proj`), `beta=0.1`, tasa de aprendizaje 5e-6 con scheduler coseno, `warmup_ratio=0.03`, 3 epocas, `batch_size=4` con acumulacion de gradiente de 4 y `max_length=3072` con `truncation_mode=keep_end`. Se entreno con `train_on_inputs=True`.

Los datos de entrenamiento son 422 pares de preferencia del conjunto `sanggusti/gsm8k-bjn-rft-pairs`, que cubre una fraccion de 0,422 del total. El estudio se enmarca en una serie denominada `s01c_language_medium` y el checkpoint corresponde a la ejecucion `r7` con semilla 77. No se proporciona informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases adicionales de RLHF o SFT.

## Capacidades

- Generacion de texto conversacional en banjar y en ingles (el modelo base es multilingue).
- Razonamiento aritmetico de tipo GSM8K, objetivo principal del ajuste.
- Capacidad de seguir instrucciones en formato conversacional, ya que el pipeline es `text-generation` y el checkpoint esta etiquetado como `conversational`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base Qwen3.5-2B, no se documenta en esta ficha).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este checkpoint.
- Capacidades multilingues: el ajuste se centra en banjar, con evaluacion de regresion en ingles.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo es de tipo texto (`qwen3_5_text`).

## Casos de uso

- Evaluacion de investigacion en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para medir el efecto de DPO sigmoide sobre banjar con un modelo base de 2B, usando el scorer `numeric_match_locale` y los intervalos de Wilson publicados.
- Linea base para experimentos de ajuste de preferencias: al estar documentados los hiperparametros, la semilla y las revisiones de dataset, se puede replicar o comparar con otras variantes de la serie `s01c_language_medium`.
- Tutoria de aritmetica escolar en banjar: el modelo puede resolver problemas de tipo GSM8K en banjar con una exactitud del 37,68 % en la evaluacion del autor, util como punto de partida para prototipos educativos.
- Generacion de datos sinteticos en banjar: el modelo puede producir respuestas en banjar para aumentar corpus de entrenamiento, siempre que se filtre la calidad por la tasa de acierto moderada.
- Estudio de regresion multilingue: permite medir cuanto degrada el ajuste en banjar el rendimiento en ingles (delta de -0,30 puntos en la evaluacion del autor), util para disenar ajustes que preserven capacidades.
- Prototipado de asistentes conversacionales en banjar: con el adaptador cargado sobre Qwen3.5-2B y un servidor compatible con la API de transformers, se puede desplegar una demo de chat en banjar para validacion cualitativa.
- Comparacion de metodos de alineacion: sirve para contrastar DPO sigmoide frente a otras funciones de perdida o metodos de preferencia en el mismo conjunto de datos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. El scorer es `numeric_match_locale` (principal), con temperatura de decodificacion 0,0 y maximo de 2048 tokens. Los intervalos son de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; el delta es la diferencia en puntos de exactitud.

| Evaluacion | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoide nativo | 0,3768 [0,351; 0,403] | 1319 | 0,3450 | +3,18 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint DPO | 0,7877 [0,765; 0,809] | 1319 | 0,7908 | -0,30 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es Qwen3.5-2B, pero no se han publicado pesos cuantizados ni mediciones de VRAM para este checkpoint. El tamano del repo (3,9 GB) incluye el adaptador y artefactos, no es una medida fiable de VRAM.
- GPU recomendadas: no disponible. Al ser un adaptador LoRA sobre un modelo de 2B, es razonable esperar que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: la model card indica `transformers` como libreria y etiqueta `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La unica referencia cuantitativa es el propio modelo base Qwen/Qwen3.5-2B evaluado en el mismo split:

| Modelo | Parametros | Contexto | bjn (exactitud) | en (exactitud) | Licencia |
|---|---|---|---|---|---|
| gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r7 | No disponible (adaptador LoRA sobre 2B) | No disponible | 0,3768 | 0,7877 | MIT |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,3450 | 0,7908 | No disponible en la informacion proporcionada |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (ajuste DPO para banjar sobre modelos de ~2B).

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la deteccion de idioma (LID) esta por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos en banjar no esta plenamente validada.
- La exactitud en banjar es moderada (0,3768), insuficiente para uso en produccion sin supervision humana o filtrado de respuestas.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; al ser un ajuste DPO sobre un modelo de 2B, el riesgo es relevante en tareas abiertas.
- Regresion en ingles: el ajuste reduce la exactitud en ingles en 0,30 puntos, aunque el efecto es pequeno.
- Restricciones de licencia: la licencia del checkpoint es MIT, pero la licencia del modelo base Qwen/Qwen3.5-2B no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Checkpoint de investigacion con 92 descargas y 0 likes; no hay evidencia de validacion por terceros.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido para este checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
