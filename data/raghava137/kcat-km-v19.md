# raghava137/kcat-km-v19

## Resumen

kcat-km-v19 es un modelo predictivo de parámetros cinéticos enzimáticos (kcat y Km) publicado en Hugging Face por el usuario raghava137. No es un modelo de lenguaje generativo, sino un sistema de aprendizaje automático especializado en bioquímica computacional que estima la constante catalítica (kcat) y la constante de Michaelis-Menten (Km) a partir de la secuencia de una enzima y la estructura de un sustrato. El modelo se distribuye como un artefacto ONNX de aproximadamente 0,9 GB y está diseñado para ejecutarse exclusivamente en CPU mediante un script de inferencia por línea de comandos.

La arquitectura combina un comité de modelos de gradient boosting (LightGBM y CatBoost) con redes de fusión y una red de atención regional que operan sobre embeddings de proteína ESM2-35M y características de sustrato derivadas de MoLFormer-XL, Morgan y RDKit. El sistema incorpora capas de búsqueda de valores publicados en bases de datos cinéticas (BRENDA, CatPred-DB, DLKcat, EnzyExtractDB) y mecanismos de protección contra fugas de datos ("leak guard") que redirigen la predicción a un comité entrenado solo con datos de competición cuando la enzima de entrada es cercana a alguna enzima pública.

La relevancia de este modelo radica en su aplicación a la ingeniería de proteínas y al diseño de enzimas: predecir kcat y Km sin experimentación húmeda acelera el cribado de mutantes y la anotación funcional. Sin embargo, se trata de un modelo de nicho, sin pipeline declarado, sin descargas ni likes, con una model card extremadamente técnica orientada a un contexto de competición, y cuya licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Comité de gradient boosting (LightGBM L1/L2, CatBoost) + redes de fusión + red de atención regional sobre embeddings ESM2-35M; miembros adicionales con embeddings ProtT5-XL-U50 y ESM-C 600M por búsqueda exacta; inferencia de redes en NumPy y ESM2/MoLFormer vía ONNX Runtime |
| Parámetros totales | No disponible (comité de modelos tabulares y redes pequeñas; no se declara recuento de parámetros) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo predictivo, no generativo); las proteínas se truncan a los primeros 510 residuos |
| Tipos de cuantización | No disponible (artefacto ONNX; se mencionan embeddings PCA-128 en int8 para el bloque de anotación) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (artefacto de 0,9 GB); modelos LightGBM y redes NumPy internas |

## Arquitectura y entrenamiento

El núcleo del sistema es un comité ("equal committee") que promedia en el espacio de etiquetas las salidas de LightGBM con pérdidas L2 y L1, CatBoost, dos redes de fusión y una red de atención regional. Todas las ramas neuronales consumen embeddings de proteína ESM2-35M calculados sobre los primeros 510 residuos (media global más 32 regiones) y características de sustrato de MoLFormer-XL, Morgan y RDKit. Una única pasada de ESM2 y otra de MoLFormer sirven para ambos objetivos (kcat y Km), lo que sitúa la inferencia en unos 4 minutos sobre 2 CPUs. Los miembros adicionales de la versión 12 incluyen un clasificador LightGBM sobre 10 bins de orden de magnitud y un modelo solo-sustrato para Km.

Los datos de entrenamiento combinan el split de competición con filas públicas de CatPred-DB (Boorla & Maranas 2025, CC BY 4.0) y DLKcat (Li et al. 2022) a medio peso, y filas de tipo salvaje de EnzyExtractDB (Wei et al. 2025) a un cuarto de peso. Antes del entrenamiento se eliminaron todas las filas públicas cuya enzima fuera de validación o compartiera un clúster de 5-meros con coseno superior a 0,08. Las versiones 13 a 15 añaden un "leak guard" en tiempo de predicción, miembros con embeddings de proteínas grandes (ProtT5-XL-U50 y ESM-C 600M) consultados por secuencia exacta en tablas públicas con reducción PCA a 256 dimensiones, y un ajuste intra-enzima que contrae las predicciones hacia la media de la enzima (kcat ×0,5, Km ×0,7). La versión 19 incorpora una capa de consulta de valores publicados (BRENDA 2026.1, CatPred-DB, DLKcat, EnzyExtractDB) que devuelve directamente el valor publicado cuando existe coincidencia exacta o por esqueleto de InChIKey.

## Capacidades

- Predicción de log10(kcat) y log10(Km) a partir de pares enzima-secuencia y sustrato (InChIKey o SMILES).
- Procesamiento por lotes mediante entrada Parquet y salida CSV con columnas `id`, `log10_kcat` y `log10_km`.
- Consulta de valores publicados en BRENDA 2026.1, CatPred-DB, DLKcat y EnzyExtractDB cuando existe coincidencia exacta o por esqueleto de InChIKey.
- Mapeo de nombres de sustrato de BRENDA a SMILES mediante PubChem PUG REST (3.804 entradas adicionales).
- Protección contra fugas: detección de enzimas relacionadas con datos públicos (coseno de 5-meros > 0,08) y enrutamiento a un comité entrenado solo con datos de competición.
- Ajuste intra-enzima para ordenar sustratos de una misma enzima mediante un LightGBM entrenado con características libres de etiqueta.
- Anotación enzimática indirecta: bloques de anotación (289 columnas) y reacción (1.033 columnas) derivados de los 10 vecinos más cercanos en Swiss-Prot y de reacciones Rhea.
- Ejecución exclusiva en CPU, sin requisitos de GPU.

