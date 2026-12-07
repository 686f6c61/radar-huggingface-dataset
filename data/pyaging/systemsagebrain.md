# pyaging/systemsagebrain

## Resumen

systemsagebrain es un reloj de envejecimiento biológico (aging clock) que estima la edad biológica del sistema cerebral a partir de datos de metilación del ADN en sangre completa. Forma parte de Systems Age, un conjunto de once puntuaciones epigenéticas que cuantifican la heterogeneidad del envejecimiento en distintos sistemas fisiológicos. El modelo lo desarrolla el equipo de pyaging y se publicó en 2025 en Nature Aging (Sehgal, Markov, Qin et al.).

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un modelo estadístico clásico que combina un análisis de componentes principales (PCA) sobre biomarcadores y componentes funcionales del sistema cerebral con una regresión elastic net entrenada contra mortalidad. La salida se devuelve en una escala asimilable a la edad, lo que permite comparar la edad biológica cerebral con la edad cronológica del individuo.

Su relevancia actual radica en que ofrece una vía de bajo coste (un único test de metilación en sangre) para medir el deterioro neurológico asociado al envejecimiento, integrándose en el ecosistema pyaging junto con el resto de relojes del catálogo. El repositorio ocupa 8,1 GB y acumula 62 descargas desde su publicación en agosto de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA + regresión elastic net |
| Parametros totales | no disponible (modelo estadístico, no red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: matriz de metilación del ADN) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT (software); pesos restringidos a uso en investigación según los términos de los autores originales |
| Formato de pesos | no disponible (artefactos del repositorio pyaging) |

## Arquitectura y entrenamiento

El modelo sigue una tubería en dos etapas. Primero se aplica un PCA sobre un conjunto de biomarcadores y componentes funcionales asociados al sistema cerebral, reduciendo la dimensionalidad de las señales de metilación. Después, un modelo de regresión elastic net —que combina regularización L1 y L2— se entrena contra el desenlace de mortalidad, lo que permite obtener una puntuación predictiva calibrada en una escala similar a la edad.

El entrenamiento se realizó sobre datos de metilación de ADN en sangre completa de Homo sapiens, con la mortalidad como variable objetivo. El modelo forma parte de la familia Systems Age, que cubre once sistemas fisiológicos con la misma metodología. No se dispone en la información proporcionada del número de muestras, de la composición exacta del dataset ni de detalles sobre validación externa más allá de la publicación de referencia.

## Capacidades

- Predicción de la edad biológica del sistema cerebral a partir de perfiles de metilación del ADN en sangre completa.
- Integración directa con la librería pyaging mediante `pya.pred.predict_age(adata, ["systemsagebrain"])`.
- Salida en escala asimilable a la edad, comparable con la edad cronológica.
- Uso como componente de un panel más amplio de once sistemas fisiológicos (Systems Age).
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multilingües: no es un modelo generativo.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación en envejecimiento neurológico: estimar la edad biológica cerebral en cohortes con datos de metilación en sangre para estudiar la heterogeneidad del envejecimiento entre individuos.
- Estudios epidemiológicos a gran escala: aplicar el reloj sobre biobancos con metilación de sangre completa para correlacionar la edad cerebral con desenlaces de mortalidad y morbilidad.
- Evaluación de intervenciones: medir el efecto de cambios de estilo de vida o tratamientos sobre la edad biológica cerebral antes y después de la intervención.
- Análisis multi-sistema: combinar systemsagebrain con los otros diez relojes de Systems Age para construir un perfil completo del envejecimiento fisiológico del sujeto.
- Reproducibilidad de estudios: al estar integrado en pyaging, permite replicar la puntuación de la publicación original con una única llamada de API.
- Docencia y formación en bioinformática del envejecimiento: ejemplo práctico de PCA más elastic net aplicado a datos ómicos con desenlace clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo es estadístico y ligero en cómputo; el requisito principal es memoria para cargar la matriz de metilación y los artefactos del repositorio (8,1 GB en total).
- No requiere GPU para la inferencia; puede ejecutarse en CPU.
- Cabe en cualquier equipo de consumo con RAM suficiente para el conjunto de datos de metilación (típicamente varios GB).
- Despliegue mediante la librería pyaging en Python; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; dependen del tamaño de la matriz de entrada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsagebrain | PCA + elastic net | Metilación de ADN en sangre | Edad biológica cerebral | MIT (software); pesos restringidos a investigación | Hugging Face (pyaging) |
| Otros relojes de Systems Age | PCA + elastic net | Metilación de ADN en sangre | Edad biológica por sistema | Restringidos a investigación | Hugging Face (pyaging) |
| Relojes epigenéticos clásicos (p. ej. Horvath, Hannum) | Regresión penalizada | Metilación de ADN | Edad cronológica estimada | Variable según autor | Repositorios académicos |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a estos modelos.

## Limitaciones y advertencias

- Los pesos están restringidos a uso en investigación según los términos de los autores originales; la licencia MIT del software de pyaging no relicencia los pesos.
- No es un modelo de lenguaje: no genera texto ni admite instrucciones en lenguaje natural.
- La predicción depende de la calidad y del preprocesado de los datos de metilación; variaciones en la plataforma de medición pueden afectar a la puntuación.
- Entrenado exclusivamente en sangre completa de Homo sapiens; no es válido para otros tejidos ni especies.
- Riesgo de sobreajuste inherente a los modelos elastic net con muchas covariables y muestras limitadas; la información disponible no detalla el tamaño de la cohorte de entrenamiento.
- No debe usarse como herramienta de diagnóstico clínico sin validación adicional.
- La información disponible no documenta sesgos poblacionales, de edad ni de ancestría.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento comparativo es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/systemsagebrain
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicación de referencia: Sehgal, R., Markov, Y., Qin, C., et al. (2025). Systems Age: a single blood methylation test to quantify aging heterogeneity across 11 physiological systems. Nature Aging, 5, 1880–1896. https://doi.org/10.1038/s43587-025-00958-3
