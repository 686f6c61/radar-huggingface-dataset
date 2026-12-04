# tuanamz/qwen2.5-coder-14b-polybench-lora

## Resumen

El modelo `tuanamz/qwen2.5-coder-14b-polybench-lora` es un adaptador LoRA (entrenado con QLoRA en NF4) sobre el modelo base Qwen2.5-Coder-14B-Instruct, desarrollado por el usuario tuanamz. Su proposito es muy concreto: la traduccion one-shot de kernels cientificos en C serial a C paralelizado con OpenMP, especificamente sobre el conjunto de benchmarks PolyBench. No es un modelo de proposito general, sino un ajuste fino orientado a una tarea de optimizacion HPC.

El adaptador se entreno mediante destilacion de conocimiento (knowledge distillation) a partir de un ensemble de seis profesores de frontera: DeepSeek-R1, Qwen3.8-Max, GLM-5.3, Nemotron-3-Super, Kimi-K2.7-Code y Hermes-4-405B. El conjunto de datos es muy reducido (123 completaciones verificadas sobre 19 kernels de PolyBench, en dos variantes doc/nodoc), con una division estratificada por familia que impide la fuga de familias de kernels al conjunto de test de 11 kernels.

Es relevante ahora porque demuestra que con un adaptador LoRA de rango 16 y apenas 31 minutos de entrenamiento en una A100 de 40 GB se puede mejorar el rendimiento del modelo base en una tarea tecnica muy especializada (de 3/11 a 5/11 kernels correctos en el holdout). Aun asi, el propio autor lo marca como no listo para produccion y sin evaluacion fuera de la familia PolyBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-Coder-14B-Instruct) |
| Parametros totales | 14B (modelo base); adaptador LoRA r=16 sobre 7 modulos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud maxima de entrenamiento); contexto del base no especificado en la informacion disponible |
| Tipos de cuantizacion | NF4 con doble cuantizacion y computo en bf16 (requerido para reproducir el entrenamiento); merge a fp16 posible pero no validado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de 14B parametros. El ajuste se realizo con QLoRA: cuantizacion NF4 de 4 bits con doble cuantizacion y computo en bf16, adaptador LoRA con r=16, alpha=32, dropout=0.05 y sin sesgo. Los modulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se entrenaron 6 epocas con batch size por dispositivo de 1, acumulacion de gradiente de 4, learning rate de 2e-4 y longitud maxima de 2048 tokens, usando perdida solo sobre la completion (el turno del usuario queda enmascarado). Todo el entrenamiento ocupo una unica A100-SXM4 de 40 GB durante aproximadamente 31 minutos.

Los datos de entrenamiento consisten en 123 completaciones verificadas generadas por un ensemble de seis profesores de frontera (DeepSeek-R1, Qwen3.8-Max, GLM-5.3, Nemotron-3-Super, Kimi-K2.7-Code y Hermes-4-405B) sobre 19 kernels de PolyBench, con dos variantes por kernel (con documentacion y sin ella). Se elimino el razonamiento de los profesores y se conservo solo el codigo. La division train/test es estratificada por familia de kernels, de modo que ninguna familia aparece simultaneamente en entrenamiento y en el holdout de 11 kernels. Los indicadores de correccion se reverificaron de extremo a extremo tras corregir un bug de colision de cache por binario el 2026-12-01.

## Capacidades

- Traduccion de codigo C serial a C paralelo con directivas OpenMP, en un unico paso (one-shot).
- Generacion de codigo cientifico y de computacion numerica sobre kernels con bucles afines (affine loops).
- Razonamiento de optimizacion HPC limitado al dominio PolyBench: paralelizacion de bucles, reparto de iteraciones y estructuras de datos tipicas de estos kernels.
- Conversacion multi-turno heredada del modelo base (pipeline text-generation, tag conversational).
- Capacidades generales de codigo, matematicas y razonamiento del Qwen2.5-Coder-14B-Instruct subyacente, aunque el adaptador no las refuerza y puede degradarlas fuera de su dominio.
- No se documenta soporte especifico de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado de paralelizacion de kernels cientificos: dado un kernel C serial con bucles afines, el adaptador emite un bloque de codigo C con OpenMP; util para generar un primer borrador que el ingeniero revise y ajuste.
- Investigacion en destilacion de conocimiento: sirve como caso de estudio de como un ensemble de profesores de frontera puede transferirse a un adaptador LoRA pequeno para una tarea tecnica acotada.
- Autotuning y exploracion de variantes: generar candidatos paralelos para un kernel y pasarlos por un pipeline de compilacion y verificacion numerica (build, run, comparacion con referencia), como hace la propia evaluacion del autor.
- Docencia de HPC: usar el adaptador como generador de ejemplos de paralelizacion OpenMP sobre kernels conocidos (atax, heat-3d, nussinov, seidel-2d, syrk) para ilustrar patrones de paralelizacion.
- Benchmarking de pipelines de evaluacion de codigo: el formato de evaluacion (PASS/RUN/BUILD con tolerancia numerica) es reutilizable para medir otros adaptadores o modelos en tareas de traduccion de codigo.
- Base para nuevos adaptadores de dominio: al ser un LoRA pequeno y con licencia apache-2.0, puede servir como punto de partida o comparacion para ajustes similares sobre otros conjuntos de kernels.

