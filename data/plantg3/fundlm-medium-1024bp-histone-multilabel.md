# PlantG3/FunDLM-Medium-1024bp-Histone-Multilabel

## Resumen

FunDLM-Medium-1024bp-Histone-Multilabel es un adaptador LoRA para clasificación multi-etiqueta de secuencias de ADN. Se construye sobre el modelo de lenguaje genómico FunDLM-Medium-1024bp, un transformer bidireccional con backbone de espacio de estados Mamba-2 (arquitectura Caduceus) desarrollado por el autor gnikesh y publicado junto al paper FunDLM. El adaptador, publicado por PlantG3, predice si una ventana de 1.024 pares de bases (bp) contiene picos de ChIP-seq para tres marcas de histonas represivas/activas: H3K27me3, H3K4me3 y H3K9me3.

El problema que resuelve es la anotación funcional de regiones genómicas en hongos: dada una secuencia de ADN, estima de forma independiente la probabilidad de que cada una de las tres marcas epigenéticas esté presente. A diferencia de una clasificación softmax de clase única, emplea tres salidas sigmoideas independientes entrenadas con entropía cruzada binaria, de modo que una misma ventana puede portar varias marcas simultáneamente (por ejemplo, H3K4me3 en genes activos y H3K27me3 en heterocromatina facultativa).

Es relevante porque demuestra el uso de modelos de lenguaje de ADN de tipo state-space (Mamba) con parameter sharing entre hebra directa y reverso-complementaria para tareas de regulación epigenética en genomas fúngicos, un dominio con menos recursos que el humano o el de plantas. El repositorio incluye tanto el adaptador como los pesos base y el código custom necesario para la inferencia, lo que lo hace autocontenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus: transformer bidireccional con backbone Mamba-2 y parameter sharing reverso-complementario |
| Parametros totales | 471M (modelo base, parametros unicos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 bp (pares de bases) |
| Tipos de cuantizacion | no disponible (pesos base en bfloat16; adaptador LoRA en safetensors) |
| Idiomas soportados | no aplica (secuencias de ADN; alfabeto ACGT) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA), pytorch_model.bin (base), codigo custom Python |

## Arquitectura y entrenamiento

El modelo base FunDLM-Medium-1024bp emplea la arquitectura Caduceus, que combina capas Mamba-2 bidireccionales con parameter sharing entre la hebra directa y su reverso-complementario. Consta de 64 capas con dimensión de modelo 768 y 471M parámetros únicos. Esta simetría reverso-complementaria es una innovación clave para genómica: garantiza que la predicción sobre una secuencia y su complementaria inversa sea consistente, algo que los transformers estándar no aseguran de forma nativa.

El adaptador LoRA tiene rango 8, alpha 32 y dropout 0,1, aplicado a las proyecciones `in_proj` y `out_proj` de las capas Mamba. Se entrenó con AdamW durante tres épocas, 128 ventanas por paso (16 por dispositivo con 8 pasos de acumulación de gradiente), learning rate 1e-4 con decaimiento coseno y 300 pasos de warm-up, hasta el checkpoint 12.213. Los datos de entrenamiento agregan ventanas de tres marcas con etiquetado por solapamiento de al menos el 50% con picos o controles; las ventanas con etiqueta indefinida se descartaron y las de H3K4me3 en el aislado O219 se marcaron como no medidas y se excluyeron de la pérdida. El conjunto contiene 521.168 ventanas de entrenamiento, 27.430 de validación y 154.002 de test (aislado O137 retenido por completo). Las fracciones positivas en entrenamiento son 0,298 / 0,205 / 0,229 para H3K27me3 / H3K4me3 / H3K9me3.

## Capacidades

- Clasificación multi-etiqueta de secuencias de ADN de 1.024 bp con tres salidas sigmoideas independientes (H3K27me3, H3K4me3, H3K9me3).
- Predicción de regiones de heterocromatina facultativa (H3K27me3), genes activamente transcritos (H3K4me3) y heterocromatina constitutiva (H3K9me3).
- Manejo de etiquetas no medidas mediante el valor -1 durante el entrenamiento (excluidas de la pérdida).
- Procesamiento por lotes mediante script de predicción del repositorio FunDLM (`examples/05_predict.py`).
- Consistencia reverso-complementaria gracias al parameter sharing del backbone Caduceus.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un clasificador de secuencias puro.
- Capacidades multilingües: no aplica; el tokenizador mapea caracteres no ACGT a `[UNK]`.

