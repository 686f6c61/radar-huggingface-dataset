# RahmatullohToirov/uzbek-apostrophe-restorer

## Resumen

Uzbek Apostrophe Restorer es un modelo muy pequeño (262.144 parámetros, pesos de aproximadamente 1 MiB) desarrollado por RahmatullohToirov para restaurar las marcas tipográficas del alfabeto latino uzbeko (oʻ y ʼ) que se pierden habitualmente al escribir en teclados que no las incluyen. Convierte, por ejemplo, "Oqish uchun toliq grant" en "Oʻqish uchun toʻliq grant" insertando U+02BB tras o y g, y U+02BC en el resto de posiciones.

El problema que resuelve es real en la práctica uzbeka: la omisión de apóstrofos altera el significado léxico (sher significa "león" mientras que sheʼr significa "poema") y degrada la recuperación de información. El modelo se apoya en patrones de caracteres largos para sugerir marcas incluso en palabras nunca vistas, complementando a los diccionarios ortográficos.

Su relevancia radica en que la inferencia es completamente local con NumPy y Safetensors (sin envío de texto a servidores) y en que el autor publica evaluaciones detalladas de precisión, recall y efecto en búsqueda con E5 y BM25, lo que permite valorar su uso en producción antes de integrarlo. Es un proyecto recién publicado (25 de diciembre de 2026) sin descargas ni likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 262.144 |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el modelo procesa palabras individuales de 2 a 32 letras latinas básicas) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa, aproximadamente 1 MiB) |
| Idiomas soportados | uz (uzbeko, alfabeto latino) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni la composición exacta del dataset de entrenamiento. Se indica que el modelo se entrenó durante 160 pasos de optimización, que trabaja a nivel de palabra sobre tokens de 2 a 32 letras latinas básicas y que emplea patrones de caracteres largos; el autor muestra que limitar los patrones a tres caracteres reduce el F1 en palabras no vistas de 75,6% a 63,9% (diferencia emparejada de 11,6 puntos, intervalo del 95% de 6,0 a 17,4 con 5.000 muestras bootstrap por oraciones). El seguimiento de la convergencia prolongando los pasos dio 75,6% y 64,3% en el corte principal, y se conservaron los pesos originales.

El conjunto de datos declarado en el Hub es wikimedia/wikipedia y las evaluaciones se realizaron sobre los corpus Uzbek-UT, Uzbek-UzUDT y Uzbek-TueCL. No se mencionan etapas de RLHF, DPO u otras técnicas de alineación, ni datos de contexto largo o entrenamiento multilingüe.

## Capacidades

- Restauración de marcas apostróficas en texto uzbeko con alfabeto latino: inserta ʻ (U+02BB) tras o y g, y ʼ (U+02BC) en el resto de posiciones.
- Recuperación de marcas en palabras nunca vistas en el vocabulario de ajuste (F1 del 75,6% en Uzbek-UT, 74,1% en Uzbek-UzUDT y 88,1% en Uzbek-TueCL sobre tokens no vistos).
- Preservación de las letras existentes, las mayúsculas y el espaciado.
- Omisión deliberada de palabras completamente en mayúsculas, tokens con marcas ya reconocidas, palabras fuera del rango de 2 a 32 letras y cadenas con forma de dirección web o correo electrónico.
- Ejecución local en CPU con NumPy y Safetensors, sin envío de texto a servicios externos.
- Interfaz de Python mediante la clase `Restorer` y el método `restore()`.
- No dispone de generación de texto, razonamiento, código, matemáticas, llamadas a herramientas, capacidades de agente ni visión.

## Casos de uso

- Normalización de consultas de búsqueda: el modelo puede aplicarse a las búsquedas del usuario antes de pasarlas a un motor de recuperación; en el experimento del autor, repair recuperó la redacción original de 69 de 74 consultas alteradas y una búsqueda con E5 small int8 sobre pasajes en uzbeko latino pasó de nDCG@10 de 0,8004 a 0,8332.
- Corrección ortográfica en editores y formularios: ofrece una sugerencia junto al texto original cuando el teclado no tiene la tecla de apóstrofo, manteniendo intacta la entrada del usuario.
- Preprocesamiento de corpus en pipelines de PLN: al procesar texto scrapeado o transcrito del uzbeko, la herramienta restaura marcas en palabras fuera de diccionario, reduciendo el nivel de ruido del corpus wikimedia/wikipedia.
- Indexación de documentos para búsqueda interna: en la comparativa del autor, el sistema con mejor nDCG@10 sobre pasajes uzbekos fue el BM25 de trigramas (0,9588), pero el corrector permite acercar consultas sin marcas a ese resultado antes de la búsqueda.
- Validación de contenidos en datos de entrenamiento: aplicable a la revisión automática de textos de noticias y ficción, donde el F1 en palabras no vistas alcanzó 90,0% y 68,8% respectivamente en muestras pequeñas.
- Integración en herramientas de escritura offline: al pesar aproximadamente 1 MiB y depender solo de NumPy, puede incrustarse en aplicaciones de escritorio o móviles sin conexión ni servidores de inferencia.
- Revisión de títulos y citas bibliográficas: útil para detectar y sugerir marcas en metadatos mal codificados, siempre que el usuario revise manualmente nombres propios e identificadores.

## Benchmarks y rendimiento

Tabla de restauración de marcas ausentes sobre corpus uzbekos (F1 agregado por nivel de posición; variantes tipográficas cuentan como la misma marca):

