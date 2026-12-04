# nosheen-dara/Autocorrect_English_Spelling

## Resumen

Autocorrect English Spelling es un corrector ortografico estadistico para ingles desarrollado por nosheen-dara como proyecto de fin de master (MSc NLP). No es una red neuronal ni un transformer: se trata de un sistema de recuperacion de candidatos y ranking basado en trigramas de caracteres, distancia de Damerau-Levenshtein y modelos de frecuencia de n-gramas de palabras, empaquetado en formato pickle y JSON. Resuelve el problema de la correccion ortografica en texto ingles escrito, tomando frases con errores (`incorr`) y devolviendo frases corregidas (`corr`).

El modelo se entreno sobre el dataset sintetico `startc/synthetic-spelling`, particion `csd` de ingles escrito, con un maximo de 40.000 pares de frases filtradas. La relevancia practica es limitada: el resultado medido en el conjunto de test retenido es de un 10,90 % de coincidencia exacta de frase, lo que indica que la mayoria de las frases no se corrigen de forma identica a la referencia. Es util como referencia didactica de un pipeline NLP clasico y como baseline ligero (0,1 GB), no como solucion de produccion.

El repositorio incluye el modelo serializado (`traditional_autocorrect_model.pkl`), una version portable en JSON (`model.json`) usada por el Space publico, metadatos de procedencia del dataset y ficheros CSV con metricas de validacion y test. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estadistico de n-gramas (trigramas de caracteres para recuperacion de candidatos, unigramas/bigramas/trigramas de palabras para ranking); no es una red neuronal |
| Parametros totales | no disponible (no aplica: contadores de frecuencias, no pesos neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa frases; sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pkl` (pickle de Python con contadores y configuracion) y `.json` (modelo portable para el Space estatico) |

## Arquitectura y entrenamiento

El sistema sigue un pipeline clasico de correccion ortografica en cuatro etapas: recuperacion de candidatos mediante trigramas de caracteres, filtrado por distancia de Damerau-Levenshtein con un maximo de dos ediciones, estimacion de frecuencias de unigramas, bigramas y trigramas de palabras a partir de las frases objetivo de entrenamiento, y ranking contextual de candidatos seleccionado sobre validacion (se evaluaron pesos 0,30, 0,50 y 0,70). Ademas, se aprenden pares de correccion palabra erronea a palabra correcta a partir de las frases alineadas del dataset.

El entrenamiento utiliza como maximo 40.000 pares de frases del dataset sintetico `startc/synthetic-spelling` (particion `csd`, ingles escrito), con una division aproximada de 80 % entrenamiento, 10 % validacion y 10 % test, aplicando agrupacion para reducir fuga de datos entre particiones. No se usa ningun corpus de audio ni ASR. Al ser un modelo estadistico, no tiene epocas, tasa de aprendizaje ni curvas de perdida neuronal; la model card lo indica explicitamente.

## Capacidades

- Correccion ortografica de texto en ingles escrito, a nivel de palabra y de frase.
- Recuperacion de candidatos por similitud de trigramas de caracteres.
- Manejo de errores de hasta dos ediciones (insercion, borrado, sustitucion, transposicion) mediante Damerau-Levenshtein.
- Ranking contextual de candidatos usando frecuencias de n-gramas de palabras.
- Aplicacion de pares de correccion aprendidos de las frases de entrenamiento.
- Exportacion del modelo a JSON para despliegue en un Space estatico sin dependencias de pickle.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Baseline de referencia en investigacion: sirve para comparar un corrector estadistico clasico frente a modelos neuronales (BERT, T5, ByT5) en tareas de correccion ortografica, con metricas reproducibles en los CSV incluidos.
- Preprocesado ligero de texto en ingles: normalizacion de errores tipograficos frecuentes antes de indexar documentos o alimentar un buscador, dado el bajo coste computacional (0,1 GB, sin GPU).
- Prototipado rapido en entornos sin GPU: al no requerir aceleracion por hardware, puede ejecutarse en CPU y desplegarse como servicio sencillo en el Space de Hugging Face.
- Demostracion docente de un pipeline NLP: ilustra recuperacion de candidatos, distancia de edicion y modelos de lenguaje estadisticos en un curso de NLP.
- Herramienta de sugerencia con revision humana: el Space publico puede usarse para proponer correcciones que un revisor valide antes de aplicar, tal como advierte la model card.
- Filtrado de ruido en datasets sinteticos: util para estudiar como se comporta un corrector entrenado con errores sinteticos frente a errores reales, y para medir la brecha entre ambos dominios.
- Generacion de pares de correccion para aumento de datos: los pares aprendidos palabra erronea a palabra correcta pueden servir como semilla en la construccion de datasets de correccion.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Coincidencia exacta de frase (sentence exact match) | 10,90 % | Test retenido |

No se han publicado en la informacion disponible resultados adicionales (precision por palabra, F1, tasas de sobrecorreccion) ni comparaciones con otros modelos. Los ficheros `autocorrect_validation_metrics.csv` y `autocorrect_test_metrics.csv` del repositorio contienen las metricas de evaluacion reales, pero sus valores no se detallan en la model card.

## Requisitos de hardware

- VRAM para inferencia: 0 GB; el modelo no usa GPU.
- GPU recomendadas: no aplica; se ejecuta en CPU.
- Cabe en cualquier GPU consumer o en un equipo sin GPU: el repositorio ocupa 0,1 GB y el modelo JSON es portable.
- Opciones de despliegue: carga directa del pickle en Python (solo desde fuentes de confianza), carga del JSON en un Space estatico de Hugging Face, o servicio HTTP propio en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de n-gramas y distancia de edicion, la latencia depende del tamano de la frase y del vocabulario, no de aceleracion por hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Autocorrect English Spelling | Estadistico (n-gramas + Damerau-Levenshtein) | no aplica | no disponible | Recuperacion de candidatos y ranking por frecuencias | Apache 2.0 |
| SymSpell | Estadistico (correccion por distancia de edicion) | no aplica | no disponible | Diccionario de frecuencias y busqueda por borrado | MIT |
| Norvig spell corrector | Estadistico (n-gramas) | no aplica | no disponible | Ediciones a distancia 1-2 y probabilidad de unigramas | Dominio publico |
| Modelos neuronales de correccion (p. ej. T5/BART ajustados) | Transformer encoder-decoder | cientos de millones a miles de millones | cientos a miles de tokens | Seq2seq entrenado | variable |

La comparacion cuantitativa con estas alternativas no esta disponible en la informacion proporcionada. Frente a los correctores neuronales, este modelo carece de comprension semantica y de contexto largo; frente a SymSpell o al corrector de Norvig, anade ranking contextual con bigramas y trigramas y pares de correccion aprendidos.

## Limitaciones y advertencias

- El dataset contiene errores ortograficos sinteticos, no necesariamente errores escritos por usuarios reales; el rendimiento en texto real puede ser inferior.
- Puede sobrecorregir palabras raras o poco frecuentes.
- No detecta ni corrige errores que requieran mas de dos ediciones.
- El resultado medido de coincidencia exacta de frase es solo del 10,90 %, por lo que la mayoria de las frases no se corrigen de forma identica a la referencia.
- Las sugerencias del Space publico deben revisarse antes de usarse en produccion.
- El pickle serializado solo debe cargarse desde fuentes de confianza; el Space publico usa `model.json` en su lugar.
- Solo soporta ingles; no hay soporte multilingue.
- No dispone de comprension semantica ni de contexto largo, al no ser un modelo neuronal.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y no atribuir al modelo garantias de calidad.
- No se han publicado resultados de benchmarks mas alla de la metrica de coincidencia exacta de frase indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nosheen-dara/Autocorrect_English_Spelling
- Space publico: https://huggingface.co/spaces/nosheen-dara/Autocorrect_English_Spelling
- Dataset de entrenamiento: https://huggingface.co/datasets/startc/synthetic-spelling
