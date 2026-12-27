# RockTheBoat/poziomka-instruct-OPRD-Link-v04-corr-50

## Resumen

Poziomka Instruct OPRD-Link v0.4 corr step 50 es un checkpoint experimental de la familia Poziomka Instruct, un modelo de lenguaje en polaco con arquitectura MoE (Bailing-MoE) publicado por el usuario RockTheBoat en Hugging Face. El modelo se ha obtenido a partir de `cpral/poziomka_instruct_eksperyment_bieg15_5214` mediante una variante de destilacion por preferencias on-policy denominada OPRD-Link, desarrollada en el repositorio de codigo del autor. El checkpoint corresponde al paso 50 de una ejecucion (Run15) en la que se combinaron 64 respuestas on-policy con 8 conversaciones de replay supervisado en cada actualizacion.

Con 4.119.797.632 parametros totales y un repositorio de 8,2 GB en formato safetensors, el modelo esta disenado para instrucciones conversacionales en polaco, con enfasis en tareas de generacion de texto y dialogo. Su relevancia actual es limitada pero documentada: se trata de una prueba de concepto experimental (descargas 0, likes 0, licencia no especificada) que sirve para estudiar la contribucion de objetivos geometricos y replay supervisado en entrenamiento MoE, mas que como un modelo listo para produccion.

La model card reporta evaluaciones internas (Three Lodуga) que promedian 2.27 en conjunto, 2.59 en el primer turno y 1.95 en el segundo, frente al 2.25 de Run15, si bien advierte que la comparacion no aisla el efecto de la geometria respecto al replay supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE, codigo de modelo `bailing_moe` (requiere `trust_remote_code`) |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,2 GB |
| Modelo base | `cpral/poziomka_instruct_eksperyment_bieg15_5214` |
| Etiquetas | safetensors, bailing_moe, moe, knowledge-distillation, oprd-link, experimental, custom_code |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (mezcla de expertos) con codigo personalizado bajo el identificador `bailing_moe`. El entrenamiento se realizo dentro del marco OPRD-Link: 50 actualizaciones, cada una combinando 64 respuestas on-policy con 8 conversaciones de replay supervisado. El objetivo geometrico utiliza proyecciones White Conditional, emparejando proyecciones centradas por similitud coseno. Los deficits de norma de gradiente por bloque se fijaron en un 50 % geometria y un 50 % replay supervisado. Durante el entrenamiento se congelaron los routers y se desactivo PowerOPD. La tasa de aprendizaje maxima fue de 5e-6. No se especifican el numero total de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto e instrucciones en polaco.
- Dialogo conversacional multi-turno, segun las evaluaciones por turnos reportadas (turno 1: 2.59; turno 2: 1.95).
- Aprendizaje residual mediante replay supervisado de conversaciones.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al polaco segun el campo `language`.

## Casos de uso

- Experimentacion en investigacion sobre deflacion por destilacion on-policy: el checkpoint permite comparar el efecto de los objetivos geometricos (White Conditional) frente al replay supervisado en un MoE pequeno.
- Reproduccion de experimentos OPRD-Link: al estar asociado a un repositorio de codigo explicito, sirve como punto de control de un pipeline de entrenamiento reproducible a step 50.
- Evaluacion de dialogo en polaco: las metricas por turnos (2.27/2.59/1.95) permiten medir degradacion conversacional tras el entrenamiento on-policy.
- Pruebas de integracion de codigo de modelo personalizado: el checkpoint es un caso de uso para validar el flujo `trust_remote_code` con modelos `bailing_moe` antes de aplicar macro en produccion.
- Etiquetado y generacion de datos sinteticos en polaco con fines de investigacion, siempre que se apliquen controles de calidad manuales.
- Analisis de deriva entre rondas de entrenamiento: al ser una instantanea concreta (corr, step 50), permite estudiar la estabilidad del entrenamiento por pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con metricas estandar (MMLU, HumanEval, GSM8K, etc.). La unica informacion de evaluacion disponible es interna:

| Evaluacion | Resultado |
|---|---|
| Three Lodуga (overall, promedio) | 2.27 |
| Three Lodуga (turno 1) | 2.59 |
| Three Lodуga (turno 2) | 1.95 |
| Run15 (overall) | 2.25 |

La model card advierte que esta comparacion no aisla la contribucion de la geometria respecto al replay supervisado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, 4.119.797.632 parametros en bf16 requieren en torno a 8 GB de pesos; con cuantizacion de 4 bits, aproximadamente 2-3 GB, aunque no se ha confirmado compatibilidad con herramientas de cuantizacion.
- GPU recomendadas: no especificadas por el autor. Por tamano de pesos, un modelo de esta magnitud puede ejecutarse en GPU de consumo con 12-16 GB de VRAM o superior en bf16, pero no hay validacion publicada.
- Compatibilidad con GPU de consumo: probable por el conteo de parametros, no confirmada.
- Opciones de despliegue: no documentadas. Al tratarse de codigo personalizado (`bailing_moe`), la carga requiere `trust_remote_code` activado; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se identifican modelos comparables de la misma categoria; el unico modelo relacionado es el propio modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214`.

## Limitaciones y advertencias

- Licencia no especificada: no se autoriza explicitamente el uso comercial; debe verificarse con el autor antes de cualquier despliegue.
- Modelo experimental con 0 descargas y 0 likes: carece de validacion externa y de soporte comunitario.
- Solo polaco: el modelo no esta orientado a otras lenguas.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad.
- El propio autor advierte de la necesidad de revisar el codigo del modelo antes de habilitar `trust_remote_code`, dado que la carga implica ejecutar codigo remoto.
- Contexto, cuantizacion y parametros activos no documentados, lo que impide planificar inferencia en produccion.
- Las metricas internas (2.27 overall) son bajas en terminos absolutos y no comparables con benchmarks publicos.
- La comparacion con Run15 (2.27 frente a 2.25) no es concluyente segundo admite la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-v04-corr-50
- Codigo de entrenamiento OPRD-Link: https://github.com/adamo1139/OPRD-Link
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
