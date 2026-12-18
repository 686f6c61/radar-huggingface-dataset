# wumqie/product-price-extraction

## Resumen

`wumqie/product-price-extraction` es un modelo de clasificación tabular basado en gradient boosting (árboles de decisión potenciados) que resuelve un problema muy concreto de extracción de datos: vincular cada celda de precio de una tabla de catálogo con la celda de identidad del producto al que pertenece. Lo publica el usuario `wumqie` como un finetune del modelo original `tibetyalman/product-price-extraction` de Yalman AI, y no constituye una release oficial de Yalman AI.

El modelo no es un transformer ni un LLM: es un conjunto de árboles que opera sobre características de layout y de celda extraídas de hojas de cálculo. La versión 2 del repositorio amplía el modelo original (207 árboles, 14 características) a 328 árboles y 26 características, añadiendo cabeceras de columna, filas vecinas, celdas intermedias y apilamiento vertical. Según la model card, sobre listas de precios reales de proveedores no vistas en entrenamiento, la v2 vincula el 93 % de los precios con el producto correcto (frente al 81 % de la v1) y encuentra el 88 % de los vínculos verdaderos (frente al 46 % de la v1).

Su relevancia práctica está en que se ejecuta con la biblioteca estándar de Python, en CPU, a unas 8.000 parejas puntuadas por segundo, sin dependencias de GPU ni de frameworks de deep learning, lo que lo hace adecuado para pipelines de importación de catálogos en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (conjunto de árboles de decisión) sobre características tabulares de layout y celda |
| Parametros totales | no disponible (207 árboles en v1; 328 árboles en v2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; no procesa secuencias de texto) |
| Tipos de cuantizacion | no aplica (pesos en JSON, sin cuantización) |
| Idiomas soportados | no disponible (los ejemplos de la model card usan texto en turco: "Stok Kodu", "Ürün Adı", "Matkap") |
| Licencia | `yalman-price-to-item-1.0` (campo `license: other`) |
| Formato de pesos | JSON (`price-to-item.json` para v1, `price-to-item-v2.json` para v2) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de gradient boosting que decide si una celda de precio está vinculada (`linked`) o no (`not_linked`) a una celda de identidad de producto. La v1 recibe una pareja de celdas (precio e identidad) más el resto de candidatos de la fila, con 14 características de layout y celda, y se usa mediante `relation_features()` y `predict()`. La v2 recibe una tabla completa de celdas y añade 26 características: las 14 originales más cabeceras de columna, filas vecinas, celdas entre las dos columnas y apilamiento vertical; se invoca con `link_table()`.

La model card no detalla el número de tokens de entrenamiento (no aplica, al ser tabular), la composición exacta del dataset ni si hubo técnicas de ajuste tipo RLHF o DPO, que no tienen sentido en este tipo de modelo. Sí indica que la v2 se evaluó sobre listas de precios reales de proveedores no vistas en entrenamiento y sobre tablas generadas con layouts específicos: productos en paralelo (F1 de 0,65 en v1 a 0,99 en v2), SKU, código de barras y nombre en una fila (0,36 a 1,00), nombre encima del precio en fichas de catálogo (no soportado en v1, 0,97 en v2), nombres de producto en varias filas (0,64 a 0,93) y varias columnas de precio por fila (0,74 a 1,00). Las innovaciones destacables son el uso de contexto de tabla completa en lugar de parejas aisladas y la inclusión de una bandera de confianza (`confident`) y una marca de ambigüedad (`ambiguous`) en la salida.

## Capacidades

- Vinculación de precios con productos en tablas orientadas a filas, con múltiples precios por producto (por ejemplo, precio al contado, precio con tarjeta y condiciones de pago).
- Soporte de layouts variados en v2: productos en paralelo, SKU/código de barras/nombre en una misma fila, fichas de catálogo con el nombre encima del precio, nombres de producto en varias filas y varias columnas de precio por fila.
- Salida con etiqueta (`linked`/`not_linked`), probabilidad de la etiqueta ganadora, `probabilities["linked"]`, margen y bandera `confident` frente a un umbral de confianza.
- Detección de ambigüedad mediante el campo `ambiguous` en `link_table()`.
- Puntuación por lotes con `model.predict_many(pairs)`.
- Interfaz de línea de comandos: `python price_to_item.py --table table.json`.
- Validación de entradas con `ValueError` y `TypeError` (índices cero o negativos, columnas de identidad duplicadas, celda de identidad ausente de `identity_columns`, precio e identidad en la misma celda).
- Ejecución en CPU con la biblioteca estándar de Python 3.9 o superior, sin dependencias externas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, modo de pensamiento ni capacidades multilingües declaradas.

## Casos de uso

