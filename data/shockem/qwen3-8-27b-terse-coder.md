# Shockem/Qwen3.8-27b-Terse-Coder

## Resumen

Qwen3.8-27b-Terse-Coder es un ajuste fino completo (full fine-tune) del modelo denso Qwen/Qwen3.8-27B, publicado por el usuario Shockem en Hugging Face. Su objetivo es reducir de forma drastica la verbosidad del razonamiento interno en tareas de codigo: segun la model card, consigue aproximadamente una decima parte de los tokens de cadena de pensamiento en tareas de programacion manteniendo la correccion. El resultado se obtiene mediante un adaptador DPO (ronda 8 del estudio Terse-Coder) fusionado en los pesos del modelo base, de modo que el comportamiento queda incorporado y no requiere cargar ningun adaptador en tiempo de ejecucion.

El modelo tiene 27.781.427.952 parametros (unos 27,8 mil millones) y se distribuye en formato safetensors con pesos fp16 de aproximadamente 52 GB, con un repositorio de 110,3 GB que incluye variantes. La licencia es Apache 2.0 y el modelo base es Qwen3.8-27B, un transformer denso orientado a razonamiento y codigo. La motivacion declarada es practica: en hardware de consumo, un modelo de este tamano que genera trazas de razonamiento muy largas puede tardar horas antes de producir una salida o una edicion de codigo, por lo que recortar el presupuesto de deliberacion sin perder capacidad resulta directamente util para despliegues locales.

La relevancia actual del modelo radica en que aborda el coste de inferencia del razonamiento explicito desde el entrenamiento y no desde la configuracion o las plantillas, una linea de trabajo abierta por propuestas como Signal-3.8-27B. El autor lo presenta como la release final del estudio, con una variante NVFP4 cuantizada que es la ruta de despliegue probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5/Qwen3.8, tag `qwen3_5`) |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos completos); NVFP4 W4A16 con atencion FP8 en el repo variante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16); variante NVFP4 en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de unos 27,8 mil millones de parametros, y aplica sobre el un ajuste fino completo que fusiona un adaptador DPO entrenado en la ronda 8 del estudio Terse-Coder. El entrenamiento se realizo sobre trazas de razonamiento procedentes de varias fuentes: el modelo Signal-3.8-27B, la cuantizacion NVFP4 oficial de NVIDIA y una variante abliterated del propio autor, evaluadas contra HumanEval con 600 preguntas por ronda. La tecnica consiste en preferir, mediante DPO, respuestas correctas con trazas de pensamiento mas cortas frente a respuestas equivalentes con deliberacion larga.

El autor documenta una innovacion destacable: el recorte no elimina la capacidad de modular el esfuerzo. En GPQA-Diamond el modelo sigue escalando el razonamiento en problemas dificiles (mediana de 884 tokens, maximo de 16k) en lugar de responder de forma impulsiva, lo que sugiere que se ha reducido el presupuesto de deliberacion y no la competencia del modelo. La variante NVFP4 conserva la decodificacion especulativa MTP del stack original, con una tasa de aceptacion medida de 0,41, de modo que la reduccion de tokens de razonamiento no penaliza el rendimiento de decodificacion. Se advierte explicitamente de que el adaptador no debe apilarse sobre este modelo fusionado, ya que la preferencia ya esta incorporada y una doble aplicacion acorta en exceso el razonamiento.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable, con trazas de pensamiento mucho mas breves que el modelo base en tareas de codigo.
- Generacion y edicion de codigo en lenguajes de programacion estandar, con enfasis en correccion bajo test automatizado (HumanEval+, MBPP+).
- Razonamiento cientifico de nivel avanzado (GPQA-Diamond), manteniendo precision con presupuestos de deliberacion reducidos.
- Razonamiento matematico y resolucion de problemas aritmeticos y algebraicos (GSM8K).
- Ejecucion de codigo y evaluacion de expresiones (CRUXEval, medido en la ronda 7).
- Capacidad agentica multi-paso: el autor reporta un harness interno de 30 pruebas agenticas (facil/medio/dificil) con resultados casi perfectos.
- Soporte de decodificacion especulativa MTP en la variante NVFP4 para acelerar la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible; el modelo base es de texto.

## Casos de uso

- Asistencia de programacion en local: el modelo permite editar y generar codigo en un equipo de consumo con tiempos de espera mucho menores que el base, gracias al recorte de tokens de razonamiento en tareas de codigo.
- Pipelines de CI/CD con revision de codigo automatizada: su buen resultado en HumanEval+ (91,5 %) y MBPP+ (79,4 %) lo hace adecuado para generar parches y tests que se validan automaticamente antes de fusionar.
- Agentes de codigo multi-paso: el harness agentico interno del autor (14/14 en el nivel dificil en dos de tres ejecuciones) respalda su uso en tareas encadenadas de edicion, busqueda y verificacion.
- Razonamiento cientifico y tecnico asistido: con 79,8 % en GPQA-Diamond y un consumo medio de unos 1.685 tokens de razonamiento, sirve para responder consultas de dominio especializado sin agotar la ventana ni el tiempo.
- Despliegue en estaciones de trabajo con una sola GPU: la variante NVFP4 W4A16 con atencion FP8 esta pensada para servir el modelo en hardware de consumo o semiprofesional con vLLM.
- Evaluacion comparativa de estrategias de razonamiento: util como referencia para estudiar el equilibrio entre verbosidad y precision, ya que el autor publica metricas de tokens de razonamiento junto a las de exactitud.
- Tutorizacion y explicaciones tecnicas: la reduccion de trazas largas mejora la latencia percibida en conversaciones interactivas donde el usuario espera respuestas breves y correctas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la variante NVFP4, con vLLM 0.28, thinking activado y muestreo propio. La columna de tokens de razonamiento indica media / mediana.

