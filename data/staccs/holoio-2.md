# staccs/HoloIO-2

## Resumen

HoloIO-2 es un modelo de lenguaje de tipo transformer "byte-native" desarrollado por el autor staccs dentro del proyecto HoloIO Lab. Con 14.371.200 parámetros, está diseñado específicamente para tareas de E/S (I/O) a nivel de byte: protocolos de red como DNS, HTTP, BitTorrent, TCP ack, framing con prefijo de longitud o codificación bencode. No es un modelo de propósito general, sino un especialista compacto entrenado sobre un corpus cerrado de familias de tareas de protocolo.

El modelo combina un transformer estándar de 8 capas (dimensión 384, 6 cabezas, feed-forward 1024, longitud máxima 176) con un vocabulario de 272 tokens (256 bytes crudos más 16 tokens de control). Sobre esa base se empaquetan circuitos "in-weight" (`circ.*`), tensores holográficos FHRR/VSA (`holo.*`) y un componente DeltaRAM (`delta_ram.weight`) dentro de un único checkpoint safetensors de 97 tensores.

Su relevancia es experimental: demuestra un enfoque de memoria en pesos y representaciones vectoriales simbólicas (VSA/HRR) orientado a I/O verificable, con recibos Ed25519 y anclaje en Solana. El autor declara resultados auto-evaluados (90,37% exacto en semilla 7007) y reconoce explícitamente que no existe verificador externo ni benchmark de rendimiento en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer byte-native (8 capas, dim 384, 6 cabezas, FF 1024) con circuitos in-weight, tensores holograficos FHRR/VSA y DeltaRAM |
| Parametros totales | 14.371.200 (metadatos Hub: 15.719.300) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 176 tokens (max_len) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (operacion a nivel de byte, no orientada a lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 97 tensores, 62.886.874 bytes) |

Vocabulario: 272 tokens (256 bytes crudos + 16 tokens de control). Checkpoint sha256: `a25e76defa24ef5ab4e678c726c262b7fcf8f97a281f52bc1fe0baa123434890`.

## Arquitectura y entrenamiento

HoloIO-2 es un transformer byte-native de 8 capas con dimensión 384, 6 cabezas de atención y feed-forward de 1024. El vocabulario de 272 tokens (256 bytes más 16 de control) permite operar directamente sobre bytes sin tokenizador subword, lo que encaja con su dominio objetivo: manipulación exacta de tramas binarias y mensajes de protocolo. El checkpoint empaqueta 97 tensores: 75 pesos del modelo más 22 tensores extras de circuitos (`circ.*`), hologramas (`holo.*`) y DeltaRAM (`delta_ram.weight`), que actúan como memoria en pesos y representaciones vectoriales simbólicas.

El entrenamiento se realizó en tres fases: una fase inicial de 8.000 pasos sobre un Mac M5 Pro con corpus v2 y semilla de datos 1101; una fase de pulido (polish1) de 2.000 pasos con lr 8e-5 en una AMD Radeon 8060S vía DirectML; y una segunda fase de pulido (polish2) de 1.500 pasos con lr 5e-5, enfocada en las familias `dns_q`, `ctx`, `frame`, `http_resp` y `bt`. En total, 11.500 pasos de optimizador. El corpus v2 cubre las familias `ack`, `bt_ext`, `bt_hs`, `bt_msg`, `ctx`, `dns_q`, `echo`, `frame`, `http_req`, `http_resp` y `tracker`. No se menciona RLHF, DPO ni datos de entrenamiento de propósito general.

## Capacidades

- Generación de texto a nivel de byte para tareas de protocolo de red y E/S binaria.
- Resolución exacta de familias concretas: TCP ack, handshake de extensión BitTorrent, handshake de 68 bytes, framing peer wire, copia con prefijo de longitud, petición y respuesta HTTP/1.0 con cuerpo, y tracker bencode.
- Recuerdo de clave/valor dentro de la ventana de contexto (familia `ctx`), aunque con rendimiento débil (47,5% exacto).
- Generación de consultas DNS (familia `dns_q`), también con rendimiento parcial (50% exacto).
- Capacidad de eco de bytes (familia `echo`, 97,5% exacto).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo opera sobre bytes, no sobre texto natural.
- Integración con un sistema de recibos verificables Ed25519 y anclaje en Solana (HoloIO RPC), fuera del modelo en sí.

## Casos de uso

- Generación y validación de mensajes HTTP/1.0: el modelo produce peticiones y respuestas HTTP con cuerpo de forma exacta (40/40 en ambas familias en la semilla 7007), útil como generador de tramas de prueba en suites de fuzzing de servidores y proxies.
- Simulación de handshakes BitTorrent: genera handshakes de 68 bytes, handshakes de extensión y framing peer wire de forma exacta, adecuado para construir clientes o simuladores de pares en entornos de test sin depender de implementaciones completas.
- Construcción de consultas DNS: aunque con precisión del 50% (20/40), puede usarse como generador de consultas candidatas en pruebas de parsers DNS, siempre con validación posterior obligatoria.
- Framing con prefijo de longitud: la familia `frame` obtiene 40/40, por lo que el modelo sirve para generar tramas de longitud-prefijo en protocolos binarios personalizados durante pruebas de integración.
- Codificación de trackers bencode: la familia `tracker` obtiene 40/40, lo que permite generar respuestas de tracker en formato bencode para tests de clientes BitTorrent.
- Recuerdo de clave/valor en contexto corto: la familia `ctx` (19/40) puede emplearse como banco de pruebas para investigar mecanismos de memoria en pesos (DeltaRAM, hologramas FHRR/VSA) en modelos pequeños, no como componente de producción.
- Investigación en memoria en pesos y VSA/HRR: el empaquetado de circuitos `circ.*`, tensores `holo.*` y DeltaRAM en un único checkpoint lo convierte en una plataforma experimental para estudiar representaciones vectoriales simbólicas en transformers.

