# OpenExplorer/Muse-Glimmer-1.5-30B

## Resumen
Muse-Glimmer-1.5-30B en Horizon Matrix6P es un paquete de despliegue optimizado de un modelo de 1.5B? No: el modelo es un transformer denso de 52 capas y alrededor de 30,5B de parametros segun la nomenclatura, aunque el dato exacto de parametros no se detalla en la model card. Lo publica OpenExplorer sobre el modelo base Muse-Glimmer-1.5-30B y compila su ejecucion para la plataforma Horizon Matrix6P (SoC J6P "nash-p", 4 nucleos BPU y una ventana de memoria BPU SMMU IOVA de 16,0 GiB).

El pack resuelve un problema de ingenieria bastante concreto: meter la totalidad de los 52 capas del modelo, cuantizadas a 4 bits (11,89 GiB), en la memoria IOVA de la BPU sin ningun operador en CPU, y ademas sostener una longitud de contexto de hasta 1.048.576 tokens con KV global empaquetado a INT4 (3,25 GiB) y decodificacion especulativa oficial DFlash-2. Incorpora un mecanismo de cinco cubos de contexto con conmutacion en caliente (0,2 s a 1,6 s) y servidores compatibles con OpenAI Chat Completions, OpenAI Responses, OpenAI Completions y Anthropic Messages.

Es relevante porque demuestra inferencia de un modelo de ~30B en una placa embebida de 16 GiB mediante co-diseno de cuantizacion, motores BPU y un LM Head alternativo en ARM SDOT, algo poco frecuente con ventanas de contexto de un millon de tokens.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decoder denso de 52 capas: 39 capas locales con SWA=2048 y RoPE (theta=500.000) y 13 capas globales NoPE; H=6656; FFN=19968 con SwiGLU; GQA 32Q/2KV (16:1); head_dim=128; vocab=202.048 |
| Parametros totales | No disponible (el nombre del modelo indica ~30B; no se detalla el conteo exacto) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M); 256K tambien soportado; cubos de 10.240, 262.144, 524.288, 786.432 y 1.048.576 |
| Tipos de cuantizacion | Pesos W4A8 (INT4 con activaciones INT8) mediante b30.load4bit; KV INT8 y KV global Packed-INT4; LM Head Q4_K en ARM SDOT |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Other (no se detalla el texto de la licencia en la informacion disponible) |
| Formato de pesos | Artefactos propios para Horizon Matrix6P (BPU ION) y binarios Q4_K; modelo base disponible en GGUF (UD-Q4_K_XL) y en variante QAT-INT4 |

## Arquitectura y entrenamiento
El modelo es un decoder transformer denso de 52 capas con una mezcla de atencion local deslizante (ventana de 2048, RoPE con theta 500.000) en 39 capas y atencion global sin RoPE en 13 capas. Emplea GQA con 32 cabezas de consulta y solo 2 cabezas KV (ratio 16:1), dimension de cabeza 128, dimension oculta 6656 y FFN SwiGLU de 19968. El vocabulario es de 202.048 tokens con el tokenizador oficial "inkling2".

El pack de OpenExplorer no cambia los pesos del modelo: los pre-cuantiza a W4A8 y los mapea a los 4 nucleos BPU del J6P. La innovacion esta en el sistema: un pipeline unico de prefill de 156 instrucciones, atencion estatica en 4 nucleos sin spill, KV emitido directamente por la BPU en INT8 o Packed-INT4, y un esquema Packed-INT4 para las 13 capas globales que empaqueta pares de cuantizados (q0, q1 en [-8..7]) en un int8 (b = q0*16 + (q1+8)) con escalas fijas, reduciendo el KV global de 1M de 6,50 GiB a 3,25 GiB. Para el cubo de 1M se libera el LM Head de la BPU y se ejecuta en 16 hilos ARMv8.2-A A78AE con instrucciones SDOT sobre `lm_head.q4k.bin` (721,4 MiB en RAM Linux), bajando el coste por token de 79,6 ms a 14,75 ms.

La decodificacion especulativa usa el drafter oficial DFlash-2: 5 capas QAT-INT4, NKV=8, KV bidireccional FP16 con SWA-2048 (40 MiB), LM Head compartido W4 (M=16) y selector de ruta bilineal de rango 256, con tamano de bloque 16. No se aportan datos sobre el proceso de entrenamiento del modelo original (tokens, composicion del dataset o si hubo RLHF/DPO).

