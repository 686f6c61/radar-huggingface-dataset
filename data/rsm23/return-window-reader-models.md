# rsm23/return-window-reader-models

## Resumen

Return Window reader models es un ajuste fino de Gemma 4 E4B orientado a una tarea muy concreta: extraer de un documento (recibo, folleto, ticket) una fecha impresa y su proposito, devolviendo la linea numerada que la contiene. Lo desarrolla el usuario rsm23 y se distribuye como modelos LiteRT-LM para inferencia en dispositivo, con una version empaquetada para Android y un lector Python standalone sobre el runtime CPU de LiteRT-LM 0.20.0.

El modelo parte de `litert-community/gemma-4-E4B-it-litert-lm`, una variante de Gemma 4 con 4B de parametros efectivos (E4B) ya convertida al formato LiteRT-LM. El ajuste no busca un asistente general, sino un extractor determinista: recibe texto numerado procedente de un lector de documentos y responde con el indice de linea y la accion asociada (por ejemplo `2 event`) o `NONE` si no hay evidencia suficiente.

Su relevancia esta en el enfoque de ingenieria: decodificacion greedy, modo thinking desactivado, limite de 16 tokens de salida, instrucciones de sistema fijas y una segunda pasada de verificacion cuando la linea citada es ambigua o falta evidencia. El autor reporta 94 casos de desarrollo resueltos con la linea y accion exactas (o `NONE` correcto) en un Pixel 9 Pro XL, y 12 ejemplos congelados antes de la seleccion del modelo que pasaron en el runtime host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variante E4B) convertido a LiteRT-LM |
| Parametros totales | no disponible (modelo base E4B, 4B efectivos segun nomenclatura) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos LiteRT-LM; el autor menciona pesos "compactos" V3 de 3,27 GB) |
| Idiomas soportados | arabe, aleman, ingles, espanol, frances, portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el paquete Android se distribuye como ZIP de actualizacion |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `litert-community/gemma-4-E4B-it-litert-lm`, es decir, una Gemma 4 en su variante E4B (4B de parametros efectivos) ya exportada al formato LiteRT-LM para ejecucion en dispositivo. La model card no detalla la composicion del dataset de ajuste, el numero de tokens de entrenamiento ni si se empleo RLHF o DPO; esa informacion no esta disponible.

La innovacion tecnica no esta en la arquitectura, sino en el protocolo de inferencia. El autor fija una instruccion de sistema (contenido de `instructions-v3.txt`), exige decodificacion greedy, desactiva el modo thinking y limita la salida a 16 tokens, lo que fuerza respuestas cortas y reproducibles del tipo `N event` o `NONE`. Ademas, el lector Python implementa una segunda pasada de verificacion (`verification-v3.txt`) que se activa cuando la linea citada carece de evidencia de fecha o cuando podria haberse pasado por alto una obligacion explicita; cada pasada arranca una conversacion nueva y la numeracion preserva las lineas originales del documento.

## Capacidades

- Extraccion de fechas impresas y su proposito a partir de texto numerado procedente de recibos, folletos y tickets.
- Devolucion de la linea fuente exacta junto con la accion asociada (por ejemplo `2 event`).
- Respuesta `NONE` cuando el texto no aporta evidencia suficiente, lo que reduce falsos positivos.
- Deteccion de ambiguedad numerica en fechas dia/mes y solicitud de una segunda lectura al mismo modelo.
- Soporte multilingue en arabe, aleman, ingles, espanol, frances y portugues, segun los metadatos del repositorio.
- Inferencia en dispositivo mediante LiteRT-LM, sin dependencia de servicios en la nube.
- Integracion con un lector de documentos externo: el modelo consume texto ya extraido, no procesa imagenes por si mismo.

## Casos de uso

