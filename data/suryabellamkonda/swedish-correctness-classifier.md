# SuryaBellamkonda/swedish-correctness-classifier

## Resumen

El clasificador de corrección gramatical en sueco (Swedish Grammatical Correctness Classifier) es un modelo desarrollado por SuryaBellamkonda que estima la corrección gramatical de oraciones en sueco y devuelve una puntuación continua entre 0 y 1, donde los valores altos indican mayor corrección estimada. No se trata de un modelo de lenguaje generativo, sino de un pipeline de puntuación compuesto por un codificador de texto y un regresor.

La arquitectura es de dos etapas: primero, el codificador ModernBERT-large de AI Sweden genera embeddings contextuales de 1024 dimensiones para cada oración; después, un pipeline de scikit-learn formado por un StandardScaler y una Support Vector Regression (SVR) con kernel RBF predice la puntuación final. El regresor se entrenó con tan solo 478 ejemplos y se evaluó sobre 120 ejemplos de test.

El modelo resulta relevante como pieza de investigación para tareas de evaluación gramatical automatizada en sueco, un idioma con menos recursos que el inglés, y como ejemplo de reutilización de un codificador moderno con un regresor ligero. Su utilidad en producción es limitada por el reducido tamaño del conjunto de entrenamiento, la ausencia de licencia declarada y unas métricas moderadas (correlación de Spearman de 0,528 y ROC-AUC de 0,783).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: codificador ModernBERT-large (embeddings de 1024 dimensiones) + StandardScaler + SVR con kernel RBF |
| Parametros totales | No disponible (el repo pesa 0,0 GB; el codificador ModernBERT-large se descarga por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del codificador ModernBERT-large, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el artefacto es un pipeline de scikit-learn en joblib; el codificador admite las cuantizaciones habituales de ModernBERT, no documentadas aquí) |
| Idiomas soportados | Sueco (sv) |
| Licencia | No disponible (sin licencia declarada; la model card advierte de revisar las licencias del codificador y de los datos de entrenamiento) |
| Formato de pesos | joblib (`svr_final.joblib`) para el regresor; el codificador ModernBERT-large se obtiene aparte desde su repositorio |

## Arquitectura y entrenamiento

El modelo no es un transformer entrenado de extremo a extremo, sino una composición en dos fases. La primera fase usa AI-Sweden-Models/ModernBERT-large como extractor de características congelado: cada oración se convierte en un embedding contextual de 1024 dimensiones. La segunda fase es un regresor clásico de scikit-learn: un StandardScaler seguido de una SVR con kernel RBF (C = 1,0, gamma = "scale") que produce una puntuación continua recortada al intervalo [0, 1].

El entrenamiento del regresor se realizó con 478 ejemplos y una validación mediante 5-fold GroupKFold, lo que sugiere que los ejemplos se agruparon para evitar filtración de datos entre particiones. No se documenta el volumen de tokens, la composición del dataset ni si hubo ajuste fino del codificador, RLHF o DPO; tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. La innovación principal es metodológica: sustituir un cabezal neuronal por una SVR ligera sobre embeddings preentrenados, lo que reduce drásticamente los requisitos de entrenamiento a costa de capacidad de generalización.

## Capacidades

- Puntuación de corrección gramatical en sueco: devuelve un valor continuo entre 0 y 1 por oración.
- Clasificación binaria implícita mediante umbral sobre la puntuación (por ejemplo, 0,5), con ROC-AUC de 0,783 en el conjunto de test.
- Procesamiento por lotes mediante el script `predict.py`, que acepta JSONL de entrada y genera JSONL de salida con el campo `score`.
- Extracción de embeddings de oraciones en sueco a través del codificador ModernBERT-large subyacente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al sueco; no se declaran otros idiomas.

## Casos de uso