## Benchmarks y rendimiento

Evaluacion del autor sobre un holdout de 11 kernels, pass@1 con temperatura 0.2 e intervalos de confianza Wilson al 95%:

| Modelo | PASS | RUN | BUILD |
|---|---|---|---|
| Este adaptador | 5/11 [0.21, 0.72] | 10/11 | 10/11 |
| Qwen2.5-Coder-14B-Instruct (vanilla) | 3/11 [0.10, 0.57] | 9/11 | 9/11 |
| Estudiante 7B (hermano) | 1/11 [0.02, 0.38] | 8/11 | 9/11 |
| Techo del ensemble de profesores | 10/10 [0.72, 1.00] | — | — |

Kernels resueltos por el adaptador: `atax`, `heat-3d`, `nussinov`, `seidel-2d`, `syrk`. PASS significa que el candidato compilado coincidio con la salida de referencia (`CORRECT` o `CORRECT_NUMTOL`) en una ejecucion cronometrada. La prueba de McNemar (mid-p) frente al base vanilla sobre los 7 kernels resolubles da p = 0.625; el propio autor senala que n = 11 es demasiado pequeno para significacion estadistica y que la senal es el cambio de direccion respecto al estudiante 7B.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0.3 GB; el modelo base en NF4 con doble cuantizacion ronda los 8-10 GB de VRAM, y en fp16 completo requiere aproximadamente 28 GB.
- GPU recomendadas: A100-SXM4 40 GB (la usada en entrenamiento); para inferencia en NF4 son suficientes GPUs de 24 GB como la RTX 4090 o la L4/A10.
- Cabe en GPU de consumo: si, en una RTX 4090 (24 GB) con carga en 4 bits; en GPUs de 16 GB el margen es ajustado y depende del contexto.
- Opciones de despliegue: transformers + peft + bitsandbytes (ruta validada por el autor); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en holdout PolyBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen2.5-Coder-14B-Instruct) | 14B + LoRA r=16 | 2048 (entrenamiento) | 5/11 PASS | apache-2.0 | Hugging Face, 22 descargas |
| Qwen2.5-Coder-14B-Instruct (base) | 14B | no disponible en la informacion | 3/11 PASS | apache-2.0 | Hugging Face |
| Estudiante 7B (hermano) | 7B | no disponible | 1/11 PASS | no disponible | no disponible |
| Ensemble de profesores (techo) | seis modelos de frontera | no disponible | 10/10 PASS | no disponible | no disponible |

## Limitaciones y advertencias

- No listo para produccion segun el propio autor; solo para investigacion y autotuning sobre kernels con forma PolyBench.
- Sin evaluacion fuera de la familia PolyBench: el comportamiento fuera de distribucion es desconocido.
- El kernel `gramschmidt` fue irresoluble para todo el ensemble de profesores, por lo que no cabe esperar mejora en el.
- La inferencia QLoRA requiere `bitsandbytes` (NF4) para reproducir exactamente la numerica del entrenamiento; el merge del adaptador en un base fp16 es posible pero no esta validado.
- La mejora frente al base vanilla no es estadisticamente significativa (McNemar p = 0.625, n = 11); el tamano de muestra es muy pequeno.
- Riesgo de alucinacion y de generar codigo paralelo incorrecto o no compilable fuera de los patrones vistos en entrenamiento.
- Sesgos conocidos: no documentados; los idiomas soportados no estan disponibles en la informacion.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tuanamz/qwen2.5-coder-14b-polybench-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
