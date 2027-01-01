# Yash-Codezz/LaptiQ

## Resumen

LaptiQ es un modelo de regresión tabular basado en XGBoost que estima el precio de un portátil en rupias indias (Rs) a partir de sus especificaciones de hardware. Lo desarrolla el usuario de Hugging Face Yash-Codezz y se publica bajo licencia MIT. No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural, sino que predice un valor numérico continuo a partir de variables tabulares estructuradas (procesador, RAM, almacenamiento, pantalla, etc.).

El paquete incluye en el mismo repositorio la ingeniería de características y el preprocesado, empaquetados junto con el estimador entrenado, de modo que la inferencia se realiza cargando un fichero `Lapti_Q.pkl` con `joblib`. El modelo se entrenó con aproximadamente 7 600 anuncios de portátiles del mercado indio y reporta un R² de 86,26 % y un MAPE de 14,59 %.

Su relevancia es acotada pero práctica: sirve como referencia reproducible de un pipeline de regresión tabular completo con XGBoost, con demo pública en Streamlit y código en GitHub, útil para tasación orientativa de equipos y para comparar precios de catálogo frente a mercado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (árboles de decisión con boosting por gradiente), pipeline de scikit-learn con ingeniería de características |
| Parametros totales | no disponible (modelo de árboles; no se publica recuento de parámetros ni número de árboles/profundidad) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo tabular; no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica; los modelos de árboles no se cuantizan como los transformers) |
| Idiomas soportados | en (inglés; las variables de entrada son nombres de especificaciones y categorías en inglés) |
| Licencia | MIT |
| Formato de pesos | Pickle de Python (`Lapti_Q.pkl`) cargado con `joblib`, más el módulo `feature_engineering.py` necesario para la carga |

## Arquitectura y entrenamiento

El modelo es un regresor XGBoost integrado en un pipeline de scikit-learn que incorpora las etapas de ingeniería de características y preprocesado. La entrada son atributos tabulares de un portátil y la salida es un único valor continuo: el precio estimado en rupias indias. La librería declarada en la model card es `sklearn`, con la etiqueta `xgboost` y el pipeline `tabular-regression`.

El entrenamiento se realizó sobre aproximadamente 7 600 listados de portátiles del mercado indio. No se detallan en la información disponible el número de árboles, la profundidad máxima, la tasa de aprendizaje, el esquema de validación ni el reparto train/test, ni si hubo búsqueda de hiperparámetros. Tampoco se especifica el tratamiento de valores atípicos o faltantes más allá de indicar que el preprocesado está incluido en el pipeline. La importación requiere descargar `feature_engineering.py` y añadirlo al `sys.path` antes de cargar el `.pkl`, lo que implica que el objeto serializado depende de ese módulo para deserializarse correctamente.

## Capacidades

- Regresión tabular: predice un precio numérico continuo (en rupias) a partir de las especificaciones de un portátil.
- Ingeniería de características integrada: el pipeline transforma las variables de entrada antes de la predicción, sin que el usuario tenga que replicar el preprocesado.
- Uso sobre el mercado indio: el rango de precios y las categorías reflejan listados de la India.
- Entrada en inglés: las variables categóricas y los nombres de especificaciones están en inglés.
- Sin generación de texto, sin razonamiento, sin soporte de tool calling, sin capacidad de agentes y sin capacidades multimodales.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Tasación orientativa de portátiles de segunda mano: dado el hardware de un equipo, el modelo devuelve un precio de referencia en rupias que puede usarse como punto de partida antes de una revisión manual.
- Comparación de precios de catálogo: introducir las especificaciones de un modelo a la venta y comparar el precio de la tienda con la estimación del modelo para detectar sobrecoste o chollos.
- Filtrado en marketplaces: priorizar anuncios cuyo precio se desvía significativamente de la predicción para revisión humana, usando R² de 86,26 % y MAPE de 14,59 % como referencia de error esperado.
- Valoración de inventario: estimar el valor agregado de un lote de equipos a partir de una tabla de especificaciones, procesable en lote con pandas.
- Análisis de sensibilidad de especificaciones: variar una característica (por ejemplo, RAM o almacenamiento) manteniendo el resto y observar el impacto estimado en el precio.
- Demo interactiva: la aplicación pública en Streamlit permite a usuarios no técnicos obtener una estimación introduciendo las especificaciones en un formulario.
- Integración en un pipeline de datos: al ser un objeto de scikit-learn compatible con `joblib`, puede incrustarse en un ETL o en un servicio interno que reciba registros tabulares.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de evaluación reportadas en la model card, sin comparación con otros modelos.