## Benchmarks y rendimiento

Resultados auto-evaluados en semilla retenida 7007 (per_task=40), según la model card:

| Tarea | Exacto | Notas |
|---|---:|---|
| ack | 40/40 | Aritmética de TCP ack |
| bt_ext | 40/40 | Handshake de extensión BitTorrent |
| bt_hs | 40/40 | Handshake de 68 bytes |
| bt_msg | 36/36 | Framing peer wire |
| ctx | 19/40 | 47,5%, recuerdo clave/valor débil |
| dns_q | 20/40 | 50%, error off-by-one en longitud de etiqueta |
| echo | 39/40 | 97,5%, un byte perdido |
| frame | 40/40 | Copia con prefijo de longitud |
| http_req | 40/40 | Petición HTTP/1.0 |
| http_resp | 40/40 | Respuesta HTTP/1.0 con cuerpo |
| tracker | 40/40 | Tracker bencode |
| **Total** | **394/436 = 90,37%** | byte loss 0,00775 nats, ppl 1,00778, precisión de token objetivo 99,673% |

La versión inicial pre-polish (semilla 3003) obtuvo 391/436 = 89,68%. El autor indica que los resultados son auto-evaluados y que no existe verificador externo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 14,37M de parámetros y un checkpoint de 62,9 MB, la huella en memoria es mínima y cabe en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en un Mac M5 Pro y en una AMD Radeon 8060S vía DirectML, lo que indica soporte para hardware Apple y AMD.
- Cabe en GPU consumer: sí, por tamaño (menos de 100 MB de pesos en precisión nativa).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería es `custom` y el autor menciona un entorno propio ("HoloIO Userland") y un RPC en `rpc.holosol.xyz`.
- Latencia y throughput estimados: no disponibles; el autor reconoce que el benchmark de throughput en Vulkan sobre hardware real está pendiente.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (transformers byte-native especializados en protocolos de red con memoria en pesos y VSA/HRR). El propio autor lista otros modelos de su colección (HoloIO-1, HoloIO-3, HoloIO-4, Qwen4-35B-A3B-HoloIO-Specialists, Qwen3.5-0.8B-HoloIO-Specialists), pero no se aportan datos de rendimiento de esos modelos para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Resultados auto-evaluados: el autor declara explícitamente "No outside verifier yet · Coin not minted" y que las gates 1-5 y 7 son auto-ejecutadas, con la gate 6 medida y descartada.
- Precisión no exacta en varias familias: `ctx` (47,5%) y `dns_q` (50%) tienen tasas de acierto bajas, con errores off-by-one en longitud de etiqueta DNS y recuerdo clave/valor débil. El autor admite "not exact (weak families remain)".
- Ventana de contexto muy corta: 176 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Dominio muy restringido: no es un modelo de propósito general; no se documentan capacidades de lenguaje natural, razonamiento, código general ni matemáticas.
- Idiomas soportados: no disponibles; opera a nivel de byte.
- Riesgo de alucinación: no evaluado de forma estándar; en tareas de protocolo, los errores de byte producen tramas inválidas, lo que exige validación externa en cualquier uso real.
- Licencia MIT: permite uso comercial, pero el modelo depende de un ecosistema propietario/experimental (RPC `rpc.holosol.xyz`, anclaje en Solana) cuyas condiciones no se detallan.
- Benchmark de rendimiento en hardware real pendiente (Vulkan), según el propio autor.
- Estado del proyecto: el reindexado de especificaciones se reporta como 234 pass / 55 partial / 22 miss / 2 blocked, lo que indica componentes incompletos.
- No se documentan sesgos conocidos ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/HoloIO-2
- Colección HoloIO Lab: https://huggingface.co/collections/staccs/holoio-lab-6b23317ef521ad6f1d8c5e5e
- HoloIO-1: https://huggingface.co/staccs/HoloIO-1
- HoloIO-3: https://huggingface.co/staccs/HoloIO-3
- HoloIO-4: https://huggingface.co/staccs/HoloIO-4
- Qwen4 Specialists: https://huggingface.co/staccs/Qwen4-35B-A3B-HoloIO-Specialists
- Qwen3.5 Specialists: https://huggingface.co/staccs/Qwen3.5-0.8B-HoloIO-Specialists
- RPC de verificación HoloIO: https://rpc.holosol.xyz/holoio/v1/run?task=ack&src=000000070040
- Script de verificación (referenciado en la model card): `scripts/verify_holoio1.py`
- Sitio del autor (radio y player): https://fullstacc.fun