| Benchmark | Puntuacion | Tokens de razonamiento (media / mediana) | Referencia base |
|---|---|---|---|
| GSM8K (n=200) | 98,5 % | 93 / 77 | no disponible |
| GPQA-Diamond (198) | 79,8 % | 1.685 / 884 | no disponible |
| HumanEval+ (164, EvalPlus, greedy) | 91,5 % | 37 / 28 | 93,9 % base |
| MBPP+ (378, EvalPlus, greedy) | 79,4 % | 88 / 25 | 92,9 % base |
| CRUXEval (ronda 7, n=800) | 92,1 % entrada / 92,9 % salida | no disponible | no disponible |

Sonda interna held-out del autor (40 problemas de codigo, disjuntos del entrenamiento, temperatura 0,6): 61 % en el artefacto fusionado frente a 70 % del adaptador servido en tiempo de ejecucion y 67,5 % de la fusion de la ronda 7. El autor atribuye la diferencia a una pequena atenuacion propia de la fusion en formato de 4 bits. El resto de cifras externas se midieron sobre el mismo artefacto fusionado.

## Requisitos de hardware

- Pesos fp16 completos: aproximadamente 52 GB, lo que exige al menos 60-80 GB de VRAM para inferencia comoda (A100 80 GB, H100 80 GB, o varias GPU).
- Variante NVFP4 W4A16 con atencion FP8: reduce el peso a una cuarta parte en los pesos lineales, lo que la hace viable en GPUs de consumo de gama alta con 24 GB o mas (RTX 4090, RTX 5090), aunque el autor no publica cifras exactas de VRAM.
- Cabe en GPU de consumo en su forma cuantizada NVFP4; en fp16 no cabe en una unica GPU de consumo.
- Despliegue recomendado: vLLM 0.28 o superior con la variante NVFP4, que es la ruta probada por el autor. No se documentan rutas con llama.cpp, Ollama ni TGI.
- Plantilla de chat: debe usarse Shockem/froggeric-terse-coder, basada en froggeric/Qwen-Fixed-Chat-Templates; la plantilla por defecto puede degradar el comportamiento.
- Rendimiento: la variante NVFP4 corre a la velocidad de pared del modelo base, con decodificacion especulativa MTP preservada y aceptacion de 0,41. No se publican cifras de throughput en tokens por segundo.
- Advertencia: no apilar el adaptador LoRA sobre este modelo fusionado; la doble aplicacion reduce la calidad (63 % de acierto en las pruebas del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27b-Terse-Coder (este) | ~27,8 B denso | no disponible | Ajuste fino DPO para reducir razonamiento en codigo | Apache 2.0 | Hugging Face, variante NVFP4 |
| Qwen/Qwen3.8-27B (base) | ~27,8 B denso | no disponible | Modelo denso de razonamiento y codigo | Apache 2.0 | Hugging Face |
| Signal-3.8-27B (agentionai) | ~27,8 B (derivado del base) | no disponible | Reduccion de razonamiento mediante ajuste fino | no disponible | Hugging Face |
| Quant NVFP4 oficial de NVIDIA (base) | ~27,8 B denso | no disponible | Cuantizacion de referencia del base | Apache 2.0 | Hugging Face |

Frente al base, este modelo sacrifica entre 1,4 y 13,5 puntos en HumanEval+ y MBPP+ respectivamente, pero reduce el razonamiento a 37 y 88 tokens de media en esas pruebas. Frente a Signal-3.8-27B, el autor reporta una reduccion adicional del 52 % en tokens de razonamiento; frente a la cuantizacion NVFP4 de NVIDIA, la reduccion es del 95 %.

## Limitaciones y advertencias

- La sonda interna held-out del propio autor muestra una caida de 61 % frente al 70 % del adaptador en tiempo de ejecucion, atribuida a la fusion en formato de 4 bits; conviene validar en el dominio propio antes de produccion.
- MBPP+ baja de 92,9 % del base a 79,4 %, una perdida notable de exactitud en generacion de codigo corto que puede no compensar el ahorro de tokens en algunos flujos.
- El recorte de razonamiento puede perjudicar tareas que requieren deliberacion larga fuera de la distribucion de codigo; el autor solo verifica GPQA-Diamond como caso extremo.
- No se deben apilar adaptadores Terse-Coder sobre este modelo fusionado: la doble aplicacion sobre-acorta el razonamiento y provoca fallos de tipo `no_code`.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un ajuste fino sobre Qwen3.8-27B, hereda los sesgos del base y de las trazas de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la model card; la reduccion de deliberacion puede disminuir la capacidad de autocorreccion que el autor atribuye al base.
- Idiomas soportados: no disponible; el entrenamiento se centra en tareas de codigo, presumiblemente en ingles.
- Longitud de contexto: no disponible; conviene consultar la ficha de Qwen3.8-27B antes de disenar flujos con contexto largo.
- Requiere una plantilla de chat especifica; usar la plantilla por defecto puede alterar el comportamiento esperado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las trazas de entrenamiento de terceros pueden imponer condiciones adicionales que no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder
- Adaptador LoRA del mismo estudio: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Variante NVFP4 (despliegue probado): https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-NVFP4
- Plantilla de chat recomendada: https://huggingface.co/Shockem/froggeric-terse-coder
- Plantillas de chat Qwen corregidas: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Signal-3.8-27B (referencia del estudio): no disponible el enlace exacto en la informacion proporcionada
