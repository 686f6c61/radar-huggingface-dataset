# Ronyy33/leak-curber-ec-kmer-knn

## Resumen

Leak-curber-ec-kmer-knn es un artefacto de inferencia publicado en Hugging Face por el usuario Ronyy33 como envío a la tarea de clasificación de enzimas del reto Leak CURBER, que consiste en predecir el número EC (Enzyme Commission) de una enzima a partir de su secuencia de aminoácidos. No es un modelo entrenado en sentido estricto: es un sistema de recuperación por vecino más cercano construido sobre embeddings de un modelo de lenguaje de proteínas preentrenado, ESM-2 150M de Meta (licencia MIT), sin ajuste fino.

El método es deliberadamente simple: cada secuencia se recorta a las primeras 1.022 residuos, se embebe con ESM-2 150M tomando la media de los estados de la última capa, se normaliza L2 y se busca la secuencia de referencia con mayor similitud coseno en el conjunto de entrenamiento, transfiriendo su etiqueta EC. Como mecanismo de seguridad, si no hay GPU disponible, la ruta ESM falla o se supera un límite de 35 minutos, el sistema recurre a un clasificador de reserva basado en TF-IDF de 3-meros con búsqueda coseno.

Su relevancia es acotada: sirve como referencia reproducible de una línea base de clasificación enzimática sin entrenamiento supervisado y como ejemplo de diseño defensivo para entornos de evaluación con restricciones de tiempo y hardware. El repositorio ocupa 0,9 GB, no registra descargas ni interacciones, y no declara licencia, idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperación por vecino más cercano sobre embeddings de ESM-2 150M (transformer de proteínas); reserva con TF-IDF de 3-meros |
| Parametros totales | Aproximadamente 150 millones (ESM-2 150M, sin ajuste fino); el índice de referencia no tiene parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.022 residuos por secuencia (recorte aplicado antes del embedding) |
| Tipos de cuantizacion | fp16 para el cálculo de embeddings; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | No disponible en los metadatos del repositorio; los pesos ESM-2 incluidos son MIT |
| Formato de pesos | safetensors (pesos ESM-2 sin modificar), más `weights/kmer_index.npz`, `weights/ec_labels.json` y `weights/reference.parquet` |

## Arquitectura y entrenamiento

El sistema no entrena un modelo de clasificación. La componente principal es ESM-2 150M (`facebook/esm2_t30_150M_UR50D`), un transformer de proteínas de 30 capas y 150 millones de parámetros que se usa congelado para generar un embedding por secuencia: media de los estados de la última capa, con normalización L2. La clasificación se resuelve por búsqueda del vecino más cercano por similitud coseno contra las secuencias únicas de `train.parquet`, con transferencia de la etiqueta EC más frecuente en el split de entrenamiento cuando una secuencia tiene varias anotaciones.

Los datos utilizados se limitan al split público de entrenamiento (`train.parquet`) y a los pesos públicos de ESM-2; no se emplean etiquetas de validación, datos de test ni fuentes externas, y no hay ajuste fino ni RLHF/DPO. El vocabulario de etiquetas EC procede de ExPASy ENZYME, release 02-Sep-2026 (SIB, CC BY 4.0). El cálculo de embeddings de referencia se realiza en la GPU del evaluador al inicio de la inferencia, en fp16 y con lotes ordenados por longitud, procesando aproximadamente 198.000 secuencias (referencia más consultas). La ruta de reserva usa una featurización TF-IDF de 3-meros con índice precalculado en `weights/kmer_index.npz`.

## Capacidades

