# sasudo2/cafa5_models

## Resumen

`sasudo2/cafa5_models` es un repositorio de modelos entrenados para la predicción multilabel de funciones de proteínas mediante términos de Gene Ontology (GO), alineado con las directrices del torneo CAFA 5. Lo desarrolla el usuario sasudo2 y agrupa tres paradigmas de modelado complementarios evaluados sobre el mismo conjunto de datos: 142.241 proteínas de entrenamiento y 141.864 de test.

El componente principal es `esm2_ffn`, que combina el backbone congelado `facebook/esm2_t33_650M_UR50D` (33 capas, 1.280 dimensiones ocultas) con una cabeza feed-forward que predice 4.152 términos GO. Se acompaña de dos baselines clásicos: `blast_knn` (alineamiento con DIAMOND y propagación por k-NN con k=50) y `lr3mer` (regresión logística sobre frecuencias normalizadas de 3-meros).

Su relevancia radica en la reproducibilidad y la comparabilidad: todos los modelos comparten vocabulario, secuencias y artefactos verificados con hashes SHA-256, lo que permite evaluar y combinar enfoques de aprendizaje profundo con métodos de homología clásicos dentro del marco de CAFA 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 congelado (33 capas, 1.280 dim. ocultas) + cabeza FFN (Linear 1280→512 → ReLU → Dropout 0.2 → Linear 512→4152); baselines adicionales BLAST+kNN y regresión logística 3-mer |
| Parametros totales | No disponible de forma explícita; el backbone ESM-2 es `esm2_t33_650M_UR50D` (aproximadamente 650M) más la cabeza FFN |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la inferencia usa presupuestos dinámicos de 4.096 tokens por lote |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de secuencias de aminoácidos); no disponible como idiomas naturales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`esm2_ffn/model.safetensors`); el repositorio incluye también FASTA, TSV, JSON y Parquet como artefactos auxiliares |

## Arquitectura y entrenamiento

`esm2_ffn` parte del modelo de lenguaje de proteínas `facebook/esm2_t33_650M_UR50D` congelado, aplica mean pooling sobre los tokens de residuo válidos (excluyendo tokens especiales) y pasa la representación por una cabeza de dos capas lineales con ReLU y dropout de 0,2 hasta un vector de 4.152 salidas, correspondiente al vocabulario de términos GO seleccionado. El checkpoint `model.safetensors` empaqueta el encoder ESM-2 completo junto con la cabeza entrenada, el tokenizador y las configuraciones, de modo que la inferencia es autocontenida y no requiere descargar los pesos originales.

Los tres modelos se entrenaron sobre el mismo conjunto de 142.241 proteínas filtradas y 4.692.553 anotaciones GO experimentales. El vocabulario de etiquetas se construyó con cortes de frecuencia por dominio (BPO ≥ 106, MFO ≥ 70, CCO ≥ 79) y se podaron los términos raíz no informativos (`GO:0003674`, `GO:0005575`, `GO:0008150`). `blast_knn` usa DIAMOND en modo `blastp --fast` contra una base de referencia construida con las proteínas de entrenamiento, selecciona los k=50 vecinos más cercanos con umbral de e-value ≤ 0,001 y pondera por identidad de secuencia (`pident`), filtrando predicciones con confianza mínima de 0,01. `lr3mer` es una regresión logística multilabel sobre frecuencias normalizadas de 3-meros. La inferencia de `esm2_ffn` optimiza memoria mediante ventanas ordenadas por longitud y presupuestos dinámicos de 4.096 tokens.

## Capacidades

- Predicción multilabel de funciones de proteínas sobre 4.152 términos de Gene Ontology en los dominios BPO (proceso biológico), MFO (función molecular) y CCO (componente celular).
- Extracción de representaciones contextuales de secuencias de aminoácidos mediante ESM-2.
- Búsqueda por homología y propagación de anotaciones mediante alineamiento DIAMOND y k-NN ponderado.
- Clasificación lineal sobre características de 3-meros como baseline reproducible.
- Generación de ficheros de envío en formato CAFA 5 (`submission.tsv` con `EntryID`, `term` y `score`) para 141.864 proteínas de test.
- Capacidad de ensamblado (blending) entre los tres modelos sin reejecutar pipelines de inferencia, gracias a los ficheros de envío precalculados.
- No dispone de capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni uso multilingüe: es un modelo específico de bioinformática.

