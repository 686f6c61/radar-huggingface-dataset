# tahamajs/bert-comp-fwsvd-compressor-sst2

## Resumen

bert-comp-fwsvd-compressor-sst2 es un checkpoint comprimido de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado sobre GLUE SST-2 y comprimido fisicamente mediante el motor `FWSVDCompressor` (Fisher-Weighted SVD) de la libreria NeuralOps, desarrollada por el autor tahamajs. El modelo resuelve un problema concreto de ingenieria: reducir el coste de almacenamiento y computo de un clasificador BERT manteniendo la precision en la tarea de analisis de sentimiento binario.

El checkpoint publicado corresponde al rango `k=256`, que reduce los parametros a 100.058.882 (un -8,61 %, ratio de compresion 1,094x) y conserva una exactitud del 90,94 % en la validacion de SST-2 frente al 91,63 % del profesor original, es decir, una perdida de 0,69 puntos. La compresion se aplica sustituyendo capas `nn.Linear` densas por capas `SVDLinear` de bajo rango, con precondicionamiento de las matrices de pesos mediante informacion de Fisher empirica o covarianza de activaciones.

Es relevante ahora porque demuestra un flujo reproducible de compresion fisica con evaluacion Pareto multi-rango (k=256, 128, 64, 32) y una estrategia de "curacion" mediante LoRA de rango 8 cuando la caida de precision supera el 2 %. El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en pipelines existentes de Hugging Face Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, D=768) con capas `SVDLinear` de bajo rango |
| Parametros totales | 100.058.882 (comprimido, k=256); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-Base estandar: 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en `pytorch_model.bin` sin cuantizacion declarada) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango y adaptadores LoRA integrados); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros, afinado previamente sobre GLUE SST-2. Sobre esa base, NeuralOps aplica el compresor `FWSVDCompressor`, que precondiciona cada matriz de pesos antes de la descomposicion SVD: bien usando la informacion de Fisher empirica (F = (1/M) sum g_i g_i^T, producto exterior de gradientes), bien mediante blanqueamiento por covarianza de activaciones (C_X = (1/M) X^T X + lambda * I). Posteriormente sustituye las capas densas por `SVDLinear` de rango truncado k=256.

La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). El pipeline incluye una fase de "healing" con LoRA de rango r=8 (50 pasos, lr=2e-4, presupuesto de 45 segundos) que se activa cuando la compresion zero-shot degrada mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x. En el checkpoint publicado (k=256) no fue necesario aplicar LoRA, ya que la caida zero-shot fue de solo 0,69 puntos.

## Capacidades

- Clasificacion de sentimiento binario (positivo/negativo) en ingles, especializada en el dominio de resenas estilo SST-2.
- Generacion de logits sobre dos clases mediante `BertForSequenceClassification` con `num_labels=2`.
- Integracion con el ecosistema Hugging Face Transformers y con la API universal de NeuralOps (`load_surgeried_model`).
- Reconstruccion programatica de la topologia comprimida mediante `compress_model` y carga del state dict con `strict=False`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles (tokenizer `bert-base-uncased`).

## Casos de uso

- Moderacion de comentarios en plataformas en ingles: el modelo clasifica rapidamente resenas y comentarios de usuarios como positivos o negativos, con un coste de inferencia reducido gracias a la compresion del 8,6 % de parametros.
- Analisis de sentimiento en pipelines de monitorizacion de marca: al ocupar solo 191 MB de pesos, puede desplegarse en multiples instancias sin agotar memoria, procesando lotes de resenas de productos o servicios.
- Filtrado previo en sistemas de atencion al cliente: clasificar el tono de los mensajes entrantes para enrutarlos a colas prioritarias o a agentes especializados, usando un modelo ligero que corre en CPU con latencia aceptable.
- Investigacion en compresion de modelos: sirve como referencia reproducible para comparar tecnicas SVD (FWSVD frente a SVD estandar) y evaluar el equilibrio precision/compresion en tareas GLUE.
- Evaluacion de tecnicas de LoRA healing: el repositorio incluye telemetria (`compression_summary.json`) de cuatro rangos, lo que permite estudiar cuando el healing es necesario y cuanto recupera.
- Prototipado rapido de clasificadores de texto: al cargarse en una sola linea mediante `load_surgeried_model`, es adecuado para pruebas de concepto donde se necesita un clasificador funcional sin entrenamiento adicional.
- Docencia y experimentacion: util para demostrar en cursos de ML como la descomposicion SVD con precondicionamiento de Fisher afecta a la precision downstream en un transformer real.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision con healing | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (checkpoint publicado) | 1,09x | 100.058.882 (-8,6 %) | 90,94 % | 90,94 % | -0,69 % |
| 128 | 1,21x | 90.615.554 (-17,2 %) | 80,50 % | 86,47 % (LoRA) | -5,16 % |
| 64 | 1,27x | 85.893.890 (-21,5 %) | 66,17 % | 80,28 % (LoRA) | -11,35 % |
| 32 | 1,31x | 83.533.058 (-23,7 %) | 56,88 % | 79,13 % (LoRA) | -12,50 % |

Evaluacion sobre GLUE SST-2 validation split (872 muestras) en NVIDIA GeForce RTX 3090 (24 GB).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 100 millones de parametros del checkpoint comprimido (191 MB de pesos en disco).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor valido el modelo en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es sobradamente pequeno para GPUs mucho menores.
- Cabe en cualquier GPU de consumo (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: Hugging Face Transformers con la libreria NeuralOps para reconstruir la topologia comprimida; la serializacion en `pytorch_model.bin` requiere `compress_model` antes de `load_state_dict(strict=False)`. No se declara soporte directo para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| bert-comp-fwsvd-compressor-sst2 (k=256) | 100.058.882 | no disponible | 90,94 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor) | 109.483.778 | 512 tokens (estandar) | 91,63 % | Apache 2.0 | Hugging Face |
| Variante k=128 del mismo zoo | 90.615.554 | no disponible | 86,47 % (con LoRA) | MIT | Hugging Face |
| Variante k=64 del mismo zoo | 85.893.890 | no disponible | 80,28 % (con LoRA) | MIT | Hugging Face |

La comparativa con alternativas externas (DistilBERT, RoBERTa-base, ALBERT) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica sentimiento binario en ingles; no es un modelo generativo ni un asistente conversacional.
- La precision del 90,94 % esta declarada por el autor y no ha sido verificada de forma independiente (`verified: false` en el model-index).
- La carga requiere reconstruir la topologia comprimida con `compress_model` antes de aplicar el state dict; no funciona como un `from_pretrained` estandar de Transformers.
- Las variantes de rango inferior (k=128, 64, 32) solo alcanzan precisiones aceptables tras aplicar LoRA healing, y aun asi quedan entre 5 y 12,5 puntos por debajo del profesor.
- Riesgo de alusionacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez fuera del dominio SST-2; el modelo puede degradarse en textos de otros dominios (redes sociales, dominios tecnicos, jerga).
- Limitacion de contexto: la informacion proporcionada no confirma la longitud maxima; se asume la de BERT-Base (512 tokens), insuficiente para documentos largos.
- Licencia MIT permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` se distribuye bajo Apache 2.0, cuyos terminos deben respetarse en la redistribucion.
- El checkpoint incluye pesos comprimidos con factores de bajo rango; cualquier fine-tuning adicional debe considerar la topologia `SVDLinear`, no capas densas estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-fwsvd-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor FWSVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/fwsvd_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
