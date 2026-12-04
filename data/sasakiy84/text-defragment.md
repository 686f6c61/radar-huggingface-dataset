# sasakiy84/text-defragment

## Resumen

Text Defragmenter v0.8 es un modelo discriminativo desarrollado por el usuario independiente sasakiy84 que resuelve un problema muy concreto dentro de los pipelines de OCR: decidir si el fragmento de texto contenido en una region delimitada (rectangulo) continúa la misma frase que un rectangulo de referencia, o si por el contrario esa frase ya ha terminado. El modelo no genera texto libre, sino que recibe un ancla y entre uno y cinco candidatos y devuelve el identificador del candidato que mejor continúa la frase, o `null` cuando no procede unir.

Tecnicamente se construye sobre mDeBERTa-v3-base y DeBERTa-v3-base de Microsoft, con un modelo multilingue cuantizado a 4 bits para la ruta principal y una rama especifica para entradas con fuerte presencia de ingles. El repositorio pesa 0,6 GB y se distribuye en tres variantes de tamano (estandar de 288,38 MB, Lite de 87,22 MB y Lite Lite de 9,93 MB). Soporta japones e ingles.

Su relevancia radica en que ataca una etapa intermedia de la reconstruccion de documentos escaneados que habitualmente se resuelve con heuristicas geometricas fragiles. La version es una preview (v0.8) con una precision declarada del 84,55% sobre el split de test de su propio dataset, por debajo del objetivo del 95%, por lo que debe tratarse como un componente experimental y no como una solucion cerrada de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3 / mDeBERTa-v3 base) con capas de clasificacion y ramas auxiliares |
| Parametros totales | no disponible (modelo base DeBERTa-v3-base, aproximadamente 86M en su configuracion original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (ruta multilingue mDeBERTa-v3) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | other (licencia personalizada, ver LICENSE y NOTICE.md) |
| Formato de pesos | no disponible (repo de 0,6 GB con `requirements.txt` y scripts de inferencia) |

## Arquitectura y entrenamiento

El modelo parte de dos encoders de la familia DeBERTa-v3 de Microsoft: mDeBERTa-v3-base para la via multilingue y DeBERTa-v3-base para la via especifica de ingles. Sobre ellos se anaden capas de decision que puntuan pares ancla-candidato. La ruta multilingue se cuantiza a 4 bits y se somete a un entrenamiento adicional con el mismo texto original pero con distintos patrones de ruido OCR, de modo que el modelo aprenda a ser robusto a errores de reconocimiento tipicos.

El entrenamiento combina varias senales. En japones se entrena un modelo de recuperacion sobre los casos de decision y su ranking de candidatos se usa como senal auxiliar para el ajuste del modelo multilingue; en inferencia se combinan las puntuaciones previas y posteriores al ajuste. En ingles, cuando la entrada tiene senales claras de ese idioma y existe algun rectangulo de ocho caracteres o menos, se incorpora la frecuencia de aparicion de las palabras vecinas como criterio adicional, y se usan dos modelos ingleses cuyas puntuaciones se combinan. Para los caracteres ilegibles marcados con el simbolo de geta (〓) se entrena una capa que estima el tipo y la posicion de la edicion OCR y corrige la puntuacion de union. El conjunto de datos es text-defragment-dataset v1, con particiones train, dev y test; los umbrales se seleccionan sobre dev.

## Capacidades

- Seleccion de continuacion de frase entre uno y cinco candidatos para un ancla dada, devolviendo un `id` o `null`.
- Abstraccion explicita: devuelve `null` cuando el ancla ya cierra la frase, cuando la continuacion correcta no esta entre los candidatos o cuando el modelo no se atreve a decidir.
- Deteccion de duplicados: si otro candidato coincide en texto con el elegido tras recortar espacios, devuelve `null`.
- Manejo de ruido OCR, incluidos caracteres ilegibles marcados con geta (〓), con correccion basada en el contexto.
- Procesamiento bilingue japones-ingles en una sola tuberia.
- Inferencia local en CPU mediante un punto de entrada Python y ficheros JSONL.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio; es un clasificador de emparejamiento, no un modelo generativo.

## Casos de uso

- Reconstruccion de documentos escaneados: tras un OCR que devuelve rectangulos desordenados, el modelo permite encadenar fragmentos de la misma frase antes de reordenar el texto final, mejorando la legibilidad de contratos, facturas o formularios.
- Digitalizacion de archivos historicos en japones: los documentos con tipografia antigua generan muchos errores de OCR; la robustez al ruido y el manejo de caracteres ilegibles permiten reconstruir parrafos con mayor fidelidad que una heuristica de coordenadas.
- Postprocesado de OCR en facturas y albaranes bilingues: permite decidir si una linea de concepto continua en la linea siguiente o si ya ha terminado, algo critico para extraer importes y descripciones correctamente.
- Limpieza de corpus para entrenamiento: al preparar datos textuales extraidos de PDF, el modelo ayuda a eliminar cortes artificiales de frase antes de alimentar un pipeline de preprocesado.
- Extraccion de informacion en pipelines documentales: la union correcta de fragmentos reduce falsos negativos en la deteccion de entidades y relaciones que dependen de frases completas.
- Evaluacion comparativa de motores OCR: sirve como juez auxiliar para medir que motor produce fragmentos mas coherentes, pasando sus salidas por el defragmentador y contando las abstenciones y uniones correctas.
- Procesamiento por lotes en local: al ejecutarse en CPU y con un formato JSONL sencillo, encaja en tareas nocturnas de reprocesado masivo sin necesidad de GPU.

## Benchmarks y rendimiento

| Dataset y split | Casos | Precision | Falsos positivos (union indebida) | Omisiones (union no realizada) |
|---|---:|---:|---:|---:|
| text-defragment-dataset v1 `test` | 2.000 | 84,55% | 111 | 198 |

Respecto a la version v0.7, los falsos positivos bajan de 113 a 111 y las omisiones suben de 196 a 198. La precision incluye los casos cuya etiqueta correcta es `null`. El objetivo declarado por el autor es del 95%, por lo que la version actual queda aproximadamente diez puntos por debajo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, algo esperable dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo esta disenado para inferencia en CPU y la variante estandar ocupa 288,38 MB en disco, por lo que el consumo de memoria es muy reducido.
- GPU recomendadas: no son necesarias; cualquier GPU moderna puede acelerar la inferencia, pero no se documentan requisitos.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el punto de entrada documentado es CPU.
- Opciones de despliegue: script Python propio (`predict_bilingual.py`) con dependencias en `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La rama inglesa puede invocar dos modelos y un calculo de frecuencias, lo que incrementa el coste frente a la ruta multilingue simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sasakiy84/text-defragment | no disponible (base DeBERTa-v3-base) | no disponible | Union de fragmentos OCR | other | Hugging Face |
| sasakiy84/text-defragment-lite | no disponible | no disponible | Union de fragmentos OCR | other | Hugging Face |
| sasakiy84/text-defragment-lite-lite | no disponible | no disponible | Union de fragmentos OCR | other | Hugging Face |

No se dispone de informacion sobre modelos de terceros directamente comparables en la documentacion proporcionada; las unicas alternativas documentadas son las variantes Lite y Lite Lite del mismo autor, con 87,22 MB y 9,93 MB respectivamente. No disponible para comparacion con soluciones de otros desarrolladores.

## Limitaciones y advertencias

- Precision del 84,55% frente a un objetivo del 95%: no es un componente listo para produccion sin supervision humana o umbrales conservadores.
- Solo admite japones e ingles; cualquier otro idioma queda fuera del alcance declarado.
- El modelo devuelve `null` en casos ambiguos, lo que puede dejar frases sin unir y obliga a un paso posterior de resolucion.
- La seleccion de umbrales se hizo sobre el split dev del propio dataset del autor, por lo que la generalizacion a dominios distintos no esta demostrada.
- Licencia `other` con condiciones personalizadas: es imprescindible revisar LICENSE y NOTICE.md antes de cualquier uso comercial; la model card indica que la preview esta pensada para evaluacion local.
- El rendimiento depende de la calidad de los candidatos suministrados: si la continuacion correcta no esta entre los uno a cinco candidatos, el modelo no puede acertar.
- Riesgo de sesgo derivado de los datos de entrenamiento (text-defragment-dataset v1), cuya composicion y origen no se detallan; puede comportarse peor en generos documentales poco representados.
- No es un modelo generativo: no debe emplearse para tareas de resumen, traduccion ni respuesta a preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sasakiy84/text-defragment
- Demo publica: https://huggingface.co/spaces/sasakiy84/text-defragment-demo
- Variante Lite: https://huggingface.co/sasakiy84/text-defragment-lite
- Variante Lite Lite: https://huggingface.co/sasakiy84/text-defragment-lite-lite
- Licencia: https://huggingface.co/sasakiy84/text-defragment/blob/main/LICENSE
- Aviso legal y atribuciones: https://huggingface.co/sasakiy84/text-defragment/blob/main/NOTICE.md
- Registro de evaluacion: https://huggingface.co/sasakiy84/text-defragment/blob/main/evaluation.json
- Modelo base multilingue: https://huggingface.co/microsoft/mdeberta-v3-base
- Modelo base en ingles: https://huggingface.co/microsoft/deberta-v3-base
