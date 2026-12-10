# yojun313/korean-name-pattern-charlm

## Resumen

El modelo `korean-name-pattern-charlm` es un clasificador de patrones de nombres personales romanizados, desarrollado por Mose Kim (usuario `yojun313`). No se trata de una red neuronal ni de un modelo de lenguaje preentrenado: es un sistema estadístico clásico construido con scikit-learn que combina modelos de lenguaje de caracteres (n-gramas de orden 7 con suavizado Kneser-Ney interpolado) con una regresión logística multinomial. Dado un nombre romanizado, predice si sigue un patrón no coreano, coreano, o un nombre de pila occidental con apellido coreano.

El problema que resuelve es la desambiguación de nombres romanizados, un caso frecuente en listas bibliográficas, revisiones académicas y metadatos donde apellidos como "Kim", "Lee" o "Park" pueden corresponder tanto a personas coreanas como a nombres chinos, taiwaneses o de otras procedencias. El modelo distingue tres clases y permite al llamador aplicar políticas de inclusión o exclusión según su criterio.

Es relevante por su eficiencia extrema: entrena en CPU en pocos minutos, alcanza un macro F1 de 0,9892 en su conjunto de test y ofrece una alternativa interpretable y ligera frente a enfoques neuronales como Qwen3-0.6B con LoRA (macro F1 0,9944) o una SVM lineal (0,9927). El repositorio ocupa 0,4 GB, mayoritariamente por el fichero `model.pkl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de caracteres (n-gramas de orden 7, Kneser-Ney interpolado) por clase + regresión logística multinomial |
| Parametros totales | no disponible (no es un modelo neuronal; el pickle ocupa ~400 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de cadenas cortas, nombres) |
| Tipos de cuantizacion | no aplica (modelo estadístico, sin pesos neuronales) |
| Idiomas soportados | en, ko (nombres romanizados) |
| Licencia | Apache 2.0 |
| Formato de pesos | Python pickle (`model.pkl`) + paquete Python `charlm/` |

## Arquitectura y entrenamiento

El sistema no emplea redes neuronales. Para cada clase se entrena un modelo de lenguaje de caracteres con n-gramas de orden 7 y suavizado Kneser-Ney interpolado sobre el nombre completo. Adicionalmente se calcula una puntuación por palabra mediante modelos de n-gramas de caracteres por palabra (un modelo de "palabra coreana" frente a uno de "palabra extranjera"). Estas puntuaciones, junto con las del modelo de nombre completo, alimentan una regresión logística multinomial que produce tres probabilidades (clases 0, 1 y 2).

El entrenamiento se realizó sobre 4.283.816 nombres (2.210.152 de clase 0, 1.936.069 de clase 1 y 137.595 de clase 2), el mismo conjunto que los otros dos métodos del proyecto. La configuración (n = 7 para los modelos de nombre completo, mezcla de modelos de clase 0, n = 7 para las puntuaciones por palabra) se seleccionó exclusivamente sobre el split de validación. El ajuste completo se ejecuta en CPU en pocos minutos. La innovación principal es el uso de puntuaciones por palabra interpretables (positivas indican palabra con aspecto coreano) que se exponen al usuario en la salida de `predict.py`.

## Capacidades

- Clasificación de nombres romanizados en tres clases: no coreano, coreano y nombre de pila occidental con apellido coreano.
- Salida de probabilidades calibradas por clase, lo que permite aplicar políticas de inclusión (`P(1) + P(2) >= 0.5`) o exclusión (`P(1) >= 0.5`).
- Puntuación por palabra interpretable: indica qué componente del nombre contribuye a la decisión (por ejemplo, `kim(+3.7)`).
- Manejo de nombres con iniciales (por ejemplo, "S. W. Park").
- Procesamiento por lotes desde línea de comandos (`--words`) o desde Python mediante `predict_proba`.
- Entrenamiento e inferencia en CPU, sin requisitos de GPU.
- Idiomas de trabajo: inglés y coreano (nombres romanizados).
- No soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Desambiguación de autores en bibliografías académicas: dado un listado de nombres romanizados de un congreso o revista, el modelo clasifica cada autor y permite filtrar o etiquetar autores coreanos con una precisión cercana al 99 % en su distribución de test.
- Limpieza de metadatos en bases de datos bibliográficas: integrado como paso de preprocesado en pipelines de normalización de nombres, aplicando la política de inclusión o exclusión según la convención de la institución.
- Análisis demográfico agregado de publicaciones: estimar la proporción de autores con patrón de nombre coreano en un corpus, siempre con la advertencia de que el nombre no determina la nacionalidad de una persona.
- Enrutamiento de correspondencia o formularios: decidir si un nombre requiere tratamiento de orden apellido-nombre o nombre-apellido en sistemas de gestión documental.
- Verificación de registros en CRM o bases de clientes: detectar entradas donde el apellido coreano aparece en posición occidental (clase 2) para normalizar el formato de visualización.
- Investigación en procesamiento de nombres: servir como baseline ligero y reproducible para comparar con enfoques neuronales (Qwen3-0.6B + LoRA, SVM lineal) en tareas de clasificación de nombres romanizados.
- Prefiltrado en pipelines de deduplicación de autores: reducir el espacio de candidatos antes de aplicar reglas más costosas o revisión manual.

## Benchmarks y rendimiento

Conjunto de test compartido: 30.000 nombres (10.000 por clase), sin solapamiento de nombres ni grupos de nombres con el entrenamiento.

| Metrica | Valor |
|---|---:|
| Accuracy | 0,9892 |
| Macro F1 | 0,9892 |
| F1 clase 0 / 1 / 2 | 0,9878 / 0,9942 / 0,9856 |
| Politica include: precision / recall / F1 | 0,9975 / 0,9902 / 0,9939 |
| Politica exclude: precision / recall / F1 | 0,9898 / 0,9987 / 0,9942 |

Matriz de confusión (filas: clase real, columnas: clase predicha):

| | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 9.951 | 32 | 17 |
| 1 | 7 | 9.988 | 5 |
| 2 | 189 | 73 | 9.738 |

Comparación con los otros métodos del proyecto sobre el mismo test (macro F1):

| Metodo | Macro F1 |
|---|---:|
| Qwen3-0.6B + LoRA | 0,9944 |
| SVM lineal | 0,9927 |
| Este modelo (charlm) | 0,9892 |

En una lista real de autores de artículos de seguridad, el modelo identificó 257 de 271 nombres coreanos y 52 de 53 nombres con iniciales coreanas, y 43 de 118 nombres no coreanos (mayoritariamente taiwaneses y chinos). El autor advierte que los datos de entrenamiento se ampliaron tras revisar esa lista, por lo que es una comprobación de regresión y no un test independiente.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. El modelo se carga como pickle en memoria (unos 400 MB) y clasifica en milisegundos por nombre.
- Entrenamiento en CPU en pocos minutos, sin necesidad de aceleradores.
- VRAM estimada: 0 GB (no aplica).
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y contenedores pequeños.
- Opciones de despliegue: script `predict.py` del repositorio, importación directa del paquete `charlm` en Python, o envoltorio propio (por ejemplo, un servicio HTTP ligero).
- Latencia y throughput: no se publican cifras concretas; por la naturaleza del modelo (n-gramas y regresión logística) se espera latencia de milisegundos y throughput alto en CPU, aunque no se dispone de mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Macro F1 (test del proyecto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| korean-name-pattern-charlm (este) | n-gramas + regresión logística | no aplica (~400 MB pickle) | no aplica | 0,9892 | Apache 2.0 | Hugging Face + GitHub |
| korean-name-pattern-qwen3-0.6b | Qwen3-0.6B + LoRA | 0,6 B (aproximado) | no disponible | 0,9944 | no disponible en la informacion | Hugging Face |
| korean-name-pattern-svm | SVM lineal | no aplica | no aplica | 0,9927 | no disponible en la informacion | Hugging Face |

Los tres modelos comparten el mismo conjunto de datos de entrenamiento y el mismo test, lo que permite una comparación directa. El modelo con LoRA obtiene el mejor macro F1 pero requiere infraestructura neuronal; la SVM lineal queda en un punto intermedio; este modelo es el más ligero e interpretable.

## Limitaciones y advertencias

- El 79 % del conjunto de test es sintético y sus etiquetas siguen las mismas reglas que los datos de entrenamiento, por lo que las métricas no reflejan necesariamente el rendimiento sobre nombres de otras fuentes.
- El test está balanceado 1:1:1; en escenarios donde dominan los nombres no coreanos, la precisión será menor.
- Solo 11 personas reales aparecen en la clase 2 del test; el rendimiento sobre nombres coreanos de ultramar reales es desconocido.
- La clase 2 cubre únicamente el orden "nombre de pila + apellido". Un nombre escrito con apellido primero y nombre de pila occidental ("Lee Vicki") queda fuera de los datos de entrenamiento.
- Los errores se concentran en nombres de pila occidentales vistos solo en contextos no coreanos (Paulina, Yessenia) o que se parecen a sílabas coreanas (Mirna), y en nombres taiwaneses y chinos con apellidos compartidos con el coreano (Lee, Lim, Song).
- Un nombre por sí solo no establece la identidad de una persona; el autor advierte explícitamente de no usar la salida para tomar decisiones sobre individuos.
- El fichero `model.pkl` es un pickle de Python: al deserializarlo se ejecuta código, por lo que debe cargarse solo desde fuentes de confianza.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las advertencias éticas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yojun313/korean-name-pattern-charlm
- Modelo Qwen3-0.6B + LoRA del mismo proyecto: https://huggingface.co/yojun313/korean-name-pattern-qwen3-0.6b
- Modelo SVM lineal del mismo proyecto: https://huggingface.co/yojun313/korean-name-pattern-svm
- Repositorio con código, descripción de datos y listas de errores: https://github.com/yojun313/NameClassfier