## Casos de uso

- Anotación epigenómica de genomas fúngicos recién ensamblados: dado un genoma sin datos de ChIP-seq, el modelo permite predecir regiones con marcas de heterocromatina y genes activos ventana a ventana, orientando experimentos posteriores.
- Priorización de regiones para validación experimental: las probabilidades por marca permiten seleccionar candidatos con alta confianza para ChIP-qPCR o CUT&Tag, reduciendo el coste de validación.
- Estudio de organización de la cromatina en hongos fitopatógenos: comparar los perfiles predichos de H3K27me3 y H3K9me3 entre aislados (Br48, Guy11, O135, O219) para inferir diferencias en heterocromatina.
- Integración en pipelines de anotación genómica: el script `05_predict.py` acepta CSV con columna `sequence` y devuelve probabilidades, lo que facilita su inclusión en flujos de bioinformática existentes.
- Búsqueda de genes con firma epigenética activa: usar la salida de H3K4me3 como proxy de transcripción activa para priorizar genes en estudios de expresión sin RNA-seq disponible.
- Análisis comparativo entre especies o cepas: aplicar el clasificador a ventanas homólogas y comparar las probabilidades por marca para detectar cambios en el paisaje epigenético.
- Docencia y experimentación con modelos de lenguaje de ADN: el repositorio autocontenido (base + adaptador + código) sirve como ejemplo reproducible de fine-tuning LoRA sobre arquitecturas Mamba para genómica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint base está en bfloat16 con 471M parámetros, lo que supone aproximadamente 1 GB para los pesos; con activaciones y overhead de inferencia, se estima un uso de 2-3 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM y soporte para bfloat16 (Ampere o superior: RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y similares. En CPU es posible con `model.float()`, aunque más lento.
- Opciones de despliegue: PyTorch + transformers (4.49.0) + peft (0.14.0); requiere `mamba_ssm` y `causal_conv1d` compilados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El entrenamiento usó lotes de 16 por dispositivo, lo que sugiere que la inferencia por lotes es viable en GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FunDLM-Medium-1024bp-Histone-Multilabel | 471M (base) + LoRA | 1.024 bp | Clasificación multi-etiqueta de 3 marcas de histonas | MIT | Hugging Face |
| FunDLM-Medium-1024bp (base) | 471M | 1.024 bp | Modelo de lenguaje de ADN (representaciones) | no disponible | Hugging Face |
| PlantCAD2 | no disponible | no disponible | Genómica de plantas (referenciado para instalación) | no disponible | GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con datos de hongos (aislados Br48, Guy11, O135, O219); su generalización a otros reinos o especies no está validada.
- Requiere secuencias de exactamente 1.024 bp; caracteres no ACGT se mapean a `[UNK]`, lo que puede degradar predicciones en secuencias con ambigüedades.
- No se debe llamar a `merge_and_unload()` sobre el adaptador: las ramas Mamba directa y reverso-complementaria tienen pesos LoRA separados y fusionarlos altera las predicciones.
- Riesgo de alucinación en sentido biológico: el modelo puede asignar probabilidades altas a marcas en regiones no medidas experimentalmente; las predicciones deben validarse.
- Sesgos potenciales derivados de la composición del conjunto de entrenamiento (cuatro aislados, fracciones positivas concretas) y de la ausencia de H3K4me3 en O219.
- La licencia MIT permite uso comercial, pero no se documentan garantías de idoneidad para aplicaciones clínicas o agronómicas.
- Dependencia de kernels Mamba compilados (`mamba_ssm`, `causal_conv1d`), lo que complica el despliegue en entornos sin CUDA o con versiones incompatibles.
- No hay información sobre calibración de las probabilidades ni sobre umbrales recomendados para decisiones binarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlantG3/FunDLM-Medium-1024bp-Histone-Multilabel
- Modelo base: https://huggingface.co/gnikesh/FunDLM-Medium-1024bp
- Repositorio FunDLM: https://github.com/gnikesh/FunDLM
- Script de predicción: https://github.com/gnikesh/FunDLM/blob/main/examples/05_predict.py
- Instalación de referencia (PlantCAD2): https://github.com/plantcad/plantcad/blob/main/docs/local-install.md
