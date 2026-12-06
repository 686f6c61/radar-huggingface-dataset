# tahamajs/bert-comp-enlighten-compressor-sst2

## Resumen

`bert-comp-enlighten-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado en GLUE SST-2 y posteriormente comprimido mediante el motor `ENLightenCompressor` de la librería NeuralOps, desarrollada por tahamajs. El modelo aplica una combinación de descomposición SVD de bajo rango y sparsity estructurada 2:4 sobre los pesos originales, seguida de un proceso de "curación" con LoRA para recuperar parte de la precisión perdida. El resultado es un clasificador de sentimiento binario (positivo/negativo) en inglés con 45,78 millones de parámetros frente a los 109,48 millones del modelo base, lo que supone una reducción del 58,2 % (ratio de compresión físico de 2,39x).

El interés de este checkpoint es fundamentalmente metodológico: forma parte de un zoo de modelos comprimidos que documenta exhaustivamente el compromiso entre ratio de compresión y precisión downstream en varios rangos (`k=256, 128, 64, 32`). El checkpoint publicado corresponde al rango `k=128`, seleccionado como punto de Pareto del barrido. Frente a la línea base del profesor (91,63 % de accuracy en SST-2), el modelo comprimido alcanza un 71,90 % tras la curación LoRA, lo que representa una pérdida de 19,73 puntos porcentuales.

Se trata por tanto de un artefacto de investigación orientado a estudiar técnicas de compresión de modelos, no de un modelo listo para producción. Su relevancia radica en la trazabilidad de las métricas y en la reproducibilidad del pipeline de compresión, no en el rendimiento absoluto del clasificador resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), comprimido con SVD de bajo rango + sparsity 2:4 estructurada + LoRA de recuperación |
| Parametros totales | 45.782.786 (comprimido); 109.483.778 (modelo base original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-Base) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y buffers de compresión) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstrucción de la topología NeuralOps antes de cargar el `state_dict` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros, afinado previamente en la tarea GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese checkpoint se aplica `ENLightenCompressor`, un operador neuronal registrado en NeuralOps que combina descomposición en valores singulares de bajo rango con sparsity estructurada 2:4 alineada con aceleradores fotónicos. El rango de truncamiento seleccionado es `k=128`, lo que reduce el recuento de parámetros a 45.782.786.

Cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos porcentuales con un ratio superior a 1,10x, el pipeline aplica una curación LoRA dirigida con `r=8`, 50 pasos, tasa de aprendizaje `2e-4` y un presupuesto de 45 segundos. En el caso de `k=128`, la compresión zero-shot arroja un 52,41 % de accuracy, que la curación LoRA eleva hasta el 71,90 %. El barrido multi-rango documentado (`k=256, 128, 64, 32`) se evaluó físicamente sobre una NVIDIA GeForce RTX 3090 (24 GB) usando las 872 muestras de validación de SST-2. No se detalla la composición del dataset de entrenamiento más allá de GLUE SST-2, ni si hubo fases adicionales de RLHF o DPO (no aplicables a una tarea de clasificación).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiqueta 0 = negativo, 1 = positivo) sobre texto de hasta 512 tokens.
- Inferencia estándar de `BertForSequenceClassification` una vez reconstruida la topología comprimida y cargado el `state_dict` con `strict=False`.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta razonamiento multi-paso ni modo de pensamiento extendido.
- No dispone de capacidades multimodales (visión, audio) ni de generación de texto libre.
- Capacidad multilingüe limitada al inglés; el vocabulario `bert-base-uncased` no cubre otras lenguas de forma fiable.
- Integración con el ecosistema NeuralOps a través de `neuralops.core.compression_pipeline` y de la API universal del hub de NeuralOps.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica polaridad positiva o negativa en textos cortos en inglés, adecuado para volcados masivos donde el coste por inferencia importa más que la precisión absoluta.
- Moderación de comentarios a escala: con 45,8 millones de parámetros y un ratio de compresión de 2,39x, permite desplegar el clasificador en hardware modesto para filtrar toxicidad o polaridad extrema en flujos de comentarios.
- Enrutamiento de tickets de soporte: clasificar la carga emocional de un mensaje entrante (cliente satisfecho frente a cliente frustrado) para priorizar la cola de atención al cliente antes de la intervención humana.
- Investigación en compresión de modelos: sirve como punto de referencia reproducible para comparar técnicas de SVD, sparsity y curación LoRA frente a la línea base de 91,63 % de accuracy del profesor.
- Docencia y experimentación: el pipeline de reconstrucción documentado en la model card permite reproducir el experimento completo en una RTX 3090 en menos de un minuto de curación LoRA.
- Clasificación de reseñas en pipelines de CI/CD: al ser un modelo pequeño y determinista, puede integrarse como paso de validación de sentimiento en pruebas automatizadas de productos o contenidos.
- Análisis de opinión en redes sociales en inglés: procesamiento por lotes de tuits o publicaciones cortas donde el contexto de 512 tokens es suficiente y el despliegue en CPU es viable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint publicado, `k=128` con LoRA) | 71,90 % |
| GLUE SST-2, validacion, accuracy zero-shot (`k=128`, sin LoRA) | 52,41 % |
| GLUE SST-2, validacion, accuracy del profesor (BERT-Base original) | 91,63 % |
| Delta de paridad frente al profesor | -19,73 % |

Barrido multi-rango documentado por el autor (872 muestras de validación, RTX 3090):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Paridad vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 56,08 % | -35,55 % |
| **128** | **2,39x** | **45.782.786 (-58,2 %)** | **52,41 %** | **71,90 %** | **-19,73 %** |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 50,92 % | -40,71 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 50,11 % | 69,15 % | -22,48 % |

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 (45,8 millones de parámetros, aproximadamente 183 MB de pesos), con margen amplio para lotes grandes.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó sobre NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GTX 1650, RTX 3050 o superiores.
- Cabe en GPU de consumo sin problema; también es viable en CPU para inferencia por lotes.
- Opciones de despliegue: no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama. El despliegue requiere reconstruir la topología con `neuralops.core.compression_pipeline.compress_model` y cargar el `state_dict` con `torch.load` y `strict=False`. Una vez reconstruido, puede exportarse a `torchscript` o `onnx` de forma manual.
- Latencia y throughput: no disponibles en la información proporcionada. La curación LoRA reportada consume 45 segundos en RTX 3090, pero no se ofrecen cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-enlighten-compressor-sst2` (`k=128`) | 45,78 M (comprimido) | 512 | 71,90 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,48 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` afinado en SST-2 | 66 M | 512 | No disponible en esta informacion | Apache 2.0 | Hugging Face |

La comparación con DistilBERT no puede completarse con datos de la información proporcionada; se indica como referencia de tamaño, no de rendimiento. El checkpoint comprimido ocupa un punto intermedio en recuento de parámetros entre DistilBERT y BERT-Base, pero con una accuracy sustancialmente inferior a la del profesor.

## Limitaciones y advertencias

- Pérdida de accuracy severa: 71,90 % frente al 91,63 % del profesor, una caída de 19,73 puntos porcentuales que lo sitúa cerca de un clasificador trivial en un dataset balanceado.
- El barrido multi-rango muestra un comportamiento no monotónico (el rango 256 rinde peor que el 128 tras LoRA), lo que sugiere inestabilidad en el pipeline de curación y cuestiona la reproducibilidad del proceso.
- El checkpoint requiere reconstruir la topología NeuralOps antes de cargar los pesos; no es directamente cargable con `AutoModel.from_pretrained`, lo que añade fricción operativa y riesgo de error en producción.
- Sesgos heredados de `bert-base-uncased` y de GLUE SST-2: el corpus de SST-2 procede de reseñas de películas y tiene una distribución léxica y de dominio muy concreta, lo que limita la generalización a otros dominios.
- Riesgo de alucinación no aplicable (es un clasificador), pero sí de clasificaciones erróneas sistemáticas en dominios fuera de distribución.
- Limitación idiomática: solo inglés; el tokenizador `uncased` no maneja bien texto con acentos, emoticonos o jerga no inglesa.
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0; conviene verificar la compatibilidad en despliegues comerciales.
- No hay resultados de benchmarks verificados de forma independiente; todas las métricas proceden del autor y están marcadas como `verified: false`.
- No se documentan pruebas de robustez ante adversarial examples, texto ruidoso o dominios distintos de SST-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-enlighten-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/enlighten_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
