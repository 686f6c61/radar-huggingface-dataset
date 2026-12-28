# xThr45hx/LFM2.5-8B-A1B-Tensor_G6

## Resumen

LFM2.5-8B-A1B-Tensor_G6 es una distribucion especifica del modelo MoE LFM2.5-8B-A1B de LiquidAI, empaquetada por el usuario xThr45hx para ejecutarse sobre la NPU del Google Tensor G6 (Pixel 11). El objetivo es aprovechar el acelerador neuronal del movil para ejecutar todas las multiplicaciones de matrices del modelo en el dispositivo, incluyendo los expertos MoE, las capas densas y la cabeza de vocabulario de 128k, manteniendo el cache KV, las normas, la convolucion corta y el router en la CPU dentro de llama.cpp.

El repositorio combina un GGUF de 5,8 GB con un conjunto de plantillas de kernels de 22 MB (`Tensor_G6_kernels/`) que permiten al backend `ggml-g6npu` empaquetar los pesos en los layouts de la NPU al cargar. Es relevante porque demuestra inferencia local de un modelo MoE de 8,4 mil millones de parametros totales en un telefono, con tasas medidas de 17,35 tok/s en llama.cpp y hasta ~31 tok/s con un motor "one-call" independiente, y contexto efectivo de hasta 128k tokens mediante segmentos de 4.096 celdas.

El modelo base tiene 8.467.856.832 parametros totales y, por su condicion de MoE con sufijo A1B, aproximadamente 1B de parametros activos por token (dato no confirmado en la ficha del Hub). La licencia es LFM Open License v1.0 y esta restringida a text-generation conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos) segun tags del repo; detalles de capas no disponibles |
| Parametros totales | 8.467.856.832 (metadatos del Hub) |
| Parametros activos | ~1B (implicito en el nombre A1B; no confirmado en la informacion disponible) |
| Longitud de contexto | Hasta 128k tokens en el motor one-call; segmentos de 4.096 celdas. Capacidad nativa del modelo base no disponible |
| Tipos de cuantizacion | Expertos MoE int4 per-channel (Hadamard-rotated + GPTQ, almacenados como tensores Q4_0); resto de pesos de matmul y embeddings en BF16, cuantizados a int8 per-channel en carga por el runtime. Cache KV con `turbo3` en la linea de ejemplo |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (`other`, `lfm1.0`) |
| Formato de pesos | GGUF (`LFM2.5-8B-A1B-Tensor_G6.gguf`, 5,8 GB) + plantillas de kernels `Tensor_G6_kernels/` (22 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) que emplea convolucion corta ("short conv"), normas y un router, elementos que en el backend llama.cpp permanecen en CPU y en el motor one-call se trasladan a la NPU. El modelo tiene una cabeza de vocabulario de 128k tokens y seis capas de atencion segun las mediciones del autor ("about 1.5 ms/token here (6 attention layers)"). El autor del empaquetado no detalla el numero de capas, dimension de modelo ni composicion del dataset de entrenamiento del modelo base; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal reside en el empaquetado para Tensor G6: los expertos se rotan con Hadamard y se cuantizan con GPTQ a int4 per-channel, por lo que el GGUF solo funciona con el backend NPU (`ggml-g6npu`) y produce resultados incorrectos con llama.cpp estandar en CPU. El runtime incluye un programa de expertos en bucle (`exprot_m16_loop`) que ejecuta los 4 expertos de un token en una sola llamada a la NPU (de 88 a 22 llamadas por token, con reduccion del 13-16 % en decode y 13-36 % en prefill), programas de atencion por bloques (C1_B*, C64_B* y variantes de carriles L1_B1024/L1_B2048) con K en int8 y V en uint4, y un "one-call engine" en C con servidor compatible con OpenAI (`lfm_serve`) que encadena 47 llamadas NPU por token sin intervencion de CPU. No se documenta en la informacion disponible si el modelo base fue entrenado con RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional y completado de prompts (`text-generation`, `conversational`).
- Razonamiento con contexto largo: se han verificado needles a 17k (al 10 % y 90 % de profundidad), 65k y en un prompt de 122k tokens; coseno >= 0.99986 frente a atencion en float sobre el mismo cache int8 entre 8k y 122k.
- Uso en tareas de agente: el autor reporta pruebas de herramientas de agente (14 de 18 superadas) y una suite de comportamiento de 22 prompts (15-16 de 22).
- Inferencia en dispositivo sobre la NPU del Pixel 11 sin root, a traves del servicio Tachyon de Google o del dispositivo NPU directo.
- Compatibilidad con `llama-server` y servidor OpenAI-compatible (`lfm_serve`), lo que permite integracion como endpoint.
- No se documentan capacidades de vision, audio, tool calling formal, matemematicas o multilingues en la informacion disponible.

