# prithivMLmods/DR-Tulu2-4B-GGUF

## Resumen

DR-Tulu2-4B-GGUF es la version cuantizada en formato GGUF del modelo allenai/DR-Tulu2-4B, un agente denso de Deep Research de 4.326 millones de parametros publicado en diciembre de 2026 por el Allen Institute for AI (Ai2) junto con colaboradores academicos, y empaquetado por prithivMLmods. El modelo se post-entrena directamente desde Qwen/Qwen3.5-4B mediante Decoupled PPO (DPPO, una variante de GRPO) sin ajuste supervisado ni destilacion de un profesor, y esta especializado en busqueda iterativa, inspeccion de documentos y razonamiento multi-turno con hasta 150 llamadas a herramientas por rollout.

El modelo base destaca porque alcanza un rendimiento de estado del arte entre agentes Deep Research de pesos abiertos en 9 de los 10 benchmarks evaluados, con una media de 49,3 puntos, lo que supone +18,5 puntos sobre Qwen3.5-4B (30,8) y queda a solo 0,9 puntos de Qwen3.5-397B-A17B. Esta version GGUF anade soporte de Multi-Token Prediction (MTP) para decodificacion especulativa local, con cuantizaciones desde BF16 (8,67 GB) hasta IQ3_XXS (2,02 GB), lo que permite ejecutar el modelo en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) con soporte de Multi-Token Prediction (MTP) en los GGUF |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint original en safetensors BF16, 9,1 GB en dos shards) |

## Arquitectura y entrenamiento

DR-Tulu2-4B es un transformer denso post-entrenado directamente desde Qwen/Qwen3.5-4B mediante Decoupled PPO (DPPO), una variante de GRPO, sin pasar por una fase de ajuste supervisado ni por destilacion de un modelo profesor. El entrenamiento se realiza de forma secuencial sobre entornos de busqueda BM25 simulados localmente: General Web (dr-tulu2-web), Science (dr-tulu2-science) y Finance (dr-tulu2-finance), construidos con el framework DR-Anything. Durante el rollout se permiten hasta 150 llamadas a herramientas y se preservan los bloques de etiquetas think en conversaciones multi-turno.

El modelo opera como un agente que consulta motores de busqueda de forma iterativa e inspecciona documentos completos mediante una herramienta de shell llamada webterminal, sin depender de un sumarizador externo de paginas. La version GGUF de prithivMLmods incorpora MTP (Multi-Token Prediction), que integra cabeceras adicionales de prediccion en los propios pesos para acelerar la inferencia local mediante decodificacion especulativa sin necesidad de un modelo borrador separado. La cuantizacion utiliza matrices de importancia (imatrix) para calibrar las versiones IQ.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo de hasta 128.000 tokens.
- Agente de Deep Research: busqueda iterativa, consulta de motores y lectura de documentos completos.
- Uso de herramientas (tool calling / function calling), incluida la herramienta webterminal tipo shell.
- Razonamiento multi-paso con hasta 150 llamadas a herramientas por rollout.
- Preservacion de bloques de etiquetas think para razonamiento explicito entre turnos.
- Decodificacion especulativa integrada mediante MTP en los ficheros GGUF.
- Capacidades multilingues limitadas al ingles.
- Orientado a dominios especificos: web general, ciencia y finanzas.

## Casos de uso

