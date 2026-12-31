# tejes49/indic-name-matcher

## Resumen

Indic Name Matcher es un modelo de clasificación de pares de nombres diseñado para decidir si dos nombres escritos pertenecen a la misma persona. Lo desarrolla el usuario tejes49 y se distribuye como un modelo ONNX de 3,4 MB acompañado de un único archivo Python, pensado para ejecutarse en CPU con solo `numpy` y `onnxruntime`. Resuelve un problema concreto de los procesos KYC (conocimiento del cliente) en la India: comprobar si el nombre de un documento coincide con el nombre declarado cuando aparecen en escrituras distintas o con variantes de transliteración.

El modelo devuelve tres etiquetas: SAME, NEEDS_PROOF y DIFFERENT, cada una acompañada de un motivo. Está entrenado sobre datos de Aksharantar y del benchmark de pares de nombres KYC indios, y cubre inglés más ocho escrituras indias (hindi, tamil, telugu, bengalí, guyaratí, maratí, canarés y malabar). Por su tamaño reducido y su licencia Apache 2.0, es relevante para pipelines de verificación documental de bajo coste computacional, con una velocidad de unas 56 comparaciones por segundo en una CPU gratuita de Colab.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer pequeño (modelo de clasificación de pares de palabras) |
| Parámetros totales | 3.292.417 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en formato ONNX) |
| Idiomas soportados | Inglés y escrituras indias: hindi, tamil, telugu, bengalí, guyaratí, maratí, canarés, malabar |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El núcleo es un transformer pequeño de 3,29 millones de parámetros que recibe dos palabras individuales de forma conjunta y emite una probabilidad de que sean el mismo nombre, en cualquiera de las escrituras soportadas o en su forma romanizada. Sobre esa puntuación se aplica una capa de reglas en Python: divide nombres completos en palabras, elimina tratamientos (Mr, Smt, Thiru, श्रीमती…), expande abreviaturas como Mohd/Md/Kr, interpreta iniciales (incluidas las escritas con letras sueltas como எஸ்.), gestiona el formato apellido-nombre separado por coma, une palabras partidas (Senthil Kumar = Senthilkumar), alinea las palabras y decide con umbrales: por debajo de 0,5 son distintos, a partir de 0,8 son el mismo, y en medio queda como dudoso.

Los datos de entrenamiento provienen de la partición de entrenamiento de Aksharantar (ocho idiomas, entidades nombradas primero), excluyendo todas las palabras de sus particiones de validación y test. Los pares incluyen nombre nativo frente a romanizado, variantes ortográficas de romanización y el mismo nombre en dos escrituras (etiquetados como iguales), así como nombres parecidos reales y cambios de una letra que generan un nombre distinto (por ejemplo Kumar/Kumari). La lista swami93/indian-names-1.5M se usó para ponderar. Los umbrales (0,5 y 0,8) se fijaron sobre 4000 filas de train_v6 y nunca sobre un conjunto de test. No se menciona uso de RLHF ni de DPO.

## Capacidades

- Generación de la decisión de coincidencia entre dos nombres con tres etiquetas (SAME, NEEDS_PROOF, DIFFERENT) y motivo asociado.
- Emparejamiento entre scripts distintos y con variantes de romanización.
- Normalización de nombres: eliminación de tratamientos, iniciales, expansión de abreviaturas y unión de palabras divididas.
- Gestión de formatos documentales como SURNAME, GIVEN.
- Inferencia en CPU con solo `numpy` y `onnxruntime`, sin GPU.
- Aplicación de política de anotación del benchmark KYC: las partes ausentes y las iniciales requieren prueba; un nombre propio o intermedio distinto, o una inicial en conflicto, implica DIFFERENT.

## Casos de uso

- Verificación KYC en entidades financieras: comprobar si el nombre de un documento de identidad transcrito en tamil coincide con el nombre declarado en inglés; el modelo marca SAME con motivo SCRIPT_VARIANT cuando son equivalentes y NEEDS_PROOF cuando faltan partes que revisar.
- Onboarding digital con formularios multi-script: si el usuario introduce el nombre en hindi y la empresa lo almacena en alfabeto latino, el modelo detecta equivalencias de transliteración sin necesidad de GPU.
- Enrutado de casos en equipos de cumplimiento: clasificar automáticamente los pares en DIFFERENT, SAME o NEEDS_PROOF para que solo los dudoso lleguen a revisión humana, reduciendo carga manual.
- Detección de suplantación en sanciones y listas de vigilancia: comparar nombres de clientes con entradas de listas, usando las etiquetas DIFFERENT y SAME para priorizar alertas o descartar falsos positivos.
- Normalización de bases de datos de clientes: deduplicar registros de distintas sucursales o sistemas que almacenan el mismo nombre con abreviaturas o tratamientos distintos.
- Procesamiento batch en entornos sin GPU: su velocidad de unas 56 comparaciones por segundo en CPU gratuita permite lote de miles de registros en poca máquina, adecuado para conciliaciones puntuales.
- Investigación sobre entidad-resolution en lenguas de la India: modelo base para estudiar transliteración y variantes ortográficas con el benchmark público de pares.

## Benchmarks y rendimiento

