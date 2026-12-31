# ridloabelian/gte-multilingual-reranker-base-mlx-4bit

## Resumen

`ridloabelian/gte-multilingual-reranker-base-mlx-4bit` es un port a MLX en cuantizacion de 4 bits del cross-encoder `Alibaba-NLP/gte-multilingual-reranker-base`, desarrollado por el usuario de Hugging Face ridloabelian a partir del modelo original de Alibaba-NLP. Se trata de un reranker de pasajes para sistemas RAG y busqueda semantica, convertido para ejecutarse de forma autonoma en Apple Silicon sin dependencia de PyTorch.

El modelo original cuenta con 306 millones de parametros, soporte para mas de 70 idiomas y una ventana de contexto de 8192 tokens con RoPE escalado linealmente. El port mantiene la cabeza clasificadora escalar (768 a 1) en FP16 mientras cuantiza el backbone con `bits=4` y `group_size=32`, reduciendo el tamano en disco de aproximadamente 1167 MB (PyTorch FP32) a 182,52 MB.

Su relevancia practica radica en que permite ejecutar reranking multilingue de calidad casi identica al modelo original en hardware de consumo de Apple, con una latencia de 32,23 ms por lote de pares en un M4 Pro y una correlacion de Pearson de 0,9985 respecto a la referencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (base, derivado de GTE multilingual) |
| Parametros totales | 306 millones (segun model card del port; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (RoPE con escalado lineal) |
| Tipos de cuantizacion | 4 bits (`bits=4`, `group_size=32`) en backbone; cabeza clasificadora en FP16 |
| Idiomas soportados | Mas de 70 idiomas (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es un cross-encoder de arquitectura transformer de tipo base, disenado para puntuar pares consulta-pasaje y producir un logit de relevancia. Incorpora RoPE con escalado lineal para extender el contexto hasta 8192 tokens. La cabeza de clasificacion es un unico escalar (proyeccion de 768 dimensiones a 1) que en este port se mantiene en FP16 para preservar la fidelidad numerica de la puntuacion.

El port no ha sido reentrenado: es una conversion de pesos del modelo `Alibaba-NLP/gte-multilingual-reranker-base` a MLX con cuantizacion de 4 bits. La model card no detalla los datos de entrenamiento del modelo original (numero de tokens, composicion del corpus, uso de RLHF o DPO), por lo que esa informacion no esta disponible en la documentacion proporcionada. La innovacion tecnica del port es la cuantizacion selectiva del backbone con `group_size=32` manteniendo la cabeza en FP16, lo que reduce el peso 6,4 veces con una perdida minima de correlacion (Pearson 0,9985, Spearman 0,9650, MAE de logits 0,073).

## Capacidades

- Reranking de pares consulta-pasaje mediante puntuacion cross-encoder (pipeline `text-ranking`).
- Soporte multilingue en mas de 70 idiomas, lo que permite reranking de documentos y consultas en distintos idiomas sin modelos separados.
- Manejo de contextos largos de hasta 8192 tokens, adecuado para pasajes extensos.
- Ejecucion autonoma en Apple Silicon con MLX, sin necesidad de PyTorch.
- Inferencia en precision mixta: backbone en 4 bits y cabeza clasificadora en FP16.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Reranking en pipelines RAG: tras la recuperacion inicial de candidatos con un modelo de embeddings, este cross-encoder reordena los pasajes por relevancia antes de pasarlos al LLM generador, mejorando la precision del contexto inyectado.
- Busqueda semantica multilingue: en un buscador corporativo con documentos en varios idiomas, el modelo puntua pares consulta-documento sin requerir traduccion previa, gracias a su cobertura de mas de 70 idiomas.
- Asistentes de documentacion tecnica en local: integrado en una aplicacion de escritorio para Mac, permite reranking de fragmentos de manuales o wikis internas sin enviar datos a la nube, aprovechando la ejecucion local en Apple Silicon.
- Filtrado de resultados en sistemas de preguntas y respuestas: dado un conjunto de respuestas candidatas, el modelo asigna un logit de relevancia a cada par pregunta-respuesta para seleccionar la mas adecuada antes de mostrarla.
- Clasificacion de relevancia en moderacion o curacion de contenido: puntuar pares consulta-texto para ordenar o descartar documentos en flujos de revision editorial o legal.
- Prototipado rapido en portatiles Mac: con 182,52 MB de pesos y 32,23 ms de latencia por lote en un M4 Pro, es viable para experimentar con arquitecturas de recuperacion en equipos de desarrollo sin GPU dedicada.
- Evaluacion offline de sistemas de recuperacion: usar el modelo como juez de relevancia para calcular metricas de ranking (NDCG, MRR) sobre conjuntos de prueba multilingues.

## Benchmarks y rendimiento

La model card proporciona una comparativa de paridad empirica y latencia medida en Apple M4 Pro 24 GB con MLX 0.33.0 sobre 12 pares multilingues consulta-pasaje:

| Precision / Runtime | Tamano (MB) | Latencia mediana | Aceleracion vs PT CPU | Pearson | Spearman | MAE de logits | Precision por pares |
|---|---|---|---|---|---|---|---|
| PyTorch FP32 (CPU, referencia) | 1167,4 | 76,47 ms | 1,00x | 1,000000 | 1,000000 | 0,000000 | 6/6 |
| MLX FP16 (paridad) | 583,7 | no disponible | no disponible | 1,000000 | 1,000000 | 0,000798 | 6/6 |
| MLX 4 bits (`group_size=32`, publicado) | 182,52 | 32,23 ms | 2,37x | 0,998491 | 0,965035 | 0,073032 | 6/6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BEIR, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano en disco: aproximadamente 182,52 MB con cuantizacion de 4 bits; 583,7 MB en MLX FP16; 1167,4 MB en PyTorch FP32.
- GPU recomendadas: Apple Silicon (la model card reporta mediciones en M4 Pro 24 GB). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; el modelo es lo suficientemente pequeno para ejecutarse en equipos con 8 GB de memoria unificada o mas.
- Opciones de despliegue: MLX (libreria oficial del port, con el modulo `gte_reranker_mlx.py` incluido en el repo). Existe un port ONNX complementario (`ridloabelian/gte-multilingual-reranker-base-ONNX`) para despliegue multiplataforma. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32,23 ms de latencia mediana por lote de 12 pares en M4 Pro con MLX 4 bits; 76,47 ms en PyTorch FP32 sobre CPU. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ridloabelian/gte-multilingual-reranker-base-mlx-4bit` | 306 M | 8192 | MLX (Apple Silicon) | Apache-2.0 | Hugging Face, 0 descargas |
| `Alibaba-NLP/gte-multilingual-reranker-base` (original) | 306 M | 8192 | PyTorch / Transformers | Apache-2.0 | Hugging Face |
| `ridloabelian/gte-multilingual-reranker-base-ONNX` | 306 M | 8192 | ONNX Selective-INT8 | Apache-2.0 | Hugging Face |
| `ridloabelian/gte-multilingual-base-mlx-4bit` (embeddings) | no disponible | no disponible | MLX | Apache-2.0 | Hugging Face |

El port MLX 4 bits ofrece el mismo rendimiento funcional que el original con una huella 6,4 veces menor y ejecucion nativa en Apple Silicon, a costa de una ligera perdida de correlacion (Spearman 0,965 frente a 1,0). La version ONNX cubre despliegues fuera de Apple Silicon. No se dispone de datos de benchmarks comparativos frente a otros rerankers como BGE-reranker o Cohere Rerank en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar los pesos del modelo original de Alibaba-NLP, los sesgos de ese modelo se trasladan al port.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede puntuar como relevantes pasajes que no responden realmente a la consulta; la precision reportada es 6/6 en un conjunto de solo 12 pares, una muestra muy pequena.
- Limitaciones de contexto o idioma: contexto maximo de 8192 tokens; aunque se declaran mas de 70 idiomas, no se detalla el rendimiento por idioma ni si hay idiomas con calidad degradada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveats para produccion: el repo tiene 0 descargas y 0 likes, y el recuento de parametros no esta verificado; la validacion de paridad se limita a 12 pares y a un unico entorno (M4 Pro, MLX 0.33.0). No hay soporte documentado para servidores de inferencia estandar (vLLM, TGI) ni para GPU NVIDIA. El port depende de la libreria MLX, por lo que no es portable a Linux o Windows sin usar la version ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/gte-multilingual-reranker-base-mlx-4bit
- Modelo base original: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Port ONNX del reranker: https://huggingface.co/ridloabelian/gte-multilingual-reranker-base-ONNX
- Modelo de embeddings MLX 4 bits: https://huggingface.co/ridloabelian/gte-multilingual-base-mlx-4bit
- Modelo de embeddings ONNX: https://huggingface.co/ridloabelian/gte-multilingual-base-ONNX
- Perfil del autor: https://huggingface.co/ridloabelian