- Investigacion web automatizada: el modelo puede lanzar consultas iterativas a un motor de busqueda, inspeccionar documentos completos y sintetizar una respuesta final, aprovechando el contexto de 128.000 tokens y hasta 150 llamadas a herramientas por rollout.
- Analisis financiero asistido: entrenado sobre el corpus dr-tulu2-finance, es adecuado para tareas de busqueda y sintesis sobre informacion financiera, como el benchmark FinSearchComp donde obtiene 57,8.
- Revision cientifica y bibliografica: con entrenamiento sobre dr-tulu2-science y 39,0 en FrontierScience-Research, sirve para localizar y contrastar literatura cientifica en flujos de investigacion.
- Asistentes de busqueda para QA complejo: su rendimiento en GAIA (78,7) y DeepSearchQA (57,7) lo hace util en pipelines de preguntas y respuestas que requieren recuperacion y razonamiento encadenado.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ4_XS (2,62 GB) y Q4_K_M (2,82 GB) permiten ejecutar el agente en GPUs de consumo con llama.cpp u Ollama para prototipado de agentes de investigacion.
- Integracion en pipelines de agentes con vLLM o SGLang: el modelo base se distribuye con soporte para Transformers, vLLM, SGLang y Docker Model Runner, lo que facilita servir el agente en produccion con tool calling.
- Aceleracion de inferencia local: las variantes GGUF con MTP permiten decodificacion especulativa sin modelo borrador, reduciendo la latencia en entornos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | DR-Tulu2-4B | Qwen3.5-4B | Qwen3.5-397B-A17B |
|---|---|---|---|
| Media (10 benchmarks) | 49,3 | 30,8 | 50,2 (inferido: 49,3 + 0,9) |
| GAIA | 78,7 | no disponible | no disponible |
| FinSearchComp | 57,8 | no disponible | no disponible |
| DeepSearchQA | 57,7 | no disponible | no disponible |
| BrowseComp-Plus | 53,1 | no disponible | no disponible |
| BrowseComp | 44,6 | no disponible | no disponible |
| FrontierScience-Research | 39,0 | no disponible | no disponible |

Los datos proceden de la model card del modelo base. La media de Qwen3.5-397B-A17B se deriva de la afirmacion de que DR-Tulu2-4B queda a 0,9 puntos de ese modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,3 GB en IQ3_XXS/IQ3_XS, 2,6-2,8 GB en IQ4_XS/IQ4_NL/Q4_K_M, y 8,67 GB en BF16 (mas overhead de contexto KV).
- El checkpoint BF16 original (9,1 GB) cabe en una unica GPU de 24 GB, segun la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones IQ4; RTX 3060/4060 o superiores para Q4_K_M; A100, H100 o RTX 4090 para BF16 y contextos largos.
- Cabe en GPU de consumo en cuantizaciones de 3 y 4 bits (IQ3, IQ4, Q3_K, Q4_K).
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, Transformers, vLLM, SGLang y Docker Model Runner.
- Latencia y throughput: no disponible. Las variantes con MTP estan disenadas para acelerar la inferencia local mediante decodificacion especulativa, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media Deep Research) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B | 4,3B | 128K | 49,3 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-4B | 4B (aproximado) | no disponible | 30,8 | no disponible | Hugging Face |
| Qwen3.5-397B-A17B | 397B totales / 17B activos | no disponible | 50,2 (inferido) | no disponible | Hugging Face |

DR-Tulu2-4B supera ampliamente a su modelo base Qwen3.5-4B en tareas de Deep Research (+18,5 puntos de media) y se acerca al modelo de 397B de la misma familia. No se dispone de datos de otros agentes Deep Research de pesos abiertos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo soporta ingles; no se garantiza rendimiento en castellano u otros idiomas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto; en tareas de investigacion conviene verificar las fuentes recuperadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B del que deriva.
- El modelo esta especializado en Deep Research y uso de herramientas; su rendimiento en tareas generales de generacion de texto no esta documentado.
- Las cuantizaciones de 3 bits (IQ3_XXS, Q3_K_S) sacrifican calidad; la model card recomienda IQ4_XS, IQ4_NL, Q4_K_M, Q4_K_S y Q4_K_XL para uso general.
- El repo ocupa 77,7 GB en total por incluir todas las variantes; descargar solo el fichero necesario.
- No se publican datos de latencia ni throughput, ni resultados de benchmarks especificos de las versiones cuantizadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/DR-Tulu2-4B-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Fichero BF16 GGUF: https://huggingface.co/prithivMLmods/DR-Tulu2-4B-GGUF/blob/main/DR-Tulu2-4B.BF16.gguf
- Repositorio de codigo citado: allenai/dr-tulu2 (no se proporciona URL directa en la informacion disponible)
- Datasets citados: allenai/dr-tulu2-web, allenai/dr-tulu2-science, allenai/dr-tulu2-finance (en Hugging Face)