## Casos de uso

- Anotación funcional a gran escala de proteomas: `esm2_ffn` puede procesar lotes de secuencias con presupuestos de 4.096 tokens y generar probabilidades por término GO, adecuado para anotar miles de proteínas sin intervención manual.
- Priorización de genes candidatos en investigación: las puntuaciones sobre 4.152 términos permiten ordenar proteínas no caracterizadas por función probable en dominios concretos (BPO, MFO, CCO).
- Detección de homología con anotación conocida: `blast_knn` ofrece alta precisión para proteínas con homólogos conservados (e-value ≤ 0,001, k=50), útil como primera pasada rápida antes de modelos más costosos.
- Ensamblado de predicciones en entornos de competición CAFA: los `submission.tsv` precalculados permiten combinar los tres paradigmas con pesos ajustados sin reejecutar inferencia.
- Validación de pipelines bioinformáticos: los manifiestos con hashes SHA-256, semilla fija (42) y versiones de paquetes permiten reproducir exactamente los experimentos en entornos de CI.
- Baseline para nuevos modelos de predicción funcional: `lr3mer` y `blast_knn` sirven como referencia cuantitativa frente a la que medir mejoras de modelos más complejos.
- Análisis de enriquecimiento funcional: las probabilidades por término GO pueden agregarse por conjunto de proteínas para estudiar sobrerrepresentación de funciones en un experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia de `esm2_ffn`: no disponible de forma explícita; el backbone ESM-2 de 650M en precisión completa ronda los 2,6 GB de pesos, más activaciones y la cabeza FFN. Con presupuestos de 4.096 tokens por lote el consumo es acotado.
- GPU recomendadas: el manifiesto del autor cita Tesla T4 como hardware de entrenamiento/inferencia, lo que indica que el modelo cabe en GPUs de 16 GB.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 (24 GB) y en GPUs de 16 GB como RTX 4080 o T4; no se especifica el mínimo exacto.
- Opciones de despliegue: inferencia mediante scripts propios del repositorio con PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de proteínas).
- Latencia y throughput: no disponibles; el autor menciona optimizaciones de batching y ventanas ordenadas por longitud para reducir padding y acotar VRAM.
- Almacenamiento: el repositorio ocupa 152,5 GB, por lo que conviene descargar solo los subdirectorios necesarios.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sasudo2/cafa5_models` (esm2_ffn) | ESM-2 650M + cabeza FFN | ~650M + cabeza | No disponible (lotes de 4.096 tokens) | Apache 2.0 | Hugging Face |
| `facebook/esm2_t33_650M_UR50D` | Modelo de lenguaje de proteínas | 650M | No disponible | MIT (según el repositorio original) | Hugging Face |
| `blast_knn` (incluido en el repo) | Alineamiento + k-NN | No aplica | No aplica | Apache 2.0 | Incluido en el mismo repo |
| `lr3mer` (incluido en el repo) | Regresión logística 3-mer | No aplica | No aplica | Apache 2.0 | Incluido en el mismo repo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en predicción de función de proteínas; no es un modelo de propósito general y no debe evaluarse con benchmarks de texto, código o razonamiento.
- Riesgo de alucinación en el sentido de falsos positivos en términos GO poco frecuentes: las probabilidades deben calibrarse y filtrarse con umbrales adecuados al caso de uso.
- El vocabulario se limita a 4.152 términos GO tras aplicar cortes de frecuencia; funciones asociadas a términos raros o raíz quedan fuera del espacio de predicción.
- `blast_knn` depende de la existencia de homólogos en la base de referencia; para proteínas sin homología detectable su rendimiento cae.
- El repositorio ocupa 152,5 GB, lo que puede dificultar su descarga y despliegue en entornos con almacenamiento limitado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento originales (anotaciones GO y secuencias) antes de aplicaciones comerciales.
- No se han publicado métricas de evaluación en la información disponible, por lo que no es posible verificar el rendimiento real frente a alternativas.
- El pipeline de inferencia y los scripts no están documentados en detalle en la información proporcionada; la integración en producción requerirá revisar el código del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sasudo2/cafa5_models
- Backbone ESM-2: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Torneo CAFA 5: no disponible en la información proporcionada
- Gene Ontology: no disponible en la información proporcionada
