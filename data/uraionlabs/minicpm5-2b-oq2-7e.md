# UraionLabs/MiniCPM5-2B-oQ2.7e

## Resumen

MiniCPM5-2B-oQ2.7e es una cuantizacion mixta en precision reducida del modelo OpenBMB/MiniCPM5-2B, publicada por Uraion Labs en formato MLX para inferencia local en Macs con Apple Silicon. El modelo base es un transformer de tipo LlamaForCausalLM de 2.516.756.480 parametros totales (1.981.982.720 sin embeddings), 42 capas y atencion con Grouped-Query Attention de 16 cabezas de consulta y 2 de clave/valor, con una ventana de contexto nativa de 131.072 tokens. Esta variante reduce el peso en disco a 0,98 GB (1.005,44 MB) mediante una asignacion de precision guiada por una matriz de importancia.

El problema que resuelve es el despliegue de un modelo de 2B con contexto largo en hardware de consumo Apple: la cuantizacion base de 2 bits se compensa elevando selectivamente 23 capas a 5 bits y 8 capas a 6 bits, y manteniendo la proyeccion de salida (lm_head) a 8 bits, lo que da una media efectiva de aproximadamente 3,1 bits por peso. El resultado es un checkpoint sub-1 GB compatible con oMLX y mlx-lm, pensado para inferencia en dispositivo y en el borde.

Es relevante ahora porque combina tres factores poco frecuentes en la franja de 2B: contexto de 131k tokens, capacidades declaradas de tool calling y flujos agenticos, y un empaquetado que cabe en memoria unificada de cualquier Mac moderno. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, y el modelo hereda el curriculo de datos UltraData de OpenBMB, orientado a codigo, matematicas y datos de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (`llama`), transformer con GQA |
| Parametros totales | 2.516.756.480 (~2,52B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | oQ2.7e: mixta 2/5/6/8 bits (23 capas a 5 bits, 8 capas a 6 bits, lm_head a 8 bits), grupo de 64, modo affine |
| Idiomas soportados | ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (BF16 en tensores no cuantizados: LayerNorm, escalas y sesgos de embedding) |

Datos adicionales: 42 capas, atencion con 16 cabezas de consulta y 2 de clave/valor con dimension de cabeza 128, tamano del repositorio de 1,1 GB, tamano del archivo de pesos de 0,98 GB, calibracion con el dataset `oqe_code_multilingual` (294 muestras), runtime objetivo macOS sobre Apple Silicon mediante `omlx` o `mlx-lm`.

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer estandar de tipo LLaMA con atencion GQA, sin innovaciones estructurales exoticas: 42 capas, 16 cabezas de consulta y 2 de clave/valor, lo que reduce el coste de KV cache en contextos largos. Esta eleccion de arquitectura convencional es deliberada, ya que permite ejecutar el modelo en runtimes estandar sin kernels personalizados. La ventana de 131.072 tokens es nativa, no extendida por interpolacion posterior, segun la model card.

El entrenamiento del modelo base corre a cargo de OpenBMB y utiliza su curriculo UltraData, que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT y RL de agente indica un ajuste posterior orientado a function calling y razonamiento multi-paso, aunque la model card no detalla el numero de tokens de entrenamiento ni la composicion exacta por etapa. La cuantizacion de Uraion Labs aplica una matriz de importancia para decidir que capas reciben mas bits, priorizando la proyeccion de salida a 8 bits y dejando el grueso del cuerpo en 2 bits con refuerzos puntuales.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte declarado de conversaciones multi-turno.
- Razonamiento y resolucion de problemas, con enfasis en matematicas segun los datasets de entrenamiento (UltraData-Math).
- Generacion y asistencia de codigo, incluyendo razonamiento sobre repositorios completos gracias al contexto de 131k tokens (UltraData-Code).
- Tool calling y function calling, con generacion de salida estructurada para integracion en pipelines.
- Flujos agenticos y razonamiento multi-paso, respaldados por los datasets UltraData-SFT-Agent-2609 y UltraData-RL-2609.
- Procesamiento de documentos largos y sintesis de informacion dentro de la ventana de 131.072 tokens.
- Capacidades multilingues limitadas a ingles y chino; no se declara soporte de otros idiomas.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede analizar un repositorio mediano completo dentro de su ventana de 131k tokens y responder sobre dependencias cruzadas entre archivos, sin enviar codigo a servicios externos.
- Automatizacion de atencion al cliente en ingles o chino: gestiona hilos de conversacion largos con contexto persistente y puede invocar herramientas de consulta de pedidos mediante function calling.
- Agente de escritorio para tareas multi-paso: con tool calling y un footprint de 0,98 GB, se integra en aplicaciones macOS que necesitan razonar sobre archivos locales y ejecutar acciones encadenadas.
- Procesamiento de documentos largos en el dispositivo: resumen y extraccion de datos de contratos o informes de decenas de miles de tokens en equipos con memoria unificada limitada.
- Generacion de codigo en pipelines de CI/CD: el modelo puede actuar como revisor automatizado de diffs o generador de tests, con la ventaja de que el checkpoint cabe en runners con Apple Silicon.
- Prototipado de agentes con presupuesto de memoria ajustado: util para validar arquitecturas agenticas en un MacBook antes de escalar a modelos mayores, gracias a su compatibilidad con mlx-lm.
- Asistencia matematica y educativa en chino e ingles: resolucion paso a paso de problemas, con la ventaja de ejecucion completamente offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita una media de 53,9 en el conjunto de evaluacion propio de OpenBMB para el modelo base, pero no desglosa resultados por tarea ni ofrece comparaciones numericas con modelos de la misma categoria.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: el checkpoint ocupa 0,98 GB; con overhead de runtime y KV cache para contexto largo, se recomienda un minimo de 4 GB de memoria unificada, y 8-16 GB para aprovechar la ventana de 131k tokens.
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3, M4 y posteriores). No es compatible con CUDA ni con GPUs de NVIDIA o AMD.
- Cabe en cualquier Mac con Apple Silicon; los modelos con 8 GB de memoria unificada pueden ejecutarlo con contexto moderado, y los de 16 GB o mas permiten contextos extensos.
- Opciones de despliegue: oMLX y mlx-lm son los runtimes soportados. No hay versiones GGUF ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-oQ2.7e | ~2,52B | 131.072 | MLX safetensors | Apache-2.0 | Hugging Face, solo Apple Silicon |
| MiniCPM5-2B (base) | ~2,52B | 131.072 | safetensors | Apache-2.0 | Hugging Face, multiplataforma |
| MiniCPM5-2B-oQ5e | ~2,52B | 131.072 | MLX safetensors | Apache-2.0 | Hugging Face, 1,67 GB |
| MiniCPM5-2B-oQ8e | ~2,52B | 131.072 | MLX safetensors | Apache-2.0 | Hugging Face, 2,49 GB |

