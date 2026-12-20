# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1` es un checkpoint de ajuste fino por preferencias publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado con KTO (Kahneman-Tversky Optimization) para mejorar el razonamiento aritmetico en javanes (`jv`), una lengua de bajos recursos dentro del grupo de idiomas indonesios. Forma parte de un estudio denominado `s01c_language_medium` sobre ajuste nativo por preferencias, con semilla 11.

El problema que aborda es la brecha de rendimiento entre ingles y javanes en tareas de matematicas de nivel escolar (GSM8K). Segun la evaluacion del autor, el checkpoint eleva la precision en javanes del 23,50 % al 27,37 % (delta de +3,87 puntos) manteniendo practicamente intacta la precision en ingles (0,7908 a 0,7900, delta de -0,08 puntos). Es, por tanto, un artefacto de investigacion orientado a medir si el ajuste por preferencias con datos nativos puede mejorar un idioma de bajos recursos sin degradar el rendimiento en el idioma dominante del modelo base.

El modelo se distribuye en formato `safetensors` con la libreria `transformers`, bajo licencia MIT, y su uso previsto es la investigacion academica y la experimentacion controlada, no el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de `Qwen/Qwen3.5-2B` (tipo `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repositorio esta sin verificar; no se infiere tamano de pesos a partir de el) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos `safetensors` del adaptador) |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo de entrenamiento; ingles (`en`) evaluado como regresion; el modelo base Qwen3.5-2B soporta multilingue, pero no se detalla en esta ficha |
| Licencia | MIT |
| Formato de pesos | `safetensors` (adaptador LoRA, libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 (`lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`) aplicado sobre todas las capas lineales del modelo base Qwen3.5-2B. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de estado `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, lo que indica que el base emplea componentes de atencion con proyecciones de estado (compatibles con mecanismos de atencion lineal o hibridos), aunque la model card no detalla la arquitectura interna del base.

El entrenamiento usa KTO (`loss_type: kto`) con `beta = 0.1`, `learning_rate = 5e-6`, `n_epochs = 3`, `batch_size = 4` con `gradient_accumulation_steps = 2` y `per_device_batch_size = 2`, programador coseno con `warmup_ratio = 0.03` y `scheduler_num_cycles = 0.5`. Los datos provienen del conjunto `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con 325 filas y una cobertura de 0,325. Se entrena con `train_on_inputs = True` y `max_length = 3072`.

## Capacidades

- Generacion de texto conversacional en javanes e ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmetico de nivel escolar (GSM8K) en javanes, con mejora medida de +3,87 puntos sobre el base.
- Razonamiento en ingles mantenido como regresion (delta de -0,08 puntos), lo que sugiere que el ajuste no degrada la capacidad general del base.
- Soporte de conversaciones multi-turno (etiqueta `conversational` en el repositorio).
- Capacidad de ajuste por preferencias mediante LoRA, lo que permite reutilizar el adaptador sobre el base con distintos pesos.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion para medir el efecto de KTO frente a otros metodos (DPO, SFT) en javanes, dado que el autor publica la configuracion exacta y las semillas.
- Evaluacion de regresion multilingue: permite comprobar si el ajuste en un idioma minoritario degrada el rendimiento en ingles, usando el protocolo `numeric_match_locale` con temperatura 0,0 y 2048 tokens maximos.
- Educacion y tutoria matematica en javanes: el modelo puede resolver problemas aritmeticos de primaria y secundaria en javanes, aunque con una precision del 27,37 % que lo limita a escenarios experimentales o como asistente con verificacion humana.
- Generacion de datos sinteticos en javanes: el adaptador puede usarse para producir pares de preferencia o respuestas candidatas que alimenten nuevos ciclos de ajuste en la serie `s01c`.
- Estudio de transferencia entre idiomas: al comparar el checkpoint con el base en el mismo split, se puede analizar cuanto del conocimiento matematico en ingles transfiere al javanes.
- Prototipado de pipelines de evaluacion: el repositorio incluye exportaciones de evaluacion (`logs/<series>/<benchmark>/<lang>/<condition>/`) y un libro de experimentos (`docs/experiments.md`), utiles para reproducir el flujo completo.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale` (principal), temperatura de decodificacion 0,0 y maximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; el delta es la diferencia en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7900 [0,767; 0,811] | 1319 | 0,7908 | -0,08 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint KTO nativo | 0,2737 [0,250; 0,298] | 1319 | 0,2350 | +3,87 | `sanggusti/gsm8k-jv@2b92d78b` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,9 GB, pero el recuento de parametros esta sin verificar y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del modelo base Qwen3.5-2B y de la cuantizacion elegida, datos no publicados en esta ficha.
- Opciones de despliegue: la libreria declarada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados de Hugging Face. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia interna, el propio autor compara el checkpoint contra su modelo base `Qwen/Qwen3.5-2B` en el mismo split (ver seccion de benchmarks).

| Modelo | Parametros | Contexto | Precision jv | Precision en | Licencia |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1` | No disponible | No disponible (max_length de entrenamiento: 3072) | 0,2737 | 0,7900 | MIT |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,2350 | 0,7908 | No disponible en esta ficha |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Precision baja en javanes: 27,37 % en GSM8K javanes, insuficiente para uso autonomo en tareas matematicas sin supervision humana.
- Riesgo de alucinacion: al ser un modelo de 2B ajustado con LoRA sobre un conjunto pequeno (325 filas), la probabilidad de respuestas incorrectas o inventadas en problemas fuera de distribucion es alta.
- Sesgo de idioma: el ajuste se realizo solo en javanes; el resto de idiomas del base no se ha evaluado en esta ficha.
- Cobertura de datos limitada: el conjunto de entrenamiento cubre 0,325 del total, lo que puede introducir sesgos hacia los tipos de problema presentes en esa fraccion.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que deben verificarse antes de redistribuir o desplegar.
- Sin datos de cuantizacion ni de despliegue: no se ofrecen pesos GGUF ni recetas para servidores de inferencia, lo que limita su uso fuera de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
