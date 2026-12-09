# wumqie/product-price-extraction

## Resumen

`wumqie/product-price-extraction` es un modelo de clasificación tabular orientado a la extracción de datos: su tarea concreta es emparejar celdas de precio con la celda de identidad del producto (nombre o SKU) dentro de tablas de catálogos y listas de precios de proveedores. No es un modelo de lenguaje ni una red neuronal: es un conjunto de árboles de gradient boosting serializados en JSON que se ejecutan sobre características de disposición y contenido de las celdas de una hoja de cálculo. Lo publica el usuario wumqie como un fine-tune (en realidad, una extensión) del modelo `tibetyalman/product-price-extraction` de Yalman AI, sobre cuyos pesos v1 se construye.

El repositorio incluye dos conjuntos de pesos: el v1 original (207 árboles, 14 características, emparejamiento fila a fila) y un v2 nuevo (328 árboles, 26 características) que lee la tabla completa alrededor del precio, incluyendo cabeceras de columna, filas vecinas, celdas intermedias y apilamiento vertical. Según la model card, el v2 eleva el emparejamiento correcto del 81 % al 93 % en listas de precios reales y cubre disposiciones que el v1 no soporta en absoluto, como nombres de producto encima del precio o productos en paralelo.

La relevancia práctica es acotada pero clara: es una pieza de infraestructura para pipelines de importación de catálogos, no un modelo generativo. Funciona solo con la biblioteca estándar de Python 3.9 o superior, en CPU, a unas 8.000 parejas puntuadas por segundo, sin GPU ni dependencias externas. La licencia es propietaria (`yalman-price-to-item-1.0`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles de decisión (dos conjuntos de pesos: v1 y v2) |
| Parametros totales | No disponible (207 árboles en v1, 328 árboles en v2; no se publica el número de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; el v1 evalúa una pareja de celdas, el v2 evalúa una tabla de celdas sin límite de contexto declarado |
| Tipos de cuantizacion | No disponible; los pesos se serializan en JSON y se ejecutan en coma flotante nativa |
| Idiomas soportados | No disponible; los ejemplos de la model card usan textos en turco ("Stok Kodu", "Ürün Adı", "Nakit", "Matkap") |
| Licencia | `yalman-price-to-item-1.0` (propietaria, etiquetada como "other") |
| Formato de pesos | JSON (`price-to-item.json` para v1, `price-to-item-v2.json` para v2) más módulo Python `price_to_item.py` |

## Arquitectura y entrenamiento

El modelo es un ensamblado de gradient boosting sobre árboles de decisión, no un transformer. Cada predicción se calcula a partir de un vector de características construido por la función `relation_features()`: 14 características en v1 (disposición y contenido de una celda de precio y una celda de identidad en la misma fila) y 26 en v2, que añade cabeceras de columna, filas vecinas, celdas entre las dos columnas y apilamiento vertical. La inferencia se ejecuta enteramente en CPU con la biblioteca estándar de Python, sin framework de deep learning.

No se detallan en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si hubo ajuste por refuerzo o preferencias, algo esperable en un modelo de esta familia. La model card sí indica que el v2 se evaluó sobre listas de precios reales de proveedores no vistas durante el entrenamiento y sobre tablas generadas por disposición, y que el v1 y el módulo Python original son obra de Yalman AI, mientras que los pesos v2, las características de tabla, `link_table()`, los tests y la evaluación se añadieron en este repositorio. La etiqueta `base_model_relation: finetune` describe la relación con `tibetyalman/product-price-extraction`.

## Capacidades

- Emparejamiento precio-producto en tablas: asigna cada celda de precio a la celda de identidad correcta (nombre o SKU) dentro de una fila o tabla.
- Puntuación con umbral de confianza: cada predicción devuelve `label` (`linked` o `not_linked`), `probability`, `margin` y un indicador `confident` (probabilidad ≥ 0,995 y margen ≥ 0,5).
- Soporte de múltiples precios por fila: un mismo producto puede tener precio en efectivo, precio con tarjeta y varias condiciones de pago; el modelo puntúa cada precio por separado.
- Disposiciones de tabla cubiertas en v2: precio y producto en la misma fila, productos en paralelo, nombre encima del precio (tarjetas de catálogo), variantes de talla bajo un nombre de familia y nombres de producto en varias filas.
- Interfaz de tabla completa: `link_table()` procesa una lista de celdas con roles (`header`, `sku`, `name`, `price`) y devuelve los emparejamientos.
- Procesamiento por lotes: `model.predict_many(pairs)` puntúa listas de parejas reutilizando el modelo cargado.
- Validación de entradas: `relation_features()` lanza `ValueError` o `TypeError` ante índices no positivos, columnas de identidad duplicadas, celdas de identidad ausentes de `identity_columns` o precio e identidad en la misma celda.
- Interfaz de línea de comandos: `python price_to_item.py --table table.json`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; es un clasificador tabular especializado.

## Casos de uso

- Importación de listas de precios de proveedores: el pipeline recibe una hoja de cálculo con precios en efectivo, con tarjeta y por plazos de pago, y `link_table()` asigna cada importe al producto correcto antes de cargarlo en el ERP, evitando el emparejamiento manual celda a celda.
- Normalización de catálogos de distribuidores: cuando el proveedor cambia el diseño de la tabla (nombre encima del precio, productos en paralelo), el v2 sigue resolviendo el emparejamiento sin reescribir reglas ad hoc por proveedor.
- Enriquecimiento de fichas de producto: a partir de una tabla con SKU, código de barras y nombre en la misma fila, el modelo identifica qué precio corresponde a qué identidad y permite consolidar precios por SKU en una base de datos.
- Extracción de precios en hojas de cálculo operativas: integrado como script en un flujo de Python, procesa ficheros exportados a JSON y deja los emparejamientos listos para revisión humana, con el flag `confident` para separar los casos dudosos.
- Control de calidad de datos de pricing: puntuar parejas con `predict_many()` permite detectar filas donde el precio y el producto no están claramente vinculados y marcarlas para revisión antes de publicar el catálogo.
- Procesamiento de catálogos con variantes de talla: en tablas donde una familia de producto tiene varias tallas bajo el mismo nombre, el v2 resuelve la asignación de cada precio a su variante, algo que el v1 no cubría.
- Automatización de tareas de back office en CPU: al ejecutarse solo con la biblioteca estándar a unas 8.000 parejas por segundo, encaja en servidores sin GPU o en funciones serverless donde no se quiere desplegar infraestructura de inferencia pesada.

## Benchmarks y rendimiento

Los datos de la model card son métricas de emparejamiento, no benchmarks de LLM. Se presentan a continuación tal como se publican.

| Conjunto de evaluación | v1 pair F1 | v2 pair F1 |
|---|---:|---:|
| Productos en paralelo (tablas generadas) | 0,65 | 0,99 |
| SKU, código de barras y nombre en una fila | 0,36 | 1,00 |
| Nombre encima del precio, tarjetas de catálogo | no soportado | 0,97 |
| Nombres de producto en varias filas | 0,64 | 0,93 |
| Varias columnas de precio por fila | 0,74 | 1,00 |

Además, en listas de precios reales de proveedores no vistas durante el entrenamiento, el v2 enlaza el 93 % de los precios con el producto correcto (frente al 81 % del v1) y encuentra el 88 % de los enlaces verdaderos (frente al 46 % del v1). El throughput declarado es de aproximadamente 8.000 parejas puntuadas por segundo en CPU. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks equivalentes, y no procede aplicarlos a este tipo de modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna; no se necesita acelerador.
- Cabe en cualquier equipo con CPU y Python 3.9 o superior, incluidos portátiles y contenedores ligeros.
- Despliegue: módulo Python (`price_to_item.py`) con la biblioteca estándar, o línea de comandos (`python price_to_item.py --table table.json`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de pesos.
- Latencia y throughput: unas 8.000 parejas puntuadas por segundo en CPU según la model card; la latencia por pareja no se publica de forma explícita.
- Requisito operativo: los pesos y el módulo Python deben residir en el mismo directorio.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa posible es entre las dos versiones incluidas en el propio repositorio:

| Criterio | v1 (`price-to-item.json`) | v2 (`price-to-item-v2.json`) |
|---|---|---|
| Entrada | Una celda de precio, una de identidad y candidatas de la fila | Tabla completa de celdas |
| Árboles | 207 | 328 |
| Características | 14 | 26 |
| Disposiciones | Precio y producto en la misma fila | Misma fila, productos en paralelo, nombre encima del precio, variantes de talla, nombres en varias filas |
| Función de uso | `relation_features()` y `predict()` | `link_table()` |
| Enlaces correctos en listas reales | 81 % | 93 % |

Frente a alternativas genéricas de extracción de tablas o a heurísticas basadas en reglas, no hay datos publicados en la información disponible que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un clasificador tabular especializado: no genera texto, no razona, no responde preguntas y no debe presentarse como un modelo de lenguaje.
- La licencia `yalman-price-to-item-1.0` es propietaria y está etiquetada como "other"; es imprescindible revisar el fichero `LICENSE` antes de cualquier uso comercial o redistribución, y los pesos v1 pertenecen a Yalman AI.
- No es una release oficial de Yalman AI; los pesos v2, las características de tabla, `link_table()`, los tests y la evaluación son añadidos en este repositorio, lo que implica un nivel de soporte y mantenimiento incierto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni validación externa conocida.
- Los idiomas soportados no están declarados; los ejemplos usan turco, por lo que el comportamiento con cabeceras y nombres en castellano no está documentado.
- El umbral de confianza (`confident`: probabilidad ≥ 0,995 y margen ≥ 0,5) es estricto; los casos por debajo deben enviarse a revisión humana en lugar de aceptarse automáticamente.
- Riesgo de error en tablas con disposiciones no cubiertas (por ejemplo, jerarquías multinivel complejas o celdas combinadas no descritas), donde el rendimiento puede degradarse respecto a las métricas publicadas.
- Las métricas de la model card proceden del propio autor del repositorio y no de una evaluación independiente; conviene reproducirlas sobre los datos concretos de cada pipeline antes de confiar en ellas en producción.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni procesos de mitigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wumqie/product-price-extraction
- Modelo base: https://huggingface.co/tibetyalman/product-price-extraction
- Licencia (referenciada en la model card): fichero `LICENSE` del repositorio
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales.
