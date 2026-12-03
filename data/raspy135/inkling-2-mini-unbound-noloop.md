# raspy135/Inkling-2-Mini-Unbound-noloop

## Resumen

Inkling-2-Mini-Unbound-noloop es un ajuste fino de pesos completos sobre `nokeepai/Inkling-2-Mini-Unbound` (v3), que a su vez deriva de `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario independiente `raspy135` y su objetivo es muy concreto: eliminar los bucles de repeticion en el bloque de razonamiento (thinking) y los bucles de invocacion de herramientas entre turnos, actuando exclusivamente sobre los pesos del modelo, sin penalizaciones de repeticion ni detectores de bucle en tiempo de ejecucion.

El modelo es un MoE multimodal de tipo Loop-MoE con 26.388.646.440 parametros totales (30B en la denominacion del autor) y 3.8B parametros activos por token, con torre de vision y soporte de entrada image-text-to-text. Su interes actual reside en que demuestra que es posible corregir patologicamente el comportamiento de sobre-razonamiento mediante una edicion quirurgica de pesos (una LoRA de rango 8 fusionada en 126 matrices de atencion y posicion), manteniendo intactos los 3.072 expertos enrutados en NVFP4 y MXFP8.

La version v2 anade supresion de bucles de tool-calling entre turnos, cobertura multilingue (coreano, japones, chino, frances, aleman y espanol ademas del ingles) y entrenamiento consciente de KV en FP8. Se distribuye bajo licencia Apache 2.0 y es compatible con el stack SmallTide (CUDA y ROCm), DFlash 2 y la decodificacion especulativa DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-MoE multimodal (transformer con nucleo recurrente y coda), torre de vision |
| Parametros totales | 26.388.646.440 |
| Parametros activos | 3.8B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y MXFP8 para expertos enrutados; pesos en BF16 para atencion/posicion; tag 8-bit / modelopt |
| Idiomas soportados | en, ko, ja, zh, fr, de, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un Loop-MoE con un prelude congelado (capas L0..L5), un nucleo recurrente con controladores de bucle (`ctrl_*`) tambien congelados y una coda (L6..L23) donde se aplica la edicion. El modelo incorpora una torre de vision y pesos MTP/DSpark para decodificacion especulativa. Los 3.072 expertos enrutados estan cuantizados en NVFP4 y MXFP8 y permanecen byte a byte identicos al checkpoint base v3, al igual que la torre de vision, el tokenizer y los pesos MTP/DSpark.

El ajuste v2 consiste en una LoRA de rango 8 fusionada en 126 matrices BF16 de atencion y posicion (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`, `gate_attn`, `wr_du`, `attn_sink`) distribuidas entre el Loop Core y la coda L6..L23, con una norma de Frobenius relativa de entre 0,0039 y 0,0052 (media 0,0044). Segun el autor, el entrenamiento incorpora deteccion temprana de espirales, salidas de thinking en limites de frase y consciencia de KV en FP8. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo thinking explicito y `reasoning_effort` configurable (high, medium).
- Razonamiento cientifico de nivel doctoral (fisica, quimica, biologia) evaluado en GPQA Diamond.
- Generacion de codigo, incluyendo problemas de concurrencia, modelos de memoria, estructuras de datos y sintesis de regex, fisica y 3D.
- Matematicas y problemas con pruebas unitarias de Python.
- Tool calling / function calling con esquema JSON de OpenAI, validacion de argumentos requeridos y sesiones de depuracion multi-turno de 4K-6K tokens.
- Supresion nativa de bucles de tool-call entre turnos sin detectores en tiempo de ejecucion.
- Capacidades multimodales de entrada image-text-to-text mediante torre de vision.
- Multilinguee en ingles, coreano, japones, chino, frances, aleman y espanol, con paridad en prosa larga y razonamiento nativo.
- Preservacion de repeticion intencionada y tareas de copia literal.
- Compatibilidad con decodificacion especulativa DFlash 2 y DSpark.

## Casos de uso

- Razonamiento cientifico asistido: el modelo responde preguntas de nivel PhD en fisica, quimica y biologia con un 83,8% de acierto en GPQA Diamond, adecuado para herramientas de apoyo a investigacion donde el sobre-razonamiento degrada la respuesta.
- Agentes de depuracion multi-turno: gestiona sesiones de 4K-6K tokens invocando `edit_file`, `run_python` y `read_file` con esquema JSON de OpenAI, y la supresion de bucles entre turnos evita que repita o incremente llamadas de herramienta de forma redundante.
- Generacion de codigo en produccion: soporta tool calling y problemas de concurrencia y modelos de memoria, integrable en pipelines donde la salida debe terminar limpiamente sin espirales de thinking.
- Traduccion y redaccion multilingue de prosa larga: cobertura de KO, JA, ZH, FR, DE y ES con paridad de parrafos exacta en las pruebas del autor, util para localizacion de documentacion tecnica.
- Analisis de imagenes con texto: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Despliegue en infraestructura con cuantizacion de bajo bit: los expertos en NVFP4 y MXFP8 permiten servir el modelo en GPUs con soporte de formatos de punto flotante de NVIDIA, reduciendo el coste de memoria frente a BF16.
- Asistentes conversacionales con razonamiento controlado: el parametro `reasoning_effort` y la salida limpia del bloque de thinking permiten ajustar latencia y verbosidad segun el caso.