## Capacidades
- Generacion de texto en ingles y chino con razonamiento multi-paso a traves de contexto largo.
- Ventana de contexto de hasta 1.048.576 tokens, con cubos intermedios de 256K, 512K y 768K.
- Codigo y tareas de larga longitud: la model card reporta pruebas con generacion de Merge Sort y Fibonacci como cargas de codigo.
- Llamada a herramientas: el tokenizador alinea el formato `<atem:function_calls>` para tool calling, y la API admite Responses de OpenAI, compatible con `apply_patch` de Codex CLI.
- Servidores de inferencia compatibles con OpenAI Chat Completions, OpenAI Completions, OpenAI Responses y Anthropic Messages (compatible con Claude Code).
- Decodificacion especulativa DFlash-2 con bloque 16, con verificacion que la model card describe como sin perdida frente a la decodificacion autorregresiva por token.
- Gestion de cubos de contexto automatica segun "prompt_tokens + max_tokens + 32" a traves de la opcion `--auto-bucket`.
- Vision o audio: no disponibles.

## Casos de uso
- Asistencia sobre corpus completos de codigo en placa empedida: con 1M tokens de contexto y el cubo de 1M activado, el modelo puede cargar un repositorio entero y responder preguntas o refactorizar sin trocear el contexto; el coste medido es de 3,05 tok/s en 1M y 7,22 tok/s en la ventana base de 4K AR.
- Generacion de codigo en local dentro de Codex CLI: el endpoint Responses compatible con `apply_patch` permite usar el modelo como motor en un flujo de edicion de parches en una placa con 16 GiB de IOVA, con decodificacion especulativa DFlash-2 para acelerar el bufer decodificado.
- Atencion al cliente con conversaciones largas y documentos adjuntos: el cubo de 256K con KV INT8 sin perdidas (1,625 GiB) cubre hilos multi-turno extensos sin degradar la precision del KV.
- Agente autonomo con herramientas externas: el soporte de `<atem:function_calls>` y las APIs eliminacion de interoperabilidad con clientes existentes permiten orquestar agentes que llaman a funciones en pasos sucesivos.
- Resumen y extraccion estructurada sobre documentos legales o tecnicos de cientos de miles de palabras: los cubos de 512K y 768K permiten ajustar la capacidades de memoria al tamano del documento, con conmutacion rapida (198 ms entre 256K y 512K).
- Despliegue embebido en automocion o robotica con el propio SoC J6P: al residir los 52 capas en la BPU sin caida a CPU, no compite por CPU con el resto del sistema, lo que encaja en entornos de percepcion o HMI locales.
- Evaluacion comparativa de cuantizaciones en concepciones de compresion de KV: los cubos INT8 sin perdidas y Packed-INT4 permiten medir el compromiso memoria/precision en un mismo equipo.

## Benchmarks y rendimiento
Los datos publicados en la model card son metricas de despliegue sobre Horizon Matrix6P, no de evaluacion de calidad del modelo (no hay MMLU, HumanEval ni similares).

| Metrica (Matrix6P, 4C BPU @1,5 GHz + 18x A78AE) | Valor |
|---|---|
| Prefill 4K, KV INT8 | 1.501,0 tok/s (2.728,8 ms) |
| Prefill 4K con DFlash-2 | 1.429,9 tok/s |
| Prefill 4K, Packed-INT4 KV (cubo 1M) | 1.423,1 tok/s (2.878,2 ms) |
| DFlash-2 en Merge Sort | 45,67 tok/s (longitud media de aceptacion 7,16) |
| DFlash-2 en Fibonacci | 41,17 tok/s (longitud media de aceptacion 6,50) |
| DFlash-2 pico (16/16 aceptados) | 101,7 tok/s |
| Base autorregresiva 4C | 8,02 tok/s (5,65x maximo con especulativa) |
| Decodificacion 4K end-to-end | 25,32 tok/s (AL=4,03); tramo de codigo 31,26 tok/s (AL=4,97) |
| Base autorregresiva 4K | 7,73 tok/s (aceleracion 3,28x a 4,04x) |
| Decodificacion 512K | 4,29 tok/s |
| Decodificacion 1M | 3,05 tok/s (327,6 ms/tok) |
| Conmutacion 256K a 512K | 198 ms |
| Conmutacion 1M a 10K | 1.623 ms |
| LM Head ARM SDOT 16 hilos (cubo 1M) | 14,75 ms/tok frente a 79,6 ms en FP32 NEON |

