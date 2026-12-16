# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativo orientado a lenguas con pocos recursos (`s01c_language_medium`), en concreto el sundanés (`su`), y se evalua sobre la tarea de razonamiento aritmetico GSM8K.

El modelo se distribuye como adaptador LoRA fusionado o checkpoint derivado en formato `safetensors` (3,9 GB en el repositorio) con arquitectura `qwen3_5_text`, etiqueta de pipeline `text-generation` y libreria `transformers`. Su interes practico es limitado: es un artefacto de investigacion con 47 descargas y sin resultados de benchmarks publicados fuera de la evaluacion interna del autor, pero documenta un incremento medido de +4,62 puntos de precision en sundanés (0,2441 a 0,2904) y de +1,74 puntos en ingles (0,7908 a 0,8082) frente al modelo base.

La relevancia actual reside en que ejemplifica una metodologia reproducible de DPO sobre modelos pequenos (2B) para idiomas de bajos recursos, con hiperparametros, revisiones de dataset y semillas explicitamente fijadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer de la familia Qwen3.5, segun el modelo base) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso `max_length` de 3072 tokens) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; no se publican variantes GGUF cuantizadas) |
| Idiomas soportados | sundanés (`su`) como idioma objetivo; ingles (`en`) evaluado como regresion |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de Hugging Face figura como no disponible) |
| Formato de pesos | `safetensors` |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | DPO con perdida sigmoide (`dpo_sigmoid`), LoRA con `lora_r` 16 y `lora_alpha` 32 |
| Tamano del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con arquitectura `qwen3_5_text`. Sobre el se aplica un ajuste fino por preferencias mediante DPO con funcion de perdida sigmoide (`beta` = 0,1), usando LoRA (`lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05) con modulos entrenables `all-linear` y una lista explicita de modulos objetivo que incluye `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`.

Los datos de entrenamiento proceden del dataset `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0105497c49c4352713cac1dffc24f576e`), con 345 filas y una cobertura indicada de 0,345. Los hiperparametros registrados son: `batch_size` 4, `per_device_batch_size` 1, `gradient_accumulation_steps` 4, tasa de aprendizaje 5e-06 con planificador coseno (`scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `min_lr_ratio` 0,0), `weight_decay` 0,0, `max_grad_norm` 1,0, 3 epocas, `max_length` 3072, `truncation_mode` `keep_end` y `train_on_inputs` activado. La semilla del experimento es 77.

## Capacidades

- Generacion de texto en la tarea de razonamiento aritmetico de GSM8K, con evaluacion mediante coincidencia numerica (`numeric_match_locale`).
- Razonamiento matematico de tipo problemas de primaria (GSM8K), en sundanés e ingles.
- Ajuste de preferencias orientado a mejorar la tasa de acierto numerico en el idioma objetivo (`su`).
- Capacidad multilingue limitada a los dos idiomas evaluados: sundanés (`su`) e ingles (`en`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte de etiquetas think en la model card.

## Casos de uso

- Investigacion academica sobre ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla, revision de dataset y configuracion de serie fijadas) para medir el efecto de DPO sigmoide sobre un modelo de 2B en sundanés.
- Evaluacion de regresion multilingue: el autor reporta una evaluacion en ingles (`sanggusti/gsm8k-en@7b1298ef`, 1319 ejemplos) para comprobar que el ajuste en sundanés no degrada el rendimiento en ingles; util para disenar protocolos de control de olvido catastrofico.
- Prototipado de tutoria aritmetica en sundanés: puede emplearse en entornos de investigacion para generar resoluciones paso a paso de problemas de primaria, siempre con evaluacion humana y sin uso en produccion.
- Generacion de pares de preferencia y datos sinteticos: el checkpoint puede actuar como generador de candidatos para construir nuevos conjuntos `rft-pairs` en el mismo idioma.
- Estudio de hiperparametros de LoRA/DPO: la configuracion publicada (`lora_r` 16, `all-linear`, `beta` 0,1, `max_length` 3072) sirve como linea base para replicar experimentos en otros idiomas de la serie `s01c_language_medium`.
- Comparacion de checkpoints intermedios: al ser un `r7` de la serie, permite trazar la evolucion del rendimiento entre rondas de entrenamiento sobre el mismo split de evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluador `numeric_match_locale`, temperatura de decodificacion 0,0, `max_tokens` 2048, intervalos de Wilson al 95 %):

| Evaluacion | Condicion | Precision | n | Base | Delta (pp) | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8082 [0,786; 0,829] | 1319 | 0,7908 | +1,74 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO-sigmoide nativo | 0,2904 [0,267; 0,315] | 1319 | 0,2441 | +4,62 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint se apoya en un modelo base de 2B, pero el recuento de parametros no esta verificado y no se infiere del tamano del repositorio (3,9 GB, que incluye pesos en `safetensors`).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no se publican variantes cuantizadas (GGUF, AWQ, GPTQ) que permitan estimar requisitos en tarjetas consumer.
- Opciones de despliegue: la model card declara `library_name: transformers`, por lo que la via documentada es `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7 | no disponible (base de 2B) | no disponible | su: 0,2904; en: 0,8082 | MIT (segun model card) | Hugging Face, 47 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B (segun denominacion) | no disponible | su: 0,2441; en: 0,7908 | no disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de terceros de la misma categoria.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Precision baja en el idioma objetivo: 0,2904 en GSM8K sundanés, con un intervalo de confianza al 95 % de [0,267; 0,315], lo que supone que aproximadamente siete de cada diez problemas no se resuelven correctamente.
- Tamano de datos muy reducido: 345 filas del dataset `gsm8k-su-rft-pairs` con cobertura 0,345, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al split de evaluacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, calibracion ni tasas de alucinacion; en tareas aritmeticas el evaluador solo comprueba coincidencia numerica, no la correccion del razonamiento intermedio.
- Cobertura idiomatica restringida a `su` y `en`; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de cualquier uso comercial.
- Sin cuantizaciones publicadas ni datos de despliegue en servidores de inferencia, lo que dificulta su integracion en pipelines existentes.
- La model card no documenta sesgos conocidos; al estar ajustado sobre un corpus muy pequeno y de un unico idioma, es previsible que herede los sesgos del modelo base y del dataset.
- No se han verificado los parametros del modelo; cualquier estimacion de recursos debe hacerse a partir del modelo base, no del tamano del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
