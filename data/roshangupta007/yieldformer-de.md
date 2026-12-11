# Roshangupta007/YieldFormer-DE

## Resumen

YieldFormer-DE es un modelo de predicción de rendimiento agrícola desarrollado por Roshan Kumar Gupta, Manisha Samal y Sreedeepthi Ramanath en la Cátedra de Informática IV (Visión por Computador) de la Universidad Julius-Maximilians de Würzburg, bajo la supervisión del profesor Radu Timofte y con la asesoría de Fayaz Ali. Estima el rendimiento oficial de diez cultivos herbáceos en los distritos alemanes (NUTS-3) al final de cada campaña, antes de que se publiquen las estadísticas oficiales, resolviendo así el desfase temporal entre la cosecha y la disponibilidad de datos administrativos.

Técnicamente es un ensamblado por media aritmética de tres redes transformer para series temporales multivariantes: iTransformer, Temporal Fusion Transformer y PatchTST, cada una entrenada por campaña móvil y semilla, con un ajuste fino posterior por cultivo. La predicción del ensamblado se corrige con una memoria de error por distrito que recoge la sobreestimación o subestimación reciente de cada uno.

El modelo se distribuye como checkpoints de PyTorch (10 GB de repositorio) y no como un modelo autónomo de la librería `transformers`: requiere las clases del código del proyecto para construir las ventanas de entrada. Su relevancia radica en que, con datos de 2010 a 2025 y 37.383 observaciones distrito-cultivo-año en 363 distritos, supera en precisión a la media quinquenal por distrito y a la normal de largo plazo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensamblado de iTransformer, Temporal Fusion Transformer y PatchTST (media de pesos iguales) más memoria de error por distrito |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana estacional de 69 entradas diarias por cultivo más 23 entradas fijas por distrito (no expresada en tokens) |
| Tipos de cuantización | no disponible (checkpoints PyTorch en punto flotante) |
| Idiomas soportados | en |
| Licencia | MIT (checkpoints); los datos de entrenamiento conservan sus licencias originales |
| Formato de pesos | Checkpoints PyTorch (`.pt`) con metadatos `.pipeline.json` y `.finetune.json` |

## Arquitectura y entrenamiento

El modelo combina tres arquitecturas transformer para series temporales multivariantes. iTransformer aplica atención sobre la dimensión de variables en lugar de sobre la dimensión temporal; Temporal Fusion Transformer incorpora mecanismos de atención interpretable y variables estáticas; PatchTST divide la serie en parches y los procesa como tokens. Cada red se entrena una vez por campaña móvil (`rollYYYY`, con año de test entre 2010 y 2025, más 2026 para la predicción sellada) y por semilla (`s42`, `s43`, `s44`), usando únicamente datos de al menos dos campañas anteriores al año de test. Cada campaña tiene dos etapas: entrenamiento sobre todos los cultivos y ajuste fino por cultivo con los hiperparámetros registrados en `.finetune.json`.

Las entradas son 69 variables diarias a lo largo de la campaña de cada cultivo (meteorología de estaciones del DWD, agua en suelo y radiación de ERA5-Land, índices de vegetación MODIS sobre tierra arable y fases de desarrollo del DWD) y 23 variables fijas por distrito (suelo de SoilGrids, terreno e indicador de cultivo). El objetivo es la desviación del rendimiento respecto a la normal del distrito. La media del ensamblado se corrige con una memoria de error por distrito calculada a partir de predicciones anteriores, que no tiene checkpoint asociado. Las carpetas de la versión v20, con entradas de estrés adicionales, se conservan como evidencia de una variante probada y no adoptada.

## Capacidades

- Predicción de rendimiento agrícola por distrito y cultivo para diez cultivos herbáceos en Alemania, expresada como desviación respecto a la normal del distrito.
- Procesamiento de series temporales multivariantes con entradas diarias de meteorología, suelo, radiación y vegetación.
- Integración de variables estáticas por distrito (suelo, terreno, indicador de cultivo) junto con la serie temporal.
- Corrección sistemática del sesgo por distrito mediante memoria de error acumulada de predicciones previas.
- Generación de predicciones selladas con verificación de integridad mediante huellas SHA-256 registradas en el historial git del proyecto.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni modalidades de visión, audio o texto generativo. Es un modelo de regresión tabular sobre series temporales.

## Casos de uso

