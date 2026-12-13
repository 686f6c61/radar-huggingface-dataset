# VedaVachan/kcat-km-v18

## Resumen

kcat-km-v18 es un modelo de predicción de parámetros cinéticos enzimáticos desarrollado por VedaVachan Reddy (IIT Madras) en el contexto de la asignatura DA3410 Deep Learning Lab. El modelo estima dos magnitudes fundamentales de la cinética de Michaelis-Menten: la constante catalítica kcat (número de recambio, moléculas de sustrato convertidas por enzima y segundo) y la constante de Michaelis Km (concentración de sustrato a la que la reacción alcanza la mitad de su velocidad máxima). La entrada es un par enzima-sustrato formado por la secuencia aminoacídica de la enzima y el SMILES del sustrato.

A diferencia de los modelos de lenguaje generativos, se trata de un ensemble de árboles de decisión (LightGBM y ExtraTrees) que opera exclusivamente en CPU, sin necesidad de GPU. Combina embeddings congelados de ESM2-8M con descriptores moleculares de RDKit y un conjunto de características auxiliares construidas mediante validación cruzada. El modelo predice log10_kcat y log10_km de forma independiente, con un modelo separado por cada objetivo.

Su relevancia radica en el contexto de la ingeniería de proteínas y el diseño de enzimas: predecir kcat y Km permite priorizar mutaciones, estimar rendimientos de biocatalizadores y filtrar candidatos antes de recurrir a ensayos experimentales costosos. El modelo alcanza un Spearman medio de 0,7399 en el leaderboard de validación, aunque el propio autor advierte que esta cifra está inflada por el solapamiento con datos externos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles: 3 miembros, cada uno 50% LightGBM + 50% ExtraTrees, con features auxiliares cruzadas |
| Parametros totales | no disponible (modelo de árboles; el componente principal es ESM2-8M congelado, ~8M parámetros, no reentrenado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; las secuencias largas usan los primeros 256 y últimos 256 residuos |
| Tipos de cuantizacion | no disponible (no aplica a modelos de árboles) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entrada en secuencia aminoacídica y SMILES) |
| Licencia | no disponible en la model card (las dependencias tienen licencias MIT, CC-BY-4.0) |
| Formato de pesos | joblib y safetensors (según tags de Hugging Face); repo de 1,0 GB |

## Arquitectura y entrenamiento

El modelo no es una red neuronal entrenada de extremo a extremo, sino un pipeline de extracción de características seguido de un ensemble de árboles. Para la proteína se emplean embeddings congelados de ESM2-8M (nunca reentrenados) más características de composición aminoacídica; para secuencias largas se concatenan los primeros 256 y los últimos 256 residuos. Para el sustrato se calculan fingerprints de Morgan, claves MACCS y descriptores moleculares con RDKit.

La innovación principal son las características auxiliares construidas con validación cruzada (cross-fitting), de modo que ninguna fila ve su propia etiqueta: incluyen un prior por sustrato, estadísticas de las 10 enzimas más similares y estadísticas de los 5 sustratos más similares. El ensemble final consta de tres miembros que difieren en qué características auxiliares usan; cada miembro promedia 50% LightGBM y 50% ExtraTrees, y los tres se promedian por igual. kcat y Km se modelan por separado porque cada fila externa contiene solo una de las dos etiquetas.

Los datos de entrenamiento combinan 42.524 filas oficiales de la competición con 31.287 filas limpias de CatPred-DB (Boorla & Maranas, Nature Communications 2025), derivada de BRENDA y SABIO-RK. La limpieza incluyó eliminación de cofactores y moléculas pequeñas, canonicalización con RDKit, verificación de unidades, fusión de pares repetidos y eliminación de pares ya presentes en los datos oficiales. No se menciona RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Predicción de log10_kcat y log10_km para pares enzima-sustrato a partir de secuencia y SMILES.
- Procesamiento de secuencias proteicas largas mediante truncamiento a primeros y últimos 256 residuos.
- Extracción de características moleculares del sustrato con RDKit (Morgan, MACCS, descriptores).
- Inferencia exclusiva en CPU, sin requisito de GPU.
- Ejecución offline dentro de una imagen Docker construida desde el repositorio.
- Entrada en parquet con columnas `id`, `smiles`, `sequence`; salida en CSV con `id`, `log10_kcat`, `log10_km`.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo predictivo de regresión, no un modelo de lenguaje.

## Casos de uso

