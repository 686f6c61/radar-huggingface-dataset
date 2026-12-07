# pyaging/systemsagehormone

## Resumen

systemsagehormone es un reloj epigenético de envejecimiento (aging clock) desarrollado por el equipo de pyaging, publicado en 2025 en el marco del estudio Systems Age. Predice la edad biológica del sistema endocrino a partir de datos de metilación de ADN en sangre completa de Homo sapiens, devolviendo el resultado en una escala asimilable a años de edad. Forma parte de una batería de 11 puntuaciones que cuantifican la heterogeneidad del envejecimiento en distintos sistemas fisiológicos.

Técnicamente no es un modelo de lenguaje ni una red neuronal profunda: se trata de un modelo estadístico clásico que combina análisis de componentes principales (PCA) con regresión elastic net sobre perfiles de metilación. El entrenamiento incorpora biomarcadores del sistema endocrino y datos de mortalidad, de modo que la puntuación resultante refleja riesgo asociado al sistema hormonal más que una simple estimación cronológica.

Su relevancia radica en la creciente demanda de herramientas interpretables y ligeras para investigación biomédica del envejecimiento. Al integrarse en la librería pyaging, se puede aplicar directamente sobre objetos AnnData con matrices de metilación, lo que facilita su uso en estudios de cohortes y análisis de envejecimiento diferencial por sistema. La licencia del software es MIT, pero los pesos conservan términos de uso restringido a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA + regresión elastic net |
| Parametros totales | no disponible (modelo estadístico, no neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no aplica (entrada numérica de metilación de ADN) |
| Licencia | MIT para el software; pesos restringidos a uso en investigación según los términos de los autores originales |
| Formato de pesos | no disponible (integrado en la librería pyaging; repositorio de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline en dos etapas: primero reduce la dimensionalidad de las señales de metilación de ADN mediante análisis de componentes principales, y después ajusta una regresión elastic net sobre esas componentes para predecir una puntuación de edad endocrina. Esta combinación es habitual en relojes epigenéticos porque maneja la alta colinealidad entre sitios CpG y produce coeficientes dispersos e interpretables.

El entrenamiento utiliza datos de metilación de sangre completa y una señal objetivo construida a partir de biomarcadores del sistema endocrino junto con información de mortalidad, lo que ancla la predicción en desenlaces clínicos y no solo en la edad cronológica. El estudio de referencia (Sehgal et al., 2025, Nature Aging) describe el marco completo de Systems Age con 11 sistemas fisiológicos; esta ficha cubre únicamente el componente hormonal. No se dispone en la información proporcionada del número exacto de muestras, CpGs seleccionados ni detalles del proceso de validación.

## Capacidades

- Predicción de edad biológica del sistema endocrino en escala tipo edad a partir de metilación de ADN en sangre completa.
- Integración nativa con pyaging mediante la función `pya.pred.predict_age(adata, ["systemsagehormone"])`.
- Aplicable a objetos AnnData con matrices de metilación, encajando en flujos de análisis bioinformático en Python.
- Puntuación interpretable y ligera en cómputo comparada con modelos de deep learning.
- Parte de un conjunto coordinado de 11 relojes de sistemas fisiológicos, lo que permite comparar heterogeneidad de envejecimiento entre sistemas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo.

## Casos de uso

- Estudios de cohortes sobre envejecimiento hormonal: aplicar el reloj a matrices de metilación de sangre para estimar la edad endocrina de cada participante y correlacionarla con fenotipos clínicos.
- Análisis de heterogeneidad del envejecimiento: combinar esta puntuación con los otros 10 relojes de Systems Age para identificar individuos con envejecimiento acelerado específico del sistema hormonal.
- Investigación en endocrinología traslacional: evaluar si intervenciones (terapia hormonal, cambios de estilo de vida) modifican la edad endocrina estimada en estudios longitudinales.
- Biomarcador exploratory en ensayos clínicos: usar la puntuación como variable secundaria de envejecimiento biológico en ensayos que recluten población de edad avanzada.
- Reproducibilidad y meta-análisis: al estar empaquetado en pyaging, permite reaplicar exactamente el mismo pipeline a datos públicos de metilación y comparar resultados entre estudios.
- Docencia y formación bioinformática: ejemplo práctico de pipeline PCA más elastic net sobre datos ómicos de alta dimensionalidad, con código de una línea para la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de correlación con edad cronológica, error absoluto medio ni comparaciones numéricas con otros relojes epigenéticos.

## Requisitos de hardware

- No requiere GPU: el modelo es una regresión sobre componentes principales y se ejecuta en CPU.
- VRAM estimada: 0 GB; el consumo relevante es memoria RAM para cargar la matriz de metilación (el repositorio ocupa 8,1 GB, principalmente datos auxiliares).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer; el cuello de botella es el tamaño de la matriz de metilación de entrada, no el modelo.
- Despliegue mediante la librería pyaging en Python; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; en la práctica dominados por el preprocesado de datos de metilación.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsagehormone | PCA + elastic net | Edad endocrina | Sangre completa | Pesos restringidos a investigación | Hugging Face vía pyaging |
| Otros relojes de Systems Age (mismo estudio) | PCA + elastic net | Edad de otros 10 sistemas fisiológicos | Sangre completa | Restringidos a investigación | Hugging Face vía pyaging |
| Relojes epigenéticos clásicos (p. ej. Horvath, Hannum) | Regresión penalizada | Edad cronológica | Múltiples tejidos | Variable según modelo | Ampliamente disponibles |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas con estas alternativas.

## Limitaciones y advertencias

- Restricción de licencia: aunque el software pyaging es MIT, los pesos están limitados a uso en investigación según los términos de los autores; no se autoriza explícitamente el uso comercial.
- Entrada restringida: solo válido para metilación de ADN en sangre completa de Homo sapiens; no aplicable a otros tejidos, especies ni modalidades.
- No es un dispositivo médico: la puntuación es una estimación de investigación y no debe usarse para diagnóstico, pronóstico individual ni decisiones clínicas.
- Sensibilidad al preprocesado: los resultados dependen de la normalización de la matriz de metilación y de la plataforma utilizada; variaciones en el pipeline pueden alterar las predicciones.
- Interpretación limitada: la escala tipo edad del sistema endocrino no equivale a edad cronológica ni a un diagnóstico de disfunción hormonal.
- Validación: no se dispone en la información proporcionada de métricas de calibración, sesgo poblacional ni rendimiento en cohortes independientes.
- Riesgo de sobreajuste a la cohorte de entrenamiento: como en todo reloj epigenético, la extrapolación a poblaciones no representadas debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/systemsagehormone
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Artículo de referencia: Sehgal, R., Markov, Y., Qin, C., et al. (2025). Systems Age: a single blood methylation test to quantify aging heterogeneity across 11 physiological systems. Nature Aging, 5, 1880–1896. https://doi.org/10.1038/s43587-025-00958-3