- Planificación de compras y logística agroalimentaria: el modelo anticipa el rendimiento distrital antes de la publicación de estadísticas oficiales, lo que permite a operadores de cereal y cooperativas dimensionar contratos y almacenamiento con semanas de antelación.
- Seguros agrarios: las aseguradoras pueden estimar la desviación de rendimiento respecto a la normal del distrito para calibrar primas y detectar distritos con riesgo de pérdidas elevadas, usando las 69 variables diarias de la campaña.
- Gestión de riesgos en trading de materias primas: la desviación predicha por distrito alimenta modelos de oferta agregada antes de que Destatis publique los datos, con una precisión del 88,8 % en la evaluación móvil 2010-2025.
- Asesoramiento agronómico territorial: las autoridades y servicios de extensión pueden cruzar las predicciones con las fases de desarrollo del DWD y los índices MODIS para priorizar inspecciones en distritos con mayor desviación esperada.
- Investigación en agricultura de precisión: el repositorio de checkpoints por campaña y semilla permite reproducir la evaluación móvil y comparar arquitecturas (iTransformer, TFT, PatchTST) sobre el mismo conjunto de datos.
- Cuadro de mando público: el proyecto incluye un panel Streamlit desplegado que sirve las predicciones a usuarios no técnicos, útil para divulgación y validación por parte de agentes del sector.
- Auditoría de predicciones: las predicciones selladas de 2026, 2027 y 2028 con huellas SHA-256 permiten verificar a posteriori que no se modificaron tras su emisión, un caso de uso relevante para evaluación independiente de modelos.

## Benchmarks y rendimiento

Evaluación móvil de 2010 a 2025 sobre 37.383 observaciones distrito-cultivo-año en 363 distritos. La métrica es precisión (100 menos el error porcentual absoluto medio):

| Predicción | Precisión |
|---|---|
| YieldFormer-DE | 88,8 % |
| Media quinquenal por distrito | 86,9 % |
| Normal de largo plazo por distrito | 86,4 % |

La ganancia frente a la media quinquenal es de +1,93 puntos porcentuales (intervalo del 90 %: 1,04 a 3,12). El modelo supera a la normal de largo plazo en las 16 campañas e a la media quinquenal en 13. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a este dominio.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repositorio ocupa 10 GB e incluye múltiples checkpoints por campaña, semilla y cultivo; la inferencia de un ensamblado completo requiere cargar tres redes más los ajustes finos por cultivo.
- GPU recomendadas: no especificadas. Por el tamaño de los checkpoints y la naturaleza de las series temporales (ventanas de 69 entradas diarias), es plausible su ejecución en GPU de consumo, pero el autor no publica requisitos.
- Cabe en GPU de consumo: no confirmado; depende del checkpoint concreto cargado.
- Opciones de despliegue: los checkpoints se cargan con las clases de `src/models/` del repositorio de GitHub; no son modelos autónomos de `transformers`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YieldFormer-DE | Ensamblado iTransformer + TFT + PatchTST | 69 diarias + 23 fijas | 88,8 % de precisión (MAPE invertido) | MIT | Hugging Face y GitHub |
| TFT individual con memoria de error | Temporal Fusion Transformer | Mismas entradas | 88,84 % de precisión | MIT (mismo proyecto) | Incluido en el repositorio |
| Media quinquenal por distrito | Línea base estadística | Rendimientos históricos | 86,9 % de precisión | no aplica | Referencia del propio estudio |
| Normal de largo plazo por distrito | Línea base estadística | Rendimientos históricos | 86,4 % de precisión | no aplica | Referencia del propio estudio |

No se dispone de comparación con otros modelos públicos de predicción de rendimiento agrícola en la información proporcionada.

## Limitaciones y advertencias

- El Temporal Fusion Transformer individual con memoria de error alcanza una precisión prácticamente idéntica a la del ensamblado (88,84 % frente a 88,8 %); el ensamblado se eligió por una regla de decisión fijada antes de la prueba, no por superioridad empírica clara.
- Con datos truncados a 30 de junio, el modelo no supera a la media quinquenal, por lo que su utilidad depende de disponer de la campaña completa.
- Subestima las pérdidas muy grandes en distritos individuales, lo que puede infravalorar eventos extremos.
- La evidencia se apoya en 16 campañas de test, un tamaño limitado para generalizar conclusiones sobre variabilidad climática extrema.
- El modelo está entrenado solo para Alemania y diez cultivos herbáceos; no es extrapolable a otras regiones o cultivos sin reentrenamiento.
- Los checkpoints no son modelos autónomos de `transformers`: requieren el código del proyecto para construir las ventanas de entrada y cargar las clases, lo que añade fricción de integración en producción.
- La licencia MIT cubre los checkpoints, pero los datos de entrenamiento conservan licencias propias (DWD y SoilGrids CC BY 4.0, Destatis dl-de/by-2-0, ERA5-Land Copernicus, MODIS NASA LP DAAC) que deben respetarse en cualquier redistribución o uso derivado.
- No hay información publicada sobre sesgos demográficos o geográficos más allá de la cobertura distrital alemana, ni sobre robustez frente a años atípicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Roshangupta007/YieldFormer-DE
- Código del proyecto: https://github.com/roshangupta00750/transformer-based-crop-yield-prediction
- Panel interactivo: https://yieldformer-de.streamlit.app
- Datos de entrenamiento: https://huggingface.co/datasets/Roshangupta007/YieldFormer-DE-data
- Release con los datos: https://github.com/roshangupta00750/transformer-based-crop-yield-prediction/releases/tag/v1.0.0
