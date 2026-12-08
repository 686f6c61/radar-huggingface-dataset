# tibetyalman/product-price-extraction

## Resumen
`product-price-extraction` es un modelo de clasificación tabular desarrollado por Yalman AI para resolver un problema muy concreto de integración de catálogos: determinar si una celda de precio está vinculada al producto correcto dentro de una fila de tabla. En lugar de ser un modelo de lenguaje, es un conjunto de 207 árboles de decisión con gradient boosting entrenados sobre 112.212 ejemplos revisados, que puntúan la relación entre una celda de precio y una celda de identidad (nombre o SKU) a partir de 14 características de disposición y contenido.

El modelo aborda un escenario habitual en la importación de catálogos de proveedores: una misma fila puede contener un precio de contado, un precio con tarjeta y varias condiciones de pago, y el importador necesita mantener cada importe asociado al artículo correcto. La inferencia es local, en CPU, usando únicamente la biblioteca estándar de Python 3.9 o superior, con pesos distribuidos en un fichero JSON.

Su relevancia actual es acotada y muy específica: no compite con modelos generativos, sino que actúa como verificador determinista de enlaces celda-precio dentro de pipelines de extracción de datos de hojas de cálculo y PDF. La licencia es propia (`yalman-price-to-item-1.0`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles de decisión (207 árboles) |
| Parametros totales | no disponible (207 árboles; número de parámetros no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; opera celda a celda) |
| Tipos de cuantizacion | no aplica (pesos en JSON, sin cuantización) |
| Idiomas soportados | no disponible (la señal es estructural, no lingüística) |
| Licencia | `yalman-price-to-item-1.0` (categoría "other") |
| Formato de pesos | JSON (`price-to-item.json`) más módulo Python (`price_to_item.py`) |

## Arquitectura y entrenamiento
El modelo es un clasificador binario de gradient boosting con 207 árboles de decisión. Cada predicción se calcula a partir de 14 características numéricas que describen la relación entre una celda de precio candidata y una celda de identidad candidata: distancia entre columnas, distancia a la identidad más cercana, número de identidades y de precios en la fila, indicadores de si la celda es fórmula, de si la identidad es nombre o SKU, de si el texto parece un código, y de la posición relativa (precio a la derecha o a la izquierda), entre otras.

El entrenamiento se realizó sobre 112.212 ejemplos revisados. La model card no detalla la composición del dataset, el proceso de anotación ni si hubo ajuste fino posterior. Los valores ausentes, `None` y `NaN` siguen la rama por defecto almacenada en cada árbol, y un cero medido se trata como entrada distinta de un valor ausente. La salida incluye la etiqueta (`linked` o `not_linked`), las probabilidades de ambas clases, el margen entre ellas y un indicador `accepted` que se activa cuando la puntuación ganadora es al menos 0,995 y el margen al menos 0,5.

## Capacidades
- Clasificación binaria de enlaces precio-producto en tablas orientadas a filas.
- Puntuación de pares celda-precio / celda-identidad con probabilidad, margen y umbral de aceptación.
- Manejo de filas con múltiples precios (hasta seis condiciones de pago citadas en la model card) y múltiples identidades (nombre y SKU).
- Detección de identidades con formato de código (SKU) mediante una heurística sobre el texto.
- Tratamiento de celdas derivadas de fórmulas como característica adicional.
- Inferencia local en CPU sin dependencias externas más allá de la biblioteca estándar de Python.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso
- Importación de catálogos de proveedores: tras el parseo de PDF o hoja de cálculo, el modelo verifica que cada precio quede asociado al artículo de su fila antes de volcar los datos al ERP.
- Limpieza de hojas de cálculo con varias tarifas por producto: con `price_count_in_row` configurado al número de precios de la fila, se puntúa cada importe por separado y se descartan enlaces dudosos.
- Control de calidad en pipelines de extracción: el flag `accepted` permite enrutar a revisión manual solo los pares que no superan el umbral de confianza.
- Conciliación de listas de precios con nombre y SKU: pasando `identity_columns` con ambas columnas, el modelo puntúa cada candidato y la aplicación decide entre los aceptados.
- Detección de desplazamientos de columna: un cambio en la reconstrucción de la fila altera las características y puede hacer que el modelo rechace enlaces que antes aceptaba, sirviendo como señal de alarma.
- Preprocesado para migraciones de catálogo: validar miles de filas de listas de materiales o tarifas industriales antes de la carga masiva.

## Benchmarks y rendimiento
La model card presenta una evaluación sobre listas de precios reales y sintéticas. La tabla recoge los enlaces correctos aceptados y los enlaces a fila vecina rechazados:

| Lista de precios | Filas de producto | Enlaces a nombre correctos aceptados | Enlaces a fila incorrecta rechazados |
|---|---:|---:|---:|
| Suministros de limpieza, antes y después de IVA | 39 | 78 / 78 | 78 / 78 |
| Suministros HVAC y eléctricos, seis condiciones de pago | 317 | 1.902 / 1.902 | 1.902 / 1.902 |
| Fabricación de baldosas cerámicas | 49 | 147 / 147 | 147 / 147 |
| Fabricación de bombas industriales | 280 | 1.120 / 1.120 | 1.120 / 1.120 |
| Fabricación de film de embalaje | 157 | 942 / 942 | 942 / 942 |
| Fabricación de herrajes para muebles | 222 | 1.110 / 1.110 | 1.110 / 1.110 |

La model card indica además "más de 1.000 listas adicionales con precisión 10/10", sin desglose numérico. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y no serían aplicables a este tipo de modelo.

## Requisitos de hardware
- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo: solo necesita Python 3.9 o superior y la biblioteca estándar.
- Despliegue: ejecución local mediante el módulo `price_to_item.py` y el fichero `price-to-item.json` en el mismo directorio; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser 207 árboles sobre 14 características, la latencia esperada por par es muy baja, pero no se aportan cifras.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación tabular de enlaces celda-precio). Como referencia conceptual, un clasificador genérico de gradient boosting (XGBoost, LightGBM) podría resolver la misma tarea, pero requeriría entrenamiento propio y no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias
- Depende de que un lector de hojas de cálculo o un parser de PDF haya identificado previamente las celdas, los productos candidatos y los precios numéricos.
- Un desplazamiento de columna o una reconstrucción incorrecta de la fila altera las características y puede cambiar la predicción.
- El modelo puntúa un enlace propuesto cada vez; elegir entre varios candidatos aceptados corresponde a la aplicación llamante.
- El importe, la moneda y las condiciones de pago los aporta el llamador desde la tabla de origen; el modelo no los extrae.
- Licencia propia `yalman-price-to-item-1.0`: es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- No hay información sobre sesgos, cobertura idiomática ni tasa de alucinación (no aplica generación de texto).
- El repositorio registra 0 descargas y 4 likes en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tibetyalman/product-price-extraction
