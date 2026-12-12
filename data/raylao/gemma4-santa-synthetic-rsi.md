# raylao/gemma4-santa-synthetic-rsi

## Resumen

Gemma 4 Santa synthetic verifier rejection-sampling RSI es un ajuste fino (fine-tuning) del modelo base `google/gemma-4-26B-A4B-it`, desarrollado por el usuario raylao para la competicion White Circle Halo. El modelo esta especializado en la resolucion de puzles sinteticos mediante la generacion de programas de registro (register programs), un dominio muy acotado que no cubre propositos generales. Su relevancia es limitada: se trata de un artefacto de investigacion orientado a una competicion concreta, no de un modelo de proposito general.

El entrenamiento combina una primera fase de SFT con LoRA sobre trayectorias (120 pasos, semilla 42), seguida de rejection sampling con un verificador sobre prompts sinteticos nuevos y varias fases encadenadas de SFT ponderado por preferencias (etapas 2, 3, 7, 8 y 9), ademas de un promediado de pesos (soup78) y una rama "moonshot" con muestreo estratificado. Todo el proceso se apoya en datos sinteticos generados por el propio autor, sin incluir puzles reales de la competicion ni de practica.

El resultado adoptado es el checkpoint de la etapa 9, que alcanza una tasa de resolucion greedy del 39,4 % (113/384) sobre un conjunto de validacion de tres semillas, partiendo de un 1,6 % (6/384) del modelo base. La tasa de coincidencia exacta es 0, lo que indica que el modelo resuelve puzles pero no reproduce exactamente las soluciones de referencia. El modelo se distribuye bajo licencia Apache 2.0 con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base Gemma 4; detalles no disponibles) |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | no disponible (el nombre del modelo base sugiere una variante A4B, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it` y conserva su arquitectura transformer, si bien la informacion proporcionada no detalla la configuracion interna (numero de capas, dimension del modelo, mecanismo de atencion ni si emplea mezcla de expertos). El ajuste se realiza mediante LoRA en varias etapas encadenadas: la etapa 1 entrena sobre trayectorias SFT (120 pasos, semilla 42); las etapas 2 y 3 aplican rejection sampling con un verificador sobre prompts sinteticos nuevos y entrenan 24 pasos cada una sobre el modelo fusionado de la etapa anterior.

Las etapas 7 y 8 aplican SFT ponderado por preferencias (no DPO): las trayectorias elegidas por el verificador reciben peso x4 si existe un "casi acierto" con el mismo prompt y x2 en caso contrario, con replay de oro duro y exclusion de trayectorias rechazadas. La etapa 8 repite el proceso sobre candidatos nuevos disjuntos en identidad. Posteriormente, soup78 promedia por igual las etapas 7 y 8, y una rama "moonshot" comprimida parte de soup78 con muestreo estratificado por magnitud objetivo y SFT ponderado por eficiencia de pasos. La etapa 9, adoptada como checkpoint final, aplica SFT de preferencias estratificado enfocado a completar trayectorias de como maximo 8 pasos, con pesos por magnitud (pequena x1, media x2, grande x3) y factor de pasos x2 para 7 pasos o menos y x1 para 8, con un maximo de 6 repeticiones. No se menciona el uso de RLHF ni de DPO.

## Capacidades

- Resolucion de puzles sinteticos mediante generacion de programas de registro (register programs), dominio especifico de la competicion Halo.
- Generacion de trayectorias de multiples pasos con un limite practico de 8 pasos en el checkpoint adoptado.
- Razonamiento paso a paso orientado a la resolucion de problemas sinteticos.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes generales ni de razonamiento multi-paso fuera del dominio de puzles.
- Capacidades multilingues no documentadas.
- No se documentan capacidades de vision ni de audio.
- No se documenta un modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en rejection sampling y SFT ponderado por preferencias: el modelo sirve como caso de estudio reproducible de un pipeline de mejora iterativa con verificador, con tasas de resolucion documentadas por etapa (6/384 en base hasta 113/384 en la etapa 9).
- Evaluacion de estrategias de promediado de pesos: soup78 y la rama moonshot permiten analizar el efecto del model soup y del muestreo estratificado en tareas de resolucion de puzles.
- Generacion de programas de registro en dominios sinteticos: el modelo puede producir programas para puzles del mismo formato que los datos de entrenamiento, util para generar datos sinteticos adicionales.
- Estudio de la relacion entre pasos de trayectoria y exito: la etapa 9 prioriza trayectorias de 8 pasos o menos, lo que permite analizar el compromiso entre completitud y longitud.
- Benchmark de referencia para la competicion White Circle Halo: sirve como punto de comparacion para otros participantes que entrenen sobre el mismo modelo base.
- Analisis de sobreajuste a datos sinteticos: al entrenarse solo con puzles sinteticos, es util para estudiar la transferencia (o falta de ella) a puzles reales.

## Benchmarks y rendimiento

Los unicos datos disponibles son las tasas de resolucion greedy sobre el conjunto de validacion (semillas 42/43/44, 128 filas cada una, 384 en total) documentadas por el autor:

| Checkpoint | Resueltos (de 384) | Tasa |
|---|---|---|
| Modelo base | 6 | 1,6 % |
| Etapa 1 | 60 | 15,6 % |
| Etapa 2 | 72 | 18,8 % |
| Etapa 3 | 89 | 23,2 % |
| Etapa 7 | 95 | 24,7 % |
| Etapa 8 | 98 | 25,5 % |
| soup78 | 99 | 25,8 % |
| moonshot | 102 | 26,6 % (sustituido) |
| Etapa 9 (adoptada) | 113 | 39,4 % (39/36/38 por semilla) |
| soup-moonshot | 96 | 25,0 % (rechazado) |

La tasa de coincidencia exacta es 0 en todos los casos. El objetivo de superar 120/384 no se alcanzo. Los candidatos de las etapas 4 (82/384), 5 (86/384), soup345 (89/384) y 6 (71/384) no fueron adoptados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 25,8 mil millones de parametros, en precision completa (fp16) se requeririan aproximadamente 52 GB solo para los pesos, y en cuantizacion de 8 bits alrededor de 26 GB, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamano, probablemente requiera GPUs de 24 GB o mas en cuantizacion agresiva, pero no hay datos oficiales.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raylao/gemma4-santa-synthetic-rsi (etapa 9) | 25,8 mil millones | no disponible | 113/384 (39,4 %) en validacion propia | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,8 mil millones | no disponible | 6/384 (1,6 %) en validacion propia | no disponible | Hugging Face |
| Otros participantes de White Circle Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con modelos de la misma categoria fuera del modelo base.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con puzles sinteticos y no incluye puzles reales de la competicion ni de practica, por lo que su transferencia a dominios reales es incierta.
- La tasa de coincidencia exacta es 0: resuelve algunos puzles pero no reproduce las soluciones de referencia, lo que limita su uso como generador de soluciones canonicas.
- El objetivo declarado de superar 120/384 no se alcanzo; el checkpoint adoptado queda en 113/384.
- La etapa 9 limita las trayectorias a 8 pasos como maximo, lo que puede impedir resolver puzles que requieran secuencias mas largas.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, pero al ser un ajuste sobre un modelo de lenguaje general, conserva los sesgos del modelo base.
- No se documentan limitaciones de idioma ni de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente puede tener condiciones adicionales que no se detallan en la informacion disponible.
- El tamano del repositorio (309,7 GB) es muy superior al de los pesos (25,8 mil millones de parametros), lo que sugiere la presencia de multiples checkpoints o artefactos intermedios; conviene verificar que se descarga el checkpoint correcto.
- El modelo tiene muy pocas descargas (55) y likes (1), por lo que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raylao/gemma4-santa-synthetic-rsi
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
