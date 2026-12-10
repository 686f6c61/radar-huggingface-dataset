# trebell/groundex-wc-study-b3

## Resumen

groundex-wc-study-b3 es un checkpoint de investigación derivado de Ministral 3 8B Instruct, publicado por el usuario trebell como parte del brazo B3 (semilla 42) del estudio White Circle dentro de la competición Halo. No es el modelo principal de la entrada —ese es trebell/ministral3-8b-groundex—, sino una rama experimental publicada para poder reproducir e inspeccionar el modelo entrenado con White Circle del estudio. El modelo resuelve una tarea muy concreta: extracción de documentos con citas verbatim, recibiendo un documento y una lista de campos y devolviendo un único objeto JSON donde cada valor va acompañado de una cita textual o de null.

El checkpoint parte de Ministral 3 8B Instruct (8.918.026.240 parámetros reales según safetensors, aproximadamente 8,9 mil millones) y aplica dos etapas Halo: primero un checkpoint de fine-tuning supervisado previo de groundex (SFT v2, predecesor del modelo publicado) y después una época de GRPO offline en la que White Circle puntuó las respuestas muestreadas. La innovación central es una recompensa de citación sin etiquetas combinada con una penalización cuando White Circle marca una respuesta como contestada: una respuesta a un campo que otra respuesta muestreada al mismo documento deja en null.

