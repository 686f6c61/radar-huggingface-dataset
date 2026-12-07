# PlantG3/FunDLM-Medium-1024bp-H3K4me3

## Resumen

FunDLM-Medium-1024bp-H3K4me3 es un adaptador LoRA para clasificación de secuencias de ADN, publicado por PlantG3 junto con el artículo de FunDLM. Se construye sobre el modelo base gnikesh/FunDLM-Medium-1024bp, un modelo de lenguaje de ADN fúngico con arquitectura Caduceus (Mamba-2 bidireccional con compartición de parámetros entre hebra directa y complementaria inversa). La tarea concreta es predecir si una ventana de 1.024 pares de bases contiene un pico de ChIP-seq de la marca epigenética H3K4me3, asociada a genes con transcripción activa.

El modelo resuelve un problema de anotación epigenómica en hongos: dada una secuencia de ADN, estima la probabilidad de que esa región esté marcada por H3K4me3. El adaptador es ligero (LoRA con r=8, alpha=32) y se aplica sobre las proyecciones in_proj y out_proj de las capas Mamba, lo que permite reutilizar el modelo base de 471 millones de parámetros únicos sin reentrenarlo por completo.

Es relevante porque demuestra que los modelos de lenguaje de ADN específicos de hongos, entrenados con arquitecturas de espacio de estados, pueden alcanzar un rendimiento casi perfecto (AUROC 0,996) en tareas de clasificación epigenómica con un coste de adaptación muy bajo. El repositorio es autocontenido, incluye los pesos del modelo base y el código custom necesario para ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus: Mamba-2 bidireccional con compartición de parámetros entre hebra directa y complementaria inversa (RCPS); 64 capas, d_model 768 |
| Parametros totales | 471M parámetros únicos en el modelo base; el adaptador LoRA añade un conjunto reducido de pesos (rango 8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 pb (pares de bases) |
| Tipos de cuantizacion | No disponible (el modelo base se almacena en bfloat16; no se documentan cuantizaciones GGUF o similares) |
| Idiomas soportados | No aplica (secuencias de ADN; no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA en adapter_model.safetensors); pytorch_model.bin para el modelo base; tokenizer.json |
| Tarea | Clasificación de secuencias (softmax sobre 2 clases) |
| Etiquetas | 0 = ventana sin pico, 1 = ventana con pico H3K4me3 |
| Adaptador | LoRA, r = 8, alpha = 32, dropout = 0.1, aplicado a in_proj y out_proj de Mamba |
| Checkpoint de entrenamiento | checkpoint-3621 (3.621 pasos de optimización, 128 ventanas por paso) |

## Arquitectura y entrenamiento

El modelo base FunDLM-Medium-1024bp emplea Caduceus, una arquitectura de espacio de estados basada en Mamba-2 con bidireccionalidad y compartición de parámetros entre la hebra directa y su complementaria inversa (RCPS). Consta de 64 capas con dimensión de modelo 768 y 471 millones de parámetros únicos. Esta arquitectura evita el mecanismo de atención cuadrático de los transformers, lo que permite procesar secuencias de 1.024 pb con un coste computacional lineal. El adaptador LoRA se aplica únicamente a las proyecciones in_proj y out_proj de las capas Mamba, con rango 8, alpha 32 y dropout 0,1.

El entrenamiento del adaptador se realizó sobre ventanas de 1.024 pb de los aislados fúngicos Br48, Guy11 y O135. Los intervalos de picos H3K4me3 se extendieron 100 pb a cada lado y se teselaron con un paso de 182 pb; las ventanas de control provinieron del complemento mapeable no solapante con los picos. Se eliminaron ventanas con bases no ACGT o etiquetas conflictivas, se mantuvo cada secuencia una sola vez y se descartaron ventanas de test que compartían secuencia con un aislado de entrenamiento. El aislado O137 se reservó íntegramente para test. El conjunto resultante fue de 154.594 ventanas de entrenamiento, 8.137 de validación y 54.258 de test, con fracciones positivas de 0,430, 0,433 y 0,445 respectivamente.

Los ajustes de entrenamiento incluyen AdamW, tres épocas a 128 ventanas por paso (16 por dispositivo con 8 pasos de acumulación de gradiente), tasa de aprendizaje 1e-4 con decaimiento coseno y 100 pasos de calentamiento, weight decay 0,01, clipping de gradiente 1,0, bfloat16 y semilla 42. No se documenta el uso de RLHF ni DPO, ya que no es un modelo generativo de lenguaje natural.

## Capacidades

- Clasificación binaria de ventanas de ADN de 1.024 pb: predice si una secuencia contiene un pico de H3K4me3 (clase 1) o no (clase 0).
- Procesamiento de secuencias de ADN con hasta 1.024 pares de bases por ventana.
- Manejo de secuencias con caracteres no ACGT: el tokenizador los mapea a `[UNK]`.
- Inferencia en lote mediante el script `examples/05_predict.py` del repositorio FunDLM, que acepta un CSV con columna `sequence` y devuelve una columna `probability`.
- Ejecución en GPU con bfloat16 y en CPU con conversión a float32.
- No soporta tool calling ni function calling (no es un modelo de lenguaje natural).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües en el sentido de lenguas naturales; su dominio es exclusivamente genómico.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Anotación epigenómica a gran escala en genomas fúngicos: el modelo puede escanear ventanas de 1.024 pb a lo largo de un genoma completo para identificar regiones candidatas a H3K4me3, priorizando experimentos de ChIP-seq en laboratorio. Su AUROC de 0,996 en el aislado retenido O137 lo hace adecuado para generar hipótesis antes de validación experimental.

- Priorización de regiones para experimentos de ChIP-seq: dado un genoma fúngico de interés, se pueden predecir las ventanas con mayor probabilidad de pico y seleccionar únicamente esas regiones para secuenciación, reduciendo costes experimentales.

- Análisis comparativo entre aislados: al aplicar el clasificador a genomas de distintos aislados (por ejemplo, Br48, Guy11, O135, O137), se pueden comparar los patrones predichos de H3K4me3 y relacionarlos con diferencias de expresión génica o fenotipo.

- Filtrado de regiones no informativas en pipelines de epigenómica: el modelo puede actuar como paso previo para descartar ventanas con baja probabilidad de pico antes de análisis más costosos, como alineamiento fino o llamada de picos con herramientas tradicionales.

- Integración en flujos de anotación funcional: las predicciones de H3K4me3 pueden combinarse con anotaciones de genes para identificar promotores y regiones reguladoras activas en hongos, ayudando en la curaduría de genomas.

- Docencia y experimentación en genómica computacional: al ser un adaptador ligero con licencia MIT y repositorio autocontenido, sirve para ilustrar el uso de modelos de lenguaje de ADN y arquitecturas de espacio de estados en cursos o proyectos de investigación.

- Detección de ventanas con posible conflicto de etiquetas: el modelo puede señalar regiones donde la predicción difiere de anotaciones existentes, lo que puede indicar errores de anotación o variabilidad biológica a revisar manualmente.

## Benchmarks y rendimiento

Evaluación en el conjunto de test retenido: 54.258 ventanas del aislado O137 (fracción positiva 0,445).

| Metrica | Valor |
|---|---|
| AUROC | 0,996 |
| Average precision (AP) | 0,995 |
| Accuracy a probabilidad 0,5 | 0,983 |
| Precision a probabilidad 0,5 | 0,982 |
| Recall a probabilidad 0,5 | 0,981 |
| F1 a probabilidad 0,5 | 0,981 |

No se proporcionan resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 471M parámetros únicos. En bfloat16, los pesos ocupan aproximadamente 0,94 GB; con el adaptador LoRA y el overhead de activaciones para secuencias de 1.024 pb, se estima un uso de VRAM de entre 1,5 y 3 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Funciona en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100. El modelo base se almacena en bfloat16, por lo que se recomienda una GPU con soporte de bfloat16 (Ampere o posterior) para máximo rendimiento; en GPUs anteriores se puede usar float16 o float32.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM.
- Opciones de despliegue: el modelo requiere las dependencias `transformers==4.49.0`, `peft==0.14.0`, `datasets==3.3.2`, `mamba_ssm` y `causal_conv1d`. Se puede ejecutar con PyTorch directamente, con el script de predicción del repositorio FunDLM, o integrarse en pipelines de Hugging Face con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura Mamba-2 con código custom no es compatible con estos motores de inferencia estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo de 471M parámetros con arquitectura de espacio de estados lineal, se espera un throughput alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base FunDLM-Medium-1024bp es el único punto de referencia directo, y no se han publicado comparativas con otras arquitecturas de lenguaje de ADN (como DNABERT, Nucleotide Transformer o HyenaDNA) en la información disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FunDLM-Medium-1024bp-H3K4me3 | 471M (base) + LoRA | 1.024 pb | Clasificación H3K4me3 | MIT | Hugging Face |
| FunDLM-Medium-1024bp (base) | 471M | 1.024 pb | Modelo de lenguaje de ADN | No disponible en la información | Hugging Face |
| Otros modelos de ADN | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con datos de hongos (aislados Br48, Guy11 y O135) y su rendimiento en otros organismos no está validado. No se debe asumir que generaliza a plantas, animales o bacterias.
- La marca H3K4me3 se entrenó solo con los tres aislados que tenían datos de ChIP-seq; el aislado O219 no tiene datos de esta marca y no se incluyó en el entrenamiento.
- El adaptador no debe fusionarse con el modelo base mediante `merge_and_unload()`: las ramas directa y complementaria inversa de Mamba llevan pesos LoRA separados, y la fusión altera las predicciones.
- El tokenizador mapea caracteres no ACGT a `[UNK]`, lo que puede degradar las predicciones en secuencias con bases ambiguas o enmascaradas.
- La ventana de entrada debe ser exactamente de 1.024 pb; secuencias más cortas se rellenan y más largas se truncan, lo que puede perder información contextual.
- Riesgo de alucinación en el sentido de falsos positivos: aunque las métricas en test son muy altas, el modelo puede predecir picos en regiones sin la marca, especialmente en contextos genómicos no representados en el entrenamiento.
- Sesgos potenciales derivados de la composición del conjunto de entrenamiento: los genomas fúngicos de los aislados utilizados pueden no representar la diversidad de la especie ni de otros hongos.
- La licencia MIT permite uso comercial, pero el modelo base y el código custom incluido deben revisarse para cumplir con sus propias condiciones.
- El modelo requiere dependencias específicas (`mamba_ssm`, `causal_conv1d`) y versiones concretas de `transformers` y `peft`, lo que puede complicar el despliegue en entornos con restricciones de versiones.
- No se documentan pruebas de robustez frente a secuencias adversariales o distribuciones fuera de dominio.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/PlantG3/FunDLM-Medium-1024bp-H3K4me3
- Modelo base en Hugging Face: https://huggingface.co/gnikesh/FunDLM-Medium-1024bp
- Repositorio FunDLM en GitHub: https://github.com/gnikesh/FunDLM
- Script de predicción por lotes: https://github.com/gnikesh/FunDLM/blob/main/examples/05_predict.py
- Documentación de instalación de PlantCAD2 (referencia para el entorno): https://github.com/plantcad/plantcad/blob/main/docs/local-install.md
