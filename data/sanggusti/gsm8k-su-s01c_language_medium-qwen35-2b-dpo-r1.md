# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativo (`s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el sundanés (`su`), una lengua regional de Indonesia. El objetivo declarado es mejorar el rendimiento aritmetico del modelo base en tareas tipo GSM8K cuando se evalua en sundanés, sin degradar el rendimiento en ingles.

El ajuste se realizo con LoRA sobre todos los modulos lineales (`all-linear`, r=16, alpha=32) y un conjunto de datos de pares de preferencia derivado de `sanggusti/gsm8k-su-rft-pairs` (345 filas). El resultado publicado en la model card es un incremento de +5,61 puntos de exactitud en sundanés (de 0,2441 a 0,3002) y de +2,81 puntos en ingles (de 0,7908 a 0,8188) frente al base evaluado en las mismas particiones. Es, por tanto, un artefacto de investigacion pequeno, reproducible y con licencia MIT, relevante para quienes trabajan en adaptacion de modelos a lenguas de bajos recursos con tecnicas de alineamiento ligeras.

Conviene subrayar que el autor lo etiqueta explicitamente como `research artifact` y que la exactitud absoluta en sundanés sigue siendo baja (30,02 %), lo que lo sitúa como una linea base experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, segun el tag `qwen3_5_text`); ajuste fino con adaptadores LoRA |
| Parametros totales | No disponible (el recuento de parametros de la tarjeta esta sin verificar y no debe inferirse del tamano del repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como spec oficial; la configuracion de entrenamiento usa `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en `safetensors`; no se distribuyen variantes GGUF ni cuantizadas) |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo del ajuste; ingles como idioma de regresion evaluado |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador/ajuste fino del modelo base `Qwen/Qwen3.5-2B`, que pertenece a la familia Qwen3.5 de arquitectura transformer decoder-only para generacion de texto (tag `qwen3_5_text`). El ajuste se realizo mediante LoRA con rango 16, alpha 32 y dropout 0,05, aplicado a todos los modulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de entrada de una capa recurrente o de estado (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que sugiere que el bloque base incorpora componentes de atencion lineal o hibrida ademas de atencion estandar. La presencia de `in_proj_qkv` y `in_proj_z` es consistente con mecanismos de tipo Mamba/Gated DeltaNet, aunque la model card no lo detalla.

El entrenamiento uso DPO con funcion de perdida sigmoid (`loss_types: ['sigmoid']`), beta 0,1, learning rate 5e-06 con scheduler coseno (0,5 ciclos, warmup 0,03), 3 epocas, batch efectivo de 16 (batch_size 4 con acumulacion de gradiente 4, `per_device_batch_size` 1), `max_grad_norm` 1,0, `weight_decay` 0,0 y `train_on_inputs` activado con truncado `keep_end` y longitud maxima de 3072 tokens. El dataset de preferencias es `sanggusti/gsm8k-su-rft-pairs` en la revision `3dd765e0105497c49c4352713cac1dffc24f576e`, con 345 filas (cobertura 0,345). La semilla del experimento es 11.

La evaluacion se realizo con el scorer `numeric_match_locale`, decodificacion greedy (temperatura 0,0) y un maximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional en formato chat (`conversational`), heredada del modelo base.
- Razonamiento aritmetico de tipo GSM8K, con mejora medida en sundanés y en ingles tras el ajuste DPO.
- Comprension y generacion en sundanés (`su`), idioma objetivo del ajuste.
- Mantenimiento del rendimiento en ingles: la evaluacion de regresion muestra una mejora de +2,81 puntos en lugar de degradacion.
- Alineamiento por preferencias: el checkpoint esta optimizado para preferir respuestas correctas frente a incorrectas en el dataset de pares.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- **Investigacion en alineamiento para lenguas de bajos recursos**: el checkpoint sirve como punto de partida reproducible para experimentos de DPO sobre sundanés, con hiperparametros, semilla y revisiones de dataset documentados en la model card. Es adecuado porque el autor publica la configuracion completa de la serie `s01c_language_medium`.
- **Linea base para comparar tecnicas de preferencia**: al existir un delta medido frente al base (+5,61 puntos en `su`, +2,81 en `en`) con intervalos de Wilson, se puede usar como referencia para evaluar otras tecnicas (ORPO, KTO, RLHF) sobre el mismo dataset de pares.
- **Prototipos de tutoria matematica en sundanés**: el modelo puede generar explicaciones paso a paso para problemas aritmeticos escolares en sundanés, aunque con una exactitud del 30 % requiere supervision humana o verificacion automatica antes de mostrarse a usuarios finales.
- **Evaluacion de regresion multilingue**: util para medir si un ajuste especifico en una lengua de bajos recursos degrada el rendimiento en ingles; la propia model card reporta la metrica de regresion, lo que facilita integrarlo en pipelines de evaluacion continua.
- **Generacion de respuestas en formato conversacional**: al estar etiquetado como `conversational`, puede desplegarse detras de una API compatible con endpoints para pruebas de chat en sundanés, con fines de recogida de datos o evaluacion cualitativa.
- **Ajuste adicional (segunda fase)**: al ser un adaptador LoRA sobre Qwen3.5-2B, puede servir como inicializacion para un nuevo ciclo de DPO o SFT con mas datos, aprovechando que el coste de entrenamiento es bajo (345 filas, 3 epocas, batch efectivo 16).
- **Analisis de sesgos linguisticos**: permite estudiar como un modelo predominantemente angloparlante se comporta en una lengua regional tras un ajuste ligero, util para trabajos sobre equidad linguistica.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %):

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| `en` | Regresion en ingles, checkpoint DPO | 0,8188 [0,797, 0,839] | 1319 | 0,7908 | +2,81 |
| `su` | Checkpoint DPO-sigmoid nativo | 0,3002 [0,276, 0,326] | 1319 | 0,2441 | +5,61 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma oficial; el autor no publica el numero de parametros verificados ni recomienda configuracion de inferencia. El tamano del repositorio es de 3,9 GB, dato que incluye pesos y posibles artefactos del adaptador, pero no debe usarse para inferir VRAM.
- **GPU recomendadas**: no disponibles en la informacion proporcionada.
- **Compatibilidad con GPU de consumo**: no confirmada; al tratarse de un modelo de la familia Qwen3.5-2B, es plausible que quepa en GPU de consumo, pero no hay dato publicado que lo verifique.
- **Opciones de despliegue**: la model card indica `library_name: transformers` y el tag `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos GGUF.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna del propio estudio, el unico punto de comparacion documentado es el modelo base `Qwen/Qwen3.5-2B`, frente al que el checkpoint mejora +5,61 puntos en sundanés y +2,81 en ingles.

| Modelo | Parametros | Contexto | Exactitud `su` | Exactitud `en` | Licencia |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1` | No disponible | No disponible (entrenamiento a 3072) | 0,3002 | 0,8188 | MIT |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,2441 | 0,7908 | No disponible en esta ficha |

## Limitaciones y advertencias

- **Exactitud absoluta baja en sundanés**: 30,02 % en GSM8K `su`, insuficiente para uso autonomo en produccion sin verificacion.
- **Artefacto de investigacion**: el autor lo declara explicitamente como `research artifact` y remite a los informes del estudio para conocer el alcance; no hay garantia de robustez fuera del dominio GSM8K.
- **Dataset de entrenamiento muy pequeno**: 345 filas de pares de preferencia, lo que limita la generalizacion y aumenta el riesgo de sobreajuste a ese conjunto.
- **Riesgo de alucinacion**: inherente a los modelos generativos de este tamano; en tareas aritmeticas puede producir cadenas de razonamiento plausibles pero incorrectas.
- **Idiomas**: solo se documenta sundanés (`su`) como idioma objetivo e ingles como regresion; el comportamiento en otras lenguas no esta evaluado.
- **Sesgos**: no se documentan analisis de sesgo en la informacion disponible.
- **Licencia**: MIT, permisiva para uso comercial, pero al derivar de `Qwen/Qwen3.5-2B` conviene verificar la licencia del modelo base antes de un despliegue comercial.
- **Formato de pesos**: solo `safetensors`; no hay variantes cuantizadas ni GGUF publicadas, lo que limita el despliegue en entornos sin GPU.
- **Contexto**: la longitud de contexto oficial del modelo base no se detalla en la model card; el valor de 3072 corresponde a la configuracion de entrenamiento, no a una spec de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de pares de preferencia: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
