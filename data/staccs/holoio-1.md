# staccs/HoloIO-1

## Resumen

HoloIO-1 es un modelo de lenguaje a nivel de byte desarrollado por staccs (HoloIO Lab), publicado en Hugging Face en diciembre de 2026 bajo licencia MIT. Su propuesta es tratar cualquier entrada y salida (texto, imagenes, audio, paquetes TCP/UDP, identidades Tor, registros de memoria) directamente como bytes sin tokenizador, combinando una base aprendida de bytes con circuitos compilados en los pesos y un organo de memoria holografica (FHRR/VSA) junto a DeltaRAM.

El checkpoint safetensors ocupa 26,4 MB y contiene alrededor de 5,25 millones de parametros en la base de bytes (272 tokens: 256 bytes brutos + 16 de control), sumando 6.602.500 parametros totales segun los metadatos del Hub. Fue entrenado desde cero durante 15.500 pasos en tres maquinas (80% MLX y NumPy), sin RLHF ni tokenizador intermedio.

Su relevancia reside en que no existe un verificador externo y deque ejecuta protocolos binarios reales (SHA-256/512/1/SHA3, Ed25519, derivacion de onion Tor v3, cabeceras IPv4/TCP/UDP, BitTorrent) sin herramientas externas en inferencia, con resultados exactos sobre conjuntos retenidos y una tasa de generacion de 1.074 tok/s en Vulkan sobre una GPU integrada Radeon 8060S. Es un prototipo de investigacion, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de byte (`holoio_byte_llama`), con base aprendida + circuitos compilados en los pesos (`circ.*`) + organo holografico FHRR/VSA (`holo.*`) + DeltaRAM (`delta_ram.weight` [1024x32]) |
| Parametros totales | 6.602.500 (metadatos del Hub), de los cuales ~5,25 M en la base de bytes |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible de forma explicita; exporta a GGUF y se ejecuta en llama.cpp con Vulkan |
| Idiomas soportados | no disponible (el modelo clasifica el flujo como bytes, no como texto por idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de 26,4 MB); exportacion a GGUF; ejecutable en MLX (macOS) y NumPy puro (Windows/AMD) |

## Arquitectura y entrenamiento

El modelo se articula en tres capas. La primera es una base de transformer a nivel de byte ("byte-Llama") con 272 tokens (256 valores brutos de byte mas 16 simbolos de control) entrenada sobre transcripciones de flujos de bytes: echo, tramas con longitud prefijada, handshake y mensajes de BitTorrent, tracker bencode, recuperacion en contexto y aritmetica de ACK de TCP, con extension posterior a DNS y HTTP. La segunda son circuitos compilados directamente en los tensores de los pesos (`circ.*`, estilo qwenputer) que implementan SHA-256/512/1/SHA3, Base32, Ed25519, derivacion de onion Tor v3, checksum RFC-1071 y constructores de IPv4/TCP/UDP. La tercera es un organo de memoria que incluye un codec FHRR/VSA de 2048 dimensiones (bind/unbind/bundle/cleanup y sonda de dano de slots) y DeltaRAM con lecturas one-hot `q @ M`, sobreescrituras por regla delta y memoria temporal o persistente (`delta_ram.weight`, 1024x32).

El entrenamiento se realizo desde cero en 15.500 pasos repartidos entre un M5 Pro (8.000), un M3 Pro (4.000) y dos fases de refinamiento dirigido en el M5 Pro (1.500 + 2.000). Segun el autor, no hay tokenizador ni capa de adaptacion multimodal; los mismos pesos producen salidas identicas byte a byte en MLX y en NumPy puro. La model card no documenta uso de RLHF ni DPO. El texto destaca resultados exactos (276/276 en retenido, perdida de 0,00194 nats, perplejidad 1,00194, precision de token objetivo 99,98%), pero estos son auto-reportados y no verificados por terceros.

## Capacidades