- Predicción del número EC de una enzima a partir de su secuencia de aminoácidos, mediante transferencia desde la secuencia de referencia más similar.
- Representación de proteínas mediante embeddings de ESM-2 150M (media de última capa, normalizada L2), reutilizable para otras tareas de similitud de secuencias.
- Recuperación por similitud coseno sobre un índice de referencia construido a partir del split de entrenamiento.
- Modo de reserva sin GPU basado en TF-IDF de 3-meros, que garantiza una salida incluso si falla la ruta principal.
- Gestión de agrupación de entradas únicas por parte del evaluador (`inputs.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre.
- No dispone de capacidades multilingües en el sentido habitual: opera sobre alfabeto de aminoácidos, no sobre lenguaje natural.

## Casos de uso

- Anotación preliminar de genomas y metagenomas: dado un catálogo de secuencias proteicas sin anotar, el sistema asigna un EC probable por similitud con enzimas de referencia, útil como primer filtro antes de la validación experimental o con herramientas como HMMER.
- Construcción de líneas base en retos de clasificación enzimática: sirve como referencia reproducible (ESM-2 congelado más kNN) contra la que comparar modelos supervisados o ajustados.
- Priorización de candidatos en biología sintética: para un conjunto de enzimas candidatas, la transferencia de EC permite agrupar por clase funcional y descartar las que no encajan en la ruta metabólica de interés.
- Enriquecimiento de bases de datos internas: asignación de EC a entradas con anotación incompleta usando el índice de referencia, con la ventaja de que no requiere reentrenamiento para actualizar el conjunto de referencia.
- Evaluación de robustez en entornos restringidos: el mecanismo de reserva a 3-meros permite ejecutar el pipeline en máquinas sin GPU o con límites de tiempo estrictos, lo que facilita pruebas de integración en CI.
- Docencia y prototipado de bioinformática: ejemplo compacto de uso de embeddings de proteínas para recuperación y clasificación, con código de inferencia, entrenamiento del índice y featurización separados en módulos legibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ESM-2 150M en fp16 requiere aproximadamente 0,3 GB para los pesos; con activaciones y lotes de secuencias de hasta 1.022 residuos, el consumo realista se sitúa en torno a 1-2 GB, dependiendo del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son suficientes. El cuello de botella es el número de secuencias a embeber (unas 198.000), no la memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más.
- Opciones de despliegue: el repositorio está pensado para ejecutarse como script (`python /app/predict.py --input INPUT --output OUTPUT`) en un contenedor con una GPU y sin red. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica un límite de seguridad de 35 minutos para la ruta ESM antes de activar la reserva, lo que da una cota superior del presupuesto de cómputo previsto.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| leak-curber-ec-kmer-knn | kNN sobre embeddings ESM-2 congelado, con reserva TF-IDF de 3-meros | ~150 M (ESM-2) | 1.022 residuos | Sin ajuste fino; solo índice de referencia | No disponible (ESM-2 MIT) | Hugging Face, 0 descargas |
| ESM-2 150M (`facebook/esm2_t30_150M_UR50D`) | Transformer de proteínas preentrenado | ~150 M | 1.024 tokens | MLM sobre UniRef | MIT | Hugging Face, ampliamente usado |
| BLASTp / Diamond | Alineamiento local de secuencias | No aplica | Longitud completa | No aplica | Dominio público / open source | Estándar de facto en bioinformática |
| Herramientas de anotación EC supervisadas (p. ej. fine-tuning de ESM-2 o ProtBert con cabeza de clasificación) | Clasificador supervisado sobre embeddings | 150 M - 420 M | 512-1.024 residuos | Ajuste fino con etiquetas EC | Variable | Disponible en la literatura y en Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: no se publican métricas de precisión, recall ni F1 para este artefacto, ni cifras comparables de las alternativas en el contexto de este reto.

## Limitaciones y advertencias

- No es un modelo generativo ni un clasificador entrenado: la calidad depende por completo de la cobertura y la corrección del índice de referencia construido a partir de `train.parquet`.
- El recorte a 1.022 residuos descarta información de secuencias largas, lo que puede degradar la similitud para proteínas multimodulares.
- La transferencia de EC por vecino más cercano asume que la similitud de embedding correlaciona con la función enzimática; en clases EC poco representadas o con convergencia funcional, la etiqueta transferida puede ser incorrecta.
- El fallback a 3-meros es sustancialmente más débil que la ruta ESM y se activa de forma silenciosa ante fallos de GPU o de tiempo, lo que puede producir resultados inconsistentes entre ejecuciones.
- La licencia del repositorio no está declarada; antes de un uso comercial debe aclararse con el autor, aunque los pesos ESM-2 subyacentes son MIT.
- No se documentan sesgos específicos, pero al derivarse de UniRef y del split de entrenamiento, hereda los sesgos de anotación y de composición taxonómica de esas fuentes.
- Riesgo de alucinación en el sentido de asignar un EC con alta confianza aparente a secuencias sin homólogo claro; no se documenta umbral de confianza ni puntuación de similitud mínima.
- El artefacto no declara idiomas, pipeline ni métricas; su uso en producción requeriría validación propia contra un conjunto etiquetado.
- El tamaño del repositorio (0,9 GB) incluye los pesos ESM-2 y los índices; conviene verificar la integridad de los ficheros antes del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Ronyy33/leak-curber-ec-kmer-knn
- ESM-2 150M (modelo base): https://huggingface.co/facebook/esm2_t30_150M_UR50D
- ExPASy ENZYME (vocabulario EC, release 02-Sep-2026, SIB, CC BY 4.0): https://enzyme.expasy.org/
- Leak CURBER (reto de evaluación): no disponible en la información proporcionada
- Paper de ESM-2 (Lin et al., 2022): no disponible en la información proporcionada