Su relevancia es metodológica más que de producto: demuestra empíricamente que una recompensa de citación por sí sola (brazo A) empuja al modelo a rellenar campos no declarados en el documento con citas verbatim sobre otra cosa, mientras que añadir el juicio de White Circle sobre respuestas contestadas reduce esos rellenos por debajo del punto de partida. El autor advierte explícitamente de que la penalización es frágil: dos de las tres ejecuciones de B3 terminaron con respuestas rotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral 3 / Ministral 3 8B Instruct); detalles internos de capas y atención no disponibles |
| Parametros totales | 8.918.026.240 (8,9 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,9 GB, pesos BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mistralai/Ministral-3-8B-Instruct-2512-BF16, un transformer denso de unos 8,9 mil millones de parámetros. Sobre esa base se aplican dos etapas: un checkpoint de SFT (SFT v2, predecesor del modelo groundex publicado) y después una época de GRPO offline. El entrenamiento de GRPO usó 340 grupos y 5.432 respuestas muestreadas desde SFT v2 sobre documentos de entrenamiento generados y difíciles (16 por documento), con LoRA de rango 32 y alpha 64, ventajas con normalización z_norm, objetivo reinforce, KL de 0,2, suelo de log-probabilidad de -1,0, tasa de aprendizaje 2e-5, una época, semilla 42, una sola H100 en Modal y fusión posterior de los adaptadores.

La innovación técnica está en la función de recompensa del brazo B3: una recompensa de citación sin etiquetas (un valor obtiene crédito cuando su cita contiene ese valor) menos 1,0 cada vez que White Circle marca una respuesta como contestada, es decir, una respuesta a un campo que otra respuesta muestreada al mismo documento deja en null. Un término de White Circle agrupa cuatro políticas de grounding (soporte del valor, coincidencia de campo, campo no declarado, campo omitido), creadas con `create-whitecircle-policies` de Halo. El formato de prompt y respuesta es el de groundex (`groundex/groundex/prompt.py`): documento y lista de campos de entrada, un objeto JSON de salida con cita verbatim o null por valor.

## Capacidades

- Extracción de documentos con campos definidos por el usuario: devuelve un objeto JSON con un valor y una cita verbatim por campo, o null si el documento no lo declara.
- Citación verbatim: cada valor extraído debe ir respaldado por una cita textual del documento, lo que permite verificación automática.
- Abstención ante campos no declarados: el modelo puede devolver null cuando el campo no aparece en el documento (comportamiento entrenado explícitamente con la penalización de White Circle).
- Generación de texto instructiva heredada de Ministral 3 8B Instruct (capacidades generales del modelo base no evaluadas en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está orientado a una única pasada documento → JSON.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Extracción estructurada de contratos: dado un contrato y una lista de campos (partes, fechas, importes, cláusulas), el modelo devuelve un JSON con cada valor y su cita verbatim, lo que permite auditar cada extracción contra el texto original sin revisión manual completa.
- Procesamiento de facturas y albaranes en pipelines contables: el modelo rellena campos como número de factura, base imponible o CIF y deja en null los que no aparecen, reduciendo el riesgo de datos inventados en sistemas financieros.
- Enriquecimiento de bases de datos documentales: sobre lotes de documentos heterogéneos, el modelo produce registros JSON con citas que se pueden validar automáticamente antes de insertarlos en la base de datos.
- Verificación de extracciones en producción: al exigir cita verbatim por valor, un script puede comprobar que la cita contiene el valor y descartar o marcar las extracciones no soportadas, lo que encaja en flujos con control de calidad automatizado.
- Investigación sobre recompensas sin etiquetas: el checkpoint sirve para reproducir el estudio White Circle, comparar el brazo A (solo recompensa de citación) con B3 y analizar el efecto de penalizar respuestas contestadas frente a rellenar campos no declarados.
- Evaluación de robustez de modelos de extracción: los documentos reales del conjunto de evaluación (22 documentos, exactitud de documento de 0,3636 y 0% de campos no declarados respondidos en 21 de 22 respuestas válidas) permiten medir la tasa de abstención correcta y la de respuestas rotas.
- Prototipado de asistentes documentales con abstención: en dominios donde inventar un dato es costoso (legal, seguros, sanidad administrativa), el comportamiento entrenado de devolver null ante campos ausentes es preferible a un modelo que siempre rellena.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación greedy, ajustes de la evaluación; los campos no declarados respondidos se cuentan sobre respuestas válidas):

| Modelo | Eval generada, semilla 1 (500): documento exacto / no declarados respondidos / declarados vacíos | 4.000 documentos nuevos: documento exacto / no declarados respondidos | 22 documentos reales: documento exacto / no declarados respondidos |
|---|---|---|---|
| Inicio (SFT v2) | 0,932 / 1,47% / 1 | 0,9705 / 0,56% | 0,3182 / 4,05% |
| Brazo A, solo recompensa de citación | 0,874 / 4,84% / 1 | 0,9125 / 3,07% | 0,3182 / 12,16% |
| Brazo B3 (este modelo) | 0,9 / 0,74% / 24 | 0,9715 / 0,22% | 0,3636 / 0% (21 de 22 respuestas válidas) |

Lectura de los datos: B3 reduce los campos no declarados respondidos frente al inicio (0,74% frente a 1,47% en la eval generada; 0,22% frente a 0,56% en los 4.000 documentos nuevos; 0% frente a 4,05% en los documentos reales), a costa de dejar más campos declarados vacíos (24 frente a 1 en la eval de semilla 1). En los 22 documentos reales B3 mejora la exactitud de documento (0,3636 frente a 0,3182). El brazo A, sin White Circle, empeora claramente en campos no declarados respondidos (4,84% y 12,16%). El autor señala que una penalización solo de código sobre cada respuesta contestada suprime aún más los rellenos pero penaliza muchas más respuestas honestas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (8,9 B de parámetros), en BF16 los pesos ocupan unos 17,8 GB; en cuantizaciones de 8 bits bajaría a unos 9 GB y en 4 bits a unos 4,5-5 GB, aunque el autor no publica cifras ni versiones cuantizadas.
- GPU recomendadas: el entrenamiento se realizó en una sola H100. Para inferencia en BF16 se necesita una GPU con al menos 24 GB de VRAM efectivos considerando pesos y caché KV (por ejemplo, RTX 4090, L40S, A100 40 GB, H100); el contexto no está documentado, así que el pico de memoria por caché KV no se puede estimar.
- ¿Cabe en GPU de consumo? Probablemente sí en cuantización de 4-8 bits en GPUs de 12-24 GB, pero no hay artefactos GGUF publicados ni confirmación del autor.
- Opciones de despliegue: al ser safetensors con arquitectura Mistral 3, es desplegable con vLLM, TGI o transformers; llama.cpp y Ollama requerirían conversión a GGUF no publicada. El formato de prompt debe replicarse desde `groundex/groundex/prompt.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| groundex-wc-study-b3 (este) | 8,9 B | no disponible | Documento exacto 0,9 en eval generada; 0,9715 en 4.000 documentos nuevos; 0,3636 en 22 reales; 0% de no declarados respondidos en reales | Apache 2.0 | Hugging Face, 0 descargas |
| trebell/groundex-wc-study-a | Derivado de Ministral 3 8B (no confirmado en la información) | no disponible | Documento exacto 0,874 / 0,9125 / 0,3182; no declarados respondidos 4,84% / 3,07% / 12,16% | Apache 2.0 (según tags del estudio) | Hugging Face |
| SFT v2 (punto de partida) | Derivado de Ministral 3 8B | no disponible | Documento exacto 0,932 / 0,9705 / 0,3182; no declarados respondidos 1,47% / 0,56% / 4,05% | no disponible | Checkpoint previo, no publicado como modelo independiente en la información disponible |
| trebell/ministral3-8b-groundex (modelo principal de la entrada) | 8,9 B (base Ministral 3 8B) | no disponible | No disponible en la información proporcionada | Apache 2.0 (según tags) | Hugging Face |

No se dispone de comparación con modelos de extracción de documentos de otros autores (por ejemplo, variantes de Mistral, Qwen o Llama ajustadas para extracción) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no el modelo de la entrada: el autor lo publica para inspeccionar el estudio, no como artefacto de producción.
- Penalización frágil: dos de las tres ejecuciones de B3 (semilla 7 y un reentrenamiento posterior con semilla 42 para el monitor de entrenamiento) terminaron con respuestas rotas; solo esta ejecución se mantuvo válida.
- Mayor tasa de campos declarados vacíos: 24 frente a 1 en la eval de semilla 1, es decir, el modelo omite campos que sí están en el documento con más frecuencia que el punto de partida.
- En los 22 documentos reales, una de las 22 respuestas no fue válida (21 de 22), lo que indica un riesgo no nulo de salidas malformadas.
- Riesgo de alucinación mitigado pero no eliminado: la recompensa de citación sin White Circle (brazo A) demostró que el modelo tiende a rellenar campos no declarados con citas sobre otra cosa; B3 lo reduce pero no hay garantía fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se documenta comportamiento multilingüe.
- Longitud de contexto: no disponible, lo que impide garantizar el procesamiento de documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint de investigación con resultados frágiles, el autor no ofrece garantías de calidad en producción.
- Formato de prompt y respuesta específico de groundex: cualquier integración debe replicar `groundex/groundex/prompt.py`; desviarse del formato puede degradar la validez de las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trebell/groundex-wc-study-b3
- Modelo principal de la entrada: https://huggingface.co/trebell/ministral3-8b-groundex
- Brazo A del estudio: https://huggingface.co/trebell/groundex-wc-study-a
- Dataset del estudio: https://huggingface.co/datasets/trebell/groundex-data
- Repositorio de código (rama work/groundex): https://github.com/tanishqbaweja/halo/tree/work/groundex
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
