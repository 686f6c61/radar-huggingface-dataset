# tahamajs/bert-comp-awq-sst2

## Resumen

`bert-comp-awq-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas y dimension oculta D=768) ajustado a la tarea de clasificacion de sentimiento de GLUE SST-2 y procesado con el compresor AWQ (`AWQCompressor`) de la libreria NeuralOps, del autor tahamajs. El problema que aborda es el de la compresion de modelos de clasificacion de texto con cuantizacion AWQ y, opcionalmente, reparacion mediante LoRA (lo que la model card denomina "LoRA healing").

La relevancia de este repositorio es mas metodologica que de rendimiento: forma parte del "Compressor Zoo" de NeuralOps, un banco de checkpoints comprimidos a distintos rangos (k=256, 128, 64 y 32) evaluados de forma pareja sobre 872 muestras de validacion de SST-2 en una NVIDIA GeForce RTX 3090 de 24 GB. En el rango empaquetado (k=32), la compresion fisica es de 1,00x (0,0 % de parametros eliminados), con un tamano de pesos de 617,0 MB y una precision declarada de 92,09 % en validacion de SST-2, frente al 91,63 % de la linea base del profesor.

El modelo es de un solo idioma (ingles), con licencia MIT, y su uso principal es el de clasificacion binaria de sentimiento (0 = negativo, 1 = positivo) en flujos de inferencia con PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (`google-bert/bert-base-uncased`), 12 capas, D=768 |
| Parametros totales | 109.483.778 (sin reduccion en el checkpoint empaquetado, 1,00x) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (arquitectura base BERT-base) |
| Tipos de cuantizacion | AWQ (compresor `awq`, `AWQCompressor`, con soporte de compressed-tensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizador `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |
| Libreria | neuralops |
| Tarea (pipeline) | text-classification (clasificacion binaria de sentimiento, 2 etiquetas) |
| Rango de compresion empaquetado (k) | 32 |
| LoRA recovery aplicado | False (segun la model card) |
| Tamano del repositorio | 0,6 GB (pesos: 617,0 MB) |
| Dataset de evaluacion | nyu-mll/glue, configuracion sst2, split validation (872 muestras) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con D=768 y 109.483.778 parametros, ajustado para clasificacion de secuencias con dos etiquetas (`BertForSequenceClassification`, `num_labels=2`) sobre GLUE SST-2. Sobre esa base, NeuralOps aplica el compresor AWQ (`AWQCompressor`, familia `quantization`, registrado bajo la clave `awq`), que envuelve una cuantizacion AWQ con soporte de compressed-tensors. El estado serializado incluye los factores de bajo rango, los buffers de cuantizacion y los adaptadores de healing de LoRA cuando procede, "horneados" en el propio `pytorch_model.bin`.

La evaluacion se realiza de forma fisica en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2 para cuatro rangos (k=256, 128, 64 y 32). Segun la metodologia descrita, cuando la compresion zero-shot reduce la precision en mas de 2,0 puntos porcentuales junto con una reduccion superior a 1,10x, NeuralOps aplica un LoRA healing dirigido con r=8, 50 pasos, lr=2e-4 y un presupuesto de 45 segundos. En este checkpoint, el rango k=32 reporta ratio fisico 1,00x, 109.483.778 parametros (reduccion del -0,0 %) y `LoRA Recovery Applied: False`, es decir, no se activo la reparacion LoRA porque no se supero el umbral de perdida de precision. No se proporcionan datos sobre los tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la fase de ajuste a SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre frases y textos cortos.
- Clasificacion de texto general basada en BERT (`pipeline_tag: text-classification`).
- Inferencia en PyTorch con la API estandar de `transformers` (`AutoTokenizer`, `BertForSequenceClassification`).
- Carga directa desde el Hub mediante la API universal de NeuralOps (`neuralops.hub.load_surgeried_model`), que reconstruye la topologia comprimida y el tokenizador.
- Reconstruccion explicita del pipeline de compresion (`neuralops.core.compression_pipeline.compress_model` con `method: "awq"`, `rank: 32`) antes de cargar el state dict.
- No se declaran capacidades de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision, audio, tool calling, function calling ni uso de agentes.
- No dispone de etiquetas think ni de modo de razonamiento explicito.

## Casos de uso

