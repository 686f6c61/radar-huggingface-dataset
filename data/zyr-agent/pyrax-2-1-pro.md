# zyr-AGENT/PYRAX-2.1-Pro

## Resumen

PYRAX-2.1 Pro es un modelo de lenguaje especializado en generacion y reparacion de codigo Python, desarrollado por ZYR AI y publicado bajo el identificador `zyr-AGENT/PYRAX-2.1-Pro`. Se trata de un ajuste fino (fine-tuning) de Qwen/Qwen2.5-Coder-1.5B-Instruct, con aproximadamente 1.543 millones de parametros, arquitectura causal decoder-only basada en Qwen2 y pesos en fp16 en formato safetensors.

El modelo esta orientado a dos tareas concretas: detectar y corregir errores en funciones Python (bug fixing) y generar nuevas funciones a partir de una descripcion. Su propuesta diferencial es ofrecer respuestas concisas (solo codigo) y un rendimiento en HumanEvalFix del 50,61%, superior al 45,12% de su predecesor PYRAX-2.1-Preview, manteniendo el mismo tamano reducido de 1,5B parametros para poder ejecutarse en GPUs modestas.

Es relevante para desarrolladores que necesitan un asistente de codigo ligero, desplegable en local o en infraestructura de bajo coste, con licencia Apache 2.0 permisiva y compatible con el ecosistema `transformers` y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16; compatible con cuantizacion estandar de transformers/llama.cpp no confirmada) |
| Idiomas soportados | Ingles (prompts) y Python (codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, `model.safetensors`) |

## Arquitectura y entrenamiento

PYRAX-2.1 Pro es un transformer causal decoder-only de la familia Qwen2, derivado por ajuste fino sucesivo desde Qwen/Qwen2.5-Coder-1.5B-Instruct a traves de la linea PYRAX-1-Preview, PYRAX-2-Preview y PYRAX-2.1-Preview. Los pesos se publican fusionados en fp16 en un unico fichero `model.safetensors` de aproximadamente 3,1 GB de repositorio.

El entrenamiento se realizo sobre datos abiertos con enfasis en correcciones de bugs verificadas por tests. Las fuentes incluyen tareas Python de nvidia/OpenCodeInstruct (solo soluciones que pasan sus tests, a partir de las cuales se generaron pares bug-fix introduciendo uno o dos bugs realistas y conservando solo los pares donde la copia defectuosa falla), programas de nvidia/OpenCodeReasoning, respuestas de Qwen/Qwen2.5-Coder-7B-Instruct usadas como profesor (filtradas por ejecucion de tests), chat cotidiano de OpenAssistant/oasst_top1_2023-08-25, y datos de bigcode/self-oss-instruct-sc2-exec-filter-50k, bigcode/commitpackft y creeperdatasets/python_debugging. Se eliminaron las filas que mencionaban nombres de funciones de HumanEval o MBPP para evitar contaminacion. No se detalla el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo Python a partir de una descripcion en lenguaje natural.
- Reparacion de bugs en funciones Python, especialmente cuando se proporcionan los tests que fallan o el mensaje de error.
- Respuestas concisas orientadas a codigo, sin explicaciones extensas, lo que facilita su integracion en herramientas y pipelines.
- Conversacion multi-turno basica mediante plantilla de chat (rol system/user).
- Generacion determinista recomendada con decodificacion greedy (`do_sample=False`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Reparacion automatica de funciones en pipelines de CI: el modelo recibe la funcion defectuosa junto con el test que falla y devuelve la version corregida, que se valida de nuevo en el pipeline antes de aceptarse.
- Asistente de desarrollo en el IDE: integrado via `transformers` en un plugin local, sugiere correcciones de bugs y funciones nuevas en Python con baja latencia al ejecutarse en GPU consumer.
- Generacion de tests y utilidades de scripting: a partir de una descripcion breve, produce funciones Python autocontenidas que el desarrollador revisa y ejecuta.
- Educacion y formacion en programacion: muestra correcciones de errores tipicos (operadores, constantes, orden de argumentos) sobre fragmentos de codigo pequenos.
- Automatizacion de tareas de mantenimiento de codigo: normalizacion de funciones heredadas con bugs conocidos en repositorios de scripts Python.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,5B en fp16, puede servirse con text-generation-inference o transformers en una unica GPU de gama media, sirviendo a varios usuarios concurrentes con respuestas cortas.
- Prototipado rapido de utilidades Python en notebooks: generacion de funciones pequenas sin depender de APIs externas de pago.

## Benchmarks y rendimiento

Resultados publicados por el autor, pass@1 con decodificacion greedy, una muestra por problema, evaluados ejecutando cada respuesta contra los tests del benchmark. No son cifras oficiales de leaderboard.

| Modelo | HumanEvalFix (Python) | HumanEval | MBPP |
|---|---|---|---|
| PYRAX-2.1 Pro | 50,61% (83/164) | 70,73% (116/164) | 63,81% (164/257) |
| PYRAX-2.1-Preview | 45,12% (74/164) | 62,80% (103/164) | 62,26% (160/257) |

HumanEvalFix corresponde al split Python de bigcode/humanevalpack (164 funciones con un bug cada una); HumanEval son los 164 problemas completos; MBPP es el split sanitized test con 257 problemas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en fp16 (pesos) mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits (si se aplica con herramientas estandar) podria reducirse a 1,5-2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas.
- Opciones de despliegue: `transformers` (metodo documentado por el autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub). No se confirma soporte de llama.cpp, Ollama ni vLLM, aunque al ser arquitectura Qwen2 serian tecnicamente compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PYRAX-2.1 Pro | ~1,5B | No disponible | 70,73% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | ~1,5B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| PYRAX-2.1-Preview | ~1,5B | No disponible | 62,80% | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos referenciados en la informacion proporcionada; no se dispone de datos de benchmarks de Qwen2.5-Coder-1.5B-Instruct en esta ficha para contrastar directamente.

## Limitaciones y advertencias

- Modelo pequeno: corrige aproximadamente la mitad de los bugs de HumanEvalFix (50,61%), por lo que es imprescindible ejecutar tests sobre sus respuestas.
- Especializado en Python: otros lenguajes funcionan peor segun el propio autor.
- Funciona mejor con funciones individuales; cambios grandes en multiples ficheros quedan fuera de su alcance fiable.
- Riesgo de alucinacion: puede generar codigo sintacticamente correcto pero funcionalmente erroneo; no debe usarse en codigo critico de seguridad sin revision humana.
- Idioma: prompts en ingles; no se documenta soporte multilingue.
- Longitud de contexto no especificada en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse las atribuciones de los datos de entrenamiento indicadas por el autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zyr-AGENT/PYRAX-2.1-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset HumanEvalPack: https://huggingface.co/datasets/bigcode/humanevalpack
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset OpenAssistant oasst_top1: https://huggingface.co/datasets/OpenAssistant/oasst_top1_2023-08-25
- Dataset self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset python_debugging: https://huggingface.co/datasets/creeperdatasets/python_debugging
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
