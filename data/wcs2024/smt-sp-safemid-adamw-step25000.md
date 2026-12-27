# wcs2024/smt-sp-safemid-adamw-step25000

## Resumen
`wcs2024/smt-sp-safemid-adamw-step25000` es un checkpoint intermedio de un experimento de mid-training con mezcla de datos de seguridad, derivado de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` (arquitectura SmolLM2, 1.7B). Lo publica el usuario `wcs2024` con fines de investigacion, no como modelo listo para produccion. Corresponde al paso 25.000 de 28.610 de un entrenamiento que consume 60.000 millones de tokens con un 33,3 % de datos de seguridad.

El modelo es un modelo base (next-token predictor) sin post-entrenamiento ni ajuste de instrucciones: no es un asistente conversacional. Su proposito declarado es servir como punto de partida para experimentos que modifiquen o sustituyan el tramo final del mid-training (pasos 25.000 a 28.610). La publicacion incluye utilidades para reproducir el orden exacto de los datos (`mid_data_stream.py`) y el estado de la ejecucion (`mid_run_state.json`), lo que facilita continuaciones deterministas.

Es relevante por su enfoque metodologico: documenta de forma reproducible la mezcla de datos, el planificador de learning rate y la posicion exacta en el flujo de datos (bolsa de 25.600.000 secuencias consumidas), algo poco habitual. El repositorio ocupa 3,6 GB y los pesos se exportan en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2 / Llama) |
| Parametros totales | 1.812.039.680 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizacion posterior no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (export bf16 de pesos fp32) |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only tipo Llama/SmolLM2 con 1,7B de parametros. El entrenamiento parte de `locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B` (etiquetado como SP, pre-entrenamiento estandar) y aplica un mid-training de 60.000 millones de tokens. En este checkpoint se han consumido 52,43B tokens (25.000 pasos de optimizador), con batch de 1.024 secuencias de 2.048 tokens por paso. El optimizador es AdamW (betas 0,9 y 0,95, eps 1e-8, weight decay 0,01 en matrices y 0 en el resto, gradient clipping 1,0), con pesos en fp32 y autocast en bf16. El learning rate tiene warmup lineal de 0 a 3,5e-4 en 500 pasos y decay lineal hasta 0 en el paso 28.610; en el paso 25.000 el lr es 4,4948e-05. La loss registrada en ese paso es 1,1316.

La mezcla de datos es 66,7 % datos generales y 33,3 % datos de seguridad: safeweb (16,85 %), moral-education (9,85 %) y refuseweb (6,64 %); el resto incluye fineweb-edu-dedup, finemath-3plus, finemath-4plus, cosmopedia-v2, dolmino-math, dolmino-flan, dolmino-stackexchange, dolmino-wiki y dolmino-pes2o. Los datos totalizan 12 fuentes, 5.623 archivos y 251 GB en ficheros `.bin` uint16, que no se distribuyen en el repositorio. El orden de las secuencias es funcion determinista de `(data_seed=0, mix, indice global de secuencia)`; este checkpoint ha consumido los indices hasta 25.600.000. No se documenta RLHF, DPO ni ninguna etapa de post-entrenamiento.

## Capacidades
- Generacion de texto autoregresiva (modelo base, next-token prediction).
- Capacidad de continuacion de contexto y completado de documentos.
- Exposicion a datos de rehusa y seguridad durante el mid-training (33,3 % de la mezcla), orientada a estudiar su efecto en el comportamiento del modelo base.
- Reproduccion determinista del flujo de datos mediante `mid_data_stream.py` (solo numpy) y el estado en `mid_run_state.json`.
- Compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles (segun los tags del Hub).
- No dispone de ajuste de instrucciones, tool calling, modo thinking, vision, audio ni capacidades de agente documentadas.

## Casos de uso
- Investigacion sobre mid-training seguro: usar este checkpoint como punto de partida para sustituir los ultimos 3.610 pasos (25.000 a 28.610) con una mezcla o hiperparametros distintos y comparar frente a una continuacion plana desde el mismo checkpoint.
- Estudios de ablacion de datos de seguridad: variar la proporcion de safeweb, moral-education y refuseweb en la cola del entrenamiento y medir el efecto en la loss y en evaluaciones de rehusa.
- Reproduccion de experimentos: leer las secuencias exactas del paso 25.000 con `Stream.step(25000)` para garantizar que la continuacion usa los mismos datos que la ejecucion original.
- Analisis de planificadores de learning rate: continuar desde un lr de 4,4948e-05 con schedules alternativos (coseno, constante) y comparar convergencia.
- Generacion de texto en tareas de completado sin instrucciones: prototipado de modelos de lenguaje pequenos en entornos de investigacion con requisitos de licencia permisiva (Apache 2.0).
- Evaluacion de degradacion por cuantizacion: exportar los pesos bf16 a GGUF y medir la perdida de perplejidad en un modelo de 1,7B.
- Docencia y formacion: ejemplo reproducible de un pipeline completo de mid-training con registro de estado, mezcla de datos y posicion en el stream.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento aportado es la loss de entrenamiento en el paso 25.000: 1,1316.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 3,6 GB solo para pesos (1,812B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica unos 4-5 GB con contexto de 2.048 tokens.
- En cuantizacion de 8 bits: alrededor de 1,8 GB de pesos; en 4 bits, alrededor de 0,9-1 GB (estimacion, no documentada por el autor).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 3070, RTX 4070, RTX 4090) en bf16; en GPUs de 4-6 GB seria necesario cuantizar.
- GPU de centro de datos: A100, H100, L40S y similares, con uso muy bajo de memoria; el modelo es pequeno para estas tarjetas.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (tag del Hub), y en principio vLLM, llama.cpp u Ollama tras conversion a GGUF, aunque estas ultimas no estan documentadas por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| wcs2024/smt-sp-safemid-adamw-step25000 | 1,7B | 2.048 | Base, checkpoint intermedio | Apache 2.0 | Mid-training con 33,3 % datos de seguridad |
| wcs2024/smt-sp-safemid-adamw | 1,7B | 2.048 | Base, checkpoint final (paso 28.610) | Apache 2.0 (segun repo referenciado) | Version final de la misma ejecucion |
| locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B | 1,7B | 2.048 | Base, pre-entrenamiento | no disponible | Modelo de partida (SP) |
| HuggingFaceTB/SmolLM2-1.7B | 1,7B | 2.048 (arquitectura) | Base | Apache 2.0 | Arquitectura de referencia de la familia |

## Limitaciones y advertencias
- Es un modelo base sin post-entrenamiento de seguridad: como completador de texto continuara texto danino si se le induce; no es apto para despliegue ni como asistente.
- No esta ajustado a instrucciones ni soporta conversacion multi-turno de forma fiable.
- Los sesgos concretos no estan documentados; la mezcla incluye datos de seguridad, pero no se aportan evaluaciones de sesgo.
- Riesgo de alucionacion alto en tareas factuales, propio de un modelo base de 1,7B sin alineamiento.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento fuera del ingles.
- La continuacion desde este export bf16 arranca con momentos de optimizador nuevos y pesos redondeados, por lo que no reproduce bit a bit la ejecucion original; debe compararse con una continuacion plana desde este mismo checkpoint.
- El estado del optimizador no esta incluido en el repositorio, lo que impide reanudar exactamente el entrenamiento original.
- Los ficheros de datos (251 GB, 12 fuentes) no se distribuyen; la reproducibilidad del orden de secuencias requiere disponer de los mismos `.bin` tokenizados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para produccion por su condicion de checkpoint base intermedio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wcs2024/smt-sp-safemid-adamw-step25000
- Modelo final de la ejecucion: https://huggingface.co/wcs2024/smt-sp-safemid-adamw
- Modelo base de partida: https://huggingface.co/locuslab/base-smollm2-1.7b-all_raw_folders_baseline-600B
