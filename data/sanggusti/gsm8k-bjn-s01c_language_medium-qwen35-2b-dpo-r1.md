# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste fino de preferencias nativo (serie `s01c_language_medium`) orientado a lenguas de bajos recursos de Indonesia, en concreto el banjar (`bjn`), y toma como datos de entrenamiento el conjunto `sanggusti/gsm8k-bjn-rft-pairs` (422 filas, revision fijada).

El objetivo del checkpoint es mejorar el razonamiento aritmetico en banjar medido con el scorer `numeric_match_locale` sobre GSM8K traducido, sin degradar el rendimiento en ingles. Segun la evaluacion del autor, el checkpoint alcanza 0,3783 de exactitud en banjar (frente a 0,3450 del base, +3,34 puntos) y 0,8029 en ingles (frente a 0,7908, +1,21 puntos), con intervalos de confianza de Wilson al 95 % y n = 1319 en ambos casos.

Es relevante porque documenta de forma reproducible un flujo de DPO con LoRA sobre un modelo de 2B para una lengua de bajos recursos, incluyendo hiperparametros completos, revisiones fijadas de datasets y evaluacion de regresion en ingles. La licencia es MIT y el repositorio ocupa 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), con modulos lineales de proyeccion y atencion; el ajuste se aplica como adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; no se infiere el tamano de los pesos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como spec del modelo; `max_length` de entrenamiento = 3072 tokens; evaluacion con max tokens = 2048 |
| Tipos de cuantizacion | No disponible (el repositorio se distribuye en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Banjar (`bjn`) como lengua de entrenamiento (provisional, LID por debajo del umbral 0,90) e ingles (evaluado como regresion); el campo `language` del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con soporte de atencion y proyecciones lineales estandar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) y modulos de proyeccion de estado (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), lo que indica un bloque hibrido con componentes de tipo SSM/linear attention junto a atencion clasica. Sobre ese base se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y modulos lineales completos, entrenado con DPO de perdida sigmoide.

El entrenamiento usa el dataset `sanggusti/gsm8k-bjn-rft-pairs` en la revision `ef600368cdfda4fadea303c982d21a5baa44e185`, con 422 filas y cobertura 0,422. Hiperparametros: batch size 4, per-device batch size 1, acumulacion de gradiente 4, learning rate 5e-06, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, 3 epocas, beta 0,1, max grad norm 1,0, weight decay 0,0, truncacion `keep_end`, `train_on_inputs` activado y semilla 11. La evaluacion se hace con temperatura 0,0, hasta 2048 tokens generados y el scorer `numeric_match_locale`.

## Capacidades

- Generacion de texto conversacional en banjar e ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K, con mejora medida de +3,34 puntos en banjar y +1,21 en ingles respecto al base.
- Formato de chat conversacional (tag `conversational` en el Hub) y compatibilidad con endpoints de inferencia.
- Capacidad multilingue limitada: el ajuste se centra en `bjn`; el ingles se mantiene como referencia de no regresion.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- El modelo se distribuye como adaptador LoRA sobre Qwen/Qwen3.5-2B, por lo que requiere cargar el base y aplicar el adaptador.

## Casos de uso

- Evaluacion de investigacion en lenguas de bajos recursos: usar el checkpoint como referencia reproducible de DPO-sigmoide sobre un modelo de 2B para medir mejoras en banjar con el scorer `numeric_match_locale` y comparar contra el base.
- Generacion de respuestas aritmeticas en banjar: atender consultas de matematicas escolares en banjar, aprovechando la ventana de entrenamiento de 3072 tokens para problemas con enunciados largos.
- Regresion multilingue en pipelines de ajuste fino: integrar el checkpoint en un banco de pruebas que verifique que el ajuste en `bjn` no degrada el rendimiento en ingles (0,8029 frente a 0,7908 del base).
- Prototipado de asistentes educativos locales: desplegar el modelo en un entorno de bajo coste (2B con LoRA) para tutorias de aritmetica en banjar, con generacion determinista a temperatura 0.
- Estudio de hiperparametros de DPO: reutilizar la configuracion publicada (beta 0,1, lr 5e-06, 3 epocas, LoRA r=16) como linea base para experimentos con otras lenguas o datasets.
- Generacion de datos sinteticos de preferencia: emplear el checkpoint para puntuar o filtrar pares de respuestas en banjar antes de entrenar iteraciones posteriores de DPO.
- Validacion de infraestructura de inferencia: probar el checkpoint en endpoints compatibles con transformers para verificar carga de adaptadores LoRA y latencia en produccion.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %, n = 1319 en ambos conjuntos.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoide nativo | 0,3783 [0,353; 0,405] | 1319 | 0,3450 | +3,34 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint DPO | 0,8029 [0,781; 0,823] | 1319 | 0,7908 | +1,21 | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el autor advierte que el recuento de parametros del Hub no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. El repositorio ocupa 3,9 GB en safetensors.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del tamano real de los pesos del base Qwen/Qwen3.5-2B y del adaptador LoRA, datos no publicados en la ficha.
- Opciones de despliegue: transformers (libreria declarada), con carga del base Qwen/Qwen3.5-2B mas el adaptador LoRA; el Hub marca `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K bjn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1 | No disponible (base Qwen/Qwen3.5-2B) | No disponible (entrenamiento a 3072) | 0,3783 (n=1319) | MIT | Hugging Face, 71 descargas |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,3450 (n=1319) | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La lengua de entrenamiento `bjn` es provisional: el autor indica que el filtro de identificacion de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos en banjar no esta garantizada.
- Riesgo de alucinacion inherente a un modelo de 2B ajustado con solo 422 filas de preferencia; la exactitud en banjar es baja (0,3783) y no apta para uso sin verificacion en dominios sensibles.
- El checkpoint es un adaptador LoRA sobre Qwen/Qwen3.5-2B: no es autocontenido y requiere el modelo base con la revision correspondiente.
- El recuento de parametros del Hub no esta verificado; no deben extraerse conclusiones de tamano o VRAM a partir de el.
- Cobertura del dataset de entrenamiento del 0,422: solo una parte del conjunto original se uso para el ajuste.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Evaluacion limitada a GSM8K en banjar e ingles; no hay datos de otros benchmarks ni de otros idiomas.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion (banjar): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
