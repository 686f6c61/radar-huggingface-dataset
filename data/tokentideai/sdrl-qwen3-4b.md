# tokentideAI/SDRL-Qwen3-4B

## Resumen

SDRL-Qwen3-4B es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 desarrollado por tokentideAI, entrenado con Strategy-Diverse Reinforcement Learning (SDRL) para convertir un modelo de lenguaje generalista de 4.022 millones de parametros en un meta-solver adaptativo para problemas de optimizacion industrial. El modelo aprende a enrutar cada problema hacia una de tres familias de estrategias: solver exacto (Gurobi) para formulaciones LP/MILP compactas, algoritmos combinatorios exactos (programacion dinamica, greedy, grafos, backtracking) cuando existe estructura explotable, y busqueda heuristica (ALNS, GRASP, busqueda local, recocido simulado) para instancias NP-hard de gran escala.

La relevancia de este lanzamiento radica en que un modelo de 4B parametros supera en promedio a modelos ajustados de 8B y 32B en benchmarks de modelado de optimizacion en lenguaje natural, y se aproxima al rendimiento de modelos frontera como GPT-5.5 o Claude-Opus-4.8 en la tarea file-grounded MIPLIB-NL (23,6 frente a 29,1 y 39,1 respectivamente). El trabajo asociado ha sido aceptado en ICLR 2027 y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de investigacion operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros, y se somete a un ajuste con refuerzo por aprendizaje (RL) bajo el marco SDRL. La innovacion central del entrenamiento es una recompensa jerarquica de diversidad con compuerta de correccion (correctness-gated hierarchical diversity reward), que promueve la exploracion tanto entre las tres familias de estrategias como dentro de cada una de ellas, evitando el colapso prematuro hacia una unica estrategia dominante. El esquema de entrenamiento de formato mixto soporta conjuntamente problemas textuales autocontenidos y problemas industriales anclados a ficheros, en los que los datos se distribuyen en archivos externos que el modelo debe leer y procesar en tiempo de ejecucion.

El subconjunto limpio de entrenamiento contiene 20.320 instancias, publicadas como `data/train.parquet` (22,2 MiB) en el repositorio de GitHub del proyecto. La evaluacion se realiza sobre siete benchmarks de NL-to-Opt: NL4Opt, MAMO-EasyLP, MAMO-ComplexLP, IndustryOR, OptMATH-Bench, OptiBench y MIPLIB-NL. Los seis primeros emplean entradas textuales autocontenidas; MIPLIB-NL introduce tareas file-grounded de escala industrial que exigen leer y procesar ficheros externos. Siguiendo el protocolo de SIRL, una solucion se considera valida si el error relativo es inferior a 1e-6. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron fases adicionales de SFT, DPO o RLHF.

## Capacidades

- Razonamiento y modelado de problemas de optimizacion en lenguaje natural: formulacion de problemas LP, MILP y combinatorios a partir de descripciones textuales.
- Enrutamiento adaptativo entre tres familias de estrategias: solver exacto (Gurobi), algoritmos combinatorios exactos (DP, greedy, grafos, backtracking) y busqueda heuristica (ALNS, GRASP, busqueda local, recocido simulado).
- Generacion de codigo para resolver problemas de optimizacion, incluyendo la invocacion de Gurobi y la implementacion de heuristicas.
- Capacidad file-grounded: lectura y procesamiento dinamico de ficheros externos (por ejemplo, CSV) en tiempo de ejecucion para instancias industriales de gran escala.
- Razonamiento multi-paso orientado a agentes y diseno automatico de algoritmos (AAD), evaluado frente a metodos como Evolution of Heuristics (EoH).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Modelado automatico de problemas de optimizacion en lenguaje natural: el modelo convierte descripciones textuales de problemas de negocio (planificacion de produccion, asignacion de recursos, rutas) en formulaciones LP/MILP o en codigo ejecutable, con tasas de exito del 96,3 % en NL4Opt y del 92,4 % en MAMO-EasyLP.
- Optimizacion industrial file-grounded: para instancias cuyos datos residen en ficheros externos (por ejemplo, CSV de inventario o demanda), el modelo lee los ficheros en tiempo de ejecucion y genera una solucion verificable; obtiene 23,6 en MIPLIB-NL, muy por encima de modelos ajustados de 8B y 32B.
- Generacion de codigo de solver en pipelines de investigacion operativa: el modelo puede integrarse en flujos que invocan Gurobi o implementan heuristicas, seleccionando automaticamente la estrategia mas adecuada segun la escala y estructura del problema.
- Diseno automatico de algoritmos (AAD): el modelo genera y refina algoritmos de optimizacion en tareas como bin packing online, comparandose con metodos de evolucion de heuristicas (EoH).
- Asistencia a analistas de operaciones: un asistente que, dado un problema de planificacion, propone la estrategia de resolucion (exacta o heuristica), genera el codigo y verifica la factibilidad de la solucion.
- Investigacion en meta-solvers y RL: el checkpoint y el codigo de inferencia (GitHub del proyecto) permiten reproducir y extender el marco SDRL sobre Qwen3-4B, util para experimentos academicos con recursos moderados.
- Prototipado de soluciones de optimizacion en entornos con GPU consumer: al ser un modelo de 4B, puede desplegarse en una unica GPU de gama alta para generar y evaluar formulaciones antes de escalar a solvers de produccion.

## Benchmarks y rendimiento

Evaluacion en siete benchmarks de NL-to-Opt (porcentaje de soluciones validas con error relativo < 1e-6):

