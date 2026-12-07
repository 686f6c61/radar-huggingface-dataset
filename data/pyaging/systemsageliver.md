# pyaging/systemsageliver

## Resumen

systemsageliver es el componente hepático de Systems Age, un reloj biológico de envejecimiento construido sobre datos de metilación de ADN en sangre completa. Lo desarrolla el equipo de pyaging y se publicó en 2025 en Nature Aging junto con el resto de componentes del sistema (Sehgal, Markov, Qin et al.). El modelo estima una "edad biológica hepática" a partir de biomarcadores del sistema hepático y entrenamiento sobre mortalidad, devolviendo el resultado en una escala asimilable a años de edad.

A diferencia de los grandes modelos de lenguaje, no es un transformer generativo: se trata de un pipeline clásico de análisis de componentes principales (PCA) seguido de regresión elastic net sobre matrices de metilación. El repositorio ocupa 8,1 GB, lo que refleja el volumen de los datos de referencia y los artefactos de preprocesado más que el tamaño del modelo en sí, que es ligero en parámetros efectivos.

Su relevancia actual radica en que forma parte de una batería de 11 relojes fisiológicos que, a partir de un único test de metilación en sangre, permiten cuantificar la heterogeneidad del envejecimiento entre órganos y sistemas. Es una herramienta de investigación biomédica, no un modelo de propósito general, y su uso está restringido a investigación según los términos de los autores originales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA + regresión elastic net |
| Parametros totales | no disponible (modelo lineal sobre componentes principales; el repo de 8,1 GB incluye datos de referencia y artefactos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: matriz de metilación de ADN, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos en formatos cuantizables tipo GGUF) |
| Idiomas soportados | no aplica (entrada numérica de metilación; no procesa texto) |
| Licencia | MIT para el software pyaging; los pesos retienen los términos de los autores originales y están restringidos a uso en investigación |
| Formato de pesos | no disponible (artefactos de pyaging; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura estadística en dos etapas: primero reduce la dimensionalidad de las señales de metilación mediante PCA y después ajusta una regresión elastic net sobre las componentes principales seleccionadas. La variable objetivo se construye a partir de biomarcadores del sistema hepático y de información de mortalidad, y la salida se calibra a una escala tipo edad. No hay, por tanto, atención, capas transformer ni mecanismo de decodificación; la innovación reside en la construcción del fenotipo de edad hepática y en la integración dentro de un marco multi-sistema.

La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento, más allá de indicar que se emplea sangre completa de Homo sapiens y datos de metilación de ADN. Tampoco se especifica si hubo ajuste por lotes, validación cruzada o cohortes de test independientes; esa información debe consultarse en el artículo de Nature Aging citado. El año de referencia es 2025 y la especie es humana exclusivamente.

## Capacidades

- Predicción de edad biológica del sistema hepático a partir de datos de metilación de ADN en sangre completa.
- Integración con la librería pyaging mediante una única llamada (`pya.pred.predict_age(adata, ["systemsageliver"])`).
- Salida en escala tipo edad, lo que facilita la comparación con la edad cronológica y con otros relojes del catálogo.
- Uso como componente dentro del marco Systems Age, que agrega 11 sistemas fisiológicos.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni generación de texto.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Investigación en envejecimiento hepático: estimar la edad biológica del hígado en cohortes con datos de metilación de sangre para estudiar la heterogeneidad del envejecimiento entre órganos.
- Estudios de asociación con enfermedades hepáticas: comparar la edad hepática estimada entre casos y controles en cohortes de hígado graso, fibrosis o hepatopatías crónicas.
- Análisis de mortalidad y riesgo: usar la desviación entre edad hepática predicha y edad cronológica como variable explicativa en modelos de supervivencia.
- Integración multi-ómica en biobancos: incorporar el reloj como una capa más en pipelines de pyaging junto al resto de componentes de Systems Age.
- Validación de intervenciones: evaluar si una intervención (dieta, fármacos, estilo de vida) modifica la edad hepática estimada en estudios longitudinales.
- Reproducibilidad metodológica: reutilizar el pipeline PCA + elastic net como referencia en comparaciones de relojes epigenéticos hepáticos.
- Docencia y formación en bioinformática del envejecimiento: ejemplo práctico de reloj epigenético específico de tejido dentro de un ecosistema estandarizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de error (MAE, correlación con edad cronológica), AUC de mortalidad ni comparaciones cuantitativas con otros relojes; esos datos deben consultarse en el artículo de Nature Aging (DOI 10.1038/s43587-025-00958-3).

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo es una regresión sobre componentes principales y su inferencia es ligera en cómputo, aunque requiere cargar los datos de referencia del repositorio (8,1 GB en disco).
- GPU recomendadas: no es necesario GPU para la inferencia; una CPU moderna es suficiente. Para procesar cohortes grandes de metilación puede resultar útil una GPU consumer (RTX 3060 o superior) si el pipeline de pyaging lo aprovecha, aunque no se especifica.
- Cabe en cualquier GPU consumer y en la mayoría de entornos sin GPU; el cuello de botella es el almacenamiento y la memoria RAM para manejar las matrices de metilación.
- Opciones de despliegue: librería pyaging en Python; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del tamaño de la cohorte y del preprocesado de las matrices de metilación.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsageliver | PCA + elastic net | Metilación de ADN en sangre | Edad hepática | MIT (software); pesos restringidos a investigación | Hugging Face (pyaging) |
| Otros componentes de Systems Age (11 sistemas) | PCA + elastic net | Metilación de ADN en sangre | Edad por sistema | Ídem | Catálogo pyaging |
| Relojes epigenéticos clásicos (p. ej. Horvath, Hannum) | Regresión regularizada | Metilación de ADN | Edad cronológica | Variable según publicación | Implementaciones en pyaging |
| Relojes específicos de tejido publicados | Regresión regularizada | Metilación de ADN | Edad de tejido | Variable | Depende del autor |

No se dispone de datos cuantitativos de rendimiento comparado en la información proporcionada; la comparación anterior es cualitativa y basada en la categoría metodológica.

## Limitaciones y advertencias

- Restricción de uso: los pesos retienen los términos de los autores originales y están limitados a investigación; la licencia MIT de pyaging no relicencia los pesos. Verificar condiciones antes de cualquier uso comercial.
- Sesgos de cohorte: al entrenarse sobre datos de metilación de poblaciones concretas, puede presentar sesgo por ancestría, edad, sexo o estado de enfermedad no representados en el entrenamiento.
- Especificidad de tejido: solo válido para sangre completa; no debe aplicarse a otros tejidos sin validación.
- Sensibilidad al preprocesado: al ser un pipeline PCA + elastic net, los resultados dependen críticamente de la normalización, la selección de sondas y el control de lotes.
- Riesgo de interpretación: la "edad hepática" es una construcción estadística asociada a mortalidad y biomarcadores hepáticos, no una medida clínica directa de función hepática.
- Sin validación clínica: no es un dispositivo médico ni debe usarse para diagnóstico o decisiones terapéuticas.
- Documentación limitada: la model card no detalla métricas de error, cohortes de validación ni número de muestras, lo que dificulta evaluar su robustez sin acudir al artículo.
- Idiomas: no aplica, pero la ausencia de información sobre diversidad poblacional impide descartar limitaciones de generalización geográfica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/systemsageliver
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Artículo: Sehgal, R., Markov, Y., Qin, C., et al. (2025). Systems Age: a single blood methylation test to quantify aging heterogeneity across 11 physiological systems. Nature Aging, 5, 1880–1896.
- DOI: https://doi.org/10.1038/s43587-025-00958-3
