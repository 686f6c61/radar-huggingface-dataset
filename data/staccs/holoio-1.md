# staccs/HoloIO-1

## Resumen

HoloIO-1 es un modelo experimental de generación de texto desarrollado por staccs, publicado en Hugging Face bajo licencia MIT. A diferencia de los modelos basados en tokenizadores BPE o SentencePiece, HoloIO-1 opera directamente sobre bytes crudos: su vocabulario consta de 272 tokens (256 bytes más 16 tokens de control), lo que le permite procesar sin capas de adaptación cualquier flujo de datos, incluidos texto, imágenes PNG, audio WAV, vídeo MP4, paquetes TCP/UDP o identidades Tor onion.

El checkpoint combina tres componentes en un único archivo safetensors de aproximadamente 26,4 MB: una base neuronal de 5,25 millones de parámetros entrenada desde cero sobre transcripciones de flujos de bytes, un conjunto de circuitos compilados directamente en los pesos (tensores `circ.*`, estilo qwenputer) que implementan funciones criptográficas y de red como SHA-256, Ed25519, checksums RFC-1071 o constructores de paquetes IPv4/TCP/UDP, y un órgano holográfico basado en FHRR/VSA de 2048 dimensiones junto con una memoria DeltaRAM de 1024×32.

Su relevancia radica en que propone una arquitectura alternativa para agentes y memoria de agente: en lugar de depender de herramientas externas de protocolo o criptografía en tiempo de inferencia, el modelo integra esas operaciones en los propios pesos y añade un mecanismo de memoria persistente (xMemory) que, según el autor, supera a RAG plano en precisión y consumo de tokens. El proyecto se presenta como verificable mediante recibos Ed25519, aunque el propio autor reconoce que aún no existe un verificador externo independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal byte-level denominada `holoio_byte_llama` con circuitos compilados en pesos (`circ.*`) y órgano holográfico FHRR/VSA (`holo.*`) más DeltaRAM (`delta_ram.weight`, 1024×32) |
| Parametros totales | 6.602.500 (metadatos del Hub); la base neuronal aprendida declara 5,25 M de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exportación a GGUF; el autor menciona Q4_K_M para el modelo Userland 9B asociado, no para HoloIO-1 |
| Idiomas soportados | No disponible (el modelo opera sobre bytes crudos, sin tokenizador ni lista declarada de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de ~26,4 MB); exportación a GGUF / llama.cpp Vulkan; ejecución en MLX y NumPy puro |

## Arquitectura y entrenamiento

HoloIO-1 se estructura en tres capas dentro de un mismo checkpoint. La capa base es una red neuronal de 5,25 M de parámetros con vocabulario de 272 tokens (256 bytes crudos más 16 de control), entrenada desde cero sobre transcripciones de flujos de bytes que cubren tareas de eco, tramas con longitud prefijada, handshake y mensajes de BitTorrent, tracker en bencode, recuperación en contexto y aritmética de ACK de TCP, con extensiones v2 para DNS, HTTP y `bt_ext`. La segunda capa son circuitos compilados en pesos (`circ.*`, estilo qwenputer) que implementan SHA-256/512/1/SHA3, Base32, Ed25519, derivación de identidades Tor v3, checksum RFC-1071, constructores de paquetes IPv4/TCP/UDP y ficheros de host-key Ed25519. La tercera capa es un códec holográfico FHRR (complex-phasor VSA) de 2048 dimensiones con operaciones bind/unbind/bundle/cleanup y sonda de daño de slots, junto con DeltaRAM, que permite lecturas one-hot `q @ M`, sobrescrituras por regla delta y memoria temporal o persistente.

