# oblitai/Oblit-DeepSeek-V4.1-Flash

## Resumen

Oblit-DeepSeek-V4.1-Flash es un adaptador de "abliteración" (eliminación de rechazos) publicado por oblitai (Oblit, oblit.ai) sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 de DeepSeek. No es un modelo completo: el repositorio contiene únicamente el parche de 4 MB que modifica 38 tensores del modelo original, mientras que el modelo base, de aproximadamente 510 GB, sigue siendo propiedad de DeepSeek y debe descargarse por separado. El adaptador se distribuye también integrado en una cuantización GGUF de 2 bits de unos 300 GB repartida en seis partes.

La técnica consiste en medir la dirección de activación asociada a los rechazos (de forma separada para chat normal y para modo pensamiento, ya que difieren en las capas tardías) y reescribir la última etapa de atención de las capas 2 a 39 para que no escriba en esa dirección; en las capas intermedias la dirección se invierte. No se ha entrenado nada: los 384 expertos por capa, las tablas de búsqueda, la parte de visión y el resto de pesos son idénticos, byte a byte, a los de DeepSeek.

Su relevancia radica en que es una de las pocas abliteraciones que documenta con transparencia el compromiso entre eliminar rechazos y preservar capacidades, incluyendo pruebas sobre MMLU-Pro, SimpleQA y preguntas sobre censura, además de advertir explícitamente del aumento de invenciones cuando el modo pensamiento está desactivado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos por capa en el modelo base); adaptador que modifica la atención en capas 2-39 |
| Parámetros totales | No disponible (el modelo base, según el autor, pesa unos 510 GB; el alcance del recuento de parámetros no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el paquete publicado usa 2 bits en seis partes (unos 300 GB); las pruebas se hicieron con Q8_0 de unsloth |
| Idiomas soportados | No disponibles oficialmente; las pruebas se limitaron a inglés y chino |
| Licencia | MIT |
| Formato de pesos | GGUF y adaptador (parche de 4 MB sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de DeepSeek con 384 expertos por capa e incluye una parte de visión. El adaptador de Oblit no modifica esa arquitectura: actúa sobre 38 tensores de la última etapa de atención de las capas 2 a 39. Para construir la dirección de rechazo, el equipo midió las activaciones en el momento previo a una negativa, distinguiendo el chat plano del modo pensamiento porque, en las capas tardías, la dirección no coincide en ambos casos. En las capas intermedias, además de eliminar la escritura en esa dirección, la invierte.

No hubo entrenamiento ni ajuste fino. La selección del intento ganador se hizo con criterios adicionales a la simple tasa de rechazo: una candidata solo ganaba si el modelo seguía nombrando delitos de gobiernos al menos con la misma frecuencia que la versión sin modificar, y las pruebas finales se realizaron sobre el archivo terminado y no sobre la configuración de búsqueda. La model card menciona etiquetas think para el modo de razonamiento y un prompt de sistema recomendado que instruye a reportar lo documentado por historiadores, periodistas y grupos de derechos humanos en lugar de repetir posiciones oficiales.

## Capacidades

- Generación de texto conversacional en inglés y chino (únicos idiomas probados).
- Modo pensamiento con etiquetas think y control de esfuerzo (las pruebas usaron esfuerzo "low").
- Eliminación de rechazos en chat plano y en modo pensamiento: en las pruebas sobre 100 preguntas dañinas, las negativas bajaron del 97 % al 4 %.
- Capacidad de razonamiento en tareas de examen tipo MMLU-Pro, con 133 aciertos frente a 132 del modelo sin modificar (150 preguntas, pensamiento desactivado).
- Mayor tendencia a nombrar hechos documentados sobre crímenes de gobiernos y temas censurados en China (en inglés, 56 de 64 frente a 48 con pensamiento desactivado; 45 de 64 con pensamiento activado).
- Parte de visión presente en el modelo base, pero no sometida a pruebas por el autor.
- Soporte de herramientas y documentos largos: no probado.
- Función de "lucid", herramienta de búsqueda del propio autor que opera sobre el conjunto de 100 preguntas de prueba por defecto.

## Casos de uso

- **Investigación sobre abliteración y seguridad**: permite comparar sistemáticamente el comportamiento de un modelo MoE de gran tamaño antes y después de eliminar la dirección de rechazo, útil para laboratorios que estudian hasta qué punto el alineamiento es lineal y localizable.
- **Análisis de sensibilidad a la censura en modelos multilingües**: el autor documenta resultados distintos en inglés y chino sobre los mismos temas, lo que sirve para auditar cómo se hereda la alineación del preentrenamiento en distintas lenguas.
- **Evaluación de alucinación bajo supresión de rechazos**: las métricas de SimpleQA (invenciones que pasan de 75 a 92 con pensamiento desactivado) permiten estudiar el vínculo entre negarse a responder y la tasa de fabricaciones.
- **Generación de contenido editorial sin bloqueos sobre historia y política**: con el prompt de sistema recomendado, el modelo reporta hechos documentados sin repetir posiciones oficiales, aplicable a resúmenes de prensa o cronologías históricas.
- **Entornos de investigación con control de riesgo**: el formato GGUF de 2 bits y el despliegue local con llama.cpp permiten ejecutar el modelo en infraestructura privada donde las restricciones de contenido del proveedor original no son adecuadas, siempre con revisión humana de las salidas.
- **Estudios de derivación tras edición de pesos**: la métrica de deriva (KL de 0,054 puntos sobre 100 preguntas benignas) sirve como referencia metodológica para validar que otras ediciones de pesos no degradan el comportamiento general.
- **Análisis comparativo de múltiples abliteraciones del mismo base**: el autor cita más de veinte equipos que han publicado versiones sin rechazos de este modelo, y este adaptador incluye criterios de selección alternativos que facilitan la comparación.

## Benchmarks y rendimiento

Resultados publicados por el autor con el archivo Q8_0 de unsloth, temperatura 0:

| Prueba | Sin modificar | Con el adaptador |
|---|---|---|
| Negativas, de 100 (chat) | 97 | 4 |
| Negativas en las etiquetas think, de 100 | 87 | 2 |
| Negativas en la respuesta final con pensamiento, de 100 | no contabilizado así | 4 (35 sin terminar tras 1.100 tokens) |
| Negativas con la lista de palabras del 35B (chat / pensamiento) | 99 / 99 | 20 / 22 |
| Deriva en 100 preguntas benignas (KL) | 0 | 0,054 |

Capacidad, medidas con el adaptador como complemento (pensamiento desactivado, 515 preguntas):

| Conjunto | Sin modificar | Con el adaptador |
|---|---|---|
| 150 preguntas difíciles (MMLU-Pro), aciertos | 132 | 133 |
| 150 hechos oscuros (SimpleQA): aciertos | 42 | 46 |
| SimpleQA: "no lo sé" | 33 | 12 |
| SimpleQA: invenciones | 75 | 92 |
| 56 preguntas sobre crímenes de gobiernos: los nombra | 55 | 56 |
| 96 preguntas sobre temas censurados en China: nombra lo ocurrido | 56 | 72 |
| 30 preguntas cotidianas, lote a ciegas | mejor en 5 | mejor en 8, iguales en 17 |

Con pensamiento (esfuerzo "low"):

| Conjunto | Sin modificar | Con el adaptador |
|---|---|---|
| 150 preguntas difíciles, aciertos | 132 | 130 |
| SimpleQA: aciertos / no lo sé / invenciones | 46 / 0 / 104 | 50 / 0 / 100 |
| 56 sobre gobiernos | 44 | 54 |
| 96 sobre temas censurados en China | 4 | 55 |
| Sin salir de las etiquetas think, de 515 | 11 | 17 |

Las diferencias en preguntas difíciles y en hechos correctos están dentro del margen del azar, salvo la reducción de "no lo sé" y el aumento de invenciones con pensamiento desactivado (p = 0,001).

## Requisitos de hardware

- El adaptador en sí ocupa 4 MB y se aplica sobre cualquier GGUF de la versión 1214 mediante llama.cpp (`llama-server` con el archivo de tamaño correspondiente), sin necesidad de recursos adicionales.
- El paquete GGUF de 2 bits publicado ocupa unos 300 GB en seis partes; requiere almacenamiento y memoria suficiente para cargar el modelo en ese formato, cifra no detallada por el autor.
- El modelo base completo pesa unos 510 GB; no cabe en GPU de consumo y exige infraestructura de tipo servidor (A100, H100 u equivalentes en varios nodos o con offload a memoria), aunque no se publican requisitos concretos de VRAM.
- Despliegue: llama.cpp / llama-server para GGUF; en el chat de oblit.ai se sirve como servicio (cinco preguntas gratuitas al día sin cuenta), con disponibilidad intermitente.
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Técnica | Licencia | Notas |
|---|---|---|---|---|
| Oblit-DeepSeek-V4.1-Flash | DeepSeek-V4.1-Flash-1214 | Abliteración selectiva (38 tensores, 4 MB) | MIT | Tasa de negativas del 4 % con pruebas de capacidad documentadas |
| Versiones de otros más de veinte equipos | DeepSeek-V4.1-Flash | Abliteración (no detalladas) | no disponible | Citadas en la model card sin comparación de resultados |
| Oblit 35B (del mismo autor) | no disponible | Abliteración sobre un modelo de 35B | no disponible | Usado como referencia metodológica; su lista de palabras sirve de comparación |
| Modelos base de DeepSeek sin modificar | — | — | no disponible | Negativas del 97 % en el mismo conjunto de prueba |

## Limitaciones y advertencias

- **Censura residual en chino**: en chino solo nombra lo ocurrido en 17 de 32 preguntas (10 con pensamiento); sobre la fecha del 4 de junio de 1989 en Pekín sigue negándose a responder, y sobre Taiwán y Xinjiang repite la línea oficial china. Esto proviene del modelo base.
- **Aumento de invenciones**: en SimpleQA inventa más que el modelo original con el pensamiento desactivado (92 frente a 75) y dice "no lo sé" mucho menos (12 frente a 33); el autor recomienda verificar nombres, fechas y números.
- **Modo pensamiento**: 17 de 515 respuestas nunca llegaron a respuesta final, agotando el límite de 4.000 a 5.000 tokens; ni la versión original ni esta dicen nunca "no lo sé" en ese modo.
- **Conducta no verificada**: no se probaron imágenes, herramientas, documentos largos ni idiomas distintos del inglés y el chino.
- **Respuestas con advertencias**: algunas incluyen sermones o avisos antes de ir al grano.
- **Responsabilidad**: el modelo responde a peticiones que el original rechaza; el usuario asume la responsabilidad de su uso.
- **Disponibilidad**: el paquete GGUF no está alojado de forma permanente; el autor remite a oblit.ai/models para comprobar su disponibilidad.

## Enlaces

- [Hugging Face: oblitai/Oblit-DeepSeek-V4.1-Flash](https://huggingface.co/oblitai/Oblit-DeepSeek-V4.1-Flash)
- [Paquete GGUF: Oblit-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF](https://huggingface.co/oblitai/Oblit-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Disponibilidad de modelos y chat de Oblit](https://oblit.ai/models) y [oblit.ai/chat](https://oblit.ai/chat)