- Generacion de salida exacta a nivel de byte sobre flujos binarios, sin tokenizador.
- Tarea de eco y tramas con longitud prefijada.
- Handshake y mensajes del protocolo BitTorrent y tracker en formato bencode.
- Recuperacion de informacion en contexto.
- Aritmetica de checksums ACK de TCP.
- Construccion de paquetes IPv4, TCP y UDP.
- Primtivas criptograficas verificables en los pesos: SHA-256/512/1/SHA3 y Base32.
- Ed25519: generacion de claves y ficheros de host-key.
- Derivacion de direcciones onion Tor v3 (aproximadamente 2 ms por identidad) que produce claves aceptadas por tor 0.4.9.8 real.
- Checksum RFC-1071.
- Memoria holografica FHRR/VSA con bind/unbind/bundle/cleanup y tolerancia a dano en slots (60% de slots danados y 98,4% de precision de byte).
- DeltaRAM con lecturas one-hot, sobreescrituras por regla delta y persistencia sincronizada entre maquinas.
- Recall de memoria tipo xMemory basado en el principio "decouple before aggregate" de Beyond RAG for Agent Memory.
- Compatibilidad con protocolos de red (TCP, UDP, Tor) sin librerias externas en inferencia.
- No se documenta soporte de vision, audio, tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- **Emulacion y fuzzing de protocolos de red:** el modelo genera y responde paquetes IPv4, TCP y UDP y handshakes de BitTorrent validados frente a scapy, lo que permite usarlo como generador de trafico de pruebas en fuzzers y suites de interoperabilidad sin depender de herramientas adicionales.
- **Verificacion inline de criptografia:** al integrar SHA-256, SHA3 y Ed25519 en los propios pesos, puede comprobar hashes y firmas dentro de un pipeline de bytes, por ejemplo en entornos aislados donde no se instalan librerias criptograficas.
- **Generacion de identidades y host-keys en entornos restringidos:** la derivacion de onion Tor v3 en unos 2 ms y la generacion de host-keys Ed25519 son utiles para aprovisionamiento automatizado de nodos Tor en entornos sin binarios `tor` y `openssl` disponibles.
- **Agentes con memoria estructurada bidireccional (xMemory):** el decoupling de mensajes en eventos, componentes y grupos, junto con recuperacion top-down, permite construir agentes que destaquen valores obsoletos y reduzcan el contexto enviado al LLM, mejorando precaucion y eficiencia respecto a RAG plano en memoria de conversaciones largas.
- **Verificacion de integridad byte a byte:** la precision exacta (276/276 en retenido) en eco y tramas permite usar el modelo para comprobaciones deterministas de flujos binarios en pipelines de datos o pruebas de regresion.
- **Procesamiento de audio y imagen sin capa multimodal:** al operar sobre bytes, admite carga de PNG, WAV o MP4 codificados como bytes y puede utilizarse para tareas de clasificacion o check de integridad de flujos de nivel bajo sin modelos auxiliares.
- **Prototipos de agentes con memoria persistente:** DeltaRAM guarda y sobrescribe notas persistentes, sincronizables entre maquinas, lo que sirve de base para prototipar agentes que conservan estado mas alla de la ventana de contexto.

## Benchmarks y rendimiento

Resultados auto-reportados en la model card (sin verificador externo):

| Metrica | Resultado |
|---|---|
| Match exacto en retenido (semilla 3003, 276 ejemplos) | 276/276 (100%) |
| Desglose por tarea | echo 40/40, frame 40/40, bt_hs 40/40, bt_msg 36/36, tracker 40/40, ctx 40/40, ack 40/40 |
| Perdida objetivo | 0,00194 nats |
| Perplejidad | 1,00194 |
| Precision de token objetivo | 99,98% |
| Estr\xe9s de eco con doble byte plantado | 300/300 |
| Throughput en Radeon 8060S (Vulkan) | 1.074 tok/s |
| Tor v3 por identidad | ~2 ms |
| xMemory frente a mejor RAG plano | 2,83-4,49x throughput equivalente, +36,1 puntos de precision (un chat sintetico, semilla 42, 36 preguntas) |
| Reconstruccion holografica | 100% exacta hasta 64 B |
| Precision de byte con 60% de slots danados | 98,4% |
| Cosine de almacenamiento multimodal cruzado | 1,0 |
| Gates | 1-5 y 7 PASS (ejecucion propia), 6 medido y descartado |

No hay comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks estandar, y el autor reconoce que el reindice de especificaciones se encuentra en 234 pass / 55 partial / 22 miss / 2 blocked y que el benchmark de throughput Vulkan en hardware real aun esta pendiente para el modelo Userland 9B.

## Requisitos de hardware