El entrenamiento se distribuyó en tres máquinas: mac1 M5 Pro (8.000 pasos), mac2 M3 Pro (4.000 pasos) y mac1 con pulido dirigido (1.500 + 2.000 pasos), sumando 15.500 pasos en total. El autor indica que los mismos pesos se ejecutan de forma byte-idéntica en MLX (macOS) y en NumPy puro (Windows/AMD), y que se exportan a GGUF para llama.cpp con Vulkan. No se documentan en la información disponible detalles sobre el dataset completo, el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Procesamiento byte-native sin tokenizador: acepta y genera bytes crudos de cualquier modalidad (texto, PNG, WAV, MP4, paquetes TCP/UDP, identidades Tor onion, filas de memoria).
- Generación de texto y tareas de eco y recuperación en contexto (in-context recall).
- Circuitos criptográficos integrados en pesos: SHA-256/512/1/SHA3, Base32, Ed25519 y derivación de identidades Tor v3.
- Constructores de red en pesos: paquetes IPv4/TCP/UDP, checksum RFC-1071 y ficheros de host-key Ed25519.
- Protocolos de red: handshake y mensajes de BitTorrent, tracker en bencode, DNS y HTTP (extensiones v2).
- Memoria holográfica FHRR/VSA: bind, unbind, bundle, cleanup y sonda de daño de slots, con roundtrip exacto al 100 % para cargas de hasta 64 bytes y 98,4 % de precisión de byte con 60 % de slots dañados.
- Memoria DeltaRAM: lecturas one-hot, sobrescrituras por regla delta y checkpoint temporal o persistente.
- xMemory para memoria de agente: desacoplamiento y agregación de mensajes crudos en eventos locales, componentes de memoria y grupos de alto nivel, con recuperación top-down.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso general ni modo thinking en la información disponible.

## Casos de uso

- Agentes autónomos con memoria persistente: el modelo puede gestionar la memoria de un agente mediante xMemory y DeltaRAM, decidiendo qué recuerdos sobrescribir y cuáles recuperar, lo que según el autor reduce el consumo de tokens frente a RAG plano.
- Generación y verificación de identidades Tor v3: los circuitos Ed25519 y Tor v3 integrados permiten derivar identidades onion en aproximadamente 2 ms por identidad, y las claves generadas son aceptadas por `tor 0.4.9.8` real.
- Automatización de protocolos de red: el modelo puede construir y validar paquetes IPv4, TCP y UDP, checksums RFC-1071 y mensajes de BitTorrent sin depender de bibliotecas externas como scapy.
- Procesamiento de flujos binarios heterogéneos: al operar sobre bytes crudos, puede analizar cabeceras PNG, tramas WAV o contenedores MP4 sin capas de adaptación específicas por modalidad.
- Firma y verificación de recibos: los circuitos SHA-256/512 y Ed25519 permiten generar recibos verificables, como el recibo Ed25519 del endpoint `/holoio/v1/run` que el autor propone como comprobación en vivo.
- Investigación en arquitecturas VSA y memoria asociativa: el códec FHRR de 2048 dimensiones con sonda de daño de slots sirve como banco de pruebas para estudiar robustez de memorias holográficas frente a corrupción.
- Inferencia en hardware de consumo: con 6,6 M de parámetros y exportación a GGUF, el modelo puede ejecutarse en GPU integradas y portátiles; el autor reporta 1.074 tok/s en una AMD Radeon 8060S con Vulkan.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Exact match en held-out (seed 3003, 276 ejemplos) | 276/276 (100 %) |
| Echo | 40/40 |
| Frame | 40/40 |
| BitTorrent handshake | 40/40 |
| BitTorrent mensajes | 36/36 |
| Tracker bencode | 40/40 |
| Recuperación en contexto | 40/40 |
| ACK TCP | 40/40 |
| Loss objetivo | 0,00194 nats |
| Perplejidad | 1,00194 |
| Precisión de token objetivo | 99,98 % |
| Estrés de eco con doble byte plantado | 300/300 |
| Roundtrip holográfico exacto | 100 % para cargas ≤64 B |
| Precisión de byte con 60 % de slots dañados | 98,4 % |
| Cosino de almacenamiento cross-modal | 1,0 |
| Throughput en AMD Radeon 8060S (Vulkan) | 1.074 tok/s |
| xMemory frente a mejor RAG plano | 2,83–4,49× throughput-equivalente y +36,1 puntos de precisión |