- Analisis de sentimiento de resenas de producto: el modelo clasifica resenas en positivo o negativo con 92,09 % de precision declarada en la validacion de SST-2, adecuado para ejecucion en lotes sobre textos cortos en ingles.
- Monitorizacion de redes sociales y opiniones: procesar menciones o comentarios en ingles y agregar polaridad por ventana temporal; el tamano de 617,0 MB permite desplegarlo en un contenedor pequeno.
- Enrutamiento de tickets de soporte: usar la polaridad detectada como senal auxiliar para priorizar incidencias negativas en una cola de atencion al cliente.
- Filtrado de contenido en pipelines de datos: marcar textos negativos o toxicos en ingles antes de alimentar un corpus de entrenamiento, como etapa previa a modelos generativos.
- Clasificacion de encuestas de satisfaccion: convertir respuestas abiertas cortas en ingles en una etiqueta binaria agregable para cuadros de mando.
- Punto de referencia en experimentos de compresion: al ser parte del Compressor Zoo de NeuralOps, sirve como referencia reproducible de cuantizacion AWQ en k=32 frente a los rangos k=256, 128 y 64 evaluados por el autor.
- Inferencia en entornos con GPU de consumo: al tratarse de un BERT-base de 109 millones de parametros, puede ejecutarse en tarjetas como la RTX 3090 empleada por el autor o en GPU de gama media para cargas de baja latencia.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Verificado |
|---|---|---|---|
| GLUE SST-2 Validation Accuracy | 92,09 % | nyu-mll/glue, config sst2, split validation (872 muestras) | No (declarado por el autor) |
| Teacher Baseline SST-2 Accuracy | 91,63 % | GLUE SST-2 | No disponible como campo verificado |
| Parity Delta vs Teacher | +0,46 % | GLUE SST-2 | Declarado por el autor |
| Zero-Shot Acc (k=32) | 92,09 % | GLUE SST-2 | Declarado por el autor |

Evaluacion multi-rango declarada por el autor en RTX 3090 (24 GB), split de validacion de GLUE SST-2:

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-Shot Acc | Healed Acc | Parity vs Teacher (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 92,09 % | 92,09 % | +0,46 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 92,09 % | 92,09 % | +0,46 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 92,09 % | 92,09 % | +0,46 % |
| 32 (empaquetado) | 1,00x | 109.483.778 (-0,0 %) | 92,09 % | 92,09 % | +0,46 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas fuera de SST-2. Los 92,09 % son datos declarados por el autor (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica de forma explicita; el autor evalua el modelo en una NVIDIA GeForce RTX 3090 de 24 GB. Los pesos ocupan 617,0 MB, por lo que la huella en memoria es del orden de 1 GB con overhead de activaciones y tokenizador.
- GPU recomendadas: RTX 3090 (24 GB, la usada por el autor) para la evaluacion; por tamano, cabe en GPU de consumo como RTX 4090, RTX 3080 o RTX 3060 de 12 GB, aunque el autor no publica medidas en esas tarjetas.
- Cabe en GPU de consumo: si, segun el tamano de pesos (617,0 MB) y los 109 millones de parametros; no hay mediciones oficiales especificas.
- Opciones de despliegue: carga en PyTorch con `transformers` tras reconstruir la topologia con `neuralops.core.compression_pipeline.compress_model` (metodo `awq`, rango 32); carga en una linea con `neuralops.hub.load_surgeried_model`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-awq-sst2` | 109.483.778 (1,00x, sin reduccion) | no disponible | 92,09 % validacion (autor, no verificado) | MIT | Hugging Face, libreria neuralops |
| `google-bert/bert-base-uncased` (teacher de referencia) | 109.483.778 | no disponible | 91,63 % (linea base del autor) | Apache 2.0 (modelo base) | Hugging Face, Transformers |
| Otros rangos del mismo zoo (k=256, 128, 64) | 109.483.778 | no disponible | 92,09 % | MIT | Hugging Face, libreria neuralops |

No se proporcionan comparaciones con otros modelos cuantizados o destilados de clasificacion de sentimiento, por lo que la comparativa se limita al propio modelo base y a los otros rangos del zoo.

## Limitaciones y advertencias

- El checkpoint empaquetado (k=32) no reduce parametros ni memoria respecto al modelo base: ratio fisico 1,00x y 109.483.778 parametros, por lo que la ventaja practica de la compresion AWQ en este rango es nula en terminos de ahorro.
- Los cuatro rangos evaluados (256, 128, 64 y 32) reportan exactamente la misma precision (92,09 %) y el mismo recuento de parametros, lo que sugiere que la cuantizacion no altera el recuento reportado; conviene validar los artefactos antes de confiar en la ganancia declarada.
- La metrica principal esta marcada como `verified: false` por el autor y la evaluacion se ejecuto sobre 872 muestras de validacion, sin datos de test oculto en la informacion disponible.
- El modelo es solo de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- No se han publicado datos de sesgos, tasas de alucinacion, robustez ante dominios fuera de SST-2 ni longitud maxima de contexto en la informacion proporcionada.
- Limitacion operativa: para cargar el estado serializado correctamente hay que reconstruir primero la topologia comprimida (`compress_model` con `awq` y `rank: 32`) y luego aplicar `load_state_dict(..., strict=False)`; un `from_pretrained` directo sobre el repositorio no funciona tal cual.
- El codigo asociado (`neuralops/compression/quantization/awq.py` y `AWQCompressor`) depende de la libreria NeuralOps, por lo que la interoperabilidad con otros frameworks de cuantizacion no esta garantizada.
- Licencia MIT, con `license_link` apuntando al `LICENSE` del repositorio `tahamajs/NeuralOps`; el uso comercial esta permitido por el titular del checkpoint, pero el modelo base `bert-base-uncased` mantiene su propia licencia (Apache 2.0), que hay que respetar conjuntamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-awq-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia en el repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor AWQ: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/awq.py
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
