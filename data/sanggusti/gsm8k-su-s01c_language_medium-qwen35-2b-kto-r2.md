# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` dentro de un estudio denominado `s01c_language_medium` sobre ajuste fino con preferencias nativas. El entrenamiento emplea KTO (Kahneman-Tversky Optimisation) mediante LoRA sobre un conjunto de 345 pares de respuestas correctas e incorrectas para problemas de aritmetica escolar en lengua sundanera (`su`), derivados del benchmark GSM8K.

El objetivo del checkpoint es mejorar el rendimiento en tareas de razonamiento matematico en un idioma de bajos recursos sin degradar la competencia en ingles. Segun la evaluacion del autor, la precision en el split nativo en sundanero pasa de 0,2441 en el modelo base a 0,3161 tras el ajuste (+7,20 puntos), mientras que en ingles se mantiene practicamente estable (0,7908 a 0,7998, +0,91 puntos). Se trata de un artefacto de investigacion, no de un modelo orientado a produccion.

El repositorio ocupa 3,9 GB y se distribuye en formato `safetensors` para la libreria `transformers`. La model card declara licencia MIT y etiqueta el modelo con los tags `low-resource`, `indonesian-languages`, `preference-tuning`, `research`, `lora` y `kto`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; familia `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere tamano a partir de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el entrenamiento uso `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanero (`su`) como idioma de entrenamiento; evaluado tambien en ingles (`en`) |
| Licencia | MIT (segun la model card) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino por preferencias con KTO (Kahneman-Tversky Optimisation) mediante adaptadores LoRA. La configuracion de LoRA usa rango 16, `lora_alpha` 32, `lora_dropout` 0,05 y modulos lineales completos (`all-linear`), con una lista explicita de modulos objetivo que incluye `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de estado `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`. La presencia de estas ultimas sugiere que el bloque base incorpora componentes de tipo SSM o hibridos, aunque la model card no detalla la arquitectura interna.

El entrenamiento se realizo sobre el dataset `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0105497c49c4352713cac1dffc24f576e`), con 345 filas y una cobertura declarada de 0,345. Los hiperparametros principales son: `batch_size` 4, `per_device_batch_size` 2, `gradient_accumulation_steps` 2, `learning_rate` 5e-06, `lr_scheduler_type` cosine con `warmup_ratio` 0,03 y `scheduler_num_cycles` 0,5, `beta` 0,1, `weight_decay` 0,0, `max_grad_norm` 1,0, `max_length` 3072, `train_on_inputs` True y 3 epocas con semilla 22. La evaluacion emplea el scorer `numeric_match_locale` con temperatura de decodificacion 0,0 y un maximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto y razonamiento aritmetico de tipo GSM8K (problemas de matematicas escolares de varios pasos).
- Resolucion de problemas en sundanero (`su`), con mejora medida de +7,20 puntos sobre el modelo base.
- Mantenimiento del rendimiento en ingles (regresion minima de +0,91 puntos en el split evaluado).
- Ajuste por preferencias para favorecer respuestas correctas frente a incorrectas en el dominio matematico.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a los idiomas evaluados (`su` y `en`); no hay informacion sobre otros idiomas.

## Casos de uso

- Investigacion academica sobre ajuste fino por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 22, hiperparametros fijados) para medir el efecto de KTO sobre un modelo de 2B en sundanero.
- Evaluacion comparativa de metodos de alineacion: al publicar deltas frente al modelo base en dos splits (ingles y sundanero), permite contrastar KTO con otras tecnicas como DPO o RLHF en el mismo banco de pruebas.
- Generacion de conjuntos de datos sinteticos en sundanero: el modelo puede producir soluciones paso a paso a problemas aritmeticos que luego se filtran por coincidencia numerica.
- Prototipado de tutoria matematica en sundanero: con un 31,6 % de acierto en GSM8K-su, puede usarse en entornos controlados como asistente de practica, siempre con verificacion humana.
- Estudio de transferencia entre idiomas: comparar el rendimiento en `su` frente a `en` para analizar cuanto conocimiento matematico transferido conserva el modelo tras el ajuste.
- Base para experimentos de destilacion o ajuste adicional: al ser un LoRA sobre Qwen3.5-2B, puede fusionarse o combinarse con otros adaptadores para estudios de composicion de preferencias.
- Analisis de regresion linguistica: el par de metricas (base frente a checkpoint en ambos idiomas) permite cuantificar el coste de especializar un modelo en un idioma minoritario.

## Benchmarks y rendimiento

Evaluacion declarada por el autor con el scorer `numeric_match_locale`, temperatura 0,0 y maximo de 2048 tokens. Los intervalos son Wilson al 95 %.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7998 [0,777; 0,821] | 1319 | 0,7908 | +0,91 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint KTO nativo | 0,3161 [0,292; 0,342] | 1319 | 0,2441 | +7,20 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del Hub no esta verificado y la model card no infiere tamano de pesos ni VRAM a partir de el; el repositorio ocupa 3,9 GB en `safetensors`.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2`) | No disponible (base Qwen3.5-2B) | No disponible | 0,3161 (n=1319) | MIT | Hugging Face, 53 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre del modelo) | No disponible | 0,2441 (n=1319) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del mismo estudio (`s01c_language_medium`, otras semillas o metodos) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables externos (por ejemplo, otros ajustes de Qwen3.5-2B en sundanero) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente "Research artifact; see the study reports for scope", sin garantias de robustez en produccion.
- Precision absoluta baja en sundanero (0,3161), insuficiente para uso autonomo en tareas matematicas.
- Dataset de entrenamiento pequeno (345 filas, cobertura 0,345), lo que limita la generalizacion fuera del dominio GSM8K.
- Riesgo de alucinacion en problemas aritmeticos fuera de la distribucion de entrenamiento; no se documentan mecanismos de mitigacion.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: la model card declara MIT, pero la informacion del Hub indica "no disponible"; conviene verificar antes de uso comercial.
- Idiomas: solo se documenta evaluacion en `su` y `en`; el comportamiento en otros idiomas no esta caracterizado.
- Longitud de contexto: no documentada; el entrenamiento uso `max_length` 3072, pero no se confirma la ventana efectiva de inferencia.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no deben asumirse.
- El recuento de parametros del Hub no esta verificado; no deben inferirse requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanero: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
