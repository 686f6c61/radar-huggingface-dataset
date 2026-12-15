# rubixhacker/minicpm5-15b-a2.5b-loom

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 15.000 millones de parametros totales y 2.500 millones activos, desarrollado originalmente por OpenBMB (referenciado en los ejemplos de la model card como `openbmb/MiniCPM5-15B-A2.5B`). Esta ficha concreta corresponde al empaquetado que ha publicado el usuario `rubixhacker` bajo el nombre `minicpm5-15b-a2.5b-loom`: un paquete nativo de Loom (`.loom` y `model.json`) construido sobre el checkpoint GGUF Q4_K_M de `bartowski/MiniCPM5-15B-A2.5B-GGUF`, sin modificar los pesos.

El paquete esta orientado a la ejecucion en GPUs AMD concretas: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB), con presets de memoria preasignada y decodificacion especulativa propia (DFlash, profundidad 3). La relevancia de esta publicacion es puramente de despliegue: no es un fine-tune ni un modelo nuevo, sino una distribucion optimizada para el ecosistema `loom-serve`/Lemonade que compite en rendimiento con llama.cpp ROCm sobre el mismo GGUF.

El contexto nativo declarado es de 524.288 tokens, aunque el preset de este paquete sirve hasta 262.144 tokens por peticion en ambas GPUs. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts); detalles internos no disponibles |
| Parametros totales | 15B |
| Parametros activos | 2.5B |
| Longitud de contexto | 524.288 tokens nativos; 262.144 tokens servidos por el preset del paquete |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como `.loom` + `model.json` |
| Modelo base | bartowski/MiniCPM5-15B-A2.5B-GGUF |
| Motor de ejecucion | loom-serve (hrx-loom 0.3.0), Lemonade |
| GPUs objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Decodificacion especulativa | DFlash, profundidad 3 |
| Fecha de publicacion | 2026-12-15 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card de este paquete no describe la arquitectura interna del modelo mas alla de su naturaleza MoE y del ratio de parametros (15B totales, 2,5B activos). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. Toda esa informacion corresponde al modelo original de OpenBMB, no al paquete Loom aqui documentado, y no esta disponible en la informacion proporcionada.