| Metodo | NL4Opt | MAMO-E | MAMO-C | Ind-OR | OptMath | OptiBench | MIPLIB-NL | Avg. |
|---|---|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 72,7 | 68,9 | 42,4 | 40,0 | 17,5 | 54,1 | 7,7 | 43,3 |
| Qwen3-32B (base) | 85,3 | 88,8 | 66,0 | 39,0 | 17,5 | 60,0 | 10,5 | 52,4 |
| ORLM-Llama3-8B* | 85,7 | 82,3 | 37,4 | 24,0 | 2,6 | 51,1 | 0,6 | 40,5 |
| OptMATH-Qwen2.5-7B* | 94,7 | 86,5 | 51,2 | 20,0 | 24,4 | 57,9 | 0,0 | 47,8 |
| OptMATH-Qwen2.5-32B* | 95,9 | 89,9 | 54,1 | 31,0 | 34,7 | 66,1 | 5,5 | 53,9 |
| SIRL-Qwen2.5-7B* | 96,3 | 91,7 | 51,7 | 33,0 | 30,5 | 58,0 | 0,5 | 51,7 |
| SIRL-Qwen2.5-32B* | 98,0 | 94,6 | 61,1 | 42,0 | 45,8 | 67,4 | 1,4 | 58,6 |
| StepORLM-Qwen3-8B | 89,8 | 89,9 | 52,2 | 40,0 | 14,5 | 56,5 | 0,9 | 49,1 |
| SDRL-Qwen3-4B | 96,3 | 92,4 | 79,3 | 55,0 | 41,0 | 67,1 | 23,6 | 64,6 |
| SDRL-Qwen3-32B | 96,3 | 96,0 | 81,8 | 56,0 | 59,0 | 69,1 | 30,0 | 69,7 |
| DeepSeek-V4-Pro | 95,5 | 90,0 | 87,2 | 63,0 | 49,4 | 66,9 | 28,2 | 68,6 |
| Qwen3.5-397B-A17B | 94,7 | 91,4 | 81,3 | 64,0 | 42,2 | 65,5 | 32,3 | 67,3 |
| GPT-5.5 | 95,5 | 93,8 | 92,1 | 67,0 | 40,4 | 69,6 | 29,1 | 69,6 |
| Claude-Opus-4.8 | 92,2 | 94,2 | 93,1 | 64,0 | 60,2 | 64,6 | 39,1 | 72,5 |
| Gemini-3.1-Pro-Preview | 90,2 | 91,6 | 93,0 | 67,0 | 51,8 | 66,1 | 40,9 | 71,5 |

*Nota: el asterisco denota resultados procedentes de los papers originales o reproducidos.*

Ademas, se reporta una evaluacion en tareas de diseno automatico de algoritmos (AAD) frente a Evolution of Heuristics (EoH) en el ajuste first fit de bin packing online; en la informacion disponible esta tabla aparece truncada y no se pueden extraer valores numericos completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 4.022 millones de parametros, la inferencia en precision completa (FP16/BF16) requiere aproximadamente 8 GB de pesos; en cuantizacion de 8 bits, alrededor de 4 GB; en 4 bits, alrededor de 2-2,5 GB, ademas del espacio para la cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es compatible con GPU de gama alta consumer (por ejemplo, RTX 4090) y con GPU de centro de datos (A100, H100) para mayor throughput.
- Cabe en consumer GPU: si, previsiblemente en GPU con 8 GB o mas de VRAM en precision reducida, aunque este dato no se detalla en la informacion disponible.
- Opciones de despliegue: la model card etiqueta el modelo con `text-generation-inference` y `endpoints_compatible`, y la libreria es `transformers`. No se detallan otras opciones (vLLM, llama.cpp, Ollama) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. NL-to-Opt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDRL-Qwen3-4B | 4,02B | no disponible | 64,6 | Apache 2.0 | Hugging Face (tokentideAI) |
| SDRL-Qwen3-32B | 32B (no disponible exacto) | no disponible | 69,7 | Apache 2.0 | Hugging Face (tokentideAI) |
| SIRL-Qwen2.5-32B | 32B (no disponible exacto) | no disponible | 58,6 | no disponible | Hugging Face (chenyitian-shanshu) |
| StepORLM-Qwen3-8B | 8B (no disponible exacto) | no disponible | 49,1 | no disponible | no disponible |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 43,3 | Apache 2.0 | Hugging Face (Qwen) |

El modelo de 4B supera en promedio a todos los modelos ajustados de 7B-8B y 32B listados, y se acerca a los modelos frontera (68,6-72,5 de promedio) pese a su menor tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reporta una evaluacion especifica; como modelo de lenguaje generativo, puede producir formulaciones o codigo incorrectos, por lo que se recomienda verificar la validez de las soluciones (el protocolo de evaluacion exige error relativo < 1e-6).
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveat para produccion: el modelo esta especializado en optimizacion y modelado; su rendimiento fuera de ese dominio no esta evaluado. El uso de Gurobi como solver exacto puede requerir licencia comercial de Gurobi en entornos de produccion.
- La evaluacion en AAD aparece truncada en la informacion disponible, por lo que no se pueden confirmar los resultados completos en esa tarea.
- El numero de descargas (46) y likes (0) indica un modelo reciente con adopcion limitada; la validacion en produccion por terceros es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/tokentideAI/SDRL-Qwen3-4B
- Paper (arXiv): https://arxiv.org/abs/2609.34427
- Repositorio GitHub: https://github.com/tokentideAI/LLMMetaSolver
- Dataset de entrenamiento: https://github.com/tokentideAI/LLMMetaSolver/raw/refs/heads/main/data/train.parquet
- Modelo hermano (32B): https://huggingface.co/tokentideAI/SDRL-Qwen3-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Referencia SIRL: https://huggingface.co/chenyitian-shanshu/SIRL
