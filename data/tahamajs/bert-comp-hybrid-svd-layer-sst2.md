# tahamajs/bert-comp-hybrid-svd-layer-sst2

## Resumen

`tahamajs/bert-comp-hybrid-svd-layer-sst2` es un checkpoint de BERT-Base comprimido mediante descomposición en valores singulares (SVD) híbrida por capas y posteriormente "curado" con adaptadores LoRA, publicado por el autor tahamajs dentro del proyecto NeuralOps. Parte de `google-bert/bert-base-uncased`, afinado originalmente sobre GLUE SST-2 (clasificación binaria de sentimiento en inglés) y comprimido con el motor `HybridSVDCompressor` a un rango seleccionado k=32, lo que reduce los parámetros de 109,48 M a 35,22 M (un 67,8 % menos, ratio de compresión físico de 3,11x).

El modelo es un artefacto de investigación sobre compresión de modelos más que un clasificador listo para producción: el propio autor documenta una caída de precisión frente al profesor de 22,02 puntos porcentuales en el split de validación de SST-2 (69,61 % frente a 91,63 % del BERT-Base original). Su interés radica en servir como ejemplo reproducible de una metodología de compresión física con recuperación LoRA, evaluada en una rejilla de rangos (k=256, 128, 64, 32) sobre una GPU de consumo.

La arquitectura subyacente es un transformer encoder BERT-Base estándar (12 capas, dimensión oculta 768, 109,48 M de parámetros) en el que las capas Linear/Conv1D se sustituyen por factores de bajo rango; los pesos resultantes se serializan junto con los adaptadores LoRA de curación. El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con capas Linear/Conv1D sustituidas por factores SVD de bajo rango (HybridSVDCompressor) |
| Parametros totales | 35.222.334 (checkpoint comprimido, k=32); modelo base original 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-Base estándar admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de BERT-Base uncased (12 capas, D=768, 109.483.778 parámetros) afinado sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `hybrid_svd_layer` (`HybridSVDCompressor`, familia `svd`) de la librería NeuralOps, que realiza SVD basado en pesos sobre las capas Linear y Conv1D. En el rango de exhibición k=32 el modelo queda con 35.222.334 parámetros, un 67,83 % menos y un ratio de compresión físico de 3,108x. El checkpoint serializado incluye los factores de bajo rango y los adaptadores LoRA de curación ya integrados.

El proceso de curación LoRA se activa cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. En ese caso se aplica LoRA con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se documentan en la información disponible detalles sobre el dataset de preentrenamiento original, el número de tokens ni el uso de RLHF/DPO (heredados del BERT-Base original, no descritos aquí).

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) en inglés sobre textos tipo SST-2.
- Generación de logits de dos clases mediante `BertForSequenceClassification` con `num_labels=2`.
- Ejecución de inferencia estándar con la API de Transformers tras reconstruir la topología comprimida y cargar el state dict.
- Carga simplificada mediante la API `load_surgeried_model` de NeuralOps Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: no, únicamente inglés.
- Uso como referencia reproducible de compresión SVD + curación LoRA, no como clasificador de propósito general.

## Casos de uso

- Investigación sobre compresión de modelos: servir como punto de partida reproducible para comparar la metodología HybridSVD frente a otras técnicas (pruning, quantización, destilación) sobre un mismo profesor BERT-Base y un mismo conjunto de evaluación (SST-2).
- Docencia y divulgación: ilustrar el compromiso entre ratio de compresión y precisión con la tabla multi-rango del autor (k=256, 128, 64, 32), útil en cursos de eficiencia de modelos.
- Prototipado de pipelines de clasificación de sentimiento de bajo coste en entornos con restricciones de memoria, aceptando la pérdida de precisión documentada (69,61 % frente a 91,63 %).
- Validación de infraestructura de compresión: comprobar que la reconstrucción del grafo comprimido y la carga del state dict funcionan en un entorno NeuralOps antes de aplicar la técnica a modelos mayores.
- Benchmarking de herramientas: usar el checkpoint como caso de prueba para medir latencia y huella de memoria de BERT comprimido en GPU de consumo (RTX 3090) frente al modelo denso.
- Análisis de la curación LoRA: estudiar el efecto de los adaptadores r=8 sobre un modelo severamente comprimido, comparando los resultados zero-shot y healed por rango.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Modelo / configuracion | Ratio de compresion | Parametros | Precision SST-2 (validacion) |
|---|---|---|---|
| Profesor BERT-Base (referencia) | 1x | 109.483.778 | 91,63 % |
| k=256 + LoRA | 1,63x | 67.034.882 | 68,58 % |
| k=128 + LoRA | 2,39x | 45.792.002 | 66,97 % |
| k=64 + LoRA | 3,03x | 36.153.858 | 50,92 % |
| k=32 + LoRA (checkpoint publicado) | 3,11x | 35.222.334 | 69,61 % |

Precisión zero-shot del checkpoint publicado (k=32): 50,92 %. Delta frente al profesor: -22,02 puntos. Evaluación sobre 872 muestras del split de validación de GLUE SST-2 en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 35,2 M de parámetros en FP32 el modelo ocupa aproximadamente 141 MB de pesos, más overhead de activaciones y tokenizer. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquiera con al menos 1-2 GB de VRAM libre; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), aunque es sobredimensionada para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier RTX/GTX moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch + Transformers con la librería NeuralOps para reconstruir la topología comprimida (`compress_model` + `load_state_dict`) o la API `load_surgeried_model`. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-hybrid-svd-layer-sst2` (k=32) | 35,2 M | No disponible | 69,61 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | No disponible en esta informacion | Apache 2.0 | Hugging Face |
| `prajjwal1/bert-tiny` (referencia de tamano) | 4,4 M | 512 tokens | No disponible en esta informacion | Apache 2.0 | Hugging Face |

La comparación con DistilBERT y BERT-tiny se ofrece solo como referencia de tamaño y categoría; no se dispone de sus cifras SST-2 en la información proporcionada y no deben interpretarse como equivalentes metodológicos.

## Limitaciones y advertencias

- Pérdida de precisión severa: 69,61 % frente al 91,63 % del profesor (-22,02 puntos), lo que lo aleja de un clasificador de sentimiento utilizable en producción.
- El resultado k=64 (50,92 %) es prácticamente equivalente al azar, lo que sugiere inestabilidad del proceso de curación LoRA a ciertos rangos.
- Las métricas están declaradas por el autor y marcadas como no verificadas (`verified: false`).
- Evaluación limitada a 872 muestras de un único dataset (SST-2); no hay evidencia de generalización a otros dominios o tareas.
- Solo inglés; no soporta otros idiomas.
- Riesgo de alucinación y sesgos: hereda los sesgos de BERT-Base uncased y del corpus de preentrenamiento original, no documentados en esta ficha.
- Requiere la librería NeuralOps para reconstruir la topología comprimida antes de cargar el state dict; no es un checkpoint estándar de Transformers cargable directamente con `from_pretrained`.
- Licencia MIT permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en producción sin validación adicional.
- No se documentan limitaciones de contexto específicas más allá de las del BERT-Base original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-hybrid-svd-layer-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/hybrid_svd_layer.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