- Gestion de garantias y devoluciones: el modelo identifica la fecha limite impresa en un ticket de compra y la clasifica como evento, permitiendo generar recordatorios automaticos antes del vencimiento.
- Procesamiento de folletos promocionales: a partir del texto extraido por OCR, localiza la fecha de fin de promocion y la devuelve con la linea exacta para auditoria.
- Aplicacion movil de finanzas personales: integrada como modelo opcional de 3,27 GB en la app Android del autor, permite al usuario fotografiar un recibo y obtener la fecha relevante sin salir del dispositivo.
- Verificacion documental en back office: el lector Python standalone procesa lotes de recibos en CPU con LiteRT-LM 0.20.0, marcando casos ambiguos para revision humana.
- Cumplimiento y auditoria: al devolver siempre la linea numerada de origen, el resultado es trazable y puede contrastarse contra el documento original antes de actuar.
- Asistentes de recordatorios: el modelo alimenta un pipeline que sugiere alertas de vencimiento, con la advertencia explicita de confirmar la sugerencia contra la fuente.
- Extraccion multilingue en entornos europeos: cubre documentos en espanol, frances, aleman, portugues, ingles y arabe con el mismo checkpoint.

## Benchmarks y rendimiento

| Evaluacion | Conjunto | Resultado |
|---|---|---|
| Exactitud de linea y accion (o `NONE` correcto) | 94 casos de desarrollo (6 extractos publicos, 10 encabezados de recibos reales, ejemplos multilingues) en Pixel 9 Pro XL | 94 casos correctos; 7 documentos requirieron segunda lectura |
| Prueba congelada previa a la seleccion del modelo | 12 ejemplos de autoria propia, runtime host | superada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son evaluaciones internas del autor sobre la tarea especifica, no comparables con benchmarks generales.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo de texto V3 ocupa 3,27 GB; el repositorio completo pesa 14,1 GB (incluye varias versiones y el paquete OCR bilingue).
- Ejecucion verificada en un Pixel 9 Pro XL (movil Android de gama alta) con el runtime LiteRT-LM.
- El lector Python standalone funciona en CPU con LiteRT-LM 0.20.0, sin GPU dedicada.
- No se especifican requisitos de GPU (A100, H100, RTX 4090) porque el objetivo es inferencia en dispositivo; esa informacion no esta disponible.
- Opciones de despliegue: LiteRT-LM (runtime oficial), app Android del autor y script `deadline_reader.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Return Window reader models (V3) | E4B (4B efectivos) | no disponible | Extraccion de fechas en documentos, on-device | Apache 2.0 | Hugging Face, LiteRT-LM |
| Gemma 4 E4B it (base) | E4B | no disponible | Asistente general multimodal | Gemma license (segun checkpoint original) | Hugging Face, LiteRT-LM |
| Modelos OCR/VLM de documentos (genericos) | variable | variable | Lectura de documentos e imagenes | variable | variable |

No se dispone de datos de rendimiento comparables con alternativas de la misma categoria en la informacion proporcionada. La comparacion con el checkpoint base es directa en linaje, pero no hay cifras publicas que permitan contrastar calidad en la tarea de extraccion de fechas.

## Limitaciones y advertencias

- El modelo solo procesa texto ya extraido por un lector de documentos; no realiza OCR ni vision por si mismo.
- Esta especializado en una unica tarea (fecha impresa y proposito); no es un asistente general y su uso fuera de ese dominio no esta validado.
- Las evaluaciones son internas, con conjuntos pequenos (94 y 12 casos) y de autoria propia; no hay validacion independiente.
- Riesgo de alucinacion en fechas o lineas cuando el texto de entrada es ruidoso o incompleto, aunque el protocolo `NONE` y la segunda pasada mitigan parte del problema.
- El autor advierte explicitamente de que las sugerencias de recordatorio deben confirmarse contra el documento fuente antes de actuar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma puede arrastrar condiciones adicionales de su licencia original; conviene revisarlas antes de desplegar en produccion.
- No hay informacion publica sobre sesgos, composicion del dataset de ajuste ni cobertura real de los seis idiomas declarados.
- El repositorio tiene un unico descargador y cero likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rsm23/return-window-reader-models
- Modelo base: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
- Runtime LiteRT-LM (PyPI): https://pypi.org/project/litert-lm/
- Documentacion de LiteRT: https://ai.google.dev/edge/litert
- Repositorio de Gemma: https://github.com/google-gemma
