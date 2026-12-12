# RoosterCogburn77/ft-meta-adapter

## Resumen

`ft-meta-adapter` es un adaptador LoRA de rango 64 y alpha 128 sobre el modelo base `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`), desarrollado por RoosterCogburn77 para la competición White Circle Halo, pista `ft-meta`. Su proposito concreto es la generacion de SQL de solo lectura a partir de un esquema SQLite y una pregunta en lenguaje natural, evaluada mediante ejecucion verificada: una consulta cuenta como correcta unicamente si se ejecuta y devuelve las mismas filas que la consulta de referencia.

El adaptador se entrena con GRPO offline sobre trazas generadas por el propio modelo base, con un LoRA aplicado a las proyecciones de atencion y MLP de todas las capas. No se distribuye fusionado con el modelo base: el autor argumenta que una fusion en bf16 alteraria solo entre el 22 y el 48 por ciento de los pesos y redondearia los cambios a pasos enteros, por lo que el modelo fusionado no reproduciria la funcion evaluada. El repositorio ocupa 0,8 GB y contiene seis ficheros generados con PEFT 0.22.0.

La relevancia actual del adaptador es doble: por un lado, ilustra una metodologia de ajuste fino verificable por ejecucion para text-to-SQL, con intervalos de confianza pareados y pruebas de McNemar; por otro, demuestra un flujo de evaluacion reproducible sobre vLLM 0.32.0 con plantilla de chat fijada por hash y decodificacion muestreada sobre tres semillas. El modelo base es de 30B parametros y el adaptador anade 766.881.192 bytes de pesos LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128) sobre transformer `meta-models/Muse-Glimmer-30B` |
| Parametros totales | No disponible (el adaptador pesa 766.881.192 bytes; el base es de 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens en el servicio de referencia (`--max-model-len 16384`); 8.192 tokens de tope de generacion en la evaluacion |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), configuracion PEFT en JSON |
| Libreria | PEFT 0.22.0 |
| Modelo base | `meta-models/Muse-Glimmer-30B`, revision `1297fd7dfeac4598948a5d15886968435c81c2b7` |
| Dataset de entrenamiento | `RoosterCogburn77/ft-meta-grpo` (split de entrenamiento de BIRD) |
| Hash del adaptador | sha256 `3dc1151bc33c351de70fe1255d84ecbd9a8723abb22d049ef3159be893ddaa0d` |
| Hash de la plantilla de chat | sha256 `d3b1ddb2ded615b720b6d853099747af76e6a141a5f5797856b905bb0e51bc56` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado a las proyecciones de atencion y MLP de todas las capas del modelo base Muse-Glimmer 30B. El entrenamiento sigue un esquema de GRPO offline: primero se muestrean ocho completions por pregunta de entrenamiento del split de BIRD, cada una puntuada ejecutandola contra la base de datos SQLite asociada a la pregunta. Solo se conservan las preguntas informativas, es decir, aquellas con al menos una completion correcta y al menos una incorrecta; de 862 preguntas, 167 cumplen esta condicion y son las que aportan senal de preferencia.

La optimizacion usa la implementacion `scripts/training/grpo/offline.py` de Halo con la configuracion `ft_meta/configs/offline_grpo_lora_1gpu.yaml`: perdida DAPO token-mean, un suelo constante de -3,0 sobre el logaritmo de probabilidad de los tokens de una completion perdedora, termino KL hacia el modelo base con `kl_beta` 0,015 (referencia = politica con adaptadores desactivados), 16 filas acumuladas por actualizacion, tasa de aprendizaje 1,5e-5 con schedule coseno, dos epocas (154 pasos de optimizador) y semilla de entrenamiento 42. Las trazas de entrenamiento son generadas por el propio modelo, no por otro modelo planificador, y el adaptador se entrena directamente sobre el modelo base sin etapa supervisada previa.

## Capacidades

- Generacion de SQL de solo lectura a partir de un esquema SQLite y una pregunta en lenguaje natural, con el requisito de devolver exactamente las filas de la consulta de referencia.
- Razonamiento multi-paso orientado a la construccion de consultas, con plantilla de chat que fija el esfuerzo de razonamiento.
- Soporte de decodificacion muestreada (temperatura 0,7, top-p 0,95, top-k 20) y decodificacion greedy, ambas documentadas en la evaluacion.
- Servicio como adaptador LoRA en vLLM con `--enable-lora`, `--max-lora-rank 64` y parser de razonamiento `muse_glimmer`.
- Carga mediante transformers y PEFT con `PeftModel.from_pretrained`.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.
- No se documentan capacidades de vision, audio, tool calling generico ni agentes fuera del dominio text-to-SQL.

## Casos de uso

- Generacion de consultas SQL en asistentes de analitica de datos: el adaptador recibe un esquema SQLite y una pregunta en ingles y produce una unica consulta de solo lectura, adecuada para integrarse en un asistente que valida la consulta ejecutandola antes de mostrarla.
- Evaluacion reproducible de text-to-SQL en investigacion: el comando `ft_meta/jobs/eval_public.sh` permite comparar el modelo base y el adaptador sobre las mismas preguntas con intervalos pareados y prueba de McNemar, util para publicar resultados verificables.
- Punto de partida para ajuste fino en dominios verticales: al ser un LoRA de rango 64 sobre un base de 30B, sirve como inicializacion para adaptar text-to-SQL a esquemas empresariales concretos sin reentrenar el modelo completo.
- Servicio en produccion con vLLM y multiples adaptadores: la linea de servicio documentada usa `--max-loras 2`, lo que permite mantener el base y el adaptador cargados simultaneamente y enrutar peticiones por nombre de modelo (`base` o `grpo_ep2`).
- Benchmarking interno de pipelines text-to-SQL: el adaptador y su conjunto de evaluacion (BIRD dev, Spider ood_real probe y B4 v3 parametric) permiten medir regresiones en la generacion de SQL con criterios de ejecucion exacta.
- Reproducibilidad de experimentos de RL: el repositorio fija el hash de la plantilla de chat y del adaptador, lo que facilita replicar la evaluacion en entornos sin token y con escritura limitada a `/tmp`.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor, con decodificacion muestreada en tres semillas (42, 137, 2026), temperatura 0,7, top-p 0,95, top-k 20, tope de 8.192 tokens, una H200 con vLLM 0.32.0:

