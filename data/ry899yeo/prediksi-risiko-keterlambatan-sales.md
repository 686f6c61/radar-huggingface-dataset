# ry899yeo/prediksi-risiko-keterlambatan-sales

## Resumen

`ry899yeo/prediksi-risiko-keterlambatan-sales` es un modelo de clasificación binaria tabular publicado en Hugging Face por el usuario ry899yeo. Su objetivo es predecir el riesgo de retraso en entregas (*late delivery risk*) en transacciones de cadena de suministro, a partir de un conjunto de datos derivado del DataCo Supply Chain Dataset. No se trata de un modelo de lenguaje ni de una red neuronal: es un artefacto de aprendizaje automático clásico serializado con `joblib`, basado en regresión logística, pensado para integrarse en flujos de trabajo de ciencia de datos en Python con pandas y scikit-learn.

El modelo resuelve un problema acotado: dada una transacción concreta (importe, cantidad, coste unitario, precio unitario y descuento), devuelve una etiqueta binaria que indica si la operación tiene alto riesgo de retraso. La relevancia práctica es limitada fuera de su contexto original, ya que se entrenó sobre un dataset pequeño (1.000 filas) y con una definición de la variable objetivo que el propio autor reconoce como un *proxy* construido a partir del descuento. El rendimiento reportado del 100 % de exactitud es un síntoma de esa correlación directa entre la característica y la etiqueta, no una señal de capacidad predictiva real.

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero *likes* en el momento de la consulta, y el modelo fue creado y actualizado el 30 de noviembre de 2026. No dispone de *pipeline* declarado en Hugging Face ni de documentación adicional más allá de la *model card*. Su licencia MIT permite uso comercial, pero la validez técnica del artefacto está condicionada a las limitaciones descritas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn 1.6.1) |
| Parametros totales | no disponible (modelo lineal; coeficientes no documentados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular) |
| Tipos de cuantizacion | no disponible (artefacto `joblib`; sin cuantizacion documentada) |
| Idiomas soportados | id (indonesio, segun metadatos) |
| Licencia | MIT |
| Formato de pesos | joblib (artefactos `model_saya.joblib` y `scaler.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica binaria implementada con scikit-learn en su version 1.6.1. El *pipeline* incluye un escalador (`scaler`) aplicado a cinco variables numericas (`Sales_Amount`, `Quantity_Sold`, `Unit_Cost`, `Unit_Price`, `Discount`) y deja sin escalar `Product_ID`, que es un identificador categorico codificado como entero. La salida es una probabilidad de la clase 1 (riesgo alto de retraso) y una etiqueta binaria.

El entrenamiento se realizo sobre el DataCo Supply Chain Dataset en su version agregada o de "nuevas ventas", con 1.000 filas y 13 caracteristicas de entrada tras eliminar identificadores administrativos. La variable objetivo `late_delivery_risk` se define, segun la *model card*, como 1 cuando el porcentaje de descuento de la transaccion esta por encima de la media, y 0 en caso contrario. Es decir, la etiqueta no es un resultado real de retraso logistico, sino un *proxy* construido a partir de una de las propias caracteristicas de entrada. El autor no documenta tokens de entrenamiento (no aplica), composicion del dataset, ni tecnicas de regularizacion, validacion cruzada o ajuste de hiperparametros.

La innovacion tecnica es nula por diseno: se trata de un modelo lineal clasico, sin atencion, sin capas ocultas y sin mecanismos de decodificacion. Su valor esta en la simplicidad y en la facilidad de despliegue mediante `joblib.load`, no en aportaciones metodologicas.

## Capacidades

- Clasificacion binaria supervisada de transacciones en dos clases: riesgo alto de retraso (1) y entrega a tiempo o segura (0).
- Prediccion de probabilidad de la clase positiva mediante `predict_proba`, lo que permite umbralizar la decision.
- Procesamiento de datos tabulares con seis campos de entrada: `Product_ID`, `Sales_Amount`, `Quantity_Sold`, `Unit_Cost`, `Unit_Price` y `Discount`.
- Integracion directa con pandas y scikit-learn en entornos Python.
- No soporta *tool calling* ni *function calling*.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues mas alla de la etiqueta de idioma indonesio en los metadatos.
- No dispone de modo de razonamiento (*thinking*), vision, audio ni generacion de texto.

## Casos de uso

- **Priorizacion de pedidos en almacen:** el modelo puede puntuar cada transaccion entrante y marcar como prioritarias aquellas con probabilidad alta de retraso, de modo que el equipo de empaquetado las procese antes. Es adecuado porque devuelve una probabilidad accionable con muy bajo coste computacional.
- **Enrutamiento alternativo de expediciones:** ante una prediccion de riesgo alto, el sistema puede derivar el pedido a una transportista con mayor fiabilidad o a una ruta mas corta. El modelo encaja en este flujo por su latencia despreciable y su integracion sencilla en un *script* de Python.
- **Notificacion proactiva al cliente:** si la probabilidad de retraso supera un umbral configurable, el sistema puede enviar un aviso anticipado al comprador. La salida `predict_proba` permite calibrar el umbral segun la tolerancia al falso positivo de cada negocio.
- **Monitorizacion de salud operativa:** agregando las predicciones por periodo, producto o region, el equipo de operaciones puede detectar patrones de riesgo y ajustar politicas de descuento o de stock. El modelo sirve como senal de alerta temprana, no como sistema de decision autonomo.
- **Prototipado rapido de un sistema de scoring logistico:** dado su tamano minimo y su formato `joblib`, es util como *baseline* en pruebas de concepto o en cuadernos docentes antes de invertir en modelos mas complejos (gradient boosting, redes tabulares).
- **Filtro previo en un pipeline de analitica:** el modelo puede actuar como primera etapa de descarte, enviando solo los casos de riesgo alto a un analista humano o a un modelo mas costoso. Su bajo coste lo hace adecuado para prefiltrar grandes volumenes de transacciones.

## Benchmarks y rendimiento

Los unicos datos publicados en la *model card* son los siguientes, medidos sobre un conjunto de prueba independiente con particion 80:20:

| Metrica | Resultado (datos de prueba) |
|---|---|
| Accuracy | 100,00 % |
| Precision (weighted) | 1,0000 |
| Recall (weighted) | 1,0000 |
| F1-score (weighted) | 1,0000 |

El propio autor advierte que la exactitud perfecta se debe a la correlacion directa entre la caracteristica `Discount` y la logica de construccion del *proxy* de la variable objetivo. No se han publicado comparaciones con otros modelos ni resultados sobre conjuntos de datos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y su huella en memoria es de unos pocos kilobytes.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier GPU de consumo, pero no la necesita; tambien funciona en CPU de un solo nucleo.
- Opciones de despliegue: `joblib.load` en Python con scikit-learn 1.6.1, exposicion mediante FastAPI o Flask, o integracion en un *notebook* de Jupyter. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles de forma oficial; por la naturaleza del modelo lineal, la inferencia por muestra es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ry899yeo/prediksi-risiko-keterlambatan-sales` | Regresion logistica tabular | no disponible | no aplica | MIT | Hugging Face |
| Modelos de gradient boosting (XGBoost, LightGBM) sobre DataCo | Arboles potenciados | no disponible | no aplica | MIT / Apache 2.0 | Bibliotecas estandar |
| Redes tabulares (TabNet, FT-Transformer) | Redes neuronales | no disponible | no aplica | MIT / Apache 2.0 | Bibliotecas estandar |

No se dispone de resultados de benchmarks publicados para este modelo frente a alternativas sobre el mismo dataset, por lo que la comparacion cuantitativa no esta disponible. Cualquier modelo de gradient boosting entrenado sobre el mismo DataCo seria, en principio, mas expresivo, pero tambien heredaria el problema de la definicion circular de la variable objetivo.

## Limitaciones y advertencias

- **Variable objetivo circular:** la etiqueta `late_delivery_risk` se define a partir del descuento, que es a su vez una caracteristica de entrada. El 100 % de exactitud es un artefacto de esta construccion, no una capacidad predictiva real sobre retrasos logisticos.
- **Dataset minimo:** 1.000 filas y 13 caracteristicas, sin validacion cruzada documentada ni conjuntos de prueba externos. El riesgo de sobreajuste es alto.
- **Sensibilidad al descuento:** el autor advierte que valores de `Discount` fuera del rango 0-1 invalidan las predicciones.
- **Ambito de validez restringido:** solo es valido para transacciones con caracteristicas de precio, descuento y coste similares a las del conjunto de entrenamiento.
- **Relacion asociativa, no causal:** las predicciones reflejan correlaciones estadisticas, no relaciones causa-efecto del mundo real.
- **Sin soporte multilingue ni de texto:** el modelo no procesa lenguaje natural; la etiqueta de idioma indonesio en los metadatos es informativa y no implica capacidades linguisticas.
- **Licencia MIT:** permite uso comercial, pero no exime al usuario de validar el modelo sobre sus propios datos antes de desplegarlo en produccion.
- **Versionado de dependencias:** requiere scikit-learn 1.6.1 para garantizar la compatibilidad de los artefactos `joblib`; versiones distintas pueden provocar errores de deserializacion.
- **Sin mantenimiento ni comunidad:** cero descargas y cero *likes* en el momento de la consulta; no hay garantia de soporte ni de actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/ry899yeo/prediksi-risiko-keterlambatan-sales
- Dataset de origen (sales_data.csv): https://raw.githubusercontent.com/ryannnyeooo20-sudo/BDS-UAS-/refs/heads/main/sales_data.csv
- Repositorio GitHub del autor: https://github.com/ryannnyeooo20-sudo/BDS-UAS-
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Documentacion de joblib: https://joblib.readthedocs.io/
