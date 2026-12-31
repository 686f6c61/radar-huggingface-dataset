# szymon-walczak/Qwen4-35B-A3B-NVFP4-LessReasoning-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-LessReasoning-Infernix es una reconstruccion cuantizada en NVFP4 (W4A16) del modelo ThinkingCap-Qwen4-35B-A3B, publicada por el usuario szymon-walczak. Se trata de un MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, derivado de la familia Qwen4-A3B y ajustado para reducir la profundidad de razonamiento (etiquetas think mas breves) y favorecer respuestas rapidas en flujos agenticos y de uso de herramientas.

La particularidad del artefacto no es solo la cuantizacion, sino el formato y el motor: los pesos se empaquetan en un formato propietario `.infernix` (weights densos NVFP4 con rotacion Hadamard `fastq_rht16` y bancos fusionados de expertos enrutados) que solo consume Infernix, un motor de inferencia escrito desde cero en C++/CUDA y orientado a una NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada). El modelo declara una ventana de 1.048.576 tokens y un borrador MTP para decodificacion especulativa.

Es relevante ahora porque documenta un caso extremo de optimizacion para hardware con memoria unificada: 1M de contexto con concurrencia 2 usando unos 61 GiB, y ~200 tokens/s de decodificacion en el propio GB10 segun las mediciones del autor. No obstante, al no ofrecerse pesos en safetensors ni GGUF, su portabilidad fuera del ecosistema Infernix es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con borrador MTP y vision; pesos densos en NVFP4 con rotacion Hadamard |
| Parametros totales | 35.000 millones (segun el identificador 35B-A3B; no detallado en la model card) |
| Parametros activos | 3.000 millones (segun el identificador A3B; no detallado en la model card) |
| Longitud de contexto | 1.048.576 tokens (configuracion maxima); probado en needle-in-a-haystack hasta ~1M |
| Tipos de cuantizacion | NVFP4 W4A16 (por defecto); variante opcional W4A4 con escalas de activacion; KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.infernix` (propietario, ~22 GB) + volumen de borrador n-gram `~20 GB`; repo de 66,1 GB total |

## Arquitectura y entrenamiento

La model card indica que se parte del fine-tune bottlecapai/ThinkingCap-Qwen4-35B-A3B y se reconvierte con el conversor Infernix en modo `fastq_rht16`: pesos densos cuantizados a NVFP4 con una rotacion Hadamard que reduce el error de cuantizacion, y bancos de expertos enrutados fusionados en el mismo artefacto. El archivo principal integra texto, vision y un drafter MTP, y se acompana de un volumen n-gram de unos 20 GB que actua como borrador adicional para decodificacion especulativa.

El ajuste de "menos razonamiento" alude a un barrido de configuracion de servicio orientado a latencia y uso de herramientas mas que a profundidad de pensamiento. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus, ni si hubo RLHF, DPO o entrenamiento con refuerzo en el fine-tune base. Tampoco se especifican detalles de atencion (completa frente a lineal/hibrida) mas alla de las menciones a `fp16-gdn-state` y a una cache KV en int8 en la configuracion de arranque, que sugieren un estado recurrente gradual en la atencion.

En el plano del motor, Infernix anade rutas rapidas especificas: `screened-lm-head`, estado de atencion en FP16, cache de prefijos persistente en disco y gestion de llamadas a herramientas tolerante a errores de formato.

## Capacidades

- Generacion de texto con decodificacion especulativa mediante drafter MTP y borrador n-gram, con tasas de aceptacion medidas entre el 72 % y el 94 % segun el tipo de prompt.
- Razonamiento reducido: respuestas mas directas que en el modelo base, pensado para turnos agenticos con latencia mediana de 0,8 s en la suite rapida.
- Llamada a herramientas y funciones: `--tolerant-tool-calls` y evaluacion con tool-eval-bench v3.3.0 (94/100 en la suite rapida, 93/100 en hardmode).
- Uso como agente multi-paso con contexto muy largo: recuperacion del 100 % en needle-in-a-haystack en 20 pruebas (4 tamanos de pajar x 5 profundidades) hasta ~1M tokens.
- Vision: la descripcion del archivo principal indica que el artefacto incluye vision junto a texto y drafter MTP; no se detallan tareas soportadas.
- Cache de prefijos persistente (guardado cada 30 minutos) para reutilizacion de contexto entre peticiones.
- Multilingue: no disponible; no se enumeran idiomas.

## Casos de uso

- Agentes con herramientas sobre repositorio de codigo: la combinacion de 1M de contexto, cache de prefijos y tool calling tolerante permite mantener el codigo del proyecto en la sesion y encadenar comandos sin reiniciar contexto.
- Asistentes conversacionales con requisitos de baja latencia: con turnos medianos de 0,8 s en la suite rapida, encaja en escenarios interactivos donde el usuario penaliza pausas de razonamiento largas.
- Recuperacion en corpus gigantescos: el 100 % en needle-in-a-haystack hasta ~1M tokens permite alimentar el contexto con documentacion extensa, contratos o registros y preguntar sobre detalles concretos sin chunking agresivo.
- Servicio multiusuario moderado: con concurrencia 2 y alrededor de 61 GiB de memoria unificada, puede atender a un par de peticiones simultaneas por nodo con prefill superior a 6.000 tokens/s.
- Asistente con entrada de imagen: al incluir vision, admite capturas de pantalla o diagramas acompanados de instrucciones textuales para tareas de analisis visual sencillo.
- Evaluacion de hardware y motores: sirve como referencia reproducible de cuantizacion NVFP4 sobre GB10, con las cifras de throughput, KL drift y calidad de tool-eval del autor.
- Prototipado de pipelines agenticos de largo aliento: el barrido de profundidad (de 16K a 262144 tokens) demuestra que la decodificacion se mantiene por encima de 120 tokens/s a 262144 tokens en concurrencia 1.

## Benchmarks y rendimiento

Calidad (tool-eval-bench v3.3.0, seed 42):

| Suite | Puntuacion | Detalle | Responsividad | Desplegabilidad |
|---|---|---|---|---|
| Quick | 94/100 | 62 pasadas / 6 parciales / 1 fallida (130/138 pts) | 88/100 (mediana 0,8 s) | 92/100 |
| Full hardmode | 93/100 | 97 pasadas / 8 parciales / 4 fallidas (202/218 pts) | 72/100 (mediana 1,6 s) | 87/100 |
| Needle-in-a-haystack | 100 % (20/20) | 4 tamanos x 5 profundidades, hasta ~1M tokens | - | - |

Throughput (llama-benchy, pp2048 + tg128, GB10):

| Profundidad | Concurrencia | pp t/s | tg t/s | TTFT (ms) |
|---:|---:|---:|---:|---:|
| 0 | 1 | 7.969 | 129,8 | 278 |
| 0 | 2 | 6.952 | 201,3 | 543 |
| 0 | 4 | 3.203 | 167,1 | 1.379 |
| 4096 | 1 | 7.074 | 127,7 | 814 |
| 4096 | 2 | 6.752 | 195,0 | 1.650 |
| 4096 | 4 | 4.836 | 120,0 | 2.941 |
| 8192 | 1 | 6.723 | 129,1 | 1.422 |
| 8192 | 2 | 6.505 | 187,5 | 2.862 |
| 8192 | 4 | 5.294 | 92,5 | 4.563 |

Contexto largo:

| Profundidad | Concurrencia | ctx_pp t/s | ctx_tg t/s | pp2048 t/s | tg128 t/s |
|---:|---:|---:|---:|---:|---:|
| 16384 | 1 | 6.602 | 130,6 | 5.724 | 135,0 |
| 16384 | 2 | 6.603 | 202,6 | 5.731 | 193,7 |
| 32768 | 1 | 6.478 | 127,2 | 5.483 | 129,9 |
| 32768 | 2 | 6.455 | 190,2 | 5.531 | 190,9 |
| 262144 | 1 | 5.789 | 120,2 | 3.596 | 120,9 |
| 262144 | 2 | 5.784 | 153,2 | 3.826 | 173,2 |

Decodificacion especulativa (tg=128, 3 ejecuciones, temperatura 0): aceptacion entre 72,3 % y 94,1 %; longitud aceptada media (tau) entre 2,3 y 5,4; throughput efectivo entre 131,9 y 255,4 t/s segun prompt y profundidad.

Variante W4A4 opcional: +8,5 % de prefill y +5,5 % en pp2048, decodificacion sin cambios, con una deriva KL medida de 0,06-0,09 frente al build W4A16 y 90/100 en tool-eval (dentro del ruido segun el autor).

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- GPU objetivo del artefacto: NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada). La configuracion por defecto (1M de contexto, concurrencia 2) consume unos 61 GiB de memoria unificada; con 24 GiB reservados al host via `--host-context-mib 24576`.
- Otro hardware NVIDIA (H100, A100, RTX 4090): no disponible; la model card no documenta soporte fuera de GB10 y el motor no publica conversiones para otras arquitecturas.
- Software necesario: Linux aarch64, CUDA 13, CMake + Ninja, FFmpeg dev y libcurl dev; el commit validado del motor es `c6065921`.
- Despliegue: exclusivamente `infernix-serve` (no hay soporte de vLLM, llama.cpp, Ollama ni TGI documentado para este formato). El motor expone una API compatible con OpenAI.
- Espacio en disco: 66,1 GB de repositorio (~22 GB de artefacto `.infernix` mas ~20 GB de volumen n-gram).
- Latencia y throughput de referencia en GB10: TTFT de 278 ms con concurrencia 1 y 543 ms con concurrencia 2 en profundidad 0; ~130-200 t/s de decodificacion; ~6.600-8.000 t/s de prefill en prompts cortos.
- Ajustes recomendados para reducir memoria: bajar `--max-context` en equipos con menos memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-LessReasoning-Infernix | 35B totales / 3B activos | 1.048.576 | `.infernix` | Apache-2.0 | Solo Infernix/GB10; 94/100 tool-eval; ~200 t/s |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo base del fine-tune; razonamiento mas profundo, mayor latencia |
| Qwen3-30B-A3B (familia MoE equivalente) | 30B totales / 3B activos | no disponible | safetensors, GGUF | Apache-2.0 | No confirmado como comparable directo; portabilidad amplia en llama.cpp/vLLM |
| Qwen3-Coder-30B-A3B (familia MoE equivalente) | 30B totales / 3B activos | no disponible | safetensors, GGUF | Apache-2.0 | No confirmado como comparable directo; orientado a codigo |

No se dispone de datos oficiales del modelo base ni de alternativas equivalentes en la informacion proporcionada, por lo que la comparacion en rendimiento no puede cuantificarse.

## Limitaciones y advertencias

- Portabilidad nula: el formato `.infernix` no es compatible con safetensors, GGUF ni con motores estandar; requiere compilar Infernix y usar Linux aarch64 con CUDA 13 sobre un GB10.
- Dependencia de un commit concreto del motor (`c6065921`) y de un volumen n-gram de 20 GB regenerable solo desde el checkpoint base.
- Concurrencia limitada a 2 en la configuracion validada; con concurrencia 4 la decodificacion cae a 92,5 t/s y el TTFT supera los 4,5 s a 8K de profundidad.
- El objetivo de "menos razonamiento" implica respuestas menos deliberadas: puede degradar la precision en tareas matematicas o de planificacion compleja frente al modelo base, aunque no hay datos de benchmark para cuantificarlo.
- Calidad de tool-eval a 93-94/100 deja 6-7 puntos sobre la mesa, con fallos concretos en las suites (1 en quick, 4 en hardmode); no equivale a fiabilidad total en llamadas a herramientas.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado; no hay datos de un conjunto de evaluacion abierto como MMLU o GSM8K.
- Licencia Apache-2.0 declarada, pero la conformidad del artefacto cuantizado con la licencia del checkpoint base y del propio motor Infernix no se detalla en la model card.
- Peso total del despliegue (mas de 60 GB de artefactos mas el motor) y memoria unificada de ~61 GiB: inviable en GPUs de consumo.
- La model card no especifica quién mantiene el conversor ni el motor ni su hoja de ruta; el modelo tiene 0 descargas y 1 like en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szymon-walczak/Qwen4-35B-A3B-NVFP4-LessReasoning-Infernix
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Motor Infernix (repositorio citado en la model card): https://github.com/eugene-kamenev/Infernix-dgx-spark-gb10
- Repositorio Infernix (logo y documentacion): https://github.com/Wallawalla47/Infernix
