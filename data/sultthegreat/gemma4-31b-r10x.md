# sultthegreat/gemma4-31b-r10x

## Resumen

Gemma-4-31B dense R10X es una cuantizacion del modelo `google/gemma-4-31B-it` realizada por el usuario sultthegreat, publicada bajo el identificador `sultthegreat/gemma4-31b-r10x`. Se trata de un checkpoint derivado que aplica una receta de cuantizacion propietaria denominada R10X, basada en una estructura de retícula diádica (dyadic-lattice) y orientada a reducir el peso del modelo original desde aproximadamente 62,5 GB hasta unos 25 GB, es decir, una compresion de en torno a 2,5 veces.

El modelo base es un transformer denso de 60 capas ocultas, segun se indica en la model card, y esta orientado a tareas de generacion de texto en ingles. La relevancia de esta publicacion no reside en el modelo en si, sino en el ejercicio de compresion: el autor publica mediciones de calidad emparejadas estudiante/profesor sobre conjuntos de prompts reservados, junto con registros de velocidad y advertencias explicitas sobre las limitaciones del artefacto.

Conviene subrayar desde el principio que el propio autor describe el checkpoint como un artefacto de calidad para hardware modesto y no como un modelo de chat interactivo, dado que la velocidad de decodificacion medida es de 0,1153 tok/s en dos GPUs de 8 GiB. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks estandar es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 60 capas ocultas (segun model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | R10X (reticula diadica, `use_r10x=true`, `use_r10x_full=true`) |
| Idiomas soportados | en (ingles) |
| Licencia | other (pesos bajo Google Gemma Terms; codigo, docs y datos de benchmark bajo MIT) |
| Formato de pesos | no disponible (libreria candle; el modelo base no se redistribuye) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es, segun la informacion proporcionada, un transformer denso con 60 capas ocultas. No se dispone de datos sobre el numero de parametros totales, la longitud de contexto nativa, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se detalla la innovacion arquitectonica del modelo original.

La contribucion de esta publicacion es la receta de cuantizacion R10X, descrita como una retícula diadica con `use_r10x_full=true`, `ssm_mode=false` y sin capas expertas de doble pasada. El autor indica que la receta se documenta en el repositorio de publicacion, no en la model card. El proceso de verificacion compara el estudiante cuantizado con el profesor BF16 sobre los mismos tokens, con el profesor cargado mediante mmap por tensor para evitar el agotamiento de RAM del host. La calibracion se realizo, segun se menciona, sobre un corpus denominado Ising, sin que se detalle su composicion.

## Capacidades

- Generacion de texto en ingles: el modelo hereda las capacidades del base `gemma-4-31B-it`, aunque la model card no las enumera.
- Razonamiento y comprension de lenguaje: no documentado de forma explicita en la informacion disponible.
- Generacion de codigo y matematicas: no documentado en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para estudiar el impacto de la receta R10X sobre la perplejidad y la divergencia KL frente al profesor BF16, usando los conjuntos `verify.json`, `verify14.json` y `verify_v2.json`.
- Investigacion sobre compresion extrema en hardware de gama baja: permite experimentar con modelos de gran tamano en configuraciones de dos GPUs de 8 GiB, aceptando velocidades de decodificacion muy reducidas.
- Generacion por lotes no interactiva: dado su throughput de 0,1153 tok/s, resulta adecuado para procesos offline donde la latencia no es critica y prima la fidelidad al profesor.
- Reproduccion de experimentos de calibracion: el autor publica los logs y el procedimiento en `docs/REPRODUCIBILITY.md`, lo que facilita replicar el pipeline con el snapshot local del modelo base.
- Estudio de artefactos de medida: los valores de `final_h_cos` documentados como artefacto del denominador del wrapper permiten analizar errores de instrumentacion en pipelines de verificacion.
- Docencia y formacion: util como caso practico de cuantizacion con retícula diadica y de las advertencias metodologicas asociadas (perplejidades no comparables entre ejecuciones, efectos de regularizacion en muestras pequenas).

## Benchmarks y rendimiento

Los unicos datos disponibles son las mediciones internas del autor sobre prompts reservados, emparejadas estudiante/profesor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Ejecucion de 60 prompts (`verify_v2.json`):

| Metrica | Estudiante R10X | Profesor BF16 |
|---|---:|---:|
| Perplejidad de respuesta | 23,46 | 27,01 |
| Top1 / Top5 | 87,84% / 97,03% | no disponible |
| KL(GT) | 0,5325 | no disponible |

Ejecucion de 6 secuencias (`verify.json`):

| Metrica | Estudiante R10X | Profesor BF16 |
|---|---:|---:|
| Perplejidad de respuesta | 99,26 | 110,28 |
| Top1 / Top5 | 82,77% / 94,93% | no disponible |
| KL(GT) | 0,8140 | no disponible |
| final_h_cos | 0,9499 | no disponible |

Ejecucion de 14 secuencias (`verify14.json`):

| Metrica | Estudiante R10X | Profesor BF16 |
|---|---:|---:|
| Perplejidad de respuesta | 53,14 | 58,64 |
| Top1 / Top5 | 84,27% / 96,11% | no disponible |
| KL(GT) | 0,6789 | no disponible |

El autor advierte que las perplejidades no son comparables entre ejecuciones (distintos conjuntos de tokens) y que una perplejidad del estudiante inferior a la del profesor refleja un efecto de regularizacion en muestras pequenas, no una superioridad sobre BF16. La lectura respaldada es que la calidad se mantiene con una compresion de aproximadamente 2,5 veces (de 62,5 GB a 25 GB) en los prompts evaluados.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa unos 25 GB; en la prueba de generacion se ejecuto en 2 GPUs de 8 GiB con un pool de slabs presupuestado. Un presupuesto de 6144 MB (`QNEST_DENSE_BUDGET_MB=6144`) provoca OOM en tarjetas de 8 GiB.
- GPUs recomendadas: no se especifican modelos concretos; la medicion se realizo en 2 GPUs de 8 GiB. No hay datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU de 8 GiB, con limitaciones severas de velocidad.
- Opciones de despliegue: motores candle compilados con `--features cuda`; variables de entorno `QNEST_DENSE_LAZY=1` y `QNEST_DENSE_BUDGET_MB`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: carga de 64,14 s, prefill de 10,31 s para 40 tokens y decodificacion de 416,23 s para 48 tokens, equivalente a 0,1153 tok/s. En la ejecucion de 6 secuencias previa a la correccion del pool de slabs se midio 0,049 tok/s con una carga de 344,5 s desde HDD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sultthegreat/gemma4-31b-r10x | no disponible | no disponible | PPL 23,46 en 60 prompts reservados | Gemma Terms (pesos) / MIT (codigo) | Hugging Face, 0 descargas |
| google/gemma-4-31B-it (BF16) | no disponible | no disponible | PPL 27,01 en el mismo conjunto | Gemma Terms | Modelo base, no redistribuido aqui |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Velocidad muy reducida: 0,1153 tok/s en 2 GPUs de 8 GiB; el autor lo describe como artefacto de calidad, no como modelo de chat interactivo.
- Perplejidades no comparables entre ejecuciones: cada conjunto de verificacion usa tokens distintos.
- La perplejidad del estudiante inferior a la del profesor no debe interpretarse como superioridad sobre BF16; es un efecto de regularizacion en muestras pequenas.
- Artefacto conocido en `final_h_cos`: los valores 0,019 y 0,020 en `verify14.json` y `verify_v2.json` son un artefacto del denominador del wrapper; debe usarse el valor de 0,9499 de la ejecucion de 6 secuencias.
- Requiere el snapshot local de `google/gemma-4-31B-it`, que no se redistribuye con este checkpoint.
- Los pesos estan sujetos a los Google Gemma Terms, con posibles restricciones para uso comercial; el codigo, la documentacion y los datos de benchmark son MIT.
- Idioma limitado al ingles segun el campo `language`.
- Sin datos publicados sobre sesgos, riesgo de alucinacion, longitud de contexto efectiva ni comportamiento en produccion.
- Sin resultados en benchmarks estandar, por lo que no es posible situar el modelo frente a alternativas de forma objetiva.
- Cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sultthegreat/gemma4-31b-r10x
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de publicacion: no disponible como URL en la informacion proporcionada (se menciona `docs/REPRODUCIBILITY.md` dentro del mismo)
- Logs y artefactos citados: `teacher_v2_profile.json`, `gemma-teacher-v2.log`, `gen24a.log`, `gen-pool23.log`, `verify.json`, `verify14.json`, `verify_v2.json`, `eval_prompts_v2.json` (referenciados en la model card, sin URL directa)
- Paper, blog o demo: no disponible