La innovacion tecnica que si documenta esta publicacion es de inferencia: el paquete integra un preset de memoria con `--pool_backing=fixed` (que reserva el pool por adelantado en lugar de crecer de forma elastica), espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`) y decodificacion especulativa DFlash con profundidad 3. Segun las mediciones del autor, el drafter propone tokens que el modelo acepta en un 77 % de los casos en la puerta `spec`. El paquete no modifica los pesos del GGUF de bartowski.

## Capacidades

- Generacion de texto en un unico turno y en conversaciones multi-turno con plantilla de chat compatible con la API `/v1/chat/completions` de estilo OpenAI.
- Modo de razonamiento opcional controlable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think internas del modelo); en los ejemplos de la model card se muestra desactivado.
- Ventana de contexto muy larga: hasta 262.144 tokens servidos por peticion en los presets incluidos, sobre un contexto nativo de 524.288.
- Procesamiento de documentos largos: la model card reporta metricas de prefill para documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Servicio concurrente: el paquete se ha evaluado con 4 peticiones en paralelo (4 streams) con decodificacion especulativa desactivada.
- Capacidades de codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada para este paquete.
- Idiomas: no disponibles.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el paquete se instala con `lemonade pull rubixhacker/minicpm5-15b-a2.5b-loom` y expone un endpoint compatible con OpenAI en `127.0.0.1:8080`, lo que permite sustituir llamadas a la nube por inferencia local en un Ryzen AI Max+ 395 sin tocar el codigo cliente.
- Analisis de documentos extensos: con 262.144 tokens servidos por peticion y un prefill medido de 1.692 tok/s con prompts de 32k, el modelo es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes tecnicos o bases de codigo de gran tamano en una sola pasada.
- Procesamiento por lotes en GPU de 32 GB: en la Radeon AI PRO R9700 el preset `chat-r9700` ofrece el mismo limite de 262.144 tokens por peticion, lo que permite desplegar el modelo en un servidor de inferencia dedicado con una unica GPU de gama profesional.
- Chat multi-turno con razonamiento desactivable: para aplicaciones de atencion al cliente o asistentes internos donde se quiere latencia baja, se puede fijar `enable_thinking: false` por peticion y activarlo solo en consultas que requieran razonamiento, sin cambiar de modelo.
- Servicio concurrente de baja carga: el paquete se ha evaluado con 4 streams en paralelo, por lo que es viable para equipos pequenos (4-8 usuarios) que compartan una unica estacion con GPU Strix Halo.
- Evaluacion comparativa de motores de inferencia: al estar construido sobre el mismo GGUF que usa llama.cpp, sirve como banco de pruebas reproducible para medir el impacto de DFlash, la espera activa y el pool fijo frente a llama.cpp ROCm en hardware AMD.
- Prototipado de agentes locales con contexto largo: la combinacion de 262k tokens servidos y una API compatible con OpenAI permite experimentar con pipelines de agentes que mantengan historiales largos sin salir del equipo.

## Benchmarks y rendimiento

Las unicas metricas publicadas corresponden al rendimiento de inferencia del paquete Loom frente a llama.cpp ROCm `llamacpp-rocm/b1408` sobre el mismo GGUF y la misma maquina (Framework Desktop con Ryzen AI Max+ 395, perfil de energia por defecto, Bazzite). No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica (Strix Halo, gfx1151) | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 88,8 | +15 % | 77 % |
| Decode tok/s, contexto 2k | 77,8 | +7 % | 63 % |
| Decode tok/s, contexto 32k | 43,1 | -9 % | 56 % |
| Prefill tok/s, documento 1k | 3170,6 | +66 % | 34 % |
| Prefill tok/s, documento 2k | 3271,1 | +94 % | 37 % |
| Prefill tok/s, documento 8k | 2884,8 | +104 % | 42 % |
| Prefill tok/s, documento 16k | 2404,8 | +146 % | 45 % |
| Prefill tok/s, documento 32k | 1692,4 | +86 % | 46 % |
| 4 streams, decode agregado | no registrado | no registrado | no registrado |
| Tokens draft aceptados (DFlash) | 77 % | n/a | n/a |

Metodologia declarada por el autor: Loom se sirve con el preset del paquete y espera activa; llama.cpp con `-ngl 99 -fa on -np 4 --spec-type draft-dspark --spec-draft-n-max 3 -ngld 99`. Los valores son medianas de 1 a 3 sesiones. El roofline se calcula para este GGUF en Strix Halo a 228 GB/s y 44 TFLOP/s sostenidos a 85 W. Medicion realizada el 2026-12-15 con hrx-loom 0.3.0. No hay datos publicados para la Radeon AI PRO R9700.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es Q4_K_M de un modelo de 15B parametros; el preset de la R9700 esta dimensionado para 32 GB y el de Strix Halo para memoria unificada del Ryzen AI Max+ 395.
- GPUs soportadas por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se mencionan otras GPUs.
- GPU de consumo: no hay soporte declarado para GPUs consumer (RTX 4090, RX 7900 XTX, etc.) en la informacion proporcionada.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch huggingface:rubixhacker/minicpm5-15b-a2.5b-loom:chat` (o `:chat-r9700`), y Lemonade (`lemonade pull rubixhacker/minicpm5-15b-a2.5b-loom`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: en Strix Halo, 88,8 tok/s de decode con prompt corto, 77,8 tok/s con 2k de contexto y 43,1 tok/s con 32k; prefill entre 1.692 y 3.271 tok/s segun longitud. Para la R9700 no hay metricas publicadas.
- Ajustes relevantes: `--pool_backing=fixed` reserva el pool de memoria por adelantado; `completion_spin_ns=4294967295` activa espera activa de la GPU (consume CPU mientras hay trabajo en vuelo).

## Comparativa con modelos similares

No se dispone de datos de calidad ni de especificaciones completas de los modelos alternativos en la informacion proporcionada. La unica comparativa documentada es de motor de inferencia, no de modelo:

| Aspecto | Este paquete (Loom) | Mismo GGUF en llama.cpp ROCm |
|---|---|---|
| Pesos | MiniCPM5-15B-A2.5B Q4_K_M | MiniCPM5-15B-A2.5B Q4_K_M |
| Motor | loom-serve 0.3.0 | llamacpp-rocm/b1408 |
| Decode corto (Strix Halo) | 88,8 tok/s | referencia (-15 % para llama.cpp) |
| Prefill 16k (Strix Halo) | 2404,8 tok/s | referencia (-146 % para llama.cpp) |
| Decode 32k (Strix Halo) | 43,1 tok/s | referencia (+9 % para llama.cpp) |
| Decodificacion especulativa | DFlash, profundidad 3 | DSpark, n-max 3 |
| Contexto servido | 262.144 tokens | no disponible |
| Licencia | MIT | MIT (heredada del GGUF) |

Comparativa con otros modelos de la misma categoria (por ejemplo, otros MoE de ~15B totales / ~2-3B activos): no disponible.

## Limitaciones y advertencias

- El paquete solo declara soporte para dos GPUs AMD concretas (Strix Halo gfx1151 y Radeon AI PRO R9700 gfx1201); no hay informacion sobre funcionamiento en otras GPUs o en CPU.
- La cuantizacion es unica (Q4_K_M); no se ofrecen variantes de mayor o menor precision en este repositorio.
- El contexto servido por el preset (262.144 tokens) es la mitad del contexto nativo (524.288); solicitudes por encima de ese limite no estan cubiertas por el preset.
- El rendimiento frente a llama.cpp empeora un 9 % en decode con contexto de 32k; las ventajas se concentran en prefill y en decode con contexto corto.
- Las mediciones se han realizado en una unica maquina y sesion, con 1 a 3 muestras por metrica; no hay datos de la R9700 ni de cargas concurrentes (la fila de 4 streams queda sin registrar).
- No hay datos de calidad del modelo (benchmarks, evaluaciones de seguridad, sesgos) en la informacion proporcionada; el empaquetado no aporta ninguna evaluacion propia.
- Riesgo de alucinacion, sesgos conocidos y comportamiento multilingue: no disponibles; deben consultarse en la documentacion del modelo original de OpenBMB.
- La licencia MIT del paquete no exime de verificar la licencia y las condiciones del checkpoint base `bartowski/MiniCPM5-15B-A2.5B-GGUF` antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye informacion sobre mantenimiento o soporte.
- La espera activa de GPU (`completion_spin_ns=4294967295`) incrementa el uso de CPU durante la inferencia; en equipos compartidos puede ser un caveat operativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rubixhacker/minicpm5-15b-a2.5b-loom
- Checkpoint base (GGUF de bartowski): https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server (instalacion): https://lemonade-server.ai/docs/guide/install/
- Fichero de metricas crudas citado en la model card: `info.json` (en el propio repositorio de Hugging Face)
