# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste de preferencias nativo (configuracion de serie `s01c_language_medium`) orientado a mejorar el rendimiento en tareas de razonamiento aritmetico (GSM8K) en una lengua de bajos recursos etiquetada como `su`, con el ingles como referencia de regresion.

El modelo se distribuye como adaptador LoRA entrenado con `lora_r=16`, `lora_alpha=32` y modulos lineales completos, sobre un conjunto de 345 pares de preferencia del dataset `sanggusti/gsm8k-su-rft-pairs`. Su relevancia es fundamentalmente investigadora: documenta una mejora medible de +4,17 puntos de exactitud en `su` (de 0,2441 a 0,2858) sin degradar el ingles, que sube +2,12 puntos (de 0,7908 a 0,8120). No es un modelo de proposito general, sino un artefacto de investigacion reproducible con hiperparametros y revisiones de datos fijadas.

El checkpoint se publica bajo licencia MIT, en formato `safetensors` con libreria `transformers`, y esta etiquetado como compatible con endpoints. El tamano del repositorio es de 3,9 GB, aunque el recuento de parametros no esta verificado y no debe inferirse de ese dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `qwen3_5_text`), ajuste fino con adaptador LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (recuento sin verificar; no inferir del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como spec del modelo; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (lengua de bajos recursos, segun la model card); evaluacion de regresion en ingles |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5, y se ajusta mediante DPO (Direct Preference Optimization) con funcion de perdida sigmoide (`loss_types: ['sigmoid']`). El entrenamiento emplea LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a` y `in_proj_b`, lo que sugiere que el modelo base incorpora componentes de atencion lineal o hibrida ademas de la atencion estandar.

Los hiperparametros documentados son: `learning_rate` 5e-06, `beta` 0,1, 3 epocas, `batch_size` 4 con `per_device_batch_size` 1 y `gradient_accumulation_steps` 4, planificador coseno con `warmup_ratio` 0,03 y `scheduler_num_cycles` 0,5, `max_grad_norm` 1,0, `weight_decay` 0,0, `max_length` 3072 con `truncation_mode` `keep_end` y `train_on_inputs: True`. La semilla es 22. Los datos provienen de `sanggusti/gsm8k-su-rft-pairs` en la revision `3dd765e0105497c49c4352713cac1dffc24f576e`, con 345 filas y una cobertura de 0,345.

## Capacidades

- Generacion de texto conversacional en el idioma `su`, orientada a la resolucion de problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos en el dominio GSM8K, con evaluacion mediante el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens maximos.
- Capacidad de regresion en ingles: el checkpoint mantiene y mejora ligeramente el rendimiento del modelo base en `gsm8k-en` (+2,12 puntos).
- Ajuste por preferencias: el checkpoint esta optimizado para alinear las respuestas con pares de preferencia del dataset de entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta soporte multilingue mas alla de `su` e ingles.

## Casos de uso

- Investigacion sobre ajuste de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 22, revisiones de datos fijadas) para medir el efecto de DPO sigmoide sobre un modelo base de 2B en `su`, con deltas de exactitud documentados frente al base.
- Evaluacion de regresion multilingue: permite comprobar que el ajuste en `su` no degrada el ingles, usando `sanggusti/gsm8k-en@7b1298ef` como conjunto de control con 1319 ejemplos.
- Reproduccion de experimentos academicos: los hiperparametros completos, la configuracion de serie (`configs/series/s01c_language_medium.yaml`) y el registro de experimentos (`docs/experiments.md`, seccion 3) permiten replicar el entrenamiento y auditar la linea de linaje.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre `Qwen/Qwen3.5-2B` con licencia MIT, puede servir como inicializacion para experimentos adicionales de DPO o RFT en el mismo idioma.
- Analisis de comportamiento de modelos pequenos en matematicas: con una exactitud de 0,2858 en `su` y 0,8120 en ingles, el checkpoint es util para estudiar la brecha de rendimiento entre lenguas de bajos recursos y lenguas de altos recursos en tareas aritmeticas.
- Validacion de pipelines de evaluacion: el scorer `numeric_match_locale` con intervalos de Wilson al 95% y temperatura 0,0 constituye una referencia para probar herramientas de evaluacion de modelos en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, maximo de 2048 tokens. Intervalos de confianza de Wilson al 95%. La referencia base es el modelo base fijado, evaluado en la misma particion; el delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8120 [0,790; 0,832] | 1319 | 0,7908 | +2,12 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO-sigmoide nativo | 0,2858 [0,262; 0,311] | 1319 | 0,2441 | +4,17 | `sanggusti/gsm8k-su@f1708e79` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio (3,9 GB).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se publica con libreria `transformers` y etiqueta `endpoints_compatible`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de referencia documentado es el modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora +4,17 puntos en `su` y +2,12 puntos en ingles.

| Modelo | Parametros | Contexto | Exactitud en `su` | Exactitud en `en` | Licencia |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2` | No disponible | No disponible (entrenamiento a 3072) | 0,2858 | 0,8120 | MIT |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,2441 | 0,7908 | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica que se trata de un "research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para uso en produccion.
- Exactitud baja en el idioma objetivo: 0,2858 en `su` implica que aproximadamente el 71% de los problemas GSM8K evaluados no se resuelven correctamente.
- Cobertura de datos limitada: el conjunto de entrenamiento tiene 345 filas con cobertura 0,345, lo que restringe la generalizacion.
- Riesgo de alucinacion: no se documenta ninguna evaluacion especifica de alucinacion ni de fidelidad factual.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque la model card no detalla condiciones adicionales del modelo base `Qwen/Qwen3.5-2B`.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto nativa del modelo; el entrenamiento se trunca a 3072 tokens con `keep_end`, y solo se evaluan `su` e ingles.
- Recuento de parametros sin verificar: no debe inferirse el tamano de pesos ni los requisitos de VRAM a partir del tamano del repositorio.
- Sin datos de despliegue: no hay informacion sobre cuantizacion, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