| Prueba | Tokens elegibles | F1 diccionario | F1 modelo corto | F1 modelo completo | Tokens no vistos | F1 completo en no vistos |
|---|---:|---:|---:|---:|---:|---:|
| Uzbek-UT | 4.964 | 83,5% | 79,8% | 92,7% | 1.168 | 75,6% |
| Uzbek-UzUDT | 1.693 | 80,4% | 80,9% | 90,7% | 493 | 74,1% |
| Uzbek-TueCL | 739 | 78,3% | 76,8% | 94,8% | 259 | 88,1% |

Métricas adicionales sobre Uzbek-UT:

| Métrica | Valor |
|---|---|
| Marcas correctas | 648 de 674 |
| Marcas de referencia | 724 |
| Precisión | 96,1% |
| Recall | 89,5% |
| Tokens sin marcar que recibieron marcas no deseadas | 20 de 4.266 |
| Oraciones intactas modificadas (Uzbek-UT) | 18 de 500 |
| Oraciones intactas modificadas (UzUDT) | 19 de 201 |
| Oraciones intactas modificadas (TueCL) | 0 de 148 |

Experiment de búsqueda (nDCG@10 medio sobre 72 pasajes, con multilingual E5 small int8 y BM25 de trigramas):

| E5 pasajes en | Deleted | Diccionario | Modelo | Original | Modelo menos Original (IC 95%) |
|---|---:|---:|---:|---:|---|
| Uzbek Latin | 0,8004 | 0,8249 | 0,8332 | 0,8332 | +0,0328 [+0,0127, +0,0559] |
| English | 0,7579 | 0,7628 | 0,7563 | 0,7602 | −0,0016 [−0,0228, +0,0201] |

| Sistema de recuperación | nDCG@10 (pasajes en uzbeko) |
|---|---:|
| BM25 de trigramas (con marcas ausentes) | 0,9588 |
| E5 small int8 con modelo | 0,8332 |
| E5 small int8 con diccionario | 0,8249 |
| E5 small int8 sin reparar | 0,8004 |

## Requisitos de hardware

- Inferencia en CPU: el peso del modelo es de aproximadamente 1 MiB, por lo que el requisito de memoria es mínimo y no precisa GPU.
- Uso de GPU: no disponible ni necesario; la inferencia se ejecuta con NumPy y Safetensors.
- Opciones de despliegue: script Python `restore.py` con la clase `Restorer`, que incluye pruebas con `python -m unittest`. No se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI, ni conversión a GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones por token o por lote.
- Dependencias: Python 3.11, NumPy y Safetensors, instalables con `requirements.txt`.

## Comparativa con modelos similares

| Criterio | Uzbek Apostrophe Restorer | Diccionario ortográfico (basado en vocabulario) | BM25 de trigramas (recuperación, no corrector) |
|---|---|---|---|
| Parámetros | 262.144 | no aplica | no aplica |
| F1 en palabras no vistas (Uzbek-UT) | 75,6% | 0% | no aplica |
| F1 general (Uzbek-UT) | 92,7% | 83,5% | no aplica |
| nDCG@10 en búsqueda (Uzbek Latin) | 0,8332 (E5) | 0,8249 (E5) | 0,9588 |
| Licencia | cc-by-sa-4.0 | no disponible | no disponible |
| Formato | safetensors | diccionario | no aplica |

No se conocen otros modelos de restauración de apóstrofos uzbekos publicados en las fuentes disponibles.

## Limitaciones y advertencias

- El modelo solo observa la palabra aislada: no puede desambiguar por contexto; por ejemplo, propone siempre `sheʼr` en lugar de `sher` («león»), lo que puede introducir errores en contextos donde la palabra correcta es la sin marca.
- No identifica el idioma, no repara palabras parcialmente marcadas y no resuelve nombres propios ambiguos; se recomienda conservar el texto original para nombres, citas, identificadores y entradas multilingües.
- En texto intacto modifica un 3,6% de las oraciones de Uzbek-UT (18 de 500) y un 9,5% de UzUDT (19 de 201), por lo que su aplicación automática sobre texto ya correcto no es fiable.
- No puede detectar ni corregir marcas incorrectas ya presentes: solo inserta marcas ausentes.
- Los resultados de búsqueda en pasajes en inglés muestran un cambio prácticamente nulo (−0,0016 nDCG@10 con intervalo de confianza que incluye el cero), y la revisión bilingüe independiente de las anotaciones del piloto está pendiente.
- Las deleciones del experimento son simuladas y pueden no reflejar los errores de tecleo reales.
- Licencia CC BY-SA 4.0: el uso comercial es posible, pero implica atribución y compartir de la misma forma las obras derivadas.
- Las evalucaciones de noticias (F1 90,0%) y ficción (F1 68,8%) corresponden a muestras pequeñas; no deben extrapolarse.
- El tamaño y la popularidad del modelo en el Hub son nulos en el momento de la publicación (0 descargas, 0 likes), por lo que no existe evidencia de producción externa.

## Enlaces

- Hugging Face: https://huggingface.co/RahmatullohToirov/uzbek-apostrophe-restorer
- Repositorio de evaluación y scripts en el propio repo (PROTOCOL.md, REPRODUCE.md, restore.py, requirements.txt, LICENSE.md, spelling.json, transfer.json, transfer.tsv, diagnostics.json, repair.svg)
- Dataset de búsqueda del piloto: https://huggingface.co/datasets/RahmatullohToirov/uzbek-english-scholarship-retrieval
- Modelo E5 utilizado en la evaluación: https://huggingface.co/Xenova/multilingual-e5-small
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/wikimedia/wikipedia