- El checkpoint de 26,4 MB y 6,6 M de parametros cabe en VRAM trivial: decenas de megabytes en f32 y aun menos cuantizado, por lo que cabe en practicamente cualquier GPU de consumo, integrada o incluso procesada solo en CPU.
- Se ha ejecutado en un AMD Radeon 8060S integrada en un ASUS ROG Flow Z13 GZ302EA con Ryzen AI MAX+ 395, alcanzando 1.074 tok/s mediante Vulkan.
- Compatible con macOS (MLX en M5 Pro y M3 Pro) y con Windows/AMD mediante NumPy puro.
- Exportacion a GGUF y ejecucion con llama.cpp Vulkan.
- La variante HoloIO Userland 9B (Qwen3.5-9B abliterado en Q4_K_M, 6.979.975.392 bytes) se ejecuto con el modelo montado en un `bwrap` como `/models/model.gguf`; esa variante requiere una GPU con suficiente VRAM para 9B en Q4, como la Radeon 8060S del ASUS ROG Flow Z13.
- No se documentan latencias absolutas por turno ni throughput bajo vLLM, TGI, Ollama o SGLang.

## Comparativa con modelos similares

Existen pocos modelos publicos comparables, ya que el enfoque de byte nativo con circuitos compilados es poco comun. A continuacion se comparan con referencias del mismo autor y con modelos de byte-level conocidos (los datos de los comparadores son no disponibles en la informacion proporcionada).

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| HoloIO-1 | 6,6 M | no disponible | Bytes nativos + circuitos en pesos + FHRR/VSA + DeltaRAM | MIT |
| HoloIO-2, HoloIO-3, HoloIO-4 | no disponible | no disponible | Variantes de la misma linea HoloIO Lab | no disponible |
| Qwen4-35B-A3B-HoloIO-Specialists | no disponible | no disponible | Especialistas HoloIO sobre Qwen4 MoE | no disponible |
| Qwen3.5-0.8B-HoloIO-Specialists | no disponible | no disponible | Especialistas HoloIO sobre Qwen3.5 0.8B | no disponible |

No se dispone de datos publicados de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un prototipo de investigacion; la model card reconoce que no hay verificador externo y que la moneda no ha sido emitida, de modo que los resultados de benchmarks son auto-reportados.
- No existe documentacion sobre sesgos, uso de datos de entrenamiento eticos ni evaluaciones de seguridad; no se recomienda su uso en produccion con usuarios finales.
- La longitud de contexto no esta publicada, lo que impide garantizar comportamiento en conversaciones largas.
- La salida a nivel de byte carece de tokenizador y no se ha validado para idiomas naturales; no es util como generador de texto generalista en castellano ni en otros idiomas.
- La arquitectura de circuitos compilados en los pesos puede tener un alcance limitado a los algoritmos implementados; no hay evidencia de generalizacion a protocolos o criptografia no entrenados.
- Los resultados de xMemory se obtuvieron sobre un unico chat sintetico (semilla 42, 36 preguntas), por lo que no garantizan generalizacion.
- La licencia MIT permite uso comercial, pero la ausencia de evaluacion de robustez adversarial y de sesgo desaconseja su uso directo en produccion.
- Las tasas de 1.074 tok/s y ~2 ms por onion Tor se midieron en hardware y condiciones concretos; no hay mediciones independientes.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/staccs/HoloIO-1
- Coleccion HoloIO Lab: https://huggingface.co/collections/staccs/holoio-lab-6b23317ef521ad6f1d8c5e5e
- Modelos relacionados: [HoloIO-2](https://huggingface.co/staccs/HoloIO-2), [HoloIO-3](https://huggingface.co/staccs/HoloIO-3), [HoloIO-4](https://huggingface.co/staccs/HoloIO-4), [Qwen4 Specialists](https://huggingface.co/staccs/Qwen4-35B-A3B-HoloIO-Specialists), [Qwen3.5 Specialists](https://huggingface.co/staccs/Qwen3.5-0.8B-HoloIO-Specialists)
- Comprobacion en vivo (ACK): https://rpc.holosol.xyz/holoio/v1/run?task=ack&src=000000070040
- Script de verificacion: `scripts/verify_holoio1.py` (en el repositorio)
- Documentacion del autor: `code/`, `scripts/`, `evidence/`, `REPORT.md` (en el repositorio)
- Radio y sitio del autor: https://fullstacc.fun, https://fullstacc.fun/embed, https://fullstacc.fun/stream