La propia model card afirma que la verificacion especulativa produce la misma salida que la base autorregresiva token a token; se trata de una afirmacion del autor, no de una medicion de terceros.

## Requisitos de hardware
- Plataforma objetivo: Horizon Matrix6P (J6P, "nash-p"), con 4 nucleos BPU a 1,5 GHz, 20 GiB de ION fisica y 16,0 GiB de BPU SMMU IOVA; sistema con `/usr/hobot/lib/libbpu.so`. Se incluyen `Matrix6P/libhbrt4.so` y binarios `aarch64` precompilados.
- Memoria requerida en IOVA: 11,89 GiB para los 52 capas W4 (245,5 MB por capa); el espacio restante se reparte entre KV (0,06 GiB en 10K INT8, 1,625 GiB en 256K INT8 o 512K Packed-INT4, 2,438 GiB en 768K y 3,250 GiB en 1M) y LM Head (650 MiB en cubos de 10K a 768K).
- RAM Linux adicional en el cubo de 1M: `lm_head.q4k.bin` de 721,4 MiB, que ejecuta la ARM en CPU.
- No cabe en GPU de consumo: no hay rutas CUDA en el pack; el modelo base GGUF (UD-Q4_K_XL) si puede ejecutarse con llama.cpp en hardware convencional, pero no se publican requisitos para esa via.
- Opciones de despliegue: motor propio para Matrix6P via `run.sh -s 8088`, con interfaz web de medicion y APIs HTTP; despliegue por SSH desde un PC de desarrollo; el modelo base GGUF puede usar llama.cpp o Ollama, aunque sin las optimizaciones descritas.
- Latencia y rendimiento: segun la tabla de benchmarks anterior (1.501 tok/s de prefill en 4K INT8 y 3,05 a 45,67 tok/s en decodificacion segun cubo y decodificacion especulativa).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenExplorer/Muse-Glimmer-1.5-30B (este pack) | ~30B (nombre) | 1.048.576 tokens | Hasta 1.501 tok/s prefill y 45,67 tok/s activar decodificacion especulativa en Matrix6P | Other | Hugging Face, repo de 16,9 GB |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (modelo base) | ~30B (nombre) | No disponible en la informacion | No disponible en la informacion | No disponible | Hugging Face (GGUF UD-Q4_K_XL) |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant (DFlash-2) | 5 capas QAT-INT4 | No disponible (SWA 2048) | Drafter para decodificacion especulativa | No disponible | Hugging Face |

No se proporcionan otras alternativas comparables en la informacion disponible.

## Limitaciones y advertencias
- Licencia "other": no se detalla el texto, de modo que el uso comercial no puede presumirse hasta verificar los terminos del repo y de los modelos base.
- Dependon de hardware concreto: los artefactos y binarios estan compilados para Matrix6P y no son portables a otro tipo de acelerador sin recompilar.
- Solo ingles y chino; el rendimiento en espanol u otras lenguas no esta documentado.
- La decodificacion especulativa DFlash-2 se desactiva en los cubos de 768K y 1M, que pasan a autorregresiva y caen a 4,29 y 3,05 tok/s.
- La cuantizacion Packed-INT4 del KV global introduce una perdida adicional en las 13 capas globales; el propio nombre del perfil 512K ("INT4-DFLASH2") lo anticipa, pero no se reportan metricas de calidad por cubo.
- Riesgo de alucinacion propio de un modelo generativo; no se incluyen evaluaciones de seguridad ni de aliniacion.
- El estado del repo en el momento de la consulta es 0 descargas y 0 likes, con fecha de creacion del 23 de diciembre de 2026, lo que indica un artefacto muy reciente y problematic de validacion comunitaria.
- Los LM Head en ARM SDOT solo se activan en el cubo de 1M; el resto depende de un LM Head de BPU cuya latencia se reporta como 4,3 ms.

## Enlaces
- Repository Hugging Face: https://huggingface.co/OpenExplorer/Muse-Glimmer-1.5-30B
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Drafter especulativo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Papers, blogs, repos de codigo y demos adicionales: no disponibles en la informacion proporcionada.
