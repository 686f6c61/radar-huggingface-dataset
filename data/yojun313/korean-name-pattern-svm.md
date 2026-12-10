# yojun313/korean-name-pattern-svm

## Resumen

El modelo `korean-name-pattern-svm` es un clasificador de texto basado en una máquina de vectores de soporte (SVM) lineal que determina qué patrón de denominación sigue un nombre personal romanizado. Lo desarrolla Minsu Kim (usuario `yojun313`) y se publica bajo licencia Apache 2.0. No emplea redes neuronales ni preentrenamiento: se apoya en características dispersas construidas con TF-IDF de caracteres y de palabras, más seis puntuaciones de perfil estilístico que miden cuánto se parece el nombre a patrones coreanos, del ámbito chino o occidentales. El entrenamiento se completa en CPU en unos diez minutos.

El modelo distingue tres clases: nombres no coreanos (clase 0), nombres coreanos (clase 1) y nombre de pila occidental con apellido coreano en posición final (clase 2). Esta separación permite al llamador aplicar políticas distintas de inclusión o exclusión según su criterio. La etiqueta describe únicamente cómo está escrito el nombre, no la nacionalidad ni la etnia de ninguna persona.

Es relevante por su eficiencia extrema: con unos 10 MB de pesos, 332.778 características y más de 4,2 millones de nombres de entrenamiento, alcanza un macro F1 de 0,9927 en un conjunto de prueba de 30.000 nombres. Supone una alternativa ligera y auditable frente a enfoques neuronales para una tarea de clasificación muy concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVM lineal (LinearSVC) sobre características dispersas TF-IDF y puntuaciones de perfil estilístico |
| Parametros totales | no disponible (modelo basado en características, no en pesos neuronales; 332.778 características) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: un nombre personal romanizado) |
| Tipos de cuantizacion | no aplica (serialización en pickle/joblib) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (pickle de Python, ~10 MB) |

## Arquitectura y entrenamiento

El modelo es un `LinearSVC` con `C=1` y `class_weight="balanced"` entrenado sobre 332.778 características. El vector de entrada combina tres bloques: TF-IDF de caracteres del nombre completo con `char_wb` de 1 a 4 gramas y 100.000 términos; un segundo bloque TF-IDF para las palabras adyacentes a un apellido coreano conocido en primera o última posición; y seis puntuaciones de perfil estilístico que cuantifican el aspecto coreano, del ámbito chino u occidental de esas palabras. Las puntuaciones de perfil de las filas de entrenamiento se obtienen mediante validación cruzada de 3 pliegues.

El conjunto de entrenamiento consta de 4.283.816 nombres (2.210.152 de clase 0, 1.936.069 de clase 1 y 137.595 de clase 2), el mismo dataset empleado por los otros dos métodos del proyecto. No hay preentrenamiento ni ajuste por RLHF/DPO. Las puntuaciones de perfil se diseñaron tras estudiar los errores de versiones anteriores del SVM en el conjunto de prueba compartido, por lo que ese conjunto no constituye una prueba ciega para este modelo.

## Capacidades

- Clasificación de nombres personales romanizados en tres patrones: no coreano, coreano y nombre de pila occidental con apellido coreano.
- Detección de nombres escritos con iniciales (por ejemplo, "S. W. Park").
- Manejo de órdenes de nombre tanto "nombre apellido" como "apellido nombre".
- Salida de márgenes SVM por clase (no probabilidades calibradas), permitiendo al llamador aplicar umbrales o políticas de inclusión/exclusión.
- Soporte bilingüe de entrada en inglés y coreano romanizado.
- Inferencia en CPU con requisitos mínimos de recursos.
- Integración mediante paquete Python propio (`svm`) y script de línea de comandos (`predict.py`).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Normalización de bases de datos de autores: clasificar listas de nombres romanizados de publicaciones académicas para separar autores coreanos de no coreanos y aplicar reglas de ordenación o deduplicación coherentes con el patrón de denominación.
- Enriquecimiento de registros bibliográficos: dado un listado de nombres de artículos (como el caso de autores de papers de seguridad citado en la model card), asignar la etiqueta de patrón para mejorar la desambiguación de autores homónimos.
- Filtrado previo en pipelines de datos multilingües: descartar o marcar nombres que no siguen patrones coreanos antes de aplicar modelos más costosos, reduciendo el volumen de procesamiento.
- Gestión de contactos y CRM: inferir el orden de nombre y apellido en registros importados de fuentes heterogéneas para presentar los nombres de forma consistente.
- Preprocesamiento para tareas de romanización: identificar qué nombres siguen el patrón coreano para dirigirlos a módulos específicos de transliteración o validación.
- Investigación lingüística y demográfica agregada: analizar grandes corpus de nombres para estudiar la distribución de patrones de denominación sin inferir atributos individuales.
- Verificación de calidad en formularios: detectar posibles inversiones de nombre y apellido en datos introducidos por usuarios y sugerir correcciones.

