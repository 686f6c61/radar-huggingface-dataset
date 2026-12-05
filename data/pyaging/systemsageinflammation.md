# pyaging/systemsageinflammation

## Resumen

systemsageinflammation es un reloj epigenético (aging clock) que estima la edad biológica del sistema inflamatorio a partir de datos de metilación de ADN en sangre completa de Homo sapiens. Forma parte de Systems Age, un conjunto de 11 puntuaciones que cuantifican la heterogeneidad del envejecimiento fisiológico mediante un único ensayo de metilación sanguínea. El modelo lo desarrollan Sehgal, Markov, Qin y colaboradores, y se distribuye empaquetado para la librería pyaging.

A diferencia de los relojes de edad cronológica clásicos, esta puntuación se construye a partir de biomarcadores inflamatorios y se entrena con información de mortalidad, devolviendo el resultado en una escala tipo edad. El modelo combina un análisis de componentes principales (PCA) con una regresión elastic net, una arquitectura lineal interpretable típica de los relojes epigenéticos, en lugar de una red neuronal profunda.

Es relevante porque permite descomponer el envejecimiento en componentes por sistema fisiológico con una sola muestra de sangre, lo que facilita estudios de estratificación de riesgo y de envejecimiento diferencial. Su uso está restringido a investigación según los términos de los autores originales, aunque el software pyaging se publica bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PCA + regresión elastic net |
| Parámetros totales | no disponible (modelo lineal; coeficientes sobre componentes principales) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de metilación de ADN) |
| Tipos de cuantización | no aplica (coeficientes numéricos, no pesos de red neuronal) |
| Idiomas soportados | no aplica (salida numérica; documentación en inglés) |
| Licencia | MIT para el software pyaging; pesos restringidos a uso de investigación según los términos de los autores |
| Formato de pesos | artefactos de la librería pyaging (tamaño del repo: 8,1 GB) |

## Arquitectura y entrenamiento

El modelo es un pipeline lineal en dos etapas: primero reduce la dimensionalidad de las señales de metilación de ADN mediante PCA y después aplica una regresión elastic net sobre las componentes resultantes. Esta combinación aporta regularización L1 y L2, lo que produce modelos dispersos y estables cuando el número de CpGs supera ampliamente el número de muestras, un escenario habitual en datos epigenómicos.

El entrenamiento se realizó sobre datos de sangre completa y se orientó a predecir la edad biológica del sistema inflamatorio, incorporando biomarcadores inflamatorios y señal de mortalidad en la construcción de la puntuación. La ficha no detalla el número de muestras, la composición exacta del dataset ni los CpGs seleccionados. El resultado se devuelve en una escala tipo edad para permitir comparaciones con la edad cronológica y con las otras 10 puntuaciones de Systems Age.

## Capacidades

- Predicción de la edad biológica del sistema inflamatorio a partir de datos de metilación de ADN en sangre completa.
- Salida en escala tipo edad, comparable con la edad cronológica y con otros relojes de Systems Age.
- Integración directa en flujos de análisis con pyaging mediante `pya.pred.predict_age(adata, ["systemsageinflammation"])`.
- Procesamiento de matrices de metilación tipo AnnData, lo que encaja en pipelines de análisis single-sample y multi-muestra.
- Descomposición del envejecimiento por sistema fisiológico al combinarse con las otras 10 puntuaciones de Systems Age.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un modelo predictivo numérico, no un modelo de lenguaje.

## Casos de uso

- Estratificación de riesgo en cohortes de investigación: aplicar la puntuación a matrices de metilación de estudios longitudinales para identificar individuos con envejecimiento inflamatorio acelerado respecto a su edad cronológica.
- Estudios de envejecimiento diferencial: combinar esta puntuación con las otras de Systems Age para analizar qué sistemas envejecen más rápido en una misma persona y correlacionarlo con fenotipos clínicos.
- Análisis de intervenciones: medir el cambio en la edad inflamatoria antes y después de una intervención (dieta, ejercicio, fármacos) en ensayos con datos de metilación pareados.
- Investigación de biomarcadores: usar los coeficientes del modelo como hipótesis sobre qué regiones de metilación contribuyen a la señal inflamatoria, para priorizar validaciones experimentales.
- Reproducibilidad y comparación metodológica: al ser un modelo lineal con PCA y elastic net, permite replicar y auditar el cálculo de la puntuación en nuevos datasets sin infraestructura de GPU.
- Control de calidad en biobancos: puntuar muestras de sangre completa de forma rutinaria para detectar cohortes con perfiles inflamatorios atípicos antes de análisis aguas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es lineal (PCA más elastic net), por lo que no requiere GPU.
- VRAM estimada: no aplica; el cálculo se ejecuta en memoria del sistema.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, aunque no es necesario; el coste es despreciable frente al preprocesado de la matriz de metilación.
- Opciones de despliegue: librería pyaging en Python, invocable desde scripts o notebooks; no aplican vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles; dependen del tamaño de la matriz de metilación y del preprocesado, no del modelo en sí.
- Almacenamiento: el repositorio ocupa 8,1 GB, lo que conviene tener en cuenta al descargarlo en entornos con espacio limitado.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsageinflammation | PCA + elastic net | Metilación de ADN en sangre completa | Edad biológica del sistema inflamatorio | Pesos restringidos a investigación | Hugging Face (pyaging) |
| Otros relojes de Systems Age (10 componentes) | PCA + elastic net | Metilación de ADN en sangre completa | Edad biológica por sistema fisiológico | Restringidos a investigación | Hugging Face (pyaging) |
| Relojes epigenéticos clásicos de edad cronológica | Regresión lineal regularizada sobre CpGs | Metilación de ADN | Edad cronológica estimada | Variable según el modelo | Múltiples repositorios |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Restricción de uso: los pesos conservan los términos de los autores originales y están limitados a investigación; la licencia MIT de pyaging no relicencia los pesos.
- Uso clínico no validado: la puntuación es una herramienta de investigación y no debe emplearse para diagnóstico ni decisiones médicas.
- Sesgos de cohorte: al entrenarse con datos de mortalidad y biomarcadores inflamatorios, el rendimiento puede degradarse en poblaciones con composición étnica, edad o estado de salud distinta a la del entrenamiento.
- Dependencia del tejido y del tipo de dato: solo es aplicable a sangre completa y a datos de metilación de ADN; no es trasladable a otros tejidos ni a otras modalidades ómicas.
- Sensibilidad al preprocesado: al ser un modelo lineal sobre PCA, los resultados dependen de la normalización y del filtrado de CpGs previos, por lo que la reproducibilidad exige seguir el pipeline de pyaging.
- Interpretación limitada: la salida en escala tipo edad no equivale a una medida directa de inflamación; es una estimación derivada de patrones de metilación.
- Sin datos de benchmarks publicados en la información disponible, no es posible cuantificar su precisión frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/systemsageinflammation
- Catálogo de relojes de pyaging: https://pyaging.readthedocs.io
- Artículo de referencia (Nature Aging, 2025): https://doi.org/10.1038/s43587-025-00958-3
