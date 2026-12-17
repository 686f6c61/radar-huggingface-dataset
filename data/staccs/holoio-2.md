# staccs/HoloIO-2

## Resumen

HOLOIO-2 es un modelo de generacion de texto de tipo byte-level desarrollado por el autor independiente staccs. Con 14,37 millones de parametros aprendidos (dim 384, 8 capas, 6 cabezas, FF 1024, longitud maxima 176), esta disenado especificamente para tareas de E/S (I/O) a nivel de byte: conversion de nombres de dominio a QNAME de DNS, generacion de peticiones y respuestas HTTP/1.0, y creacion de diccionarios de handshake extendido BitTorrent. No utiliza tokenizador: opera directamente sobre bytes con un vocabulario de 272 simbolos (256 tokens de byte mas 16 tokens de control).

El modelo se entrena desde cero sobre transcripciones sinteticas de bytes, sin partir de ningun modelo frontera. Su relevancia radica en que demuestra un enfoque alternativo a los LLM convencionales: en lugar de predecir tokens de lenguaje natural, aprende protocolos de red en su representacion binaria exacta, con una evaluacion held-out de 89,68% de coincidencia exacta (391/436 ejemplos). La revision incluye un pulido de 2000 pasos en GPU AMD Radeon 8060S mediante torch-directml, ademas de circuitos compilados en pesos y un organo holografico FHRR/VSA independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | holoio_byte_llama (transformer byte-level con organos compilados) |
| Parametros totales | 14.371.200 aprendidos (15.719.300 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 176 tokens de byte (max_len) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo byte-level, sin tokenizador) |
| Licencia | MIT |
| Formato de pesos | safetensors (97 tensores, 62,9 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo byte-level con dimension 384, 8 capas, 6 cabezas de atencion, 6 cabezas KV y capa feed-forward de 1024. El vocabulario es de 272 simbolos (256 tokens de byte mas 16 de control) y no emplea tokenizador. El checkpoint incluye pesos aprendidos, circuitos compilados (`circ.*`), un organo holografico FHRR/VSA independiente (`holo.*`) y una matriz `delta_ram.weight` de 1024x32. Los circuitos compilados, el holograma y DeltaRAM son organos de pesos fijos, no aprendidos por gradiente.

El entrenamiento se realizo en tres fases: una fase 1 en un Mac M5 Pro con 8000 pasos sobre el corpus v2 (batch 48, max_len 176, perdida 0,005); un pulido 1 en una AMD Radeon 8060S via torch-directml con 2000 pasos (63,4 muestras/s, batch 16, lr 8e-5, 504,6 s) dirigido a las tareas debiles (dns_q, http_resp, frame, ctx); y un pulido 2 focalizado en ctx/dns_q/frame/bt_msg que seguia en entrenamiento al empaquetar esta revision. No se realizo barrido de hiperparametros. El autor declara explicitamente que no esta construido sobre leCore ni cuenta con su respaldo.

## Capacidades

- Generacion de bytes exactos para tareas de red: DNS QNAME, peticiones HTTP/1.0 GET, respuestas HTTP/1.0 200 OK y handshake extendido BitTorrent (ut_metadata).
- Tareas v1 de byte: ack, echo, frame, tracker, bt_hs, bt_msg y ctx (recall de clave/valor en contexto).
- Comandos de runtime: `CMD_DNS_Q=0x14`, `CMD_HTTP_REQ=0x15`, `CMD_HTTP_RESP=0x16`, `CMD_BT_EXT=0x17`, ademas de los comandos v1.
- Circuitos compilados en pesos para SHA, Ed25519, Tor y wire.
- Organo holografico FHRR/VSA y DeltaRAM para memoria asociativa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (operacion a nivel de byte, sin modelado linguistico).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de consultas DNS en un resolver o proxy: el modelo convierte un nombre de dominio ASCII en su representacion QNAME wire (etiquetas con prefijo de longitud y cero raiz) en un solo paso, util para construir paquetes DNS sinteticos en pruebas de red.
- Construccion de peticiones HTTP/1.0 en herramientas de diagnostico: a partir de una ruta en bytes, emite la peticion GET completa, adecuado para clientes ligeros o generadores de trafico de prueba.
- Sintesis de respuestas HTTP/1.0 200 OK para servidores de simulacion: genera respuestas validas a partir de un cuerpo en bytes, util en entornos de test y fuzzing de parsers.
- Generacion de handshakes extendidos BitTorrent: convierte un peer_id de 20 bytes en el diccionario bencode de ut_metadata, aplicable en clientes o simuladores de BitTorrent.
- Evaluacion de parsers y validadores de protocolo: al producir trafico de red byte-exacto, sirve como generador de casos para probar robustez de implementaciones DNS, HTTP o BitTorrent.
- Demostracion de modelos byte-level sin tokenizador: util en investigacion para estudiar el aprendizaje de protocolos binarios con modelos pequenos (14,37 M de parametros) entrenados desde cero.
- Daemon de red local: el runtime expone un daemon UDP/TCP (`--udp-port 17410 --tcp-port 17411`) que puede desplegarse como servicio de generacion de bytes de protocolo en una maquina local.

## Benchmarks y rendimiento

Evaluacion held-out sobre corpus v2 (semilla 3003, 436 ejemplos): 391/436 coincidencia exacta = 89,68%; perdida objetivo 0,00742 nats, perplejidad 1,00744, precision de token objetivo 99,71%.

| Tarea | Exacto | Tarea | Exacto |
|---|---:|---|---:|
| ack | 40/40 | http_req | 40/40 |
| bt_ext | 40/40 | http_resp | 40/40 |
| bt_hs | 40/40 | tracker | 40/40 |
| echo | 40/40 | bt_msg | 35/36 (97,2%) |
| frame | 39/40 (97,5%) | ctx | 20/40 (50%) |
| dns_q | 17/40 (42,5%) | | |

Las pruebas unitarias de runtime v2 pasan 5/5 sobre el snapshot del pulido 1 (`evidence/v2_unit_tests.json`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 62,9 MB en safetensors; con 14,37 M de parametros, la inferencia cabe holgadamente en menos de 1 GB de memoria, incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; el autor entreno el pulido en una AMD Radeon 8060S via torch-directml y ejecuta en macOS con MLX.
- Cabe en cualquier GPU consumer y en CPU: si, por el tamano reducido del modelo.
- Opciones de despliegue: runtime propio HOLOIO (`python -m holoio.daemon`), MLX en macOS, NumPy puro en Windows/AMD. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: durante el entrenamiento se registraron 63,4 muestras/s en AMD Radeon 8060S (batch 16); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. HOLOIO-2 es un modelo byte-level especializado en protocolos de red de 14,37 M de parametros, sin equivalentes directos documentados en la ficha. Como referencia de la misma familia, el autor menciona HOLOIO-1 (modelo anterior de la misma linea, con runtime compartido), pero no se aportan especificaciones comparativas detalladas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HOLOIO-2 | 14,37 M | 176 | MIT | Hugging Face (staccs/HoloIO-2) |
| HOLOIO-1 | no disponible | no disponible | MIT (segun coleccion) | Hugging Face (coleccion holoio-lab) |
| Alternativas byte-level | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tareas debiles declaradas por el autor: ctx (recall de clave/valor en contexto) con 50% y dns_q con 42,5% de coincidencia exacta; no deben usarse en produccion sin validacion adicional.
- El pulido 2 estaba en entrenamiento al empaquetar la revision; las metricas publicadas corresponden al pulido 1 y pueden cambiar.
- Entrenado exclusivamente sobre transcripciones sinteticas de bytes (tareas v1 y v2); no se ha fine-tuneado desde un modelo frontera, por lo que su generalizacion fuera de las tareas de protocolo es limitada.
- Longitud de contexto muy reducida (176 tokens de byte), insuficiente para conversaciones o documentos largos.
- Sin tokenizador ni modelado linguistico: no es adecuado para generacion de texto en lenguaje natural ni tareas multilingues.
- Los circuitos compilados, el holograma FHRR/VSA y DeltaRAM son organos de pesos fijos no aprendidos por gradiente; su comportamiento no se deriva del entrenamiento.
- El autor declara explicitamente que no debe reclamarse SOTA ni compatibilidad con leCore.
- Licencia MIT: permite uso comercial, pero el modelo no incluye garantias de correccion en protocolos reales; validar siempre las salidas byte-exactas antes de integrarlas en sistemas de red.
- Riesgo de alucinacion en tareas fuera de distribucion: al generar bytes directamente, las salidas incorrectas pueden producir paquetes malformados sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/HoloIO-2
- Coleccion HoloIO Lab: https://huggingface.co/collections/staccs/holoio-lab-6b23317ef521ad6f1d8c5e5e
- Documentacion de procedencia (referenciada): `docs/LECORE_PROVENANCE.md` en HoloIO-1
- Evidencia de pruebas unitarias (referenciada): `evidence/v2_unit_tests.json`