- Filtrado de corpus suecos: puntuar oraciones extraídas de web o de foros para descartar fragmentos mal formados antes de usarlos en el entrenamiento de modelos mayores, aprovechando el throughput de 186 muestras por minuto del pipeline.
- Control de calidad en herramientas de escritura: integrar la puntuación como señal auxiliar en correctores ortográficos o asistentes de redacción en sueco, marcando oraciones por debajo de un umbral para revisión humana.
- Evaluación de sistemas de generación en sueco: usar la puntuación como métrica automática complementaria para medir la fluidez gramatical de textos generados por otros modelos, con la cautela de su correlación moderada.
- Investigación en lingüística computacional: analizar la distribución de puntuaciones sobre corpus anotados para estudiar qué fenómenos gramaticales el codificador captura mejor, dado el diseño de dos etapas fácilmente inspeccionable.
- Preprocesado de datasets para traducción automática: descartar pares de oraciones en sueco con baja puntuación antes de entrenar o evaluar sistemas de traducción, reduciendo ruido en el corpus.
- Prototipado rápido en entornos con pocos recursos: al ser un pipeline de scikit-learn sobre un codificador congelado, permite experimentar con umbrales y calibración sin reentrenar el transformer, aunque el despliegue en producción requiere validación adicional por la escasez de datos.

## Benchmarks y rendimiento

Evaluación sobre 120 ejemplos de test, según la model card:

| Metrica | Resultado |
|---|---|
| Correlación de Spearman | 0,528 |
| ROC-AUC | 0,783 |
| Tiempo de ejecución | 38,8 segundos |
| Throughput | 186 muestras/minuto |

No se han publicado comparaciones con otros modelos en la información disponible. El tiempo de ejecución incluye la carga del modelo y la predicción en la máquina de evaluación, y el throughput depende del hardware.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el codificador ModernBERT-large requiere varios GB en FP16 (orden de magnitud habitual para un modelo de su clase), mientras que el regresor SVR en joblib ocupa muy poco.
- GPU recomendadas: no documentadas; el pipeline puede ejecutarse en CPU, aunque la codificación con ModernBERT-large se acelera con GPU (A100, H100, RTX 4090 o similares).
- Cabe en GPU de consumo: probablemente sí para el codificador en cuantización de 8 bits o FP16 en tarjetas con suficiente VRAM, aunque no se aportan cifras concretas.
- Opciones de despliegue: el script `predict.py` con Python y las dependencias de `requirements.txt`; el regresor es un artefacto joblib de scikit-learn y el codificador se sirve con las herramientas habituales de Hugging Face (transformers). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 186 muestras por minuto y 38,8 segundos para 120 ejemplos en la máquina de evaluación; dependen del hardware.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, se trata de un pipeline ligero sobre ModernBERT-large, no de un modelo generativo, por lo que su comparación directa con modelos de lenguaje de gran tamaño no resulta adecuada. Los datos de parámetros, contexto, rendimiento y licencia de alternativas no están disponibles en esta ficha.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido (478 ejemplos), lo que limita la generalización a estilos, dominios y tipos de oración no representados.
- La correlación de Spearman de 0,528 indica una capacidad de ordenación moderada; no debe usarse como análisis lingüístico completo.
- Riesgo de sesgo hacia los patrones presentes en los datos de entrenamiento; no se documenta la composición del dataset ni posibles sesgos.
- El rendimiento puede degradarse en textos formales, técnicos o dialectales distintos de los ejemplos de entrenamiento.
- Solo cubre el sueco; no se declaran capacidades multilingües.
- No hay licencia declarada: antes de cualquier uso comercial es necesario verificar las licencias del codificador ModernBERT-large y de los datos de entrenamiento, y obtener autorización del autor.
- El modelo no genera texto ni razona; es un puntuador, por lo que no debe presentarse como un sistema de corrección gramatical completo.
- Los resultados de evaluación dependen del hardware y no se han replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SuryaBellamkonda/swedish-correctness-classifier
- Codificador base: https://huggingface.co/AI-Sweden-Models/ModernBERT-large