## Casos de uso

- Cribado de mutantes en ingeniería de proteínas: dado un conjunto de variantes de una enzima y sus sustratos, el modelo estima kcat y Km por lote en unos minutos en CPU, permitiendo priorizar experimentalmente solo las variantes con mayor actividad catalítica predicha.
- Anotación funcional de genomas: para enzimas sin caracterizar, el bloque de anotación (vecinos Swiss-Prot, clases EC, familias Pfam) y la predicción cinética permiten inferir la función probable y la eficiencia catalítica esperada.
- Diseño de rutas metabólicas sintéticas: la predicción de Km y kcat alimenta modelos cinéticos de redes metabólicas, donde estos parámetros son entradas críticas para simulaciones de flujo.
- Priorización en biología de sistemas: al predecir ambos parámetros con una sola pasada de ESM2 y MoLFormer, se pueden procesar proteomas completos por lotes y filtrar reacciones con parámetros plausibles.
- Docencia e investigación en bioinformática: el modelo sirve como referencia reproducible (licencia CC BY 4.0, ejecución CPU) para comparar métodos de predicción cinética en trabajos académicos.
- Integración en pipelines de anotación: la interfaz Parquet/CSV permite encadenar el modelo con herramientas de anotación existentes (EC numbers, Rhea) para enriquecer bases de datos internas de enzimas.
- Análisis de especificidad de sustrato: el ajuste intra-enzima ordena los sustratos de una misma enzima, útil para estudiar promiscuidad catalítica y preferencias de sustrato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona mejoras relativas en pliegues de validación internos (por ejemplo, +0,017 / +0,007 en kcat y +0,015 / +0,004 en Km para el comité con protección de fugas; +0,013 / +0,018 en kcat y +0,005 / +0,007 en Km para la capa de consulta con coincidencia por esqueleto de InChIKey), pero no se proporcionan valores absolutos de métricas como Spearman, RMSE o MAE sobre conjuntos de test públicos.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no se requiere GPU.
- La model card indica aproximadamente 4 minutos de inferencia sobre 2 CPUs para un lote completo (una pasada de ESM2 y una de MoLFormer).
- Tamaño del repositorio: 0,9 GB, lo que cabe holgadamente en RAM de cualquier máquina moderna.
- Despliegue mediante el script `python /app/predict.py --input X.parquet --output Y.csv`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- No se proporcionan datos de latencia por muestra ni de throughput más allá de la estimación global de 4 minutos por lote.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kcat-km-v19 (raghava137) | Comité boosting + embeddings ESM2/MoLFormer | No disponible | No aplica (510 residuos) | CC BY 4.0 | Hugging Face (ONNX) |
| CatPred (Boorla & Maranas 2025) | Predictor cinético con aprendizaje profundo | No disponible | No disponible | CC BY 4.0 (datos) | Referenciado en la model card; disponibilidad no verificada |
| DLKcat (Li et al. 2022) | Red neuronal sobre grafos moleculares y secuencias | No disponible | No disponible | No disponible | Referenciado en la model card; disponibilidad no verificada |
| EnzyExtractDB (Wei et al. 2025) | Base de datos minada de literatura | No aplica | No aplica | No disponible | Referenciado en la model card; disponibilidad no verificada |

No se dispone de datos comparativos de rendimiento entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho sin pipeline declarado, sin descargas ni likes; no hay evidencia de validación externa independiente.
- La model card está redactada en el contexto de una competición y hace referencia a "hidden test split" y "validation inputs", lo que dificulta la reproducibilidad fuera de ese entorno.
- El "leak guard" depende de umbrales heurísticos (coseno de 5-meros > 0,08) y de la cobertura de las bases de datos públicas; enzimas con parientes no indexados podrían recibir predicciones contaminadas por etiquetas públicas.
- La capa de consulta de valores publicados puede introducir sesgos hacia enzimas y sustratos sobrerrepresentados en BRENDA y SABIO-RK; la model card menciona un "deslizamiento de unidades ×3600" en algunas entradas de kcat de SABIO-RK que el modelo intenta corregir, lo que indica ruido en las etiquetas de origen.
- Las proteínas se truncan a los primeros 510 residuos, por lo que enzimas largas o con dominios catalíticos fuera de ese rango pueden predecirse con menor precisión.
- No se documentan sesgos por organismo, familia enzimática o tipo de reacción; la cobertura de eucariotas superiores y enzimas de membrana es incierta.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a citar la fuente y no ofrece garantías.
- No es un modelo generativo ni un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso; su uso está restringido a la predicción de parámetros cinéticos.
- No se especifican requisitos de versión de ONNX Runtime, NumPy ni dependencias del script de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/raghava137/kcat-km-v19
- CatPred-DB (Boorla & Maranas 2025): referencia citada en la model card, sin URL proporcionada
- DLKcat (Li et al. 2022): referencia citada en la model card, sin URL proporcionada
- EnzyExtractDB (Wei et al. 2025): referencia citada en la model card, sin URL proporcionada
- BRENDA 2026.1: referencia citada en la model card, sin URL proporcionada
- Protein Dimension DB 2.0 (pitagoras-alves, Hugging Face, MIT): referencia citada en la model card, sin URL proporcionada
- Rhea (CC BY 4.0): referencia citada en la model card, sin URL proporcionada
- Swiss-Prot / UniProt (CC BY 4.0): referencia citada en la model card, sin URL proporcionada