| Punto | Baseline | Con el adaptador | Diferencia | Intervalo 95 % pareado | Pares con un solo acierto | McNemar exacto p |
|---|---|---|---|---|---|---|
| BIRD dev, tres semillas | 0,444444 | 0,477778 | +3,33 pp | +0,56 a +7,22 pp | 8 a favor, 2 en contra | 0,109 |
| Spider ood_real probe, tres semillas | 0,813333 | 0,866667 | +5,33 pp | +0,67 a +10,67 pp | 10 a favor, 2 en contra | 0,039 |
| B4 v3 parametric, tres semillas | 0,99537 | 1,0 | +0,46 pp | 0,00 a +1,39 pp | 1 a favor, 0 en contra | 1,0 |
| BIRD dev, greedy | 0,416667 | 0,483333 | +6,67 pp | No disponible | No disponible | No disponible |
| Spider ood_real probe, greedy | 0,82 | 0,82 | 0,00 pp | No disponible | No disponible | No disponible |
| B4 v3 parametric, greedy | 0,986111 | 0,986111 | 0,00 pp | No disponible | No disponible | No disponible |

Reejecucion publica del comando de evaluacion por un usuario sin token (Hugging Face Jobs `6b1892a66c8590431152ce2f`, 8 de diciembre de 2026):

| Punto | Baseline | Con el adaptador | Diferencia | Intervalo 95 % pareado |
|---|---|---|---|---|
| BIRD dev, tres semillas | 0,438889 | 0,461111 | +2,22 pp | -1,67 a +6,11 pp |
| Spider ood_real probe, tres semillas | No disponible en el extracto | No disponible en el extracto | No disponible | No disponible |

## Requisitos de hardware

- El adaptador pesa 766.881.192 bytes (aproximadamente 0,77 GB) y requiere cargar el modelo base Muse-Glimmer 30B, por lo que la VRAM necesaria la determina el base, no el adaptador.
- La evaluacion de referencia se ejecuto en una GPU H200 con vLLM 0.32.0.
- No se documentan requisitos de VRAM para consumer GPU; con un base de 30B, la inferencia en GPUs de consumo requeriria cuantizacion del base, no documentada en el repositorio.
- Despliegue documentado: `vllm serve meta-models/Muse-Glimmer-30B --revision 1297fd7dfeac4598948a5d15886968435c81c2b7 --enable-lora --max-lora-rank 64 --lora-modules grpo_ep2=RoosterCogburn77/ft-meta-adapter --chat-template chat_template.jinja --reasoning-parser muse_glimmer --tool-call-parser muse_glimmer --served-model-name base --max-model-len 16384`.
- Despliegue alternativo: transformers con PEFT, cargando el base en la revision fijada y envolviendolo con `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros adaptadores text-to-SQL comparables en la informacion proporcionada. La comparacion interna disponible es contra el propio modelo base sin adaptador, cuyos resultados se recogen en la seccion de benchmarks.

| Modelo | Parametros | Contexto | BIRD dev (muestreado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ft-meta-adapter` (este) | LoRA sobre base 30B | 16.384 tokens en servicio | 0,477778 | Apache 2.0 | Hugging Face |
| `meta-models/Muse-Glimmer-30B` (base) | 30B | 16.384 tokens en servicio | 0,444444 | No disponible | Hugging Face |
| Otros adaptadores text-to-SQL | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no debe fusionarse con el modelo base: el autor documenta que una fusion en bf16 cambiaria solo entre el 22 y el 48 por ciento de los pesos y redondearia los cambios a pasos enteros, por lo que el modelo fusionado no reproduciria la funcion evaluada.
- La evaluacion se limita al dominio text-to-SQL sobre SQLite; no se documentan capacidades generales de generacion, codigo, matematicas, vision o audio.
- El unico idioma declarado es el ingles.
- La mejora en BIRD dev con decodificacion muestreada no alcanza significacion estadistica al 5 por ciento (McNemar p = 0,109); la mejora en Spider ood_real probe si la alcanza (p = 0,039), y la reejecucion publica del comando de evaluacion produce un intervalo pareado que incluye el cero en BIRD dev (-1,67 a +6,11 pp).
- La plantilla de chat esta fijada por hash; usar otra plantilla puede alterar los resultados medidos.
- El repositorio no contiene estado de entrenamiento, solo los seis ficheros del adaptador.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas; el riesgo de alucinacion en SQL se mitiga parcialmente mediante verificacion por ejecucion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene licencia no disponible en la informacion proporcionada, lo que debe verificarse antes de un despliegue en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/RoosterCogburn77/ft-meta-adapter
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/RoosterCogburn77/ft-meta-grpo
- Competicion White Circle Halo: no disponible
- Repositorio Halo (`scripts/training/grpo/offline.py`): no disponible
- Paper o blog del adaptador: no disponible
- Demo: no disponible
