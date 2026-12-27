# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit

## Resumen
Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Mistral Ministral-3-14B-Instruct-2512 en BF16, publicada por Xylolabs. Megaproyecto orientado a la familia Apple Silicon: permite ejecutar un modelo de 14.000 millones de parametros en equipos Apple mediante el framework MLX de Apple, reduciendo el peso original en BF16 a 14,35 GB en disco.

El modelo base es un transformer Mistral de la familia Ministral, afinado para instrucciones y conversacion con fecha de corte 2512 (diciembre de 2025). La relevancia de esta variante radica en que ofrece una cuantizacion de 8 bits con precision muy alta frente al BF16 de referencia: un KL medio de 0,013 y una coincidencia top-1 del 95,48 % en WikiText-2 segun los datos publicados por el autor.

El repositorio esta etiquetado con `mlx`, `safetensors` y `quantized`, se distribuye bajo licencia Apache 2.0 y esta pensado para su uso con `mlx-lm`. El autor tambien publica una variante de 4 bits para reducir el consumo de memoria a 7,82 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral, `mistral3` segun las etiquetas del repositorio) |
| Parametros totales | 14.000 millones (derivados del nombre del modelo; sin verificar para esta cuantizacion segun el alcance del recuento de parametros) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afine con grupo g=64, normas, escalas y sesgos en BF16; existe tambien una variante de 4 bits (OBS) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 14,4 GB |
| Libreria | mlx |
| Pipeline | text-generation |
| Modelo base | mistralai/Ministral-3-14B-Instruct-2512-BF16 (relacion: quantized) |

## Arquitectura y entrenamiento
Esta ficha describe una cuantizacion, no un modelo entrenado desde cero. La arquitectura corresponde al modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16, un transformer Mistral de 14.000 millones de parametros afinado para instrucciones (Instruct) con version 2512. No se dispone de informacion detallada en la documentacion proporcionada sobre la composicion del dataset de preentrenamiento, el numero de tokens, ni sobre tecnicas de alineacion como RLHF o DPO para el modelo base.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: cuantizacion afine de 8 bits con grupo de cuantizacion de 64 elementos, manteniendo en BF16 las normas, escalas y sesgos. Segun los datos del autor, el resultado tiene un tamano de 14,35 GB y una divergencia KL media de 0,013054 con coincidencia top-1 del 95,48 % en WikiText-2, y KL de 0,007901 con top-1 del 96,58 % en prose reservada, medido frente a la referencia BF16. El autor tambien publica una variante de 4 bits (OBS) de 7,82 GB con KL de 0,0289 y top-1 del 91,38 %.

## Capacidades
- Generacion de texto conversacional y seguimiento de instrucciones (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Mistral Instruct; no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card incluye un quickstart pensado para agentes de programacion que ejecutan el modelo con `mlx-lm`, pero no detalla capacidades de agente propias del modelo.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso
- Inferencia local en Mac con Apple Silicon: usar el modelo con `mlx-lm` mediante `mlx_lm.generate --model Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit --prompt "Hello"`, aprovechando MLX para ejecutar un modelo de 14B en hardware de Apple.
- Prototipado de asistentes conversacionales en equipos de desarrollo con macOS: la cuantizacion de 8 bits reduce el peso a 14,35 GB y mantiene una alta fidelidad frente al BF16 (KL 0,013 en WikiText-2) sin necesidad de GPU dedicada.
- Automatizacion de tareas de generacion de texto y redaccion asistida en portatiles Apple: el modelo se puede cargar por linea de comandos o desde Python con la libreria `mlx-lm`, lo que simplifica la integracion en scripts locales.
- Evaluacion y comparacion de cuantizaciones: el repositorio incluye metricas KL y top-1 frente a BF16 y una variante de 4 bits, lo que lo hace util para estudiar el compromiso entre tamano (14,35 GB frente a 7,82 GB) y fidelidad.
- Investigacion de despliegue en entornos sin CUDA: al estar formateado para MLX, permite probar modelos Mistral de 14B en flujos de trabajo de Apple que no disponen de GPU NVIDIA.
- Uso como base para agentes de programacion locales: la model card incluye un prompt de ejemplo para que un agente de codigo ejecute el modelo con `mlx-lm`, lo que facilita la integracion en flujos de trabajo agenticos en macOS.

## Benchmarks y rendimiento
El unico rendimiento publicado en la informacion disponible corresponde a metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia, no a benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afine g=64, BF16 en normas/escalas/sesgos) | 14,35 GB | 0,013054 | 95,48 % | 0,007901 | 96,58 % |
| Xylolabs MLX 4-bit (OBS) | 7,82 GB | 0,028964788856888437 | 91,37745098039215 % | 0,023138899488468843 | 92,43137254901961 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada para inferencia: el repositorio ocupa 14,4 GB y el peso cuantizado 14,35 GB; se necesita memoria unificada de Apple Silicon suficiente para cargar esos pesos, ademas del espacio para la clave/valor de atencion y el contexto.
- GPU recomendadas: no aplica GPU dedicada; el modelo es para Apple Silicon Mediante MLX. Una GPU NVIDIA (A100, H100, RTX 4090) no es el objetivo de este formato, aunque podria requerir conversion del formato MLX a otro formato.
- Cabe en consumer GPU: no en el sentido habitual; esta pensado para Mac con Apple Silicon (memoria unificada), no para GPU consumer. No se especifican modelos concretos de Mac en la informacion disponible.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), y el run guide del autor en Model Zoo. No se indican opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit | 14B (nombre) | no disponible | KL 0,013 / top-1 95,48 % (WikiText-2) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit | 14B (nombre) | no disponible | KL 0,0289 / top-1 91,38 % (WikiText-2) | Apache 2.0 | Hugging Face, MLX |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B (nombre) | no disponible | referencia BF16 | Apache 2.0 (segun modelo base) | Hugging Face |

## Limitaciones y advertencias
- El alcance del recuento de parametros no esta verificado; el tamano de 14B se deriva del nombre del modelo y no se debe inferir VRAM a partir de ese dato.
- Las metricas publicadas miden fidelidad de cuantizacion (KL y top-1), no calidad en tareas; no hay datos de MMLU, HumanEval ni similares.
- Riesgo de alucinacion inherito del modelo base Mistral Instruct; no se han publicado evaluaciones especificas para esta cuantizacion.
- Idiomas soportados y longitud de contexto no disponibles; pueden limitar el uso en escenarios multilingues o con contextos largos.
- Formato especifico MLX: no es directamente compatible con vLLM, llama.cpp u otros motores de inferencia habituales; requiere `mlx-lm` y hardware Apple Silicon.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse los archivos LICENSE y NOTICE del repositorio.
- El checkbox de cuantizacion agresiva de 8 bits introduce degradacion medida (KL 0,013 en WikiText-2); la variante de 4 bits degrada mas (KL 0,0289), lo que debe considerarse en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
