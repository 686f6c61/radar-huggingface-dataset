# Xylolabs/gemma-4-E4B-it-QC

## Resumen
Xylolabs/gemma-4-E4B-it-QC es una distribucion cuantizada y compilada en binarios de contexto QNN de google/gemma-4-E4B-it lista para ejecutarse en la NPU Qualcomm Hexagon (plataforma QCS6490 DragonWing) mediante ONNX Runtime con el ejecutor QNN. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm, y esta pensado para despliegue local en dispositivos con NPU Hexagon, no en GPU de centro de datos.

El modelo base Gemma 4-E4B-it procede de Google; la version aqui publicada corresponde al commit 4ecc2ba63bca y se distribuye como un decodificador de texto de 42 capas cuantizado en W4A16 con embeddings posicionales/lexicos en INT8 (PLE) y longitud de contexto compilada de 1024 tokens. El repositorio pesa 9,4 GB e incluye los binarios QNN por variante de precision, el script de ejecucion run_gemma4_qc.py, licencia Apache-2.0 y aviso NOTICE.

Su relevancia radica en que ofrece un punto de partida concreto y reproducible para inferencia en NPU Hexagon de gama baja/media: un flujo de descarga y ejecucion en tres comandos, una medicion publicada en HTP v68 (68,40 tokens/s en prefilling pp128, 3,29 tokens/s en decodificacion tg32, 663 MB de RSS y 47,3 °C) y la integracion en ONNX Runtime QNN.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto transformer de 42 capas (modelo base google/gemma-4-E4B-it); compilado como grafos QNN para Qualcomm Hexagon NPU |
| Parametros totales | 4B (denominacion E4B del modelo base); no disponible desglose exacto en parametros |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en la compilacion QNN); longitud de contexto nativa del modelo base no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + PLE en INT8; sin pesos FP16/BF16 publicados en el repo |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh), multilingue |
| Licencia | Apache-2.0 (heredada de google/gemma-4-E4B-it) |
| Formato de pesos | Binarios de contexto QNN (Hexagon) ejecutados con onnxruntime-qnn; tag de la libreria: onnxruntime |
| Tamano del repositorio | 9,4 GB (incluye binarios QNN por variante de precision) |
| Hardware objetivo | Qualcomm Hexagon NPU (probado en QCS6490 DragonWing, HTP v68, modo burst) |
| Tamano de binario | 2,91 GB (AR=1) / 2,26 GB (AR=64) |
| Identificador base | google/gemma-4-E4B-it (commit 4ecc2ba63bca) |

## Arquitectura y entrenamiento
El modelo es una redistribucion cuantizada del modelo base google/gemma-4-E4B-it para el flujo de inferencia ONNX Runtime QNN. El componente central es un decodificador de texto de 42 capas, compilado como grafo QNN de contexto (context binary) para ejecutarse en el acelerador Hexagon HTP v68. La cuantizacion aplicada en el despliegue es W4A16 (pesos en 4 bits, activaciones en 16 bits) con PLE en INT8, con dos variantes de binario segun el batch/AR: 2,91 GB para AR=1 y 2,26 GB para AR=64.

La tarjeta no documenta detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de SFT/RLHF/DPO), por lo que no se dispone de esa informacion en esta ficha. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal en el material proporcionado. El material y el licenciamiento de la base son Apache-2.0, con NOTICE incluido en el repositorio.

## Capacidades
- Generacion de texto autoregresiva en ingles, coreano, chino y escenarios multilingues, segun los idiomas declarados.
- Funcionamiento como modelo de chat/instrucciones (sufijo -it del modelo base).
- Ejecucion de inferencia en dispositivos con NPU Qualcomm Hexagon a traves de onnxruntime-qnn.
- Ejecucion local con script incluido: `python3 gemma-4-e4b-it-qc/run_gemma4_qc.py --prompt "..."`.
- Descarga automatizable con Hugging Face Hub (`hf download`), pensada para entornos de agentes de codigo.
- Soporte de batch/AR variable segun binario (AR=1 o AR=64).
- No se documentan en la tarjeta capacidades de tool calling/funciones, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think); no disponibles.

## Casos de uso
- Asistentes locales en dispositivos de borde con NPU Hexagon: ejecucion de un conversacional monohilo en un QCS6490 usando el binario AR=1 (2,91 GB), con la ventana de contexto acotada a 1024 tokens, util en interfaces de voz simples o asistentes offline.
- Generacion de texto por lotes reducidos en dispositivos empotrados: uso del binario AR=64 (2,26 GB) para tareas de resumen o extraccion de datos por lotes en equipos industriales o IoT, maximizando el aprovechamiento del NPU.
- Aplicaciones multilingues breves en coreano, chino e ingles dentro de terminales o quioscos locales, donde el uso de modelos de 4B reduce los requisitos de memoria frente a ejecutar el modelo completo.
- Prototipado de pipelines ONNX Runtime QNN: el repo sirve como referencia reproducible para validar time to first token y throughput en NPU antes de integrar el modelo base o versiones compiladas propias.
- Automatizacion con agentes de codigo: descarga y ejecucion en tres pasos comprendidos en el "slowstart", adecuado para que un agente de programacion prepare un entorno de demostracion en NPU sin intervencion manual.
- Evaluacion comparativa de hardware Hexagon: empleo del modelo como carga de trabajo de referencia al usarse junto con el repositorio npu-benchmarks para medir HTP v68 frente a otras plataformas.
- Correccion o continuacion de texto corto en ingles/chino/coreano (menos de 1024 tokens) en aplicaciones de teclado o autocompletado local en dispositivos con NPU Qualcomm.

