# tahamajs/bert-comp-coopq-quantizer-sst2

## Resumen

`bert-comp-coopq-quantizer-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificacion de sentimiento en GLUE SST-2 y posteriormente procesado con el motor de compresion `coopq_quantizer` de la libreria NeuralOps. Lo publica el usuario tahamajs dentro del proyecto NeuralOps Compressed & LoRA-Healed Model Zoo, un banco de pruebas de tecnicas de compresion fisica de modelos (cuantizacion, descomposicion de bajo rango y "healing" mediante LoRA) evaluadas sobre tareas estandar de GLUE.

El modelo es un BERT-base clasico: transformer encoder de 12 capas, dimension oculta 768 y 109.483.778 parametros totales, con cabecera de clasificacion binaria (positivo/negativo). La particularidad del repositorio no es arquitectonica sino metodologica: documenta una evaluacion Pareto multi-rango (k=256, 128, 64 y 32) del compresor `coopq_quantizer`. En el checkpoint serializado (k=32) el ratio de compresion fisica declarado es 1.00x, es decir, no se reduce el numero de parametros, y la precision en SST-2 se mantiene identica a la del profesor (91,63%).

Su relevancia practica es limitada como modelo de produccion (es un artefacto de investigacion sobre compresion, no un clasificador de proposito general), pero resulta util como referencia reproducible para quien quiera estudiar como se comporta un compresor de cuantizacion sobre BERT en una tarea downstream concreta, y para validar el pipeline de reconstruccion de NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-base estandar, tipicamente 512 tokens) |
| Tipos de cuantizacion | Compresor `coopq_quantizer` (familia quantization); niveles concretos de bits no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado, ~208,9 MB) + `config.json` + `compression_summary.json` + assets de tokenizer |

## Arquitectura y entrenamiento

La base es `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas con 768 dimensiones ocultas y atencion multi-cabeza estandar, afinado previamente para clasificacion binaria en GLUE SST-2 (2 etiquetas). Sobre ese checkpoint, NeuralOps aplica el compresor `coopq_quantizer` (implementado en `neuralops/compression/quantization/coopq_quantizer.py`) en el rango seleccionado k=32. El proceso de compresion se evaluo en cuatro rangos (256, 128, 64, 32) sobre el split de validacion de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090.

El pipeline de NeuralOps incluye un mecanismo de "healing": si la compresion zero-shot degrada la precision mas de un 2,0% con una reduccion superior a 1,10x, se aplica un ajuste LoRA dirigido (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s). En este caso, segun la model card, no fue necesario: en todos los rangos evaluados el ratio fisico es 1.00x y la precision se mantiene en 91,63%, identica al profesor. No se detalla el volumen de datos de entrenamiento adicional ni la composicion del dataset mas alla de GLUE SST-2.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles, entrenada sobre GLUE SST-2.
- Comprension de texto en ingles derivada del preentrenamiento de BERT-base (representaciones contextuales bidireccionales).
- Reconstruccion reproducible del checkpoint comprimido mediante el pipeline de NeuralOps (`compress_model` + carga del state dict).
- Carga directa desde Hugging Face Hub mediante la API `load_surgeried_model` de NeuralOps.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni agentes: es un encoder de clasificacion.
- No tiene capacidades de vision, audio ni modo "thinking".
- Capacidades multilingues: no, solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios en ingles: el modelo devuelve una etiqueta binaria por texto; es adecuado por su tamano contenido (~109M parametros) y su precision de 91,63% en SST-2.
- Moderacion de tono en foros y redes en ingles: clasificacion rapida de mensajes como positivos o negativos para priorizar revision humana.
- Enrutamiento de tickets de soporte: usar el sentimiento como senal auxiliar para dirigir quejas a colas de atencion prioritarias.
- Investigacion en compresion de modelos: punto de referencia reproducible para comparar el compresor `coopq_quantizer` con otras tecnicas (cuantizacion, pruning, destilacion) sobre una tarea fija.
- Validacion de pipelines de despliegue NeuralOps: sirve para probar la reconstruccion del grafo comprimido y la carga de pesos en entornos de CI antes de aplicar la tecnica a modelos mayores.
- Baseline en experimentos de "healing" con LoRA: permite medir si el ajuste LoRA recupera precision cuando la compresion degrada el rendimiento en otros rangos o tareas.
- Extraccion de caracteristicas de texto en ingles: aunque la cabecera es de clasificacion, el encoder subyacente puede emplearse para obtener embeddings de frases en tareas downstream simples.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Modelo / variante | Dataset | Metrica | Valor |
|---|---|---|---|
| bert-comp-coopq-quantizer-sst2 (k=32) | GLUE SST-2 (validation) | Accuracy | 91,63% |
| Profesor (BERT-base SST-2) | GLUE SST-2 (validation) | Accuracy | 91,63% |
| k=256 (zero-shot / healed) | GLUE SST-2 (validation) | Accuracy | 91,63% / 91,63% |
| k=128 (zero-shot / healed) | GLUE SST-2 (validation) | Accuracy | 91,63% / 91,63% |
| k=64 (zero-shot / healed) | GLUE SST-2 (validation) | Accuracy | 91,63% / 91,63% |

En todos los rangos el ratio de compresion fisica es 1.00x y la reduccion de parametros es del 0,0%, por lo que la paridad con el profesor es trivial en terminos de tamano. No se han publicado otros resultados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los ~109M parametros (unos 0,44 GB de pesos) mas activaciones y tokenizer; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB), aunque es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y similares; tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (con reconstruccion previa via NeuralOps), API `load_surgeried_model` de NeuralOps; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato es un `pytorch_model.bin` especifico de NeuralOps).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-coopq-quantizer-sst2 | 109,5M | no disponible | 91,63% | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor) | 109,5M | 512 | 91,63% (segun el autor) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased-finetuned-sst-2 | ~66M | 512 | ~91% (referencia habitual, no verificada aqui) | Apache 2.0 | Hugging Face |
| RoBERTa-base SST-2 | ~125M | 512 | ~94-95% (referencia habitual, no verificada aqui) | MIT | Hugging Face |

La comparativa con DistilBERT y RoBERTa se incluye como referencia de categoria; los valores de esos modelos no proceden de la informacion proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Es un modelo de investigacion sobre compresion, no un clasificador de produccion: la cabecera solo distingue dos clases y esta entrenada exclusivamente en SST-2.
- En el checkpoint publicado (k=32) el ratio de compresion es 1.00x, por lo que no ofrece ninguna ventaja de tamano frente al BERT-base original.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni evaluado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en dominios alejados de resenas de cine (SST-2), como texto tecnico, legal o conversacional.
- Sesgos: hereda los sesgos del corpus de preentrenamiento de BERT-base (libros y Wikipedia en ingles); no se documenta ninguna mitigacion.
- La carga requiere el pipeline de NeuralOps para reconstruir la topologia comprimida; no es un checkpoint directamente compatible con `AutoModelForSequenceClassification.from_pretrained` sin ese paso.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base (Apache 2.0) y las condiciones de NeuralOps en el repositorio del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-coopq-quantizer-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/coopq_quantizer.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