- Priorización de mutaciones en ingeniería de proteínas: dado un conjunto de variantes de una enzima y un sustrato de interés, el modelo estima kcat y Km para cada variante y permite ordenar candidatos antes de ensayos experimentales, reduciendo el número de experimentos necesarios.
- Diseño de biocatalizadores industriales: evaluar si una enzima candidata presenta una kcat suficiente para un proceso a escala y una Km compatible con las concentraciones de sustrato previstas en el reactor.
- Filtrado en pipelines de descubrimiento enzimático: integrado como paso de scoring en un flujo que recibe secuencias de metagenómica y sustratos objetivo, descartando pares con baja actividad predicha.
- Análisis de especificidad de sustrato: comparar las predicciones de Km para una misma enzima frente a varios sustratos y detectar cuáles se unen con mayor afinidad.
- Docencia e investigación en cinética enzimática: usar el modelo como línea base reproducible (CPU, Docker, sin GPU) para comparar con métodos experimentales o con otros predictores.
- Enriquecimiento de bases de datos cinéticas: generar estimaciones preliminares de kcat y Km para pares no medidos en BRENDA o SABIO-RK, marcándolas como predicciones para su posterior validación.
- Selección de sustratos en síntesis biocatalítica: estimar la afinidad de una enzima concreta frente a una biblioteca de sustratos y priorizar los que presenten menor Km.

## Benchmarks y rendimiento

La métrica es la correlación de Spearman (coincidencia del orden predicho con el real) por objetivo; la media es el promedio de kcat y Km.

| Test | Media Spearman | kcat | Km |
|---|---|---|---|
| Leaderboard de validación | 0,7399 | 0,6579 | 0,8220 |
| Conjunto de test oculto (publicado por los organizadores) | 0,723 | no disponible | no disponible |
| Test de desarrollo local | 0,5668 | 0,4416 | 0,6920 |
| Test interno local | 0,5665 | no disponible | no disponible |
| Test de confirmación local | 0,6357 | no disponible | no disponible |

Los tests locales dividen los datos por familia enzimática, de modo que enzimas similares no aparecen a ambos lados de la partición; por eso sus puntuaciones son más bajas y más representativas de la generalización a enzimas nuevas. El autor advierte que la puntuación de validación es optimista por el solapamiento con CatPred-DB. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia exclusiva en CPU; no requiere GPU ni VRAM.
- Tiempo medido por el autor: 137-166 s para las 1.901 entradas públicas en 2 CPUs.
- El repositorio ocupa 1,0 GB, principalmente por los embeddings ESM2-8M y los pesos de los árboles.
- Despliegue recomendado mediante la imagen Docker construida desde el repositorio, con el comando `python /app/predict.py --input INPUT --output OUTPUT`.
- No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- No se proporcionan cifras de latencia por muestra ni de throughput más allá del tiempo total citado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo se apoya en CatPred-DB (Boorla & Maranas, Nature Communications 2025) como fuente de datos externos, pero no se ofrece una comparación de rendimiento frente a CatPred ni frente a otros predictores de kcat/Km.

| Modelo | Parametros | Contexto | Spearman medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kcat-km-v18 | no disponible (ensemble de árboles + ESM2-8M) | no aplica | 0,7399 (validación, optimista); 0,5668 (desarrollo local) | no disponible | Hugging Face |
| CatPred | no disponible | no disponible | no disponible | MIT / CC-BY-4.0 (datos) | no disponible en esta ficha |
| Otros predictores de kcat/Km | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El solapamiento con el 58,1% de los pares de validación (1.104 de 1.901) hace que la puntuación de validación sea optimista y no represente el rendimiento sobre enzimas completamente nuevas.
- kcat es más difícil de predecir que Km: en el test de desarrollo local el Spearman es 0,4416 para kcat frente a 0,6920 para Km.
- Las enzimas muy distintas a las del entrenamiento son difíciles de predecir con fiabilidad.
- La temperatura y el pH no forman parte de las entradas, y las mediciones externas provienen de condiciones de laboratorio heterogéneas.
- Los valores externos de kcat son máximos por par y aproximadamente 0,30 más altos en log10 de media que los valores oficiales para los mismos pares, lo que introduce un sesgo sistemático.
- La licencia del modelo no está especificada en la model card; deben revisarse las licencias de las dependencias (ESM2 MIT, CatPred-DB MIT/CC-BY-4.0) antes de un uso comercial.
- El modelo no es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con métricas de LLM.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VedaVachan/kcat-km-v18
- CatPred-DB (Boorla & Maranas, Nature Communications 2025): no disponible en la información proporcionada
- ESM2 (Meta): no disponible en la información proporcionada
- RDKit: no disponible en la información proporcionada
- LightGBM: no disponible en la información proporcionada
- scikit-learn: no disponible en la información proporcionada
- BRENDA: no disponible en la información proporcionada
- SABIO-RK: no disponible en la información proporcionada