## Benchmarks y rendimiento
Mediciones publicadas en la tarjeta, realizadas en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 2,91 GB / 2,26 GB | 68,40 | 3,29 | 663 MB / 47,3 °C |

No se han publicado en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) para esta version cuantizada ni para el modelo base en la tarjeta facilitada.

## Requisitos de hardware
- NPU objetivo: Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing, modo `burst`). La ejecucion fuera de Qualcomm/NPU no esta documentada.
- Almacenamiento: repositorio de 9,4 GB; binario individual de 2,91 GB (AR=1) o 2,26 GB (AR=64).
- Memoria RSS observada en ejecucion: 663 MB con ctx_len=1024.
- Consumo termico observado: 47,3 °C en la plataforma de prueba; no se detalla el metodo de refrigeracion.
- GPU recomendadas: no aplica; no se documenta ejecucion en CUDA/ROCm y el modelo no esta cuantizado para GPU.
- Cabida en GPU de consumo: no disponible; los artefactos publicados son binarios QNN para NPU Hexagon.
- Opciones de despliegue: ONNX Runtime con ejecutor QNN (`onnxruntime`, `onnxruntime-qnn`), `numpy`, `tokenizers<1`, `huggingface-hub` y el script `run_gemma4_qc.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Rendimiento medido: pp128 68,40 tokens/s y tg32 3,29 tokens/s en HTP v68; latencia por token no reportada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Precision / formato | Hardware | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-QC | 4B (E4B) | 1024 tokens (compilado) | W4A16 + INT8 PLE, binarios QNN | NPU Qualcomm Hexagon (HTP v68) | Apache-2.0 | 68,40 tokens/s (pp128), 3,29 tokens/s (tg32) en QCS6490 |
| google/gemma-4-E4B-it | 4B (E4B) | no disponible en la informacion | no disponible | no disponible | Apache-2.0 (segun esta tarjeta) | no disponible en la informacion |
| Otras cuantizaciones W4A16 de Gemma 4-E4B para GPU/CPU | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos alternativos comparables (mismo tamano o tarea en NPU Hexagon), por lo que la comparativa queda limitada al modelo base y a la ausencia de cifras de terceros.

## Limitaciones y advertencias
- Contexto compilado de 1024 tokens: muy corto para conversaciones largas, documentos o agentes multi-paso con historial extenso; cualquier uso por encima de ese limite no esta soportado por los binarios publicados.
- Dependencia de hardware Qualcomm Hexagon: los artefactos QNN no son portables a GPU, CPU generica ni a accelerators de otros fabricantes sin recompilacion.
- Rendimiento de decodificacion bajo: 3,29 tokens/s (tg32) en QCS6490 supone aproximadamente 0,3 s por token, lo que limita su uso en tiempo real.
- Cuantizacion agresiva (W4A16 + PLE INT8): no se han publicado evaluaciones de degradacion de calidad frente al modelo base; existe riesgo de perdida de precision en tareas de razonamiento, codigo o matematicas.
- Riesgo de alucinacion inherente a un modelo de 4B de generacion de texto; no se documentan filtros o mecanismos de seguridad adicionales en esta tarjeta.
- Idiomas documentados: ingles, coreano y chino (multilingue); no se garantiza un rendimiento fiable en castellano u otros idiomas no listados.
- Licencia Apache-2.0 segun la tarjeta y el NOTICE, heredada de google/gemma-4-E4B-it; conviene verificar las condiciones del modelo base antes de uso comercial, ya que la tarjeta referencia dicha licencia.
- Proyecto comunitario independiente: no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Tamano del repositorio de 9,4 GB frente a binarios de 2,3-2,9 GB: requiere espacio de almacenamiento y descarga mayores de lo que sugiere el binario activo.
- Sin datos publicados de benchmarks academicos: no es posible comparar su calidad con modelos equivalentes a partir de la informacion facilitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (recursos graficos): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referencia relativa en el repositorio del modelo (https://huggingface.co/Xylolabs/gemma-4-E4B-it-QC)
- Fichero LICENSE: https://huggingface.co/Xylolabs/gemma-4-E4B-it-QC (ruta relativa del repo)
- Fichero NOTICE: https://huggingface.co/Xylolabs/gemma-4-E4B-it-QC (ruta relativa del repo)