El autor advierte que las puertas de verificación 1–5 y 7 son auto-ejecutadas, que la puerta 6 se midió y descartó, y que no existe todavía un verificador externo. El benchmark de throughput en Vulkan sobre hardware real está pendiente de confirmación según la propia model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 6,6 M de parámetros y un checkpoint de ~26,4 MB, la huella de inferencia es mínima y cabe en cualquier GPU moderna.
- GPU recomendadas: el autor reporta ejecución en AMD Radeon 8060S (Ryzen AI MAX+ 395, ASUS ROG Flow Z13 GZ302EA) con Vulkan a 1.074 tok/s; también se ejecuta en Apple Silicon (M5 Pro y M3 Pro) vía MLX y en CPU con NumPy puro.
- Cabe en GPU de consumo: sí, con margen amplio; no se documentan requisitos mínimos específicos.
- Opciones de despliegue: llama.cpp con Vulkan (exportación GGUF), MLX en macOS, NumPy puro en Windows/AMD, y el runtime propio de HoloIO con servidor RPC (`rpc.holosol.xyz`).
- Latencia y throughput: 1.074 tok/s en Radeon 8060S con Vulkan; ~2 ms por derivación de identidad Tor v3; el resto de latencias no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloIO-1 | 6,6 M | No disponible | Byte-level con circuitos en pesos, VSA y DeltaRAM | MIT | Hugging Face (`staccs/HoloIO-1`) |
| HoloIO-2 / HoloIO-3 / HoloIO-4 | No disponible | No disponible | Variantes de la misma familia HoloIO | No disponible | Hugging Face (misma colección) |
| Qwen3.5-0.8B-HoloIO-Specialists | No disponible | No disponible | Especialistas HoloIO sobre Qwen3.5-0.8B | No disponible | Hugging Face |
| Qwen4-35B-A3B-HoloIO-Specialists | No disponible | No disponible | Especialistas HoloIO sobre Qwen4-35B-A3B | No disponible | Hugging Face |

No se han publicado en la información disponible comparativas con modelos byte-level de propósito general ni con alternativas de memoria de agente (por ejemplo, sistemas RAG o bases vectoriales), más allá de la comparación interna de xMemory frente a RAG plano.

## Limitaciones y advertencias

- Modelo experimental de muy pequeño tamaño (6,6 M de parámetros): no es un modelo de propósito general y sus capacidades se limitan a las tareas de bytes y protocolos para las que fue entrenado.
- No se documentan sesgos conocidos, pero tampoco se ha realizado una evaluación de sesgos ni de seguridad.
- Riesgo de alucinación no evaluado; el autor solo reporta exactitud en tareas cerradas y verificables.
- Longitud de contexto no disponible, lo que impide planificar despliegues con ventanas largas.
- Idiomas soportados no disponibles; al operar sobre bytes crudos, el comportamiento multilingüe no está caracterizado.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Verificación auto-ejecutada: las puertas 1–5 y 7 son PASS según el propio autor, la puerta 6 se midió y descartó, y no existe verificador externo independiente. El autor indica explícitamente "No outside verifier yet · Coin not minted".
- El benchmark de throughput en Vulkan sobre hardware real está pendiente de confirmación, según la propia model card.
- El modelo se distribuye con `library_name: custom`, lo que implica que no es compatible con las tuberías estándar de Transformers y requiere el runtime propio del proyecto.
- La model card incluye enlaces promocionales (radio en streaming, endpoints RPC, referencias a Solana) que no forman parte de la funcionalidad del modelo y deben tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/HoloIO-1
- Colección HoloIO Lab: https://huggingface.co/collections/staccs/holoio-lab-6b23317ef521ad6f1d8c5e5e
- HoloIO-2: https://huggingface.co/staccs/HoloIO-2
- HoloIO-3: https://huggingface.co/staccs/HoloIO-3
- HoloIO-4: https://huggingface.co/staccs/HoloIO-4
- Qwen4-35B-A3B-HoloIO-Specialists: https://huggingface.co/staccs/Qwen4-35B-A3B-HoloIO-Specialists
- Qwen3.5-0.8B-HoloIO-Specialists: https://huggingface.co/staccs/Qwen3.5-0.8B-HoloIO-Specialists
- Comprobación en vivo del endpoint HoloIO: https://rpc.holosol.xyz/holoio/v1/run?task=ack&src=000000070040
- Script de verificación: `scripts/verify_holoio1.py` (incluido en el repositorio del modelo)
- Radio FullStacc (enlace promocional incluido en la model card): https://fullstacc.fun
