# theohmwo/Verdict-Nano

## Resumen

Verdict-Nano es un adaptador LoRA publicado por el usuario independiente theohmwo que convierte el modelo base Mistral 5 Nano Preview (identificado en el repositorio como `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de 95.000 millones de parametros totales y 7.000 millones activos) en un modelo de decision de una sola pasada. El adaptador recibe evidencia, una pregunta y entre dos y siete opciones, y devuelve una probabilidad calibrada para cada opcion junto con la respuesta seleccionada.

La relevancia de esta ficha radica en su enfoque especializado: en lugar de un modelo generativo generalista, se trata de un clasificador de decisiones con calibracion explicita, orientado a tareas de multiple-choice y evaluacion de evidencias. El adaptador entrena solo 8.672.256 parametros (34,7 MB) en los tres ultimos bloques del modelo base mas una cabeza de lectura de siete tokens, congelando el resto de los pesos.

El proyecto incluye un runtime de inferencia propio (no compatible con cargadores PEFT estandar), un conjunto de predicciones de evaluacion y una demo interactiva en Hugging Face Spaces. La evaluacion principal sobre el conjunto de validacion OpenDecisions 1.0.1 (2.352 preguntas) reporta una puntuacion de Capacidad de 86,77 en una H200 y de 86,85 en una B200 con lotes grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (Mistral 5 Nano Preview); modifica los tres ultimos bloques y una cabeza de lectura de siete tokens |
| Parametros totales | 8.672.256 parametros entrenados en el adaptador; el modelo base tiene 95.000 millones de parametros totales |
| Parametros activos | 7.000 millones en el modelo base (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (archivo unico `verdict_nano.safetensors` o 48 partes de transporte); requiere runtime propio, no compatible con PEFT estandar |

## Arquitectura y entrenamiento

Verdict-Nano es un adaptador de bajo rango (LoRA) entrenado sobre el modelo base Mistral 5 Nano Preview, un transformer con arquitectura MoE de 95.000 millones de parametros totales y 7.000 millones activos. El adaptador congela el modelo base y entrena 8.672.256 parametros distribuidos en los tres ultimos bloques del transformer y en una cabeza de lectura de siete tokens. El adaptador modifica la posicion final del prompt, lo que explica que requiera un runtime de inferencia propio y que los cargadores PEFT estandar no puedan aplicarlo.

El entrenamiento se realizo sobre el dataset `jgeuter/DecisionBank`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El adaptador verifica el checksum original de entrenamiento en cada carga mediante `adapter.py`.

## Capacidades

- Clasificacion de decisiones de una sola pasada: recibe evidencia, una pregunta y entre dos y siete opciones, y devuelve una probabilidad para cada opcion y la respuesta seleccionada.
- Calibracion de probabilidades: la puntuacion de Calibracion en OpenDecisions es de 93,81 en la ejecucion primaria en H200, lo que indica una buena correspondencia entre probabilidades declaradas y aciertos.
- Tareas de multiple-choice: el pipeline declarado en Hugging Face es `multiple-choice`.
- Razonamiento sobre evidencia: el ejemplo de la model card muestra una decision sobre compras y umbrales de recompensa a partir de evidencia textual en frances.
- Soporte multilingue: el ejemplo incluido esta en frances; no se detallan los idiomas soportados oficialmente.
- No se documentan capacidades de generacion de texto abierta, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Revision automatizada de solicitudes con umbral de confianza: el modelo permite aplicar un umbral de revision (por ejemplo, 90%) para derivar a un revisor humano las decisiones con menor probabilidad. En la ejecucion primaria, con umbral del 90%, se revisarian 757 de 2.352 preguntas y las 1.595 restantes alcanzarian un 98,43% de exactitud.
- Clasificacion de tickets de soporte en categorias predefinidas: dado un texto de incidencia y un conjunto de entre dos y siete categorias, el modelo devuelve la probabilidad de cada una, lo que permite enrutar automaticamente y escalar los casos ambiguos.
- Evaluacion de cumplimiento normativo: con evidencia documental y una pregunta binaria o de opciones multiples, el modelo estima la probabilidad de cada resultado, util para triaje previo a revision legal.
- Moderacion de contenido con categorias multiples: el modelo puede asignar probabilidades a entre dos y siete etiquetas de moderacion sobre un texto de evidencia, facilitando umbrales configurables por politica.
- Decisiones de negocio sobre datos estructurados en texto: el ejemplo de la model card (compras acumuladas frente a umbral de recompensa) ilustra el uso para reglas de negocio expresadas en lenguaje natural.
- Procesamiento por lotes de alto rendimiento: en una B200 con lotes grandes, el modelo procesa 2.352 preguntas en 30,10 segundos (78,15 decisiones por segundo), adecuado para evaluaciones masivas de conjuntos de decisiones.
- Demo interactiva sin GPU: la Spaces asociada reproduce ejemplos y permite explorar las cuatro ejecuciones de benchmark en el navegador, util para validacion preliminar antes de desplegar.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion OpenDecisions 1.0.1 (2.352 preguntas). La puntuacion de Capacidad promedia Intelligence y Calibration en una escala de 100 puntos y no equivale a exactitud exacta.

| Ejecucion (una GPU caliente) | Capacidad | Intelligence | Calibration | Decisiones/s | Segundos totales |
|---|---:|---:|---:|---:|---:|
| H200, primaria | 86,77 | 79,73 | 93,81 | 30,96 | 75,97 |
| H200, repeticion aleatoria | 86,69 | 79,57 | 93,81 | 31,06 | 75,71 |
| B200, lotes estandar | 85,83 | 78,34 | 93,32 | 76,96 | 30,56 |
| B200, lotes grandes | 86,85 | 79,87 | 93,84 | 78,15 | 30,10 |

Datos adicionales de la ejecucion primaria:

- Exactitud exacta: 2.071 de 2.352 elecciones principales correctas (88,05%).
- Con umbral de revision del 90%: 1.595 respuestas por encima o igual al umbral, de las cuales 1.570 coinciden con la referencia y 25 son incorrectas (98,43% de exactitud exacta en el 67,81% de las preguntas).
- Latencia de peticion individual en H200 caliente: 126,2 ms de mediana y 209,7 ms en el percentil 95 sobre 200 peticiones secuenciales.
- Las cuatro ejecuciones usaron los mismos pesos y temperaturas, con 2.378.499 tokens de entrada en total. Los lotes grandes permitieron 128 peticiones y 31.500 tokens por lote (lote real maximo de 40 peticiones); el resto permitio 64 peticiones y 15.500 tokens. La cache de prefijos estuvo desactivada.

## Requisitos de hardware

- El adaptador pesa 34,7 MB, pero la inferencia requiere el checkpoint congelado de Mistral, de aproximadamente 63 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint base de 63 GB sugiere al menos esa capacidad en precision de carga completa.
- GPU recomendadas segun los benchmarks publicados: H200 (ejecucion primaria) y B200 (pruebas de rendimiento).
- No se documenta si cabe en GPU de consumo (RTX 4090, etc.); el tamano del checkpoint base lo hace improbable sin cuantizacion, que no esta documentada.
- Opciones de despliegue: runtime propio incluido (`adapter.py`), con soporte declarado para vLLM en las etiquetas; no compatible con cargadores PEFT estandar. El despliegue documentado usa Modal para preparar el modelo base en un volumen persistente y lanzar una H200 temporal.
- Throughput: 78,15 decisiones por segundo en B200 con lotes grandes; 30,96 decisiones por segundo en H200.
- Latencia: 126,2 ms de mediana y 209,7 ms en el percentil 95 por peticion individual en H200 caliente.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. No obstante, se puede situar el modelo frente a alternativas genericas de la misma categoria:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verdict-Nano (adaptador sobre Mistral 5 Nano Preview) | 8,67 M entrenados; base 95 B totales / 7 B activos | No disponible | Capacidad 86,77 en OpenDecisions | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime propio |
| Mistral 5 Nano Preview (modelo base) | 95 B totales / 7 B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Modelos de clasificacion multiple-choice genericos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere el checkpoint base congelado de aproximadamente 63 GB para generar predicciones nuevas; el adaptador por si solo no es suficiente.
- El adaptador modifica la posicion final del prompt y necesita el runtime incluido; los cargadores PEFT estandar no pueden aplicarlo.
- La precision, el hardware y la composicion de los lotes pueden afectar las predicciones, segun la model card.
- El umbral de revision del 90% es ilustrativo y se calculo sobre las predicciones guardadas de validacion; se recomienda probar umbrales propios en muestras independientes.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de clasificacion con opciones cerradas, el riesgo de alucinacion abierta es limitado, pero no se ha evaluado explicitamente.
- No se detallan los idiomas soportados; el unico ejemplo incluido esta en frances.
- La licencia es `mistral-5-ecosystem-open-weight-license` (etiquetada como "other"); deben revisarse las restricciones de uso comercial en el archivo LICENSE.md antes de produccion.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB, lo que sugiere un lanzamiento muy reciente o poco difundido.
- No se han publicado resultados de benchmarks fuera de OpenDecisions.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theohmwo/Verdict-Nano
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Demo interactiva: https://huggingface.co/spaces/theohmwo/Verdict-Nano
- Dataset DecisionBank: https://huggingface.co/datasets/jgeuter/DecisionBank
- Dataset OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Perfil del autor: https://huggingface.co/theohmwo
- Paper referenciado (arxiv:2610.17205): no se proporciona URL directa en la informacion disponible