Resultados en macro-F1 y porcentaje de falsos aceptados (porcentaje de pares no-SAME llamados SAME erróneamente). Los conjuntos de test proceden de AryanM121/indian-kyc-name-pairs-v6. Las líneas "best fuzzy" son reimplementaciones del autor con dos umbrales ajustados sobre el archivo de train. La columna "4B judge" recoge los números reportados por AryanM121/kyc-name-match-judge-qwen3.5-4b-v6 (modelo de 4,5 GB).

| Conjunto de test | n | Acierto % | Este modelo (macro-F1 / falsos aceptados %) | Mejor fuzzy | 4B judge |
|---|---|---|---|---|---|
| test.jsonl | 440 | 100,0 | 100,0 / 0,0 | 47,9 / 6,2 | 100,0 / 0,0 |
| test_v2.jsonl | 440 | 99,8 | 99,7 / 0,0 | 49,7 / 6,7 | 99,1 / 0,0 |
| test_xscript.jsonl | 330 | 98,8 | 98,8 / 0,0 | 16,4 / 0,0 | 98,8 / 0,0 |
| test_ood_india.jsonl | 150 | 91,3 | 91,4 / 11,0 | 46,2 / 23,0 | 94,1 / 3,0 |
| test_docformat.jsonl | 180 | 99,4 | 99,4 / 0,0 | 51,1 / 23,3 | 100,0 / 0,0 |
| test_akblind.jsonl | 200 | 96,5 | 97,2 / 1,0 | 33,3 / 0,0 | - |
| test_realspell.jsonl | 230 | 99,1 | 99,0 / 1,2 | 25,8 / 0,0 | - |
| hand_test (no ciego) | 191 | 99,5 | 99,5 / 1,4 | 44,3 / 11,6 | - |

En Aksharantar-blind (palabras nunca vistas en entrenamiento), acierto del 96,5 % y 1 de 100 nombres distintos aceptados; el juez de 4B reporta un 94,0 % y 5 de 100. Los resultados del modelo son menos ciegos que los de la primera ejecución porque las reglas de `namematch.py` se mejoraron tras revisar los errores del primer test. Velocidad: unas 56 comparaciones por segundo en una CPU gratuita de Colab.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un ONNX de 3,4 MB que funciona con `numpy` y `onnxruntime`, sin necesidad de GPU.
- VRAM estimada: no aplica en ejecución CPU; con GPU sería insignificante por el tamaño del modelo.
- Caben en cualquier portátil y портátil, incluso sin aceleración gráfica.
- Despliegue: ejecución directa con Python (`namematch.py` + ONNX), sin necesidad de marcos de servicio tipo vLLM o TGI para este tamaño; llama.cpp u Ollama no son aplicables porque no se distribuye en GGUF.
- Latencia y throughput: aproximadamente 56 pares de nombres por segundo en una CPU gratuita de Colab (no se indican medidas en GPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic Name Matcher (este) | 3,29 M | ONNX + Python | Macro-F1 91,4-100 en test; 96,5 % en Aksharantar-blind | Apache 2.0 | Hugging Face |
| AryanM121/kyc-name-match-judge-qwen3.5-4b-v6 | 4B (4,5 GB) | No disponible | Macro-F1 94,1-100 en los conjuntos con dato; 94,0 % en Aksharantar-blind | No disponible | Hugging Face |
| Baseline fuzzy (reimplementación del autor) | Reglas léxicas | Código | Macro-F1 16,4-51,1 | No disponible | Interna del autor |

El modelo de 4B obtiene mejor puntuación en el conjunto fuera de distribución (94,1 frente a 91,4), pero consume alrededor de mil veces más almacenamiento y no puede ejecutarse solo en CPU con la misma ligereza. En la mayoría de conjuntos, el modelo pequeño iguala o supera al juez de 4B con mucha menor huella.

## Limitaciones y advertencias

- Las romanizaciones siguen hábitos ortográficos indios; nombres muy raros, escrituras urdu, panyabí u odia y apodos (Bunty = Rajesh) no están cubiertos.
- Solo compara nombres; no prueba identidad. Debe usarse para enrutar casos, con revisión humana preceptiva en los NEEDS_PROOF.
- En el conjunto fuera de distribución test_ood_india el porcentaje de falsos aceptados sube al 11,0 %, bastante superior al 0 % de casi todos los demás conjuntos; conviene vigilar este escenario en producción.
- Las reglas de `namematch.py` se ajustaron tras observar los errores del primer test, por lo que las métricas tienen un sesgo favorable frente a un test completamente ciego; la primera ejecución dio valores más bajos (test v1 97,3, OOD 78,2).
- El hand_test es del propio autor y no es ciego.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, siempre que se mantenga el aviso de licencia.
- Al ser un modelo de 3,29 M de parámetros con reglas heurísticas asociadas, no dispone de contexto extendido ni de razonamiento de largo alcance; cualquier tarea más allá de comparar nombres queda fuera de su ámbito.

## Enlaces

- Hugging Face: https://huggingface.co/tejes49/indic-name-matcher
- Código fuente: https://github.com/tejes49/indic-name-matche
- Dataset Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Dataset de pares KYC: https://huggingface.co/datasets/AryanM121/indian-kyc-name-pairs-v6
- Lista de nombres para ponderación: https://huggingface.co/swami93/indian-names-1.5M