## Benchmarks y rendimiento

Conjunto de prueba compartido de 30.000 nombres (10.000 por clase, sin solapamiento de nombres ni grupos de nombres con el entrenamiento):

| Metrica | Valor |
|---|---:|
| Exactitud | 0,9927 |
| Macro F1 | 0,9927 |
| F1 clase 0 / 1 / 2 | 0,9971 / 0,9905 / 0,9904 |
| Politica include: precision / recall / F1 | 0,9986 / 0,9986 / 0,9986 |
| Politica exclude: precision / recall / F1 | 0,9819 / 0,9993 / 0,9905 |

Matriz de confusión (filas: clase real; columnas: clase predicha):

| | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 9.971 | 24 | 5 |
| 1 | 5 | 9.993 | 2 |
| 2 | 24 | 160 | 9.816 |

Comparación con los otros métodos del proyecto (macro F1 en el mismo conjunto de prueba): Qwen3-0.6B + LoRA 0,9944; modelo de lenguaje de n-gramas de caracteres 0,9892.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: el modelo ocupa unos 10 MB en disco y opera en memoria RAM convencional.
- Despliegue: paquete Python `svm` incluido en el repositorio, script `predict.py`, o carga directa de `model.joblib` con Python 3.11.13, numpy 2.2.6, scikit-learn 1.9.1 y scipy 1.17.1.
- Latencia y throughput: no se han publicado cifras concretas; el entrenamiento en CPU tarda unos diez minutos y la inferencia es de baja latencia por diseño.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Macro F1 | Licencia | Formato |
|---|---|---|---|---|---|---|
| korean-name-pattern-svm | SVM lineal | no aplica (332.778 características) | no aplica | 0,9927 | Apache 2.0 | joblib |
| korean-name-pattern-qwen3-0.6b | LLM + LoRA | 0,6B | no disponible | 0,9944 | no disponible | no disponible |
| korean-name-pattern-charlm | n-gramas de caracteres | no aplica | no aplica | 0,9892 | no disponible | no disponible |

## Limitaciones y advertencias

- El 79 % del conjunto de prueba es sintético y sus etiquetas siguen las mismas reglas que los datos de entrenamiento; los resultados no son extrapolables a nombres de otra procedencia.
- El conjunto de prueba está equilibrado 1:1:1; en entornos donde predominan nombres no coreanos, la precisión será menor.
- Solo 11 personas reales figuran en la clase 2 del conjunto de prueba, por lo que el rendimiento sobre nombres coreanos de ultramar reales es desconocido.
- La clase 2 solo cubre el orden "nombre de pila + apellido"; un nombre con apellido primero y nombre occidental ("Lee Vicki") queda fuera de los datos de entrenamiento.
- Los errores se concentran en nombres de pila occidentales vistos solo en contextos no coreanos (Paulina, Yessenia), en nombres que se asemejan a sílabas coreanas (Mirna) y en nombres taiwaneses y chinos con apellido compartido con el coreano (Lee, Lim, Song).
- Las puntuaciones de perfil se diseñaron tras analizar los errores en el conjunto de prueba compartido, por lo que este no es una prueba ciega.
- El modelo devuelve márgenes SVM, no probabilidades calibradas; no deben interpretarse como confianza probabilística.
- `model.joblib` es un pickle de Python: al deserializarlo se ejecuta código, por lo que solo debe cargarse desde fuentes de confianza.
- Un nombre por sí solo no puede establecer la identidad de una persona; no debe usarse para tomar decisiones sobre individuos.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias éticas del autor sobre no inferir atributos personales deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yojun313/korean-name-pattern-svm
- Repositorio del proyecto (código, descripción de datos y listas de errores): https://github.com/yojun313/NameClassfier
- Modelo alternativo Qwen3-0.6B + LoRA: https://huggingface.co/yojun313/korean-name-pattern-qwen3-0.6b
- Modelo alternativo de n-gramas de caracteres: https://huggingface.co/yojun313/korean-name-pattern-charlm
