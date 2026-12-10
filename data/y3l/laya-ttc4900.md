# y3l/laya-ttc4900

## Resumen

`laya-ttc4900` es un modelo de clasificación de texto en turco desarrollado por el usuario y3l, obtenido mediante fine-tuning del modelo base `convaiinnovations/laya-multilingual` (322M de parámetros) sobre el conjunto de datos TTC4900 de noticias turcas. El modelo asigna un texto de noticia a una de siete categorías (política, mundo, economía, cultura, salud, deportes y tecnología) y devuelve una probabilidad calibrada por categoría, pensada para escenarios de enrutamiento donde el modelo puede delegar la decisión a otro sistema (por ejemplo, un LLM) cuando su confianza es baja.

La relevancia del modelo reside en su calibración explícita mediante temperature scaling: no solo clasifica, sino que sus probabilidades reflejan fielmente la probabilidad real de acierto, lo que lo hace adecuado como "modelo de decisión" de sistema uno dentro de arquitecturas híbridas. El autor reporta una mejora de accuracy del 64,49 % al 88,16 % respecto al modelo base en un conjunto de test independiente de 490 ejemplos, junto con una reducción sustancial del error de calibración (ECE de 0,0921 a 0,0416).

El modelo es de tamaño reducido (321.908.998 parámetros, repositorio de 0,7 GB), lo que permite despliegue en hardware modesto y latencias bajas, y se distribuye bajo licencia Apache 2.0. Está etiquetado como modelo de decisión y sistema uno, y utiliza la librería `laya` junto con un fichero `questions.json` que define las categorías y la instrucción de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de `convaiinnovations/laya-multilingual`) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `convaiinnovations/laya-multilingual`, un transformer de 322M de parámetros orientado a tareas de decisión dentro del ecosistema Laya. Sobre esa base se realizó un fine-tuning supervisado para clasificación de noticias turcas en siete categorías, utilizando el conjunto de datos `savasy/ttc4900`. El entrenamiento se complementó con una fase de calibración mediante temperature scaling, cuyo objetivo es que las probabilidades emitidas por el modelo coincidan con la frecuencia empírica de acierto.

El modelo emplea la estructura de pregunta de tipo `choice` de Laya: las definiciones de categoría y la instrucción de clasificación se encuentran en el fichero `questions.json`, que debe proporcionarse junto con el texto en el momento de la inferencia. El autor documenta el proceso completo de entrenamiento y calibración en una entrada de blog externa. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de TTC4900, ni sobre el uso de RLHF o DPO.

## Capacidades

- Clasificación de texto en turco en siete categorías cerradas: `politics`, `world`, `economy`, `culture`, `health`, `sports` y `technology`.
- Devolución de probabilidades calibradas por categoría, aptas para umbrales de confianza y enrutamiento.
- Capacidad de delegación: el autor propone usar un umbral de confianza (por ejemplo, 0,65) para derivar decisiones poco seguras a otro sistema, como un LLM.
- Integración con la librería `laya` mediante `laya.load()` y `agent.predict()`, con soporte de dispositivos `cuda` y `mps`.
- Normalización de entrada documentada para aproximar el texto al formato de TTC4900 (minúsculas y sin puntuación).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de noticias en un agregador: el modelo clasifica cada noticia entrante en una de las siete categorías y, si la confianza supera el umbral, la envía automáticamente a la sección correspondiente; si no, la deriva a un revisor humano o a un LLM.
- Moderación y organización de contenidos editoriales: permite etiquetar automáticamente grandes volúmenes de texto turco con bajo coste computacional gracias a sus 322M de parámetros.
- Sistema uno en arquitecturas híbridas: actúa como primera capa de decisión rápida y barata, reservando el LLM para los casos de baja confianza, lo que reduce el coste por inferencia.
- Análisis de tendencias por categoría: al clasificar flujos de noticias se pueden agregar métricas de volumen por temática (economía, salud, tecnología) para paneles de analítica.
- Filtrado temático en pipelines de datos: descartar o etiquetar noticias que no pertenecen a las categorías de interés antes de pasarlas a etapas posteriores de procesamiento.
- Clasificación de newsletters y boletines: asignar automáticamente cada envío a la sección temática adecuada dentro de una plataforma de suscripción.
- Preetiquetado para anotación humana: generar etiquetas con su probabilidad asociada para acelerar la revisión manual en proyectos de etiquetado de corpus turcos.

## Benchmarks y rendimiento

Resultados declarados por el autor en un conjunto de test independiente de 490 ejemplos (70 por clase), no verificado de forma externa:

| Metrica | Modelo base (`laya-multilingual`) | `laya-ttc4900` |
|---|---|---|
| Accuracy | 0,6449 | 0,8816 |
| Macro-F1 | 0,6324 | 0,8802 |
| Brier score (menor es mejor) | 0,4874 | 0,1855 |
| ECE, 10 bins (menor es mejor) | 0,0921 | 0,0416 |
| Confianza media | 0,7370 | 0,8864 |

Resultados por clase de `laya-ttc4900`:

| Categoria | Modelo base | `laya-ttc4900` | Precision | Recall |
|---|---|---|---|---|
| `culture` | 0,711 | 0,894 | 0,887 | 0,900 |
| `economy` | 0,576 | 0,782 | 0,825 | 0,743 |
| `health` | 0,557 | 0,932 | 0,885 | 0,986 |
| `politics` | 0,530 | 0,848 | 0,903 | 0,800 |
| `sports` | 0,905 | 0,950 | 0,944 | 0,957 |
| `technology` | 0,707 | 0,881 | 0,863 | 0,900 |
| `world` | 0,440 | 0,873 | 0,861 | 0,886 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (321,9M de parámetros, repositorio de 0,7 GB); puede reducirse aún más con cuantización, aunque el autor no documenta formatos cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo soporta explícitamente los dispositivos `cuda` y `mps` en la librería `laya`. Una RTX 4090 o una A100 están sobradamente dimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: la vía documentada es la librería `laya` (`laya.load(REPO_ID)`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en TTC4900 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `y3l/laya-ttc4900` | 321,9M | No disponible | 0,8816 | Apache 2.0 | Hugging Face |
| `convaiinnovations/laya-multilingual` (base) | 322M | No disponible | 0,6449 | No disponible | Hugging Face |
| Otros clasificadores de noticias turcas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Conjunto cerrado: el modelo asigna siempre una de las siete categorías, incluso a textos que no son noticias (por ejemplo, una receta de cocina). En esos casos la confianza suele ser baja, por lo que se recomienda usar un umbral.
- El umbral de 0,65 que aparece en la model card es un ejemplo y no ha sido validado sistemáticamente; en producción debe realizarse un barrido de umbrales con datos propios.
- El modelo fue entrenado con texto en minúsculas y sin puntuación; no se ha medido la degradación de accuracy con texto crudo, en mayúsculas y con puntuación.
- Solo soporta turco; no se documenta rendimiento en otros idiomas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en dominios alejados del corpus de noticias.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre TTC4900, puede heredar los sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base `convaiinnovations/laya-multilingual`, cuya licencia no se detalla en la información disponible.
- No se documentan resultados de benchmarks verificados de forma independiente; todos los datos proceden del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y3l/laya-ttc4900
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset TTC4900: https://huggingface.co/datasets/savasy/ttc4900
- Blog del autor sobre el entrenamiento: https://www.ufuk.party/yazilar/karar-modeli
- Repositorio del autor con métricas: https://github.com/ufuayk/model-egitmece
