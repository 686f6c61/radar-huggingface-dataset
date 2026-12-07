# PlantG3/FunDLM-Medium-1024bp-H3K9me3

## Resumen

FunDLM-Medium-1024bp-H3K9me3 es un adaptador LoRA para clasificación de secuencias de ADN, publicado por el grupo PlantG3. Clasifica ventanas de 1.024 pares de bases (bp) como portadoras o no de un pico de ChIP-seq de la marca de heterocromatina constitutiva H3K9me3 (clase 1) frente a ventanas control (clase 0). Se construye sobre el modelo de lenguaje de ADN fúngico FunDLM-Medium-1024bp, desarrollado por gnikesh y publicado junto con el artículo de FunDLM.

La arquitectura base es Caduceus, un transformer bidireccional híbrido con capas Mamba-2 y compartición de parámetros entre la hebra directa y la reversa complementaria (RCPS). El modelo base tiene 64 capas, dimensión de modelo 768 y 471 millones de parámetros únicos, con una longitud máxima de entrada de 1.024 bp. El adaptador añade pesos LoRA de rango 8 sobre las proyecciones `in_proj` y `out_proj` de los bloques Mamba.

Su relevancia es doble: por un lado, demuestra que los modelos de lenguaje genómicos pueden adaptarse de forma eficiente (LoRA, ~1 GB de repo) a tareas de anotación epigenómica con buenos resultados (AUROC 0,964 en el conjunto de test); por otro, es un ejemplo práctico de reutilización de un modelo fundacional de ADN fúngico para clasificación supervisada con datos de ChIP-seq, un flujo poco común en genómica fúngica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus: transformer bidireccional con capas Mamba-2 (modelo de espacio de estados) y compartición de parámetros entre hebras (RCPS) |
| Parametros totales | 471 M (modelo base, parámetros únicos); el adaptador LoRA añade pesos de rango 8 sobre `in_proj` y `out_proj` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 bp (ventana de entrada fija) |
| Tipos de cuantizacion | no disponible (el checkpoint base se almacena en bfloat16) |
| Idiomas soportados | no aplica (secuencias de ADN; alfabeto ACGT) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA) y `pytorch_model.bin` (modelo base) |
| Tarea | Clasificación de secuencias (2 clases: 0 = non-peak, 1 = pico H3K9me3) |
| Adaptador LoRA | r = 8, alpha = 32, dropout = 0.1 |
| Checkpoint de entrenamiento | `checkpoint-5763` (5.763 pasos de optimización, 128 ventanas por paso) |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El modelo base FunDLM-Medium-1024bp emplea Caduceus, una arquitectura que combina atención bidireccional con capas Mamba-2 (SSM) y aplica compartición de parámetros entre la hebra directa y la reversa complementaria (RCPS). Esto permite que el modelo procese ambas hebras del ADN con los mismos pesos, algo especialmente relevante en genómica porque las señales biológicas son invariantes a la orientación de la hebra. El modelo tiene 64 capas, d_model 768 y 471 M de parámetros únicos, con una ventana máxima de 1.024 bp.

El adaptador se entrenó sobre ventanas de 1.024 bp de los aislados fúngicos Br48, Guy11, O135 y O219. Los intervalos de pico de H3K9me3 se extendieron 100 bp a cada lado y se fragmentaron con un paso de 46 bp; las ventanas control provinieron del complemento mapeable no solapante con los picos. Se eliminaron ventanas con bases no-ACGT o etiquetas conflictivas, se deduplicaron secuencias y se descartaron ventanas de test que compartían secuencia con algún aislado de entrenamiento. O137 se reservó íntegramente para test. El resultado fueron 245.893 ventanas de entrenamiento, 12.942 de validación y 66.686 de test, con fracciones de positivos de 0,439, 0,439 y 0,471 respectivamente.

El entrenamiento LoRA usó AdamW, tres épocas a 128 ventanas por paso (16 por dispositivo × 8 pasos de acumulación de gradiente), learning rate 1e-4 con decaimiento coseno y 100 pasos de warm-up, weight decay 0,01, recorte de gradiente 1,0, bfloat16 y semilla 42. El adaptador se aplicó a las proyecciones `in_proj` y `out_proj` de los bloques Mamba. Un detalle técnico importante: no debe llamarse `merge_and_unload()` sobre el adaptador, porque las ramas directa y reversa complementaria llevan pesos LoRA separados y fusionarlos altera las predicciones.

## Capacidades

