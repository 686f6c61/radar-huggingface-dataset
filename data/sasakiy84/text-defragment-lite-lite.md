# sasakiy84/text-defragment-lite-lite

## Resumen

Text Defragmenter Lite Lite v0.4 es un modelo especializado desarrollado por sasakiy84 que resuelve un problema muy concreto dentro de los pipelines de OCR: decidir si un fragmento de texto (candidato) continúa la misma frase que un fragmento de referencia (anchor) o si, por el contrario, la frase ya ha terminado. El modelo está pensado para japonés e inglés y devuelve el identificador del candidato seleccionado o `null` cuando no hay continuación válida o cuando decide abstenerse.

A diferencia de los grandes modelos generativos, se trata de un componente ligero de inferencia local: el paquete completo ocupa 9,93 MB (frente a los 87,22 MB de la variante Lite y los 288,38 MB de la versión estándar). La arquitectura combina un pequeño modelo neuronal a nivel de carácter con una capa de decisión basada en estadísticas de aparición de caracteres y palabras en las uniones entre rectángulos, y añade un modelo auxiliar de restauración de caracteres para tratar los símbolos de sustitución (〓) típicos del OCR japonés.

Es relevante para quien construya sistemas de extracción documental que necesiten reconstruir frases partidas en múltiples regiones detectadas por OCR, especialmente en documentos japoneses con maquetación compleja. La versión publicada es una vista previa con una tasa de acierto del 74,65 % sobre el conjunto de test, por debajo del objetivo del 95 % que declara el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo neuronal a nivel de caracter combinado con una capa de decisión estadística (caracteres y palabras en las uniones) y un modelo auxiliar de restauración de caracteres |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre un anchor y entre 1 y 5 candidatos por consulta) |
| Tipos de cuantizacion | Pesos guardados en 16 bits (modelo base) y 8 bits (modelo adicional); no se documentan otras cuantizaciones |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | other (licencia personalizada; incluye LICENSE y NOTICE.md con las condiciones de los materiales de entrenamiento) |
| Formato de pesos | no disponible (paquete descargable con `requirements.txt` y script `lite_boundary.py`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de un pequeño modelo neuronal que opera a nivel de carácter y le añade una capa de decisión que explota las estadísticas de aparición de caracteres y palabras en la zona de unión entre rectángulos OCR. Sobre el dataset text-defragment-dataset v1 (split `train`) se añadió un objetivo de ranking que empuja al candidato correcto por encima de los demás. Además, un modelo auxiliar de restauración de caracteres, entrenado con los materiales asignados al mismo split `train`, aprende a recuperar caracteres a partir del contexto.

Los pesos del modelo base y del modelo adicional se almacenan en 16 y 8 bits respectivamente, y las puntuaciones de ambos se combinan en la decisión final. El modelo auxiliar se distribuye como un diferencial comprimido respecto al modelo de caracteres incluido en el paquete. Cuando el anchor o el candidato contienen el símbolo de sustitución 〓 en los primeros o últimos 8 caracteres, la puntuación del candidato se corrige usando la diferencia entre las predicciones del modelo de caracteres; esta corrección se introdujo en la versión v0.3.

## Capacidades

- Selección de continuación de frase: dado un anchor y entre 1 y 5 candidatos, devuelve el `id` del candidato que continúa la misma frase o `null`.
- Abstención explícita: devuelve `null` cuando el anchor ya completa la frase, cuando la continuación correcta no está entre los candidatos o cuando el modelo decide no pronunciarse.
- Detección de duplicados: si otro candidato tiene el mismo texto que el seleccionado tras recortar espacios iniciales y finales, devuelve `null`.
- Restauración de caracteres OCR: corrige posiciones con 〓 en los extremos de anchor y candidatos mediante un modelo auxiliar de caracteres.
- Soporte bilingüe japonés-inglés.
- Inferencia local en CPU mediante interfaz JSON Lines (`python lite_boundary.py < examples/input.jsonl`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un componente de decisión acotado.

## Casos de uso

- Reconstrucción de frases partidas en OCR de documentos japoneses: en maquetaciones con columnas, tablas o cuadros de texto, el OCR devuelve regiones separadas; el modelo decide qué región continúa la frase del anchor, con un coste de 9,93 MB y ejecución en CPU.
- Post-procesado de pipelines de digitalización: integrado tras el motor OCR, agrupa rectángulos en frases completas antes de enviarlas a un corrector ortográfico o a un traductor, reduciendo frases truncadas.
- Extracción de datos de formularios y facturas: cuando un campo se divide en varias cajas, el modelo selecciona el candidato que completa el valor y descarta los que pertenecen a otro campo.
- Limpieza de corpus para entrenamiento: al compilar texto OCR de archivos históricos, permite unir fragmentos de la misma oración y descartar continuaciones dudosas mediante la abstención (`null`), lo que facilita el filtrado manual posterior.
- Procesamiento por lotes en entornos sin GPU: al ejecutarse localmente en CPU con un paquete de menos de 10 MB, encaja en servidores modestos o en contenedores ligeros dentro de un flujo ETL documental.
- Preprocesado para motores de búsqueda documental: la reconstrucción de frases mejora la indexación de texto OCR y la relevancia de las búsquedas sobre documentos escaneados en japonés e inglés.
- Evaluación comparativa de variantes: útil para medir el equilibrio entre tamaño y precisión frente a las versiones Lite (87,22 MB) y estándar (288,38 MB) en un mismo pipeline.

## Benchmarks y rendimiento

| Dataset y split | Ejemplos | Tasa de acierto | Falsos positivos | Omisiones |
|---|---:|---:|---:|---:|
| text-defragment-dataset v1 `test` | 2.000 | 74,65 % | 54 | 453 |

La tasa de acierto incluye los casos cuya etiqueta correcta es `null`. El umbral de decisión se ajustó con el split `dev` de la misma versión. Respecto a v0.3, los falsos positivos bajan de 56 a 54 y las omisiones suben de 450 a 453. El objetivo declarado por el autor es alcanzar el 95 % de acierto; esta vista previa está lejos de esa meta. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el paquete completo ocupa 9,93 MB y la entrada de inferencia documentada es por CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para el volumen de cálculo descrito.
- GPU de consumo: no es necesario; el modelo cabe holgadamente en cualquier equipo, incluidos Raspberry Pi y contenedores de baja memoria.
- Despliegue: script propio `lite_boundary.py` con dependencias en `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo a nivel de carácter y con decisión estadística, se espera baja latencia por consulta, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tamaño del paquete | Idiomas | Tarea | Licencia | Tasa de acierto publicada |
|---|---:|---|---|---|---|
| text-defragment-lite-lite (este) | 9,93 MB | ja, en | Selección de continuación OCR | other | 74,65 % (test v1) |
| text-defragment-lite | 87,22 MB | ja, en | Selección de continuación OCR | other | no disponible |
| text-defragment (estándar) | 288,38 MB | ja, en | Selección de continuación OCR | other | no disponible |

Las tres variantes pertenecen al mismo autor y comparten la tarea y el formato de entrada JSONL. La información disponible no incluye tasas de acierto de las variantes Lite y estándar, por lo que no es posible comparar su rendimiento numéricamente. No se conocen modelos de terceros directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Tasa de acierto del 74,65 % en test, muy por debajo del objetivo del 95 %; no es adecuada para producción sin revisión humana o sin un umbral de confianza adicional.
- Las omisiones (453 de 2.000) son mucho más frecuentes que los falsos positivos (54), lo que implica que el modelo tiende a devolver `null` aunque exista una continuación válida.
- Solo cubre japonés e inglés; no hay soporte documentado para otras lenguas.
- La licencia es "other" y la vista previa está autorizada para evaluación local; es imprescindible revisar LICENSE y NOTICE.md antes de cualquier uso comercial, ya que las condiciones de los materiales de entrenamiento pueden imponer restricciones.
- El modelo depende de un formato de entrada muy específico (anchor más 1 a 5 candidatos con `id` únicos); no es un modelo generativo de propósito general.
- Riesgo de alucinación limitado por su naturaleza discriminativa, pero puede seleccionar una continuación incorrecta cuando las estadísticas de unión son ambiguas o el OCR introduce ruido severo.
- No se documentan sesgos lingüísticos concretos, pero al entrenarse sobre un dataset propio (text-defragment-dataset v1) hereda las características de su composición, no detallada en la información disponible.
- No hay soporte documentado para aceleración por GPU ni para servidores de inferencia estándar, lo que limita su escalado en despliegues de alto volumen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sasakiy84/text-defragment-lite-lite
- Demo pública: https://huggingface.co/spaces/sasakiy84/text-defragment-demo
- Variante estándar: https://huggingface.co/sasakiy84/text-defragment
- Variante Lite: https://huggingface.co/sasakiy84/text-defragment-lite
- Registro de evaluación: evaluation.json (incluido en el repositorio del modelo)
- Licencia: LICENSE (incluido en el repositorio del modelo)
- Aviso de materiales de entrenamiento: NOTICE.md (incluido en el repositorio del modelo)
