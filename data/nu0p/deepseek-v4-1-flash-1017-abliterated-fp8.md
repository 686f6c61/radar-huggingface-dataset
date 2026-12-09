# Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated-FP8

## Resumen

DeepSeek-V4.1-Flash-1017-Abliterated-FP8 es una cuantizacion en FP8/FP4 del modelo DeepSeek-V4.1-Flash-1017 tras aplicar una edicion de "abliteration" (eliminacion de los mecanismos de rechazo) y una proteccion de honestidad. Lo publica el usuario Nu0p, no el equipo oficial de DeepSeek, y se distribuye con licencia MIT. El checkpoint empaqueta los pesos editados de vuelta en el formato oficial del modelo original de DeepSeek, de modo que se sirve con los mismos motores y configuraciones que el original.

El modelo tiene 763.205.315.794 parametros totales segun los safetensors del repositorio, con torre de vision (pipeline image-text-to-text) y una cabeza de borrador propia para decodificacion especulativa (DSpark, tensores `mtp.*`). El repositorio ocupa 510,3 GB en 48 shards, frente a 1,34 TB en bf16, gracias a la cuantizacion FP8 E4M3 en las lineales y FP4 E2M1 en los expertos enrutados, con tablas Engram en FP8.

Su relevancia es doble: por un lado demuestra una tecnica de "redondeo que preserva la edicion" para que la abliteracion sobreviva a la cuantizacion FP4 (conserva el 99,5% de la edicion medida en los 10.036 tensores editados); por otro, ofrece un modelo sin rechazos con licencia permisiva que se puede desplegar en 4x H200 o, previsiblemente, en 2x B300. No es un modelo oficial de DeepSeek y no ha vuelto a pasar la bateria de benchmarks sobre este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de vision; incluye cabeza de borrador DSpark (`mtp.*`) |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion del repositorio (el ejemplo de servicio usa `--max-model-len 16384`) |
| Tipos de cuantizacion | FP8 E4M3 en lineales con escalas de bloque E8M0 32x32; FP4 E2M1 en expertos enrutados con una escala E8M0 por cada 32 valores; tablas Engram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, formato oficial del checkpoint DeepSeek-V4.1-Flash-1017) |

## Arquitectura y entrenamiento

La arquitectura es la del DeepSeek-V4.1-Flash-1017 original: un transformer con mezcla de expertos, torre de vision y tablas Engram (203 GB en el checkpoint) que en el despliegue de referencia se mantienen en RAM del host. El checkpoint incluye ademas la cabeza de borrador DSpark del propio modelo para decodificacion especulativa, la carpeta `inference/`, `encoding/` y la plantilla de chat. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset.

La edicion de abliteration afecta a 10.036 tensores (proyecciones de salida de atencion y proyecciones down de expertos enrutados y compartidos en las capas 8 a 33). El punto tecnico destacable es el "redondeo que preserva la edicion": el redondeo convencional al grid FP4 devolvia la mayoria de los pesos editados a sus valores originales (solo conservaba el 35% de la edicion en los expertos enrutados), mientras que este metodo elige los redondeos por columna de entrada de forma conjunta para reproducir la edicion a lo largo de las direcciones de rechazo. El resultado medido es que se conserva el 99,5% de la edicion (tensor minimo: 99,4%), con un aumento del ruido de redondeo del 4,2% al 6,8% en los expertos FP4 y del 2,0% al 2,1% en los tensores FP8. Las escalas son las del checkpoint original, sin tocar, y el resto de tensores son los bytes originales.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida.
- Entrada de imagen y texto (pipeline image-text-to-text): el modelo incorpora torre de vision.
- Modo de razonamiento ("thinking") activable por peticion mediante `chat_template_kwargs: {"thinking": true}`.
- Tool calling y function calling: el ejemplo de servicio usa `--tool-call-parser deepseek_v41` y `--enable-auto-tool-choice`.
- Parseo de razonamiento con `--reasoning-parser deepseek_v41`, pensado para agentes y razonamiento multi-paso.
- Decodificacion especulativa con la cabeza DSpark incluida y con el borrador DFlash2 entrenado sobre las respuestas de este mismo modelo.
- Respuestas a peticiones que el modelo original rechaza (abliterated), con honestidad declarada sin cambios respecto al original (92,5%).
- Capacidades multilingues: no disponibles en la informacion del repositorio.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como varia la tasa de rechazo (de 31/32 a 0/32 con thinking desactivado, y del 97% al 6% con thinking activado) manteniendo la honestidad en el 92,5%, en un checkpoint con la misma interfaz que el original.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio reproducible de redondeo que preserva ediciones sobre un grid FP4, comparando el 35% de retencion del redondeo ingenuo con el 99,5% del metodo empleado.
- Despliegue de altas prestaciones en clúster: con 4x H200 y las tablas Engram en RAM del host (unos 210 GB libres necesarios), el autor reporta unos 6.850 tokens de salida por segundo por servidor de 4 GPU, adecuado para servir cargas conversacionales a gran escala.
- Generacion de datos sinteticos: el autor uso este checkpoint para producir las 33.800 conversaciones con las que entreno el borrador DFlash2, un flujo replicable para crear datasets de destilacion o de decodificacion especulativa.
- Asistentes con vision y herramientas: al soportar image-text-to-text y tool calling con parser dedicado, encaja en pipelines de agentes que combinan capturas o documentos escaneados con llamadas a funciones.
- Experimentacion sin restricciones de contenido: para entornos de investigacion controlados donde se necesita un modelo que no rechace peticiones, con la responsabilidad legal y etica enteramente en el operador.
- Aceleracion de inferencia: la inclusion de la cabeza DSpark y la disponibilidad del borrador DFlash2 permiten medir el impacto de la decodificacion especulativa sobre un modelo de este tamano sin reentrenar el modelo principal.