- Clasificación binaria de ventanas de ADN de 1.024 bp: predice si una ventana contiene un pico de H3K9me3 (marca de heterocromatina constitutiva) o no.
- Salida probabilística (softmax sobre dos clases), lo que permite umbralizar según el caso de uso y ajustar el compromiso precisión/recall.
- Procesamiento de secuencias de ADN con manejo de ambas hebras mediante la arquitectura RCPS del modelo base.
- Inferencia por lotes mediante el script de predicción del repositorio FunDLM (`examples/05_predict.py`), que acepta CSV con columna `sequence` y devuelve una columna `probability`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de secuencias, no un modelo generativo de propósito general.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Anotación epigenómica a escala genómica: escanear genomas fúngicos completos en ventanas de 1.024 bp para localizar regiones de heterocromatina constitutiva marcadas por H3K9me3, reduciendo la necesidad de ChIP-seq experimental en especies relacionadas. El modelo ya se evaluó en un escaneo genómico completo de O137.
- Priorización de experimentos de ChIP-seq: usar las probabilidades del clasificador para seleccionar regiones candidatas antes de lanzar validaciones experimentales, ahorrando coste de secuenciación y anticuerpos.
- Transferencia entre aislados: al haberse entrenado con cuatro aislados (Br48, Guy11, O135, O219) y validado en un quinto no visto (O137), el adaptador sirve para predecir en nuevas cepas de hongos filamentosos con genomas similares.
- Anotación de elementos repetitivos y regiones silenciadas: H3K9me3 marca heterocromatina, por lo que el clasificador ayuda a delimitar regiones de silenciamiento génico y elementos transponibles en ensamblados fúngicos.
- Filtrado de ventanas en pipelines de genómica comparativa: integrar el clasificador como paso previo para etiquetar ventanas de 1.024 bp en estudios de evolución de la cromatina entre especies.
- Base para nuevos adaptadores: al ser un adaptador LoRA sobre un modelo fundacional abierto, sirve como plantilla para entrenar clasificadores de otras marcas epigenéticas (H3K27me3, H3K4me3, etc.) con el mismo flujo de trabajo.
- Docencia y prototipado en genómica computacional: el repositorio es autocontenido (incluye pesos base, código y tokenizador), lo que facilita reproducir el flujo completo en un curso o prueba de concepto.

## Benchmarks y rendimiento

Evaluación en el conjunto de test retenido: 66.686 ventanas de O137 (fracción de positivos 0,471).

| Metrica | Valor |
|---|---|
| AUROC | 0,964 |
| Average precision (AP) | 0,967 |
| Accuracy (umbral 0,5) | 0,898 |
| Precision (umbral 0,5) | 0,989 |
| Recall (umbral 0,5) | 0,791 |
| F1 (umbral 0,5) | 0,879 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base son 471 M de parámetros en bfloat16, lo que supone aproximadamente 1 GB de pesos; con activaciones y el adaptador, el consumo cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU con soporte CUDA y kernels Mamba compilados; funciona en RTX 3090, RTX 4090, A100, H100 y GPUs consumer de gama media. También puede ejecutarse en CPU convirtiendo el modelo a float32 (`model.float()`), a costa de mayor latencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~2-4 GB de VRAM efectiva para lotes pequeños.
- Opciones de despliegue: PyTorch + Transformers (4.49.0) + PEFT (0.14.0) con `trust_remote_code=True`; requiere los paquetes `mamba_ssm` y `causal_conv1d` compilados. El script `examples/05_predict.py` del repositorio FunDLM permite predicción por lotes desde CSV. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura Mamba-2 con código personalizado no es compatible de forma estándar con esos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo base FunDLM-Medium-1024bp (471 M parámetros, contexto 1.024 bp, licencia del modelo base no indicada en esta ficha) es el punto de partida; este adaptador añade la cabeza de clasificación LoRA. Otras alternativas de la misma categoría (clasificadores de ADN basados en Caduceus o en modelos de lenguaje genómicos como DNABERT-2 o Nucleotide Transformer) no cuentan con resultados comparables publicados en la información disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FunDLM-Medium-1024bp-H3K9me3 | 471 M (base) + LoRA r=8 | 1.024 bp | Clasificación H3K9me3 | MIT | Hugging Face |
| FunDLM-Medium-1024bp (base) | 471 M | 1.024 bp | Modelo fundacional de ADN | no disponible en esta ficha | Hugging Face |
| Otros clasificadores de ADN | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador específico de una única marca epigenética (H3K9me3) en hongos; no es un modelo generativo ni sirve para otras tareas sin reentrenamiento.
- La ventana de entrada es fija de 1.024 bp; secuencias más largas deben fragmentarse y secuencias más cortas se rellenan, lo que puede degradar la predicción en ventanas incompletas.
- Los caracteres no-ACGT se mapean a `[UNK]`, lo que puede introducir ruido en secuencias con ambigüedades o bases modificadas.
- El conjunto de entrenamiento procede de cuatro aislados fúngicos concretos (Br48, Guy11, O135, O219) y el test de un quinto (O137); el rendimiento en especies o linajes alejados no está validado y podría degradarse.
- El umbral 0,5 da una precisión muy alta (0,989) pero un recall moderado (0,791); para aplicaciones que prioricen sensibilidad habrá que ajustar el umbral, con el consiguiente impacto en falsos positivos.
- No debe llamarse `merge_and_unload()` sobre el adaptador: las ramas directa y reversa complementaria tienen pesos LoRA separados y fusionarlos cambia las predicciones.
- Requiere compilar `mamba_ssm` y `causal_conv1d`, lo que puede complicar el despliegue en entornos sin CUDA o con versiones de PyTorch no compatibles.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias restricciones que conviene revisar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la clasificación, especialmente en regiones genómicas atípicas.
- No se documentan sesgos de género, raza u otros sesgos sociales por tratarse de datos genómicos no humanos; los sesgos relevantes son de representación taxonómica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlantG3/FunDLM-Medium-1024bp-H3K9me3
- Modelo base: https://huggingface.co/gnikesh/FunDLM-Medium-1024bp
- Repositorio FunDLM (GitHub): https://github.com/gnikesh/FunDLM
- Script de predicción por lotes: https://github.com/gnikesh/FunDLM/blob/main/examples/05_predict.py
- Guía de instalación de PlantCAD2 (referencia de entorno): https://github.com/plantcad/plantcad/blob/main/docs/local-install.md