- Importación de catálogos de proveedores: el modelo asigna cada precio de una lista de precios a su producto correcto en tablas donde un proveedor cotiza varios precios por artículo (contado, tarjeta y plazos de pago), evitando el mapeo manual.
- Normalización de hojas de cálculo en pipelines ETL: se integra como paso de clasificación tabular antes de volcar los datos a una base de datos o a un ERP, aprovechando que se ejecuta en CPU con la biblioteca estándar y no requiere GPU.
- Extracción de fichas de catálogo con nombre encima del precio: la v2 soporta este layout (F1 de 0,97 en tablas generadas) que la v1 no puede tratar, útil para catálogos de producto en formato de tarjeta.
- Procesamiento de tablas con productos en paralelo: cuando varias columnas contienen productos distintos y sus precios, la v2 alcanza un F1 de 0,99 en tablas generadas, lo que permite desambiguar a qué producto corresponde cada precio.
- Enriquecimiento de datos con SKU, código de barras y nombre en la misma fila: la v2 obtiene F1 de 1,00 en este layout, adecuado para catálogos con identificadores múltiples por producto.
- Control de calidad con umbral de confianza: la bandera `confident` y el campo `ambiguous` permiten derivar a revisión humana las vinculaciones dudosas en lugar de aceptarlas automáticamente.
- Procesamiento por lotes de gran volumen: a unas 8.000 parejas puntuadas por segundo en CPU, es viable puntuar tablas extensas en pipelines nocturnos sin infraestructura especializada.

## Benchmarks y rendimiento

La model card proporciona resultados de evaluación sobre listas de precios reales de proveedores no vistas en entrenamiento y sobre tablas generadas por layout. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo tabular.

| Metrica | v1 | v2 |
|---|---|---|
| Precios vinculados al producto correcto (listas reales no vistas) | 81 % | 93 % |
| Vínculos verdaderos encontrados (listas reales no vistas) | 46 % | 88 % |
| F1 de pareja, productos en paralelo (tablas generadas) | 0,65 | 0,99 |
| F1 de pareja, SKU, código de barras y nombre en una fila | 0,36 | 1,00 |
| F1 de pareja, nombre encima del precio (fichas de catálogo) | no soportado | 0,97 |
| F1 de pareja, nombres de producto en varias filas | 0,64 | 0,93 |
| F1 de pareja, varias columnas de precio por fila | 0,74 | 1,00 |

Rendimiento declarado: aproximadamente 8.000 parejas puntuadas por segundo en CPU con la biblioteca estándar de Python.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna; no se necesita GPU.
- Cabe en cualquier equipo con Python 3.9 o superior, incluidos portátiles y contenedores sin aceleración.
- Opciones de despliegue: ejecución local con el módulo `price_to_item.py` y los pesos JSON en el mismo directorio; línea de comandos con `python price_to_item.py --table table.json`; descarga mediante `hf download tibetyalman/product-price-extraction --local-dir product-price-extraction`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: unas 8.000 parejas puntuadas por segundo en CPU (dato declarado en la model card); la latencia por pareja no se detalla.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (clasificación tabular para vinculación de precios con productos) en la información proporcionada. La comparación más directa disponible es entre las dos versiones del propio modelo:

| Criterio | v1 (`price-to-item.json`) | v2 (`price-to-item-v2.json`) |
|---|---|---|
| Entrada | Una celda de precio, una celda de identidad y el resto de candidatos de la fila | Una tabla completa de celdas |
| Árboles | 207 | 328 |
| Características | 14 de layout y celda | 26 (las 14 originales más cabeceras, filas vecinas, celdas intermedias y apilamiento vertical) |
| Layouts soportados | Precio y producto en la misma fila | Misma fila, productos en paralelo, producto encima del precio, variantes de talla bajo un nombre de familia, nombres en varias filas |
| Función de uso | `relation_features()` y `predict()` | `link_table()` |
| Precisión en listas reales no vistas | 81 % | 93 % |
| Cobertura de vínculos verdaderos | 46 % | 88 % |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado sobre tablas de catálogo, su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de error de vinculación: aunque la v2 alcanza el 93 % de acierto en listas reales no vistas, entre el 7 % y el 12 % de los casos pueden quedar mal vinculados o sin encontrar; se recomienda usar la bandera `confident` y el campo `ambiguous` para derivar casos dudosos a revisión.
- Limitaciones de layout: la v1 no soporta fichas de catálogo con el nombre encima del precio; la v2 amplía la cobertura, pero no se documentan límites sobre layouts más exóticos.
- Idiomas: no se declaran idiomas soportados; los ejemplos de la model card están en turco, por lo que el comportamiento con tablas en castellano no está verificado en la información disponible.
- Restricciones de licencia: la licencia es `yalman-price-to-item-1.0` (campo `license: other`), con enlace a `LICENSE`; no se detallan en la información proporcionada las condiciones para uso comercial, por lo que debe revisarse el fichero de licencia antes de un despliegue en producción.
- Los pesos v1 y el módulo Python original son obra de Yalman AI y se usan bajo la licencia Yalman Price-to-Item License 1.0; los pesos v2, las características de tabla, `link_table()`, los tests y la evaluación se añadieron en este repositorio, que no es una release oficial de Yalman AI.
- Requiere Python 3.9 o superior y que los pesos y el módulo Python estén en el mismo directorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wumqie/product-price-extraction
- Modelo base: https://huggingface.co/tibetyalman/product-price-extraction
- Licencia (referenciada en la model card): `./LICENSE` dentro del repositorio
- Descarga con la CLI de Hugging Face: `hf download tibetyalman/product-price-extraction --local-dir product-price-extraction`
- Resultados de búsqueda web: la única entrada devuelta es una página de cursos de Coursera (https://www.coursera.org/courses?query=coding&productDifficultyLevel=Beginner), sin relación con el modelo; no se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web.
