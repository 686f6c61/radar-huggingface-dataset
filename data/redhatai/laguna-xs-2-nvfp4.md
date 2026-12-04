# RedHatAI/Laguna-XS.2-NVFP4

## Resumen

Laguna XS.2-NVFP4 es la variante cuantizada a NVFP4 (FP4 de NVIDIA con escalas FP8) del modelo Laguna XS.2, desarrollado por Poolside. Se trata de un modelo de mezcla de expertos (MoE) de 33.442 millones de parametros totales con solo 3.000 millones activados por token, disenado especificamente para tareas de codigo agentico y trabajo de largo horizonte en maquina local. Esta version NVFP4 ha sido empaquetada por RedHatAI para su uso con vLLM, incorporando ademas una cache KV cuantizada a FP8 que reduce el consumo de memoria por token.

El modelo emplea una arquitectura transformer con 40 capas, de las cuales 30 usan Sliding Window Attention (ventana de 512 tokens) con gating por cabeza, mientras que las 10 restantes emplean atencion global. Esta disposicion hibrida 3:1 reduce drasticamente los requisitos de cache KV y acelera la inferencia sin sacrificar acceso a contexto largo, ya que la ventana de contexto alcanza los 131.072 tokens. El modelo incluye soporte nativo de razonamiento con pensamiento intercalado entre llamadas a herramientas.