| Metrica | Valor |
|---|---|
| R² Score | 86,26 % |
| MAPE | 14,59 % |

No se indica el conjunto de evaluación empleado (tamaño ni si es un split reservado o validación cruzada), por lo que las cifras deben interpretarse como declaradas por el autor. No se han publicado resultados de benchmarks adicionales ni comparativas en la información disponible.

## Requisitos de hardware

- El modelo es un conjunto de árboles XGBoost serializado en un fichero pequeño: el repositorio ocupa 0,0 GB según Hugging Face, por lo que la inferencia cabe holgadamente en memoria RAM convencional.
- No requiere GPU: la inferencia de XGBoost en CPU es suficiente y, con volúmenes pequeños o moderados, de baja latencia.
- Cabe en cualquier portátil actual, en instancias cloud de gama básica y en contenedores con poca memoria; no aplica el concepto de VRAM mínima de los modelos neuronales.
- Despliegue: carga directa con `joblib` en Python; también puede servirse mediante la demo de Streamlit incluida o exponerse con un microservicio propio (por ejemplo, FastAPI). No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no se han publicado mediciones. Por la naturaleza del modelo, la latencia por predicción individual es del orden de milisegundos en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la misma categoría (regresores tabulares de precios de portátiles para el mercado indio). Como referencia estructural, el modelo puede compararse con otros regresores tabulares de boosting por gradiente, pero no hay datos de rendimiento de LaptiQ frente a ellos en la información proporcionada.

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaptiQ | XGBoost en pipeline de scikit-learn | no aplica (tabular) | R² 86,26 %, MAPE 14,59 % (declarados) | MIT | Hugging Face, GitHub y demo en Streamlit |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance geográfico: el modelo está entrenado con listados del mercado indio y devuelve precios en rupias; no es fiable para otros mercados sin reentrenamiento.
- Deriva temporal: la propia model card advierte de que los precios reflejan los datos de entrenamiento y pueden diferir del mercado actual. El modelo no incorpora inflación ni evolución de precios.
- Tamaño de muestra limitado: unos 7 600 registros, sin detalle del split de evaluación; el R² de 86,26 % y el MAPE de 14,59 % son cifras declaradas por el autor y no verificadas de forma independiente.
- Riesgo de extrapolación: en configuraciones de hardware poco representadas en el conjunto de entrenamiento (gamas altas o componentes poco frecuentes), la predicción puede degradarse de forma notable.
- Dependencia de código externo: la carga del modelo exige descargar y añadir `feature_engineering.py` al `sys.path`; si ese módulo cambia o no está disponible, la deserialización del `.pkl` puede fallar.
- Idiomas: las variables de entrada están en inglés y orientadas a nomenclatura de especificaciones; no hay soporte multilingüe.
- Uso comercial: la licencia MIT permite uso comercial, modificación y redistribución con atribución y sin garantía. No obstante, las predicciones deben tratarse como estimaciones orientativas y no como tasaciones vinculantes.
- Sin información sobre sesgos: no se documenta el sesgo de la muestra (marcas, rangos de precio o tipos de equipo sobrerrepresentados), lo que limita la evaluación de equidad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Yash-Codezz/LaptiQ
- Demo en Streamlit: https://laptiq.streamlit.app
- Repositorio GitHub: https://github.com/Yash-Codezz/Lapti_Q
- Imagen de arquitectura (model card): https://cdn-uploads.huggingface.co/production/uploads/6afe97fede6ff7e4791dd944/qIxzDSy5ya7PcZQm3gLIz.png
