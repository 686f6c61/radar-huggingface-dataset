# onemunanoyo/Inkling-2-Mini-Gyro-Abliterated-GGUF

## Resumen

Inkling-2-Mini Gyro Abliterated GGUF es una variante modificada del modelo Inkling-2-Mini, un modelo de lenguaje de aproximadamente 26.000 millones de parametros distribuido originalmente en formato GGUF. Esta version concreta, publicada por el usuario onemunanoyo, aplica una direccion de "abliteracion equilibrada" (Balanced Abliteration) sobre las variantes Gyro-S y Gyro-M del modelo base de agentionai. La abliteracion es una tecnica de modificacion de pesos que busca eliminar o atenuar los mecanismos de rechazo aprendidos durante el alineamiento, de modo que el modelo responda a peticiones que de otro modo rechazaria.

El modelo hereda la arquitectura del Inkling-2-Mini original, del que no se detallan especificaciones en la informacion disponible. Se distribuye exclusivamente en formato GGUF, pensado para su ejecucion en runtimes de inferencia local compatibles con la familia Inkling-2-Mini Gyro. El repositorio ocupa 16,2 GB e incluye dos variantes cuantizadas: Gyro-S (7,20 GiB) y Gyro-M (7,86 GiB).

La relevancia de esta ficha radica en que documenta un caso de modelo derivado con fines de investigacion sobre alineamiento y seguridad, no un modelo de proposito general. El autor advierte explicitamente de que no se ha ejecutado ninguna evaluacion de comportamiento sobre estos archivos, lo que incluye pruebas como XSTest. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Inkling-2-Mini) |
| Parametros totales | 26.070.385.152 (aproximadamente 26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en dos variantes: Gyro-S (7,20 GiB) y Gyro-M (7,86 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | agentionai/Inkling-2-Mini-Gyro-GGUF |
| Tamano del repositorio | 16,2 GB |
| Pipeline | text-generation |
| Compatibilidad de endpoints | endpoints_compatible |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling-2-Mini (tipo de transformer, uso de mezcla de expertos, atencion lineal u otras innovaciones). Lo que si se documenta es el procedimiento de modificacion aplicado en esta variante: se calcula la diferencia de pesos (weight delta) entre el modelo original de Unsloth (UD-Q8_K_XL) y la version Balanced Abliterated del mismo autor (onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF), y esa direccion de abliteracion se transfiere a las variantes Gyro-S y Gyro-M del modelo de agentionai.

El proceso preserva los tipos de cuantizacion, las escalas y los bytes fuera del ambito de edicion de los modelos Gyro originales. Es decir, la modificacion se limita a las regiones de pesos afectadas por la direccion de abliteracion, manteniendo intacto el resto de la cuantizacion. No se proporcionan datos sobre el entrenamiento original del modelo base: numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. El autor menciona la existencia de un "MTP drafter" opcional documentado en la model card del modelo upstream, pero no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Respuesta a peticiones que el modelo base alineado rechazaria, como consecuencia de la abliteracion aplicada.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de un MTP drafter opcional segun la documentacion del modelo upstream, orientado a decodificacion especulativa.
- El resto de capacidades (codigo, matematicas, tool calling, agentes, vision, audio, multilingue) no estan documentadas en la informacion disponible y no deben asumirse.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteracion afecta al comportamiento de rechazo en un modelo de 26.000 millones de parametros, comparando las variantes Gyro-S y Gyro-M con el modelo original.
- Evaluacion de robustez de filtros: sirve para probar sistemas de moderacion y clasificadores de seguridad frente a modelos deliberadamente desalineados, midiendo su capacidad de deteccion.
- Experimentos de red teaming controlados: en entornos de laboratorio, permite generar respuestas que un modelo alineado bloquearia y analizar los patrones resultantes.
- Inferencia local en hardware de consumo: con variantes GGUF de 7,20 y 7,86 GiB, puede ejecutarse en equipos con GPU de gama alta para consumidor mediante runtimes compatibles con GGUF.
- Estudio de transferencia de direcciones de activacion: el procedimiento de weight delta descrito permite investigar como se transfieren direcciones de comportamiento entre cuantizaciones y variantes de un mismo modelo.
- Comparativa de cuantizaciones: las variantes Gyro-S y Gyro-M permiten analizar el efecto de distintas cuantizaciones sobre el comportamiento del modelo modificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ninguna evaluacion de comportamiento, incluida XSTest, sobre estos archivos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GiB para Gyro-S y 7,9 GiB para Gyro-M, a los que hay que sumar el espacio de contexto y el overhead del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de las variantes, caben en GPU de consumo con 12-16 GB de VRAM o mas.
- Cabe en GPU de consumo: si, en funcion de la variante y del contexto configurado.
- Opciones de despliegue: se requiere un runtime con soporte para Inkling-2-Mini Gyro, segun indica el autor. La model card upstream documenta el runtime compatible y el MTP drafter opcional. No se especifican nombres concretos de frameworks en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Gyro Abliterated (este) | 26,1 mil millones | no disponible | GGUF (Gyro-S, Gyro-M) | Apache 2.0 | Abliterado, sin evaluacion de comportamiento |
| Inkling-2-Mini Gyro (agentionai) | 26,1 mil millones (heredado) | no disponible | GGUF | no disponible | Modelo base upstream, sin abliterar |
| Inkling-2-Mini Abliterated Balanced (onemunanoyo) | 26,1 mil millones (heredado) | no disponible | GGUF (UD-Q8_K_XL) | Apache 2.0 | Fuente de la direccion de abliteracion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de evaluacion de comportamiento: el autor confirma que no se ha ejecutado XSTest ni ninguna otra prueba, por lo que se desconoce el grado real de desalineacion resultante.
- La abliteracion elimina o atenua mecanismos de rechazo, lo que puede producir contenido danino, ofensivo o inseguro sin las salvaguardas habituales.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la falta de benchmarks.
- No se documentan sesgos conocidos, pero la ausencia de evaluacion impide descartarlos.
- Idiomas soportados no disponibles; no debe asumirse un rendimiento multilingue.
- Longitud de contexto no disponible; planificar el despliegue con margen conservador.
- Requiere un runtime especifico con soporte para Inkling-2-Mini Gyro; no funciona en cualquier cargador GGUF generico sin verificar compatibilidad.
- Aunque la licencia es Apache 2.0, el uso en produccion de un modelo abliterado conlleva riesgos legales y reputacionales que deben evaluarse antes de cualquier despliegue publico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Gyro-Abliterated-GGUF
- Modelo base upstream: https://huggingface.co/agentionai/Inkling-2-Mini-Gyro-GGUF
- Configuracion upstream: https://huggingface.co/agentionai/Inkling-2-Mini-Gyro-GGUF#get-started
- Modelo original de Unsloth (UD-Q8_K_XL): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante Balanced Abliterated del autor: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF
- Variante Gyro-S: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Gyro-Abliterated-GGUF/blob/main/Inkling-2-Mini-Gyro-S-Abliterated.gguf
- Variante Gyro-M: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Gyro-Abliterated-GGUF/blob/main/Inkling-2-Mini-Gyro-M-Abliterated.gguf