La relevancia de esta ficha radica en que combina un rendimiento competitivo en benchmarks de ingenieria de software (68,2% en SWE-bench Verified) con un tamano que permite ejecucion en hardware de consumo, como un Mac con 36 GB de RAM, bajo licencia Apache 2.0. La cuantizacion NVFP4 reduce el peso del repositorio a 21,5 GB, facilitando su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Sliding Window Attention + atencion global) |
| Parametros totales | 33.442.617.168 (33B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (pesos) con cache KV en FP8; variantes BF16, FP8 e INT4 disponibles del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

Laguna XS.2 es un modelo MoE de 40 capas con 256 expertos y 1 experto compartido. La innovacion arquitectonica principal es la combinacion de capas de atencion global (10 capas) con capas de Sliding Window Attention (30 capas) en proporcion 3:1, usando gating sigmoide con escalas rotatorias por capa. La ventana deslizante es de 512 tokens. Esta disposicion reduce el coste de la cache KV y acelera la inferencia en contextos largos, manteniendo la capacidad de atencion global en una fraccion de las capas.

El entrenamiento consta de tres fases: pre-entrenamiento, post-entrenamiento y etapas de aprendizaje por refuerzo (RL). El optimizador empleado es Muon. El modelo incluye soporte nativo de razonamiento con pensamiento intercalado entre llamadas a herramientas, con capacidad de activar o desactivar el modo de razonamiento por peticion. La version NVFP4 cuantiza los pesos a FP4 con escalas FP8 y cuantiza la cache KV a FP8, reduciendo el peso del repositorio a 21,5 GB.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento nativo con pensamiento intercalado entre llamadas a herramientas (etiquetas think), activable o desactivable por peticion.
- Codigo agentico y trabajo de largo horizonte: resolucion de tareas de ingenieria de software, parcheo de repositorios y ejecucion en terminal.
- Soporte de tool calling / function calling integrado en el flujo de razonamiento.
- Capacidad de agentes multi-paso con ejecucion en sandbox.
- Capacidades multilingues en tareas de codigo (SWE-bench Multilingual evaluado).
- Inferencia local eficiente gracias a los 3B parametros activos por token y a la cache KV reducida.

## Casos de uso

- Reparacion automatica de bugs en repositorios: el modelo puede recibir un issue y el arbol del proyecto, navegar por el codigo y generar un parche verificable, como demuestra su 68,2% en SWE-bench Verified. Adecuado por su ventana de 131k tokens para repositorios medianos.
- Agente de terminal autonomo: ejecucion de comandos en sandbox, interpretacion de salidas y correccion iterativa, con soporte de hasta 500 pasos por tarea segun la metodologia de evaluacion del autor.
- Asistente de codigo en IDE con razonamiento visible: el pensamiento intercalado permite depurar la cadena de decisiones del modelo antes de aplicar un cambio, activable o desactivable por peticion para controlar latencia.
- Migracion y refactorizacion multilingue: su rendimiento en SWE-bench Multilingual (62,4%) lo hace util para proyectos con mezcla de lenguajes, traduciendo cambios entre ecosistemas.
- Automatizacion de CI/CD con tool calling: integracion en pipelines para generar tests, revisar diffs y proponer correcciones, aprovechando la ejecucion local sin dependencia de API externa.
- Despliegue en estacion de trabajo local: con 33B totales y 3B activos, cabe en un Mac con 36 GB de RAM o en GPUs de consumo con cuantizacion, permitiendo uso offline y privacidad de codigo propietario.
- Analisis de codebases extensas: la ventana de 131k tokens y la atencion global en 10 capas permiten razonar sobre multiples ficheros simultaneamente sin truncar contexto.

## Benchmarks y rendimiento

Resultados publicados por el autor (modelo BF16, no la variante NVFP4):

| Modelo | Tamano | SWE-bench Verified | SWE-bench Multilingual | SWE-bench Pro (publico) | Terminal-Bench 2.0 |
|---|---|---|---|---|---|
| Laguna XS.2 (BF16) | 33B | 68,2% | 62,4% | 44,5% | 30,1% |
| Devstral Small 2 | 24B dense | 68,0% | 55,7% | - | 22,5% |
| Gemma 4 31B IT | 31B dense | 52,0% | 51,7% | 35,7% | 42,9% |
| Qwen3.5-35B-A3B | 35B | 69,2% | 60,3% | 44,6% | 40,5% |
| Qwen3.6-35B-A3B | 35B | 73,4% | 67,2% | 49,5% | 51,5% |
| Claude Haiku 4.5 | - | 73,3% | - | 39,5% | 29,8% |
| GPT-5.4 Nano | - | - | - | 52,4% | 46,3% |

Metodologia: Harbor Framework del Laude Institute con el harness de agente de Poolside, maximo 500 pasos, sandbox de 8 GB RAM/2 CPUs (excepto Terminal-Bench 2.0), temperatura 0,7 y top_k 20. SWE-bench Verified promediado sobre 4 ejecuciones; SWE-bench Multilingual sobre 7. No se han publicado resultados especificos de la variante NVFP4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio NVFP4 ocupa 21,5 GB, por lo que la inferencia requiere aproximadamente 22-24 GB de VRAM para pesos, mas la cache KV en FP8 (que crece con el contexto).
- GPU recomendadas: NVIDIA H100, A100 (80 GB), L40S o GPUs con soporte de FP4 nativo (Blackwell). La cuantizacion NVFP4 esta optimizada para arquitecturas NVIDIA recientes.
- GPU de consumo: cabe en RTX 4090 (24 GB) con contexto moderado; el modelo BF16 original cabe en un Mac con 36 GB de RAM segun el autor.
- Opciones de despliegue: vLLM 0.21.0 (validado), RHOAI 3.5.1, RHAIIS 3.5.0-ea.2. El modelo base esta disponible en Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | SWE-bench Verified | Licencia |
|---|---|---|---|---|---|
| Laguna XS.2 | 33B | 3B | 131.072 | 68,2% | Apache 2.0 |
| Devstral Small 2 | 24B dense | 24B | no disponible | 68,0% | no disponible |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | 69,2% | no disponible |
| Gemma 4 31B IT | 31B dense | 31B | no disponible | 52,0% | no disponible |

Laguna XS.2 destaca por combinar un rendimiento en SWE-bench Verified a la altura de Devstral Small 2 y Qwen3.5-35B-A3B con un contexto de 131k tokens y licencia Apache 2.0 permisiva para uso comercial. Su principal debilidad frente a Qwen3.6-35B-A3B y Claude Haiku 4.5 es el rendimiento en Terminal-Bench 2.0 (30,1% frente a 51,5% y 29,8% respectivamente).

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a la variante BF16; el rendimiento de esta variante NVFP4 puede degradarse ligeramente por la cuantizacion de pesos y cache KV.
- No se especifican los idiomas soportados; el enfoque es claramente codigo y texto en ingles, con riesgo de menor calidad en otros idiomas.
- Riesgo de alucinacion en generacion de parches y comandos de terminal; se recomienda ejecucion en sandbox y verificacion de cambios.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado mayoritariamente con codigo, puede reflejar sesgos de los repositorios publicos.
- La cuantizacion NVFP4 requiere hardware NVIDIA compatible; no es portable a GPUs AMD o Apple Silicon en este formato.
- El modelo base esta sujeto a un gate de acceso con descripcion de tratamiento de datos personales (extra_gated_description), aunque la licencia es Apache 2.0.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar los terminos del modelo base de Poolside.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Laguna-XS.2-NVFP4
- Modelo base BF16: https://huggingface.co/poolside/Laguna-XS.2
- Variante FP8: https://huggingface.co/poolside/Laguna-XS.2-FP8
- Variante INT4: https://huggingface.co/poolside/Laguna-XS.2-INT4
- Demo Shimmer: https://shimmer.poolside.ai
- API key de Poolside: https://platform.poolside.ai
- Blog de lanzamiento: https://poolside.ai/blog/laguna-a-deeper-dive
- Ollama: https://ollama.com/library/laguna-xs.2
- Harness de agente: https://github.com/poolsideai/pool
- Politica de privacidad: https://poolside.ai/legal/privacy
- Benchmark Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
