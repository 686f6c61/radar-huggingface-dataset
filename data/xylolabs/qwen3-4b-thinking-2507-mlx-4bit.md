# Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen3-4B-Thinking-2507 de Alibaba, publicada por Xylolabs para su uso con mlx-lm sobre Apple Silicon. El modelo base pertenece a la familia Qwen3 en su variante "Thinking" de 4.000 millones de parametros, orientada a razonamiento paso a paso con etiquetas think antes de producir la respuesta final.

La pieza diferencial de esta publicacion es la calidad de la cuantizacion: segun la model card, sus pesos de 4 bits (2,318 GB) presentan una divergencia KL media de 0,0612 y una coincidencia Top-1 del 88,6% frente al modelo en BF16, lo que supone aproximadamente un 51% menos de KL media que el archivo de 4 bits de 2,263 GB de otro publicador. El repositorio ocupa 2,3 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia practica es directa: permite ejecutar un modelo de razonamiento de 4B con una ventana de contexto de 32K en equipos Apple con 16 GB de memoria unificada, algo relevante para desarrolladores que trabajan en portatiles Mac sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, variante Thinking), cuantizado a 4 bits para MLX |
| Parametros totales | 4B (modelo base Qwen3-4B-Thinking-2507); recuento no verificado en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (segun la model card, cabe con 32K de contexto en 16 GB de memoria unificada) |
| Tipos de cuantizacion | 4 bits (inferior a 4,5 bits por peso); la familia Xylolabs publica tambien 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3-4B-Thinking-2507, un transformer denso de 4.000 millones de parametros con modo de razonamiento explicito: el modelo genera un bloque de pensamiento delimitado por etiquetas think antes de emitir la respuesta. El proceso de cuantizacion de Xylolabs reduce los pesos a 4 bits (menos de 4,5 bits por peso efectivos) manteniendo el formato nativo de MLX para ejecucion optimizada en el framework de Apple.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card de esta cuantizacion detalla unicamente la evaluacion de fidelidad de la cuantizacion: divergencia KL media y coincidencia Top-1 frente a BF16 sobre WikiText-2, conversacion y prosa reservada, con resultados de 0,0612 y 88,6% respectivamente para el archivo de 4 bits.

## Capacidades

- Generacion de texto conversacional en modo thinking: produce un razonamiento interno (etiquetas think) antes de la respuesta final.
- Razonamiento multi-paso y resolucion de problemas con cadenas de pensamiento.
- Generacion de codigo y matematicas, capacidades heredadas del modelo base Qwen3.
- Ejecucion local en Apple Silicon mediante mlx-lm, sin dependencias de CUDA.
- Compatibilidad con el pipeline text-generation de Hugging Face y con la libreria mlx.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de codigo en portatiles Mac: con 2,318 GB de pesos y 32K de contexto se puede mantener un asistente local que complete funciones, explique errores y razone sobre varios ficheros abiertos en un Mac de 16 GB de memoria unificada, sin enviar codigo a la nube.
- Prototipado de agentes de razonamiento en local: el modo thinking permite encadenar pasos de planificacion en flujos multi-paso antes de actuar, util para validar disenos de agente antes de migrar a modelos mayores.
- Analisis de documentos tecnicos de hasta 32K tokens: contratos, informes o especificaciones que caben en la ventana de contexto y requieren resumen o extraccion con razonamiento previo.
- Tutoria y explicacion de problemas matematicos: el modelo genera el paso a paso del razonamiento antes de la respuesta, lo que facilita usar la traza de pensamiento como material didactico.
- Evaluacion comparativa de cuantizaciones en pipelines de investigacion: este repo sirve como referencia de calidad de 4 bits (KL 0,0612, Top-1 88,6%) frente a BF16, util para medir el impacto de la cuantizacion en tareas propias.
- Aplicaciones de escritorio sin conexion en entornos con requisitos de privacidad: la ejecucion via mlx-lm en local evita el envio de prompts a servicios externos, con huella de disco de 2,3 GB.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K), pero si una evaluacion de fidelidad de la cuantizacion frente a BF16:

| Archivo | Tamano (GB) | Mean KL | Mean Top-1 |
|---|---:|---:|---:|
| Xylolabs 3-bit | 2,061 | 0,0979 | 87,1% |
| **Xylolabs 4-bit** | **2,318** | **0,0612** | **88,6%** |
| Xylolabs 6-bit | 3,269 | 0,0041 | 96,9% |
| Xylolabs 8-bit | 4,274 | 0,0020 | 98,3% |

Segun el autor, la KL media del archivo de 4 bits es aproximadamente un 51% inferior a la de la cuantizacion de 4 bits de 2,263 GB de otro publicador. Las metricas se miden sobre WikiText-2, conversacion y prosa reservada. No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible.

## Requisitos de hardware

- Memoria: 2,318 GB de pesos; la model card indica que cabe con contexto de 32K en 16 GB de memoria unificada.
- GPU: requiere Apple Silicon (M1 o posterior); no esta pensado para GPUs NVIDIA o AMD.
- Equipos de gama de entrada: cabe en Mac con 8 GB de memoria unificada si se reduce el contexto por debajo de 32K, aunque no se da cifra exacta en la informacion disponible.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al ser formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4B (base) | 32K | MLX safetensors, 4 bits (2,318 GB) | Apache 2.0 | Mean KL 0,0612; Top-1 88,6% (fuente: model card) |
| Xylolabs 3-bit (mismo repo familiar) | 4B (base) | No disponible | MLX, 3 bits (2,061 GB) | Apache 2.0 | Mean KL 0,0979; Top-1 87,1% |
| Xylolabs 6-bit y 8-bit | 4B (base) | No disponible | MLX, 6/8 bits (3,269 / 4,274 GB) | Apache 2.0 | Mean KL 0,0041 / 0,0020 |
| Qwen/Qwen3-4B-Thinking-2507 (BF16 original) | 4B | No disponible | Safetensors BF16 | Apache 2.0 | Referencia de fidelidad; no cabe en 16 GB con 32K |
| Cuantizacion 4-bit de otro publicador (2,263 GB) | 4B (base) | No disponible | No disponible | No disponible | KL media ~51% peor segun el autor |

## Limitaciones y advertencias

- Riesgo de alucinacion propio de los modelos generativos de 4B; el modo thinking no elimina errores factuales.
- La evaluacion de la cuantizacion se limita a metrica de fidelidad (KL y Top-1) sobre tres tipos de texto; no hay benchmarks de tarea que confirmen el rendimiento en razonamiento o codigo tras cuantizar.
- Restriccion de plataforma: solo Apple Silicon con mlx-lm; no sirve en GPUs NVIDIA/AMD ni con servidores de inferencia habituales como vLLM.
- Idiomas soportados no documentados en la model card; no hay garantia expresa de cobertura multilingue.
- Licencia Apache 2.0 heredada del modelo base: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen3 original.
- La afirmacion de "51% menos KL" frente a otro publicador proviene del propio autor y no se ha verificado de forma independiente en la informacion disponible.
- Recuento de parametros no verificado en el repo, segun la ficha de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-4bit/
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Benchmarks detallados (BENCHMARKS.md del repo): https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit/blob/main/BENCHMARKS.md
- mlx-lm: https://github.com/ml-explore/mlx-lm
