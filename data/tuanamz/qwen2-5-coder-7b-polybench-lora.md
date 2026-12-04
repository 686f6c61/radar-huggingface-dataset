# tuanamz/qwen2.5-coder-7b-polybench-lora

## Resumen

El modelo `tuanamz/qwen2.5-coder-7b-polybench-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`. Lo desarrolla el usuario de Hugging Face tuanamz y su proposito es especializar el modelo base en una tarea muy concreta: la traduccion de kernels cientificos en C serial a C paralelizado con OpenMP, especificamente sobre los kernels del benchmark PolyBench. El adaptador se entrena mediante destilacion de conocimiento (knowledge distillation) a partir de un ensemble de seis modelos docentes de frontera.

La relevancia del modelo es acotada y experimental. No se trata de un modelo de proposito general ni de un competidor de los Qwen2.5-Coder estandar, sino de un artefacto de investigacion para autotuning y generacion de codigo HPC asistida. El autor es explicito al senalar que el adaptador no esta listo para produccion en generacion one-shot con 7B de parametros, y que su uso previsto es el muestreo pass@k con un verificador en el bucle de inferencia.

El modelo base Qwen2.5-Coder-7B-Instruct emplea una arquitectura transformer densa de 7.000 millones de parametros con una ventana de contexto de 32.768 tokens (ampliable segun configuracion). El adaptador LoRA anade un entrenamiento ligero sobre las proyecciones de atencion y MLP, con rango 16, sobre 123 muestras verificadas, lo que da lugar a un repositorio de apenas 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-Coder-7B-Instruct) + adaptador LoRA |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA r=16 sobre 7 modulos |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no especificado para el adaptador) |
| Tipos de cuantizacion | Entrenado en bf16 sin cuantizacion; el adaptador es compatible con cuantizacion del modelo base (no documentado) |
| Idiomas soportados | No disponible (el modelo base soporta multiples lenguajes de programacion y lenguas naturales; el adaptador esta orientado a C/OpenMP) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso de 7B parametros. El LoRA tiene rango 16, alpha 32, dropout 0,05 y bias desactivado, y afecta a los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se entrena en bf16 sin cuantizacion, durante 6 epocas, con batch size por dispositivo de 1, acumulacion de gradiente de 4, tasa de aprendizaje 2e-4 y longitud maxima de 2048 tokens. La perdida se calcula solo sobre el turno del asistente (completion-only), enmascarando el turno del usuario. El entrenamiento se ejecuto en una unica GPU A100-SXM4 de 40 GB.

Los datos de entrenamiento consisten en 123 completaciones verificadas de modelos docentes, con el razonamiento de los docentes eliminado (solo codigo). Se cubren 19 kernels de PolyBench en dos variantes (con documentacion y sin ella), con una particion estratificada por familia de kernels para evitar fugas de informacion hacia el conjunto de validacion de 11 kernels. Los docentes empleados son DeepSeek-R1, Qwen3.8-Max, GLM-5.3, Nemotron-3-Super, Kimi-K2.7-Code y Hermes-4-405B. Las etiquetas de correccion se reverificaron de extremo a extremo tras la correccion de un bug de colision de cache por binario (2026-12-01). El formato de prompt usa la plantilla de chat de Qwen con un system prompt fijo de asistente de optimizacion de compiladores HPC.

## Capacidades

- Traduccion de kernels C seriales a C paralelo con directivas OpenMP, orientada a los patrones de bucle afin de PolyBench.
- Generacion de codigo C dentro de un unico bloque de codigo como respuesta.
- Razonamiento de optimizacion HPC limitado al dominio de kernels cientificos con bucles afines.
- Herencia de las capacidades generales del modelo base Qwen2.5-Coder-7B-Instruct (generacion de codigo, conversacion, tool calling basico), aunque el adaptador no las refuerza y puede degradarlas parcialmente.
- Soporte de muestreo pass@k para generar multiples candidatos y seleccionar con un verificador externo.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autotuning de kernels cientificos: generar variantes paralelas con OpenMP de kernels tipo PolyBench para explorar el espacio de optimizacion, usando muestreo pass@5 y un verificador de correctitud y rendimiento.
- Investigacion en destilacion de conocimiento para codigo HPC: reproducir el pipeline de destilacion desde un ensemble de docentes hacia un estudiante de 7B y analizar la transferencia de capacidad de paralelizacion.
- Generacion asistida con verificador en el bucle: integrar el adaptador en un pipeline que genere N candidatos, los compile, ejecute y valide con un test de correctitud antes de aceptar la salida.
- Estudio de regresion de capacidades: comparar el adaptador frente al modelo base para medir el coste de especializar un modelo pequeno en una tarea estrecha.
- Prototipado de asistentes de compilacion: usar el adaptador como componente de un asistente que sugiere paralelizaciones a desarrolladores de codigo cientifico, siempre con revision humana.
- Docencia e investigacion sobre HPC: generar ejemplos de paralelizacion OpenMP de kernels docentes para ilustrar patrones de bucles afines.
- Baseline para experimentos con modelos mayores: emplear este adaptador de 7B como referencia frente al hermano de 14B QLoRA del mismo autor.