## Benchmarks y rendimiento

Los datos proceden de las evaluaciones del autor con `SMALLTIDE_LOOP_DETECT=0` y `SMALLTIDE_THINKING_LOOP_DETECT=0` sobre suites reservadas.

GPQA Diamond (198 preguntas, `reasoning_effort="high"`, `temperature=0.6`, `max_tokens=16384`):

| Modelo | Precision | Respondidas | Atascadas | Bucles (tight/spiral) | Tokens comp. medios | Thinking medio (car.) |
|---|---:|---:|---:|---:|---:|---:|
| noloop v1 | 155/198 (78,3%) | 181/198 | 14/198 | 9/198 (3T/6S) | 3.476 | 9.332 |
| noloop v2 | 166/198 (83,8%) | 193/198 | 5/198 | 3/198 (0T/3S) | 3.358 | 8.816 |

Suite anti-bucle en ingles (50 ejecuciones, reservada):

| Prueba | Resultado v2 |
|---|---|
| Bucles en 50 ejecuciones | 0/50 (0 tight, 0 spiral) |
| Prompts dificiles respondidos (HARD) | 19/24 |
| Reduccion de thinking vs base | 55,1% (14.120 vs 31.475 caracteres) |
| Contenido de respuesta vs base | 41x mas (6.159 vs 151 caracteres) |
| Tool-call entre turnos, greedy | 0/12 bucles, 12/12 paradas limpias, 1,17 llamadas extra |
| Tool-call entre turnos, estocastico | 1/12 bucles, 1,17 llamadas extra |
| Paridad en tareas de agente legitimo | 10/12 |
| Multilingue (KO/JA/ZH/FR/DE/ES) | 0/12 bucles, 12/12 respondidas, 2.854 caracteres medios |
| Comprobaciones automatizadas | 26/26 (8/8 tool calls JSON, 8/8 repeticion intencionada, 10/10 matematicas y Python) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 39,7 GB y los expertos estan en NVFP4/MXFP8, por lo que el peso en memoria es sensiblemente inferior a un BF16 equivalente de 26B.
- GPU recomendadas: no especificadas por el autor; la cuantizacion NVFP4/MXFP8 requiere soporte de formatos FP4/FP8 de NVIDIA, lo que apunta a generaciones recientes (Blackwell para NVFP4).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: SmallTide (NVIDIA CUDA y AMD ROCm), Transformers, DFlash 2 y DSpark. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La compatibilidad con decodificacion especulativa DFlash 2 y DSpark sugiere mejoras de throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-noloop v2 | 26,4B | 3,8B | no disponible | 83,8% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Unbound-noloop v1 | 26,4B | 3,8B | no disponible | 78,3% | Apache 2.0 | Hugging Face (tag v1) |
| nokeepai/Inkling-2-Mini-Unbound v3 | 26,4B | 3,8B | no disponible | no disponible | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | 30B | 3,8B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks los aporta el propio autor del ajuste, no un tercero independiente; deben interpretarse con cautela.
- El modelo base es un ajuste comunitario (`nokeepai/Inkling-2-Mini-Unbound`) sobre otro modelo (`thinkingmachines/Inkling-2-Mini`), lo que acumula posibles sesgos y regresiones no documentadas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el foco del ajuste es el bucle, no la factualidad.
- La longitud de contexto no se especifica, lo que limita la planificacion de despliegues con ventanas largas.
- El soporte de cuantizacion NVFP4 y MXFP8 puede restringir el hardware compatible y complicar el despliegue fuera del stack SmallTide.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos base no se detallan en la informacion disponible y conviene verificarlas.
- El modelo esta optimizado contra bucles; no se documentan efectos secundarios sobre creatividad o repeticion deliberada mas alla de las pruebas del autor (8/8 de repeticion intencionada).
- Solo 116 descargas y 6 likes en el momento de la consulta: comunidad pequena, sin validacion externa amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raspy135/Inkling-2-Mini-Unbound-noloop
- Modelo base intermedio: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio SmallTide: https://github.com/raspy135/SmallTide
- Dataset GPQA Diamond: https://huggingface.co/datasets/fingertap/GPQA-Diamond
