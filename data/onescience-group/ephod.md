# OneScience-Group/EpHod

## Resumen

EpHod es un modelo de predicción del pH óptimo catalítico (`pHopt`) de enzimas a partir de su secuencia de aminoácidos. Lo desarrolla el grupo OneScience y se distribuye bajo licencia MIT. No es un modelo generativo de lenguaje: es un sistema de regresión especializado en bioquímica que combina un codificador proteico preentrenado (ESM-1v, 650 M de parámetros) con dos cabezas de predicción independientes, una red neuronal con atención residual ligera (RLATtr) y una regresión de vectores de soporte (SVR), cuyas salidas se promedian en un ensemble.

El problema que resuelve es relevante en ingeniería de proteínas y biología sintética: determinar experimentalmente el pH óptimo de una enzima es costoso y lento, y disponer de una estimación computacional acelera el cribado de candidatos enzimaáticos para procesos industriales (biocatálisis, detergentes, alimentación, farmacia). EpHod aprovecha representaciones de proteínas de ESM-1v para transferir conocimiento de un corpus masivo de secuencias a la tarea concreta de regresión de pH.

Técnicamente, el modelo se apoya en un transformer proteico (ESM-1v) que genera representaciones de 1280 dimensiones por residuo, sobre las que operan las dos ramas de predicción. La rama RLATtr se preentrenó con aproximadamente 1,9 millones de proteínas etiquetadas con pH ambiental óptimo (`pHenv`) y después se afinó con 9855 enzimas etiquetadas con `pHopt`. El repositorio ocupa 8,2 GB e incluye los pesos necesarios para inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble: codificador ESM-1v (transformer proteico) + red de atención residual ligera (RLATtr) + regresión de vectores de soporte (SVR) |
| Parámetros totales | ESM-1v: aproximadamente 650 M; RLATtr y SVR: no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1022 residuos (las secuencias más largas se truncan) |
| Tipos de cuantización | no disponible (pesos PyTorch en coma flotante; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; la entrada real son secuencias de aminoácidos) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt` para ESM-1v y RLATtr, `.pkl` para el modelo SVR y estadísticas de normalización) |

## Arquitectura y entrenamiento

EpHod es un pipeline de tres etapas. Primero, ESM-1v (`esm1v_t33_650M_UR90S_1.pt`) codifica la secuencia de aminoácidos en representaciones a nivel de residuo de 1280 dimensiones. Sobre esas representaciones actúan dos ramas: RLATtr, una red neuronal con atención residual ligera que predice `pHopt` y puede emitir opcionalmente pesos de atención por residuo y una representación proteica final de 2560 dimensiones; y SVR, que opera sobre representaciones ESM-1v agregadas (pooled) y estandarizadas. La predicción final es la media aritmética de ambas ramas.

El entrenamiento de RLATtr se realizó en dos fases: un preentrenamiento con aproximadamente 1,9 millones de proteínas etiquetadas con pH ambiental óptimo (`pHenv`), seguido de un ajuste fino sobre 9855 enzimas con pH catalítico óptimo (`pHopt`). No se documentan en la información disponible detalles sobre composición exacta del dataset, uso de RLHF/DPO (no aplica a una tarea de regresión) ni innovaciones como decodificación especulativa o atención lineal. La entrada se trunca a 1022 residuos y el punto de entrada de inferencia usa tamaño de lote fijo de 1 para evitar sesgos asociados al pooling.

## Capacidades

- Predicción de regresión del pH óptimo catalítico (`pHopt`) de enzimas a partir de secuencia de aminoácidos.
- Cribado comparativo de candidatos enzimáticos según su pH óptimo predicho.
- Extracción opcional de pesos de atención a nivel de residuo de la rama RLATtr (análisis de interpretabilidad).
- Extracción opcional de una representación proteica de 2560 dimensiones generada por RLATtr.
- Salida desglosada por rama (`RLATtr`, `SVR`, `Ensemble`) para inspección de la variabilidad entre componentes.
- Ejecución en CPU y en aceleradores soportados por PyTorch (GPU o DCU de SCNet), con GPU recomendada para la inferencia de ESM-1v.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso; es un modelo de regresión de dominio específico.

## Casos de uso

- Cribado de enzimas industriales: dada una biblioteca de secuencias candidatas, EpHod predice el pH óptimo de cada una y permite priorizar aquellas compatibles con las condiciones del proceso (por ejemplo, pH alcalino en detergentes), reduciendo el número de ensayos húmedos.
- Ingeniería de proteínas dirigida: al evaluar variantes de una enzima con mutaciones puntuales, el modelo estima si el cambio desplaza el pH óptimo, lo que ayuda a seleccionar mutaciones antes de la validación experimental.
- Anotación funcional de genomas y metagenomas: para enzimas putativas sin caracterizar, la predicción de `pHopt` aporta una pista funcional sobre el nicho ambiental del organismo de origen.
- Análisis de atención para interpretabilidad: activando `--save_attention_weights 1`, se obtienen pesos por residuo que permiten inspeccionar qué regiones de la secuencia influyen en la predicción, útil en estudios de mecanismo catalítico.
- Generación de features para modelos posteriores: con `--save_embeddings 1`, la representación de 2560 dimensiones puede alimentar clasificadores o regresores aguas abajo (por ejemplo, predicción de estabilidad térmica o de especificidad de sustrato).
- Priorización en pipelines de bioprospección: integrado como paso computacional previo al clonaje y expresión, filtra candidatos con pH óptimo incompatible con el tampón o el reactor previsto.
- Docencia y prototipado en bioinformática: al ejecutarse en CPU (aunque más lento) y distribuirse con licencia MIT, sirve para demostrar pipelines de aprendizaje profundo aplicado a proteínas sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica; el consumo depende de la longitud de secuencia. La model card indica que, si la memoria del dispositivo es insuficiente, se reduzca la longitud de entrada o se procesen las secuencias individualmente.
- ESM-1v contiene aproximadamente 650 M de parámetros, lo que domina el coste de inferencia; RLATtr y SVR añaden una carga comparativamente menor.
- GPU recomendada: cualquier acelerador soportado por PyTorch; se recomienda GPU o DCU de SCNet para la inferencia de ESM-1v. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación disponible.
- CPU: soportada, pero significativamente más lenta.
- Despliegue: script propio `scripts/inference.py` sobre el paquete `onescience[bio-gpu]` o `onescience[bio-dcu]`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles. El punto de entrada usa lote fijo de 1, lo que limita el throughput y evita sesgos de pooling.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EpHod | Ensemble ESM-1v + RLATtr + SVR | ESM-1v ~650 M | 1022 residuos | Regresión de pH óptimo enzimático | MIT | Hugging Face (OneScience-Group/EpHod) |
| ESM-1v (base) | Transformer proteico | ~650 M | 1022 residuos | Representaciones y mutaciones de proteínas | MIT | fair-esm |
| Otros predictores de pH enzimático | no disponible | no disponible | no disponible | Regresión de pH óptimo | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a alternativas específicas de predicción de pH óptimo; la comparación se limita a la naturaleza arquitectónica.

## Limitaciones y advertencias

- Entrada truncada a 1022 residuos: las enzimas más largas pierden información de la cola de la secuencia, lo que puede sesgar la predicción.
- Lote fijo de 1 en el punto de entrada de inferencia: evita sesgos de pooling pero impide procesar lotes grandes, con impacto en el throughput.
- Modelo de regresión de dominio específico: no genera texto ni admite instrucciones; cualquier uso fuera de la predicción de pH o extracción de representaciones carece de sentido.
- Riesgo de extrapolación: al ser un modelo entrenado con 9855 enzimas etiquetadas con `pHopt`, su fiabilidad fuera de la distribución de familias proteicas representadas en el entrenamiento no está garantizada.
- Sesgos del corpus de entrenamiento: la composición del dataset (organismos, familias enzimáticas, rangos de pH) puede introducir sesgos sistemáticos no documentados en la información disponible.
- Idiomas: la etiqueta de idioma es `en`, pero la entrada real son secuencias de aminoácidos; no hay capacidades multilingües en el sentido de NLP.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las licencias de los pesos de ESM-1v descargados desde el repositorio de fair-esm y de los datos de entrenamiento publicados en Zenodo.
- Requiere descargar y colocar manualmente tres artefactos (pesos ESM-1v, pesos RLATtr y modelo SVR con estadísticas de normalización); una configuración incorrecta de rutas provoca fallos de inferencia.
- No se documentan métricas de calibración ni intervalos de confianza; la predicción puntual debe tratarse como estimación orientativa, no como valor experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/EpHod
- Artículo: Machine learning prediction of enzyme optimum pH: https://doi.org/10.1038/s42256-025-01026-6
- Pesos RLATtr y datos de entrenamiento (Zenodo): https://doi.org/10.5281/zenodo.14252615
- Checkpoint ESM-1v: https://dl.fbaipublicfiles.com/fair-esm/models/esm1v_t33_650M_UR90S_1.pt
- Entorno OneCode para AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