La comparativa mas directa es con las otras variantes de cuantizacion de la misma familia: oQ2.7e ofrece el menor footprint con lm_head a 8 bits, a costa de una precision base de 2 bits en el cuerpo; oQ5e y oQ8e sacrifican tamano por fidelidad. Frente al modelo base sin cuantizar, esta variante reduce el peso aproximadamente a la mitad o menos, pero queda restringida al ecosistema MLX. No se dispone de datos de benchmarks para comparar la perdida de calidad entre variantes.

## Limitaciones y advertencias

- La cuantizacion base de 2 bits puede degradar tareas sensibles a la precision numerica, como matematicas complejas o generacion de codigo con sintaxis estricta; el refuerzo selectivo a 5, 6 y 8 bits mitiga pero no elimina este riesgo.
- Riesgo de alucinacion inherente a modelos de 2B: la capacidad de razonamiento y el conocimiento factual son limitados en comparacion con modelos de mayor tamano.
- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Dependencia exclusiva del ecosistema MLX y de hardware Apple Silicon: no es desplegable en servidores con GPU NVIDIA ni en entornos Linux con CUDA.
- La ventana de 131k tokens es nativa, pero el uso efectivo de contextos muy largos depende de la memoria disponible y puede degradar la calidad en los extremos de la ventana.
- La licencia Apache-2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre la fidelidad respecto al modelo base.
- No se han publicado evaluaciones de la perdida de calidad de esta cuantizacion concreta frente al modelo original; conviene validar en el caso de uso propio antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.7e
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante oQ8e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ8e
- Variante oQ6e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ6e
- Variante oQ5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ5e
- Variante oQ4e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ4e
- Variante oQ3.5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3.5e
- Variante oQ3e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3e
- Variante oQ2e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2e
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm
- Sitio de Uraion Labs: https://www.uraionlabs.com
- Paper referenciado: https://arxiv.org/abs/2506.07900
- Paper referenciado: https://arxiv.org/abs/2602.09003