## Casos de uso

- Asistente conversacional en movil sin conexion: el modelo puede ejecutar dialogos multi-turno directamente en el telefono con hasta 128k tokens de contexto en el motor one-call, evitando envio de datos a la nube y costes de API.
- Resumen y analisis de documentos largos en dispositivo: con needles verificados a 65k y 122k tokens, un usuario puede cargar contratos, articulos o informes extensos y hacer preguntas sobre ellos manteniendo los datos en local.
- Agentes locales en el telefono: la suite de pruebas de agente (14 de 18) y el servidor compatible con OpenAI permiten ejecutar flujos de herramientas en aplicaciones Android que invoquen `lfm_serve` como backend local.
- Automatizacion de tareas de bandeja o notas: el modelo puede clasificar y redactar respuestas a correos, mensajes o notas con latencias de 13,8-33,6 tok/s segun contexto, suficiente para generacion interactiva.
- Prototipado de aplicaciones Android con NPU: los kernels `Tensor_G6_kernels/` sirven como referencia para desarrolladores que quieran integrar un LLM en apps Pixel 11 usando la NPU via llama.cpp o el motor standalone.
- Investigacion en inferencia on-device: el repositorio documenta un caso reproducible de cuantizacion rotada + GPTQ para NPU y comparativas de rendimiento CPU vs NPU, util como base para estudios de eficiencia energetica (0,45 W de CPU a 15-18 tok/s frente a 1,4-2,1 W a 14-15 tok/s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones de rendimiento de inferencia en Pixel 11 Pro XL:

| Metrica | one-call engine | llama.cpp + ggml-g6npu |
|---|---|---|
| Decode, contexto corto | 30,8-33,6 tok/s (26-31 en tareas de agente) | 11,5-11,6 tok/s (11-12 en las mismas tareas) |
| Prompt de 897 tokens | 739 tok/s (808 con `--pf-fused`) | 268 tok/s |
| Prompt de 3.000 / 16.384 tokens | 748 / 449 tok/s | No disponible |
| Primer prompt de 33,9k tokens | 88,9 s | 232 s |
| Decode a 34k / 66k / 104k de contexto | 21,8 / 17,3 / 13,8 tok/s | 7-9 / 6,2 / 4,3 tok/s |
| Suite de comportamiento / herramientas de agente | 15-16 de 22 / 14 de 18 | 15 de 22 / 14 de 18 |
| `llama-bench` (app uid sin privilegios, SELinux enforcing) | No aplica | pp512 259,8 t/s, tg32 17,35 t/s |
| Needle-in-a-haystack de 4.136 tokens | No aplica | NPU: 211,5 t/s prompt / 13,7 t/s generacion; CPU stock: 83,8 / 0,6 t/s |
| Prompt de 16k tokens (atencion NPU vs CPU) | No aplica | 87 s vs 232 s prefill (2,65x); decode 66 vs 90 ms/token |

Otras medidas: con atencion en programas carril (L1_B1024, L1_B2048) una atencion de un token por debajo de 4.096 celdas se resuelve en 0,33/0,37 ms frente a 0,57/0,69 ms por llamada; el bucle de expertos reduce el numero de llamadas por token de 88 a 22 y el tiempo MoE entre 13 y 36 %.

## Requisitos de hardware

- Dispositivo objetivo: Pixel 11 / Pixel 11 Pro XL con SoC Google Tensor G6 y su NPU; en la linea de comandos de ejemplo se usan parametros especificos del entorno Android (`/system/lib64:/vendor/lib64`, `-t 1 -tb 4 -C 0x3c --cpu-strict 1`).
- Memoria: el GGUF pesa 5,8 GB y el repo 7,6 GB; el despliegue requiere RAM/almacenamiento suficiente para los pesos mas el cache KV (turbo3) y las plantillas de 22 MB. VRAM no aplica al no ser una GPU convencional.
- No cabe en GPU consumer ni en GPUs de centro de datos: este GGUF esta disenado exclusivamente para el backend `ggml-g6npu` y produce salida incorrecta en llama.cpp CPU estandar por la rotacion Hadamard de los expertos. Para CPU se indica el GGUF oficial de LiquidAI.
- Opciones de despliegue: llama.cpp compilado con `-DGGML_G6NPU=ON` tras aplicar `llama/wire_g6npu.sh` (con `--jinja` y atencion flash), o el motor standalone one-call con servidor OpenAI-compatible (`lfm_serve`). No se menciona soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en decode de llama.cpp se recomienda un hilo de CPU (`-t 1`) con suelo de frecuencia uclamp.min 850 cuando se ejecuta como root, dado que el hilo duerme esperando a la NPU; con `-t 4` el worker OpenMP consume 1,4-2,1 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Tensor_G6 (xThr45hx) | 8,47B totales, ~1B activos | Hasta 128k en motor one-call | 30,8-33,6 tok/s decode en Pixel 11 Pro XL | LFM Open License v1.0 | HF, orientado a NPU Tensor G6 |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47B totales | No disponible | No disponible | LFM Open License v1.0 | HF, uso general |
| LiquidAI/LFM2.5-8B-A1B-GGUF | 8,47B totales | No disponible | No disponible | LFM Open License v1.0 | HF, para CPU llama.cpp |

La comparativa con otros modelos de la misma categoria (MoE ~8B en dispositivo movil) no esta disponible en la informacion proporcionada. La diferencia clave entre esta distribucion y el base/GGUF oficial es que Tensor_G6 solo es funcional con el backend `ggml-g6npu` o el motor one-call, a cambio de acelerar todas las matmuls en la NPU del Pixel 11.

## Limitaciones y advertencias

- Restriccion fuerte de plataforma: este GGUF no funciona en llama.cpp CPU estandar porque los expertos estan rotados con Hadamard; usar para CPU el GGUF oficial de LiquidAI.
- La licencia LFM Open License v1.0 es `other` con terminos propios de LiquidAI; antes de uso comercial es necesario revisar el archivo LICENSE, ya que no se detallan aqui las restricciones de uso comercial.
- Idioma y sesgos: no se proporciona informacion sobre idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinacion no cuantificado; las pruebas de needle-in-a-haystack muestran buena recuperacion en contexto largo, pero en el prompt de 122k la descripcion del resultado queda truncada en la model card.
- La cuantizacion int4 per-channel de expertos y la atencion con K int8 / V uint4 introducen aproximacion: el autor reporta coseno >= 0.99986 frente a atencion en float entre 8k y 122k, y 0.991 en la peor fila de atencion a 16k.
- Dependencia de entorno Android/Pixel 11: requiere el SoC Tensor G6, SELinux enforcing con el servicio Tachyon o acceso al dispositivo NPU, y variables de entorno especificas; no esta probado en otros dispositivos.
- Rendimiento sensible a temperatura y frecuencia de CPU: sin suelo uclamp (cuando se ejecuta como root) los nucleos medios bajan a ~0,5 GHz; con `-t 4` el consumo de CPU sube a 1,4-2,1 W.
- Datos ausentes: no hay datos de benchmark estandar (MMLU, HumanEval, GSM8K), idiomas soportados, composicion del entrenamiento ni capacidades de tool calling formal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G6
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- GGUF oficial para CPU: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Repositorio del runtime NPU: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Resultados detallados: https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/docs/RESULTS.md
- Pruebas de compatibilidad: https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/TESTED.md