## Benchmarks y rendimiento

Evaluacion sobre el holdout de 11 kernels, intervalos de confianza Wilson al 95%.

| Modelo | pass@1 (T=0,2) PASS | RUN | BUILD | pass@5 (T=0,7) PASS |
|---|---|---|---|---|
| Este adaptador | 1/11 [0,02; 0,38] | 8/11 | 9/11 | 5/11 [0,21; 0,72] |
| Qwen2.5-Coder-7B-Instruct (vanilla) | 2/11 [0,05; 0,48] | 8/11 | 8/11 | 4/11 [0,15; 0,65] |
| Hermano 14B QLoRA | 5/11 [0,21; 0,72] | 10/11 | 10/11 | No disponible |
| Techo del ensemble docente | 10/10 [0,72; 1,00] | No disponible | No disponible | No disponible |

En pass@1 el adaptador retrocede un kernel respecto al modelo base (1 frente a 2), lo que el autor atribuye a que 123 muestras son insuficientes para que un modelo de 7B aprenda a evitar condiciones de carrera sin danar otras capacidades. En pass@5 la direccion se invierte (5 frente a 4), lo que indica que la respuesta correcta esta en la distribucion del estudiante cuando se muestrea. El autor recomienda el hermano de 14B para correctitud greedy y este adaptador solo con un verificador de rechazo-muestreo en inferencia.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base de 7B en bf16 requiere aproximadamente 14 GB de VRAM para los pesos.
- GPU recomendadas: A100 40 GB (usada en entrenamiento), H100, L40S o A10G para inferencia; en consumer, RTX 4090 (24 GB) permite bf16; RTX 3090/4080 (16-24 GB) permiten bf16 o cuantizacion 8 bits.
- Cabe en GPU consumer con cuantizacion: 4 bits (unos 4-5 GB) en RTX 3060 12 GB o superiores; 8 bits (unos 8 GB) en RTX 4060 Ti 16 GB o superiores.
- Opciones de despliegue: transformers + PEFT (carga documentada), vLLM con soporte LoRA, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (holdout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (7B LoRA) | 7B + LoRA r=16 | 32.768 (base) | 1/11 | Apache 2.0 | Hugging Face (20 descargas) |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | 2/11 | Apache 2.0 | Hugging Face (oficial) |
| Hermano 14B QLoRA (autor) | 14B | No disponible | 5/11 | No disponible | No disponible en la informacion |
| Ensemble docente (6 modelos) | 400B+ agregados | No disponible | 10/10 | Varias | Varias |

La comparativa se limita al mismo benchmark de 11 kernels del autor; no hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador.

## Limitaciones y advertencias

- No esta listo para produccion en generacion one-shot a 7B: el propio autor lo desaconseja sin un verificador en el bucle.
- Regresion en pass@1 frente al modelo base (1/11 frente a 2/11), atribuida al tamano reducido del conjunto de entrenamiento (123 muestras).
- Entrenado exclusivamente sobre patrones de bucles afines de PolyBench; la generalizacion a otros kernels HPC o a codigo no afin no esta validada.
- Riesgo de generar paralelizaciones con condiciones de carrera no detectadas; requiere compilacion, ejecucion y verificacion de correctitud.
- El adaptador puede degradar capacidades generales del modelo base (generacion de codigo no HPC, conversacion, tool calling) por sobreespecializacion.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen2.5-Coder-7B-Instruct.
- Idiomas soportados no documentados para el adaptador; el foco es C y OpenMP.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base y de los datos de destilacion de los docentes.
- Solo 20 descargas y 0 likes: ecosistema de validacion practicamente nulo; usar con cautela en cualquier evaluacion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/tuanamz/qwen2.5-coder-7b-polybench-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio PEFT: https://github.com/huggingface/peft
- PolyBench: https://github.com/MatthiasJReisinger/PolyBenchC-4.2.1
- OpenMP: https://www.openmp.org/
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
