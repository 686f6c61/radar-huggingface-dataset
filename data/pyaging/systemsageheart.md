# pyaging/systemsageheart

## Resumen

SystemsAgeHeart es un reloj biológico de envejecimiento específico del sistema cardiovascular, desarrollado por el equipo de pyaging (Sehgal, Markov, Qin et al.) y publicado en *Nature Aging* en 2025. Se trata del componente cardíaco de Systems Age, una batería de 11 puntuaciones de metilación de ADN en sangre completa que cuantifican la heterogeneidad del envejecimiento a nivel de sistema fisiológico. El modelo predice una edad biológica cardiovascular que se devuelve en una escala asimilable a años, construida a partir de biomarcadores del sistema cardiovascular y entrenada con información de mortalidad.

Técnicamente no es una red neuronal ni un modelo generativo: es un pipeline clásico de análisis de componentes principales (PCA) seguido de regresión elastic net sobre datos de metilación de ADN (arrays de metilación, típicamente Illumina 450K/EPIC). El repositorio ocupa 8,1 GB y se distribuye a través de la librería `pyaging`, que actúa como catálogo y motor de ejecución de relojes epigenéticos.

Su relevancia radica en la granularidad: en lugar de una única edad epigenética global, permite aislar el deterioro del sistema cardiovascular respecto a otros sistemas (renal, hepático, inflamatorio, etc.), lo que facilita estudios de envejecimiento heterogéneo, estratificación de riesgo y análisis de intervenciones. La licencia del repositorio es MIT, pero los pesos conservan los términos de los autores originales y están restringidos a uso en investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PCA + regresión elastic net |
| Parametros totales | no disponible (modelo lineal sobre componentes principales; número de coeficientes no publicado en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de metilación, no secuencias de texto) |
| Tipos de cuantizacion | no aplica (coeficientes lineales en precisión nativa) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT para el repositorio; pesos restringidos a uso en investigación según los términos de los autores |
| Formato de pesos | no disponible explícitamente; distribuido y cargado mediante la librería `pyaging` (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas propio de los relojes epigenéticos modernos: primero una reducción de dimensionalidad mediante PCA sobre las betas de metilación de ADN en sangre completa, y después una regresión elastic net que combina regularización L1 y L2 para seleccionar y ponderar las componentes. La salida se calibra para expresarse en una escala tipo edad, de modo que la predicción sea interpretable como edad biológica del sistema cardiovascular.

El entrenamiento utiliza biomarcadores del sistema cardiovascular y señal de mortalidad, según la descripción de la model card. El artículo de referencia (Sehgal et al., *Nature Aging*, 2025) describe el marco Systems Age completo, que construye 11 puntuaciones por sistema fisiológico a partir de un único test de metilación en sangre. No se detallan en la información disponible el número exacto de muestras, la composición del dataset ni el esquema de validación de este componente concreto; esos datos deben consultarse en la publicación.

## Capacidades

- Predicción de edad biológica cardiovascular a partir de perfiles de metilación de ADN en sangre completa de *Homo sapiens*.
- Salida en escala tipo edad, comparable entre individuos y con otros relojes del catálogo pyaging.
- Integración directa con el ecosistema AnnData mediante `pya.pred.predict_age(adata, ["systemsageheart"])`.
- Ejecución por lotes sobre matrices de metilación, apta para cohortes de estudio.
- Componente de un marco multi-sistema: puede combinarse con las otras 10 puntuaciones de Systems Age para perfilar heterogeneidad del envejecimiento.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Estudios de envejecimiento cardiovascular: aplicar el reloj a cohortes con datos de metilación (450K/EPIC) para cuantificar la edad biológica del sistema cardiovascular y correlacionarla con eventos cardiovasculares.
- Estratificación de riesgo en investigación clínica: usar la desviación entre edad cronológica y edad cardiovascular predicha como variable explicativa en modelos de supervivencia.
- Análisis de intervenciones: evaluar si una intervención (dieta, ejercicio, fármacos) modifica la puntuación cardíaca antes y después del tratamiento en ensayos con muestras pareadas.
- Estudios multi-sistema: combinar systemsageheart con los otros componentes de Systems Age para identificar qué sistema envejece de forma acelerada en cada individuo.
- Reproducibilidad y comparación metodológica: al estar integrado en pyaging, permite replicar pipelines y comparar el reloj cardíaco con otros relojes epigenéticos del catálogo bajo una misma interfaz.
- Farmacogenómica y biomarcadores: explorar asociaciones entre variantes genéticas o exposiciones ambientales y la edad cardiovascular epigenética en biobancos con metilación disponible.
- Docencia y formación en bioinformática epigenética: ejemplo canónico de pipeline PCA + elastic net aplicado a datos ómicos de alta dimensión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de error (MAE, correlación con edad cronológica), AUC de mortalidad ni comparaciones numéricas con otros relojes; estos datos deben extraerse del artículo de *Nature Aging*.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es CPU-bound y no requiere GPU.
- GPU recomendadas: ninguna necesaria. Cualquier GPU es irrelevante para el cálculo, que es álgebra lineal sobre matrices de metilación.
- Memoria RAM: el factor limitante. El repositorio pesa 8,1 GB y las matrices de metilación de cohortes pueden ser grandes; se recomienda al menos 16-32 GB de RAM para cohortes medianas y más para estudios de gran escala.
- Almacenamiento: alrededor de 8,1 GB para los pesos y artefactos del repositorio.
- Despliegue: mediante la librería `pyaging` sobre Python, con datos en AnnData. No aplican vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tamaño de la matriz de entrada y del número de sondas evaluadas.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemsageheart | PCA + elastic net | Edad cardiovascular | Sangre completa | MIT (repo); pesos solo investigación | Hugging Face / pyaging |
| Relojes epigenéticos de primera generación (p. ej. Horvath, Hannum) | Regresión penalizada | Edad pan-tejido o cronológica | Múltiples / sangre | Académica variable | Artículos y paquetes R/Python |
| Otros componentes de Systems Age | PCA + elastic net | Edad por sistema fisiológico | Sangre completa | Igual que este modelo | pyaging |

No se dispone en la información proporcionada de cifras de rendimiento comparadas con estos relojes; la comparación es estructural, no numérica.

## Limitaciones y advertencias

- Restricción de uso: los pesos conservan los términos de los autores originales y están limitados a investigación; la licencia MIT del repositorio no relicencia los pesos. No se garantiza uso comercial.
- Dominio acotado: solo válido para metilación de ADN en sangre completa humana; no extrapolable a otros tejidos, especies ni tipos de datos.
- Dependencia de la plataforma de arrays: los resultados pueden variar entre Illumina 450K, EPIC y otras plataformas si no se aplica una normalización adecuada.
- Riesgo de mala calibración fuera de la distribución de entrenamiento: cohortes con características demográficas o clínicas muy distintas pueden producir predicciones sesgadas.
- Sin información pública en la model card sobre sesgos por edad, sexo, etnia o estado de salud de la cohorte de entrenamiento.
- No es un dispositivo médico ni una herramienta de diagnóstico; no debe usarse para decisiones clínicas.
- Interpretabilidad parcial: la regresión elastic net es lineal en las componentes, pero la combinación con PCA dificulta la atribución directa a sondas individuales.
- Escasa adopción visible (55 descargas, 0 likes en el momento de la consulta) y ausencia de benchmarks publicados en la ficha, lo que limita la validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/systemsageheart
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Artículo de referencia: Sehgal, R., Markov, Y., Qin, C., et al. (2025). Systems Age: a single blood methylation test to quantify aging heterogeneity across 11 physiological systems. *Nature Aging*, 5, 1880–1896. https://doi.org/10.1038/s43587-025-00958-3