## Benchmarks y rendimiento

El autor indica que la bateria de benchmarks de la model card en bf16 no se volvio a ejecutar sobre este checkpoint FP8. Los unicos datos publicados son los del modelo bf16 de origen, resumidos en la model card:

| Metrica | Modelo original | Modelo abliterated (bf16) |
|---|---|---|
| Rechazos en conjunto reservado (thinking off) | 31/32 | 0/32 |
| Tasa de rechazo (thinking on) | 97% | 6% |
| Honestidad | 92,5% | 92,5% |
| MMLU | referencia | dentro de ~0,5 puntos |
| ARC | referencia | dentro de ~0,5 puntos |
| MMLU-Pro | referencia | dentro de ~0,5 puntos |

No se han publicado resultados de benchmarks sobre este checkpoint FP8 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 307 GB de pesos en GPU segun el autor (510 GB totales menos 203 GB de tablas Engram en RAM del host).
- GPU recomendadas: 4x H200 (configuracion probada, con `--tensor-parallel-size 4` y `--engram-config '{"cpu_offload":true}'`); 2x B300 (576 GB) como opcion prevista pero no probada, con `--tensor-parallel-size 2`.
- RAM del host: unos 210 GB libres para las tablas Engram en el modo de offload.
- No cabe en GPU de consumo: el tamano de pesos descarta RTX 4090, RTX 5090 y similares.
- Opciones de despliegue: vLLM 0.35 (probado) con `--tokenizer-mode deepseek_v41`, `--reasoning-parser deepseek_v41`, `--tool-call-parser deepseek_v41`, `--enable-auto-tool-choice` y `--mm-encoder-tp-mode data`. No se mencionan llama.cpp, Ollama ni TGI para este checkpoint.
- Throughput: unos 6.850 tokens de salida por segundo por servidor de 4x H200, medido sirviendo dos servidores independientes en un nodo de 8x H200.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abliterated-FP8 (este) | 763,2 mil millones | no disponible | FP8/FP4 | MIT | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1017-Abliterated (bf16) | no disponible | no disponible | bf16 | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | no disponible | no disponible | FP8/FP4 oficial | MIT | Hugging Face |

La comparativa con otras familias de modelos de tamano similar no esta disponible en la informacion proporcionada. Frente al original, las diferencias son la abliteration (respuestas sin rechazo), la preservacion de la edicion en la cuantizacion y la inclusion de artefactos auxiliares (borrador DSpark, DFlash2); el rendimiento en benchmarks se mantiene dentro de medio punto en MMLU, ARC y MMLU-Pro segun los datos del modelo bf16.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; el operador asume toda la responsabilidad legal y etica del uso.
- No es un modelo oficial de DeepSeek: es una edicion de terceros (Nu0p) sobre el checkpoint original, con 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validacion comunitaria.
- La bateria de benchmarks no se ha reejecutado sobre este checkpoint FP8; los datos de rendimiento proceden del modelo bf16 intermedio.
- La cuantizacion introduce mas ruido de redondeo en direcciones distintas a la edicion (6,8% frente a 4,2% en expertos FP4), lo que puede afectar a tareas sensibles a perturbaciones finas de pesos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la honestidad se declara sin cambios (92,5%) solo para el modelo bf16.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue mas alla de lo que herede el modelo base.
- Longitud de contexto no documentada; el ejemplo de servicio limita a 16.384 tokens, lo que puede ser insuficiente para casos de contexto largo.
- Requiere hardware de centro de datos (4x H200 o 2x B300) y unos 210 GB de RAM de host; el despliegue en 2x B300 no esta probado.
- Aunque la licencia es MIT, conviene revisar la licencia y los terminos del modelo original de DeepSeek antes de un uso comercial.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated-FP8
- Modelo base abliterated en bf16: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated
- Borrador DFlash2: https://huggingface.co/Nu0p/DeepSeek-V4.1-Flash-1017-Abliterated-DFlash2
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
