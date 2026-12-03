# squarehare/LFM3-1.7B-Q4_K_M-FFN-Loop-GGUF

## Resumen

LFM3-1.7B-Q4_K_M-FFN-Loop-GGUF es una modificación experimental del modelo LFM3-1.7B de Liquid AI, publicada por el usuario squarehare. No se trata de un modelo nuevo entrenado desde cero, sino de una copia cuantizada en Q4_K_M del checkpoint original a la que se le ha aplicado una técnica de "depth-looping": tras la visita normal a las capas 8 a 11 de la red, esas mismas capas se vuelven a ejecutar con actualizaciones residuales de la feed-forward a un cuarto de intensidad y con las contribuciones de atención y convolución corta anuladas. El resultado se desenrolla en el fichero GGUF, de modo que las matrices cuantizadas aparecen duplicadas.

El modelo base LFM3-1.7B es un transformer de aproximadamente 1.972 millones de parámetros (1,7B nominales) desarrollado por Liquid AI, orientado a generación de texto y conversación. Esta variante concreta no ha pasado por entrenamiento ni recuantización adicional: es un experimento de inferencia que busca modificar el comportamiento del modelo en tareas de elección múltiple mediante la repetición de capas.

Su relevancia es acotada y experimental. El autor documenta que el bucle no mejora la precisión por sí mismo: la ganancia observada en el benchmark ARC proviene de la técnica de decodificación (promediado sobre cuatro órdenes de respuesta), no del looping. Con el mismo decodificador, el modelo original sin modificar obtiene resultados prácticamente idénticos o ligeramente superiores. Es, por tanto, una pieza útil para quien quiera estudiar efectos de depth-looping en modelos cuantizados pequeños, no una mejora de producción sobre el modelo de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de Liquid AI) con bucle de profundidad experimental sobre capas 8-11 (FFN a 1/4 de intensidad, atención y convolución corta anuladas) |
| Parametros totales | 1.972.198.720 (modelo base); el GGUF almacena copias repetidas de las matrices de las capas 8-11 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de ejecución documentado (no se especifica el máximo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B es un transformer de Liquid AI. Sobre él, esta variante introduce una modificación estructural en tiempo de inferencia: después de la visita estándar a las capas 8 a 11, esas mismas capas se vuelven a recorrer aplicando únicamente actualizaciones residuales de la feed-forward a un cuarto de su intensidad, mientras que las actualizaciones residuales de atención y de convolución corta se fijan a cero. El bucle se desenrolla estáticamente, por lo que el GGUF contiene copias repetidas de las matrices cuantizadas de esas capas.

No hubo entrenamiento, ajuste fino ni recuantización: la modificación se aplica sobre los pesos Q4_K_M ya cuantizados del modelo original. El autor indica explícitamente que no se realizó ningún proceso de entrenamiento. La única innovación técnica es, por tanto, el esquema de repetición de capas con residuales atenuados, junto con un decodificador opcional de elección múltiple que promedia las probabilidades de la siguiente letra sobre cuatro órdenes cíclicos de las opciones y las realinea a las respuestas originales. Existe además un método alternativo de un solo paso basado en un prior fijo de posición de respuesta estimado sobre validación de ARC, cuyo comportamiento en otros formatos de pregunta no está probado.

## Capacidades

- Generación de texto y conversación: hereda las capacidades del LFM3-1.7B original, orientado a text-generation y uso conversacional.
- Razonamiento de elección múltiple: el autor evalúa el modelo en preguntas de AI2 ARC (niveles Easy y Challenge) con evaluación zero-shot de chat nativo y elección forzada.
- Decodificación con promediado de órdenes: incluye un script (`followup/decoder/answer_mcq.py`) que promedia probabilidades sobre cuatro órdenes cíclicos de opciones.
- Corrección de posición de un solo paso: método alternativo con prior fijo de slot de respuesta (estimado en validación de ARC).
- Enrutamiento adaptativo (no incluido en el repositorio): política que consulta órdenes adicionales solo cuando las dos mejores opciones están próximas, con recuento de llamadas simulado, no medido.
- Compatibilidad con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre depth-looping: permite reproducir y estudiar el efecto de repetir capas con residuales atenuados en un modelo cuantizado pequeño, comparando directamente contra el checkpoint original de Liquid AI.
- Evaluación de técnicas de decodificación en elección múltiple: el repositorio incluye el script de promediado sobre cuatro órdenes y datos de benchmark en CSV, útil para replicar experimentos de selección de respuesta en ARC.
- Despliegue local ligero en CPU: con 1,2 GB de repositorio y ejecución vía llama.cpp con `-ngl 0`, encaja en entornos sin GPU para pruebas de concepto de generación de texto.
- Pruebas de pipelines con llama.cpp: sirve para validar integraciones con `llama-server` y endpoints compatibles en un modelo de 1,7B cuantizado.
- Estudio de calibración de priors de posición: el método de corrección de un solo paso y el prior estimado en ARC permiten analizar sesgos de posición en tareas de opción múltiple.
- Comparación de protocolos de evaluación: los tres conjuntos de resultados (160, 96 y 512 preguntas) con protocolos distintos permiten estudiar cómo varían las conclusiones según el cohorte y el método de puntuación.

## Benchmarks y rendimiento

Resultados del autor sobre preguntas de AI2 ARC (evaluación zero-shot de chat nativo con elección forzada; no son puntuaciones oficiales del harness de ARC). Mismas 160 preguntas retenidas:

| Seleccion de respuesta | FFN Loop Q4 | Stock Q4 | Llamadas por pregunta | Tiempo CPU tibio s/item (loop / stock) |
|---|---:|---:|---:|---:|
| Orden original | 97/160 (60,63%) | 103/160 (64,38%) | 1 | 0,597 / 0,587 |
| Corrección de posición de un paso | 106/160 (66,25%) | 109/160 (68,13%) | 1 | 0,597 / 0,587 |
| Promediado de cuatro órdenes | 123/160 (76,88%) | 124/160 (77,50%) | 4 | 2,444 / 2,224 |

Segundo conjunto de 96 preguntas (enrutamiento adaptativo):

| Seleccion de respuesta | FFN Loop correctas | Llamadas medias loop | Stock correctas | Llamadas medias stock |
|---|---:|---:|---:|---:|
| Orden original | 60/96 | 1,00 | 62/96 | 1,00 |
| Corrección de posición de un paso | 64/96 | 1,00 | 67/96 | 1,00 |
| Enrutamiento adaptativo | 69/96 | 1,65 | 67/96 | 1,31 |
| Promediado de cuatro órdenes | 73/96 | 4,00 | 75/96 | 4,00 |

Conjunto original de 512 preguntas (solo checkpoint, un pase, sin promediado de órdenes):

| Checkpoint Q4 | Precision en orden original |
|---|---:|
| Stock LFM3-1.7B | 363/512 (70,90%) |
| Bucle inicial de dos medias pasadas | 344/512 (67,19%) |
| Este bucle solo FFN | 346/512 (67,58%) |

La ganancia del promediado de cuatro órdenes frente al orden original en las mismas 160 preguntas fue de +16,25 puntos porcentuales (intervalo bootstrap pareado estratificado al 95%: +10,00 a +23,13). El autor advierte que la mejora procede de la selección de respuesta y que la comparación no demuestra una ganancia de precisión atribuible al looping. Los tiempos CPU son de puntuación por lotes en caliente, no latencia de petición individual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero GGUF Q4_K_M ocupa aproximadamente 1,2 GB, por lo que cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM si se descargan capas con `-ngl`.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente. El benchmark se ejecutó en CPU.
- Cabe en GPU consumer: sí, por el tamaño del fichero; el autor no documenta pruebas en GPU.
- Opciones de despliegue: llama.cpp (build reciente con soporte LFM3; el benchmark usó `b12921`), `llama-server` con `-ngl 0 -c 4096 --port 8080`, y endpoints compatibles.
- Latencia y throughput: el autor reporta tiempos CPU tibios por elemento de 0,597 s (loop) y 0,587 s (stock) para un pase, y 2,444 s / 2,224 s para el promediado de cuatro órdenes. No son latencias de petición individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado ARC (protocolo del autor) | Licencia | Formato |
|---|---:|---|---|---|---|
| Este FFN Loop Q4 | 1,97B | 4096 en ejemplo | 346/512 orden original; 123/160 con 4 órdenes | lfm-open-license-v1.0 | GGUF Q4_K_M |
| Stock LFM3-1.7B Q4 | 1,97B | no disponible | 363/512 orden original; 124/160 con 4 órdenes | lfm-open-license-v1.0 | GGUF |
| Bucle inicial de dos medias pasadas | 1,97B | no disponible | 344/512 orden original | lfm-open-license-v1.0 | GGUF |

La comparación relevante es interna al propio repositorio: frente al checkpoint original de Liquid AI, esta variante rinde peor en orden original y prácticamente igual con el decodificador de cuatro órdenes. No se dispone de comparación con otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El propio autor concluye que la mejora observada en ARC proviene de la selección de respuesta (promediado de órdenes), no del depth-looping; en orden original el modelo modificado es peor que el stock.
- Las evaluaciones son zero-shot de chat nativo con elección forzada sobre AI2 ARC, no puntuaciones oficiales del harness ni evidencia de mejor razonamiento abierto.
- Los cohortes de 160, 96 y 512 preguntas usan protocolos y métodos de puntuación distintos; solo deben compararse métodos dentro de cada tabla.
- El decodificador de cuatro órdenes multiplica por cuatro las llamadas al modelo y el tiempo de cómputo (2,444 s frente a 0,597 s por elemento en CPU).
- El prior de posición del método de un solo paso se estimó en validación de ARC; su transferencia a otros formatos de pregunta no está probada. Debe evitarse el uso con opciones del tipo "todas las anteriores".
- El enrutamiento adaptativo no está incluido en el repositorio y sus recuentos de llamadas son simulados a partir de puntuaciones guardadas, no latencias medidas.
- El GGUF almacena copias repetidas de las matrices de las capas 8-11, lo que aumenta el tamaño del fichero respecto al original.
- Licencia lfm-open-license-v1.0 (etiquetada como "other"): es necesario revisar sus términos para uso comercial; no se detallan restricciones en la información disponible.
- Idiomas soportados no disponibles; sesgos y riesgo de alucinación no documentados por el autor.
- Requiere una build reciente de llama.cpp con soporte LFM3; builds antiguas pueden no cargar el modelo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/squarehare/LFM3-1.7B-Q4_K_M-FFN-Loop-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Dataset de evaluación AI2 ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Resultados agregados del benchmark (CSV): assets/arc-benchmark-results.csv (en el repositorio del modelo)
- Script de decodificador de elección múltiple: followup/decoder/answer_mcq.py (en el repositorio del modelo)
- Licencia y aviso legal: LICENSE y NOTICE (en el repositorio del modelo)
