# staccs/HoloIO-1

## Resumen

HoloIO-1 es un modelo experimental de generacion de texto desarrollado por el usuario staccs, publicado en Hugging Face bajo licencia MIT. Se trata de un transformer a nivel de byte de pequeno tamano (5,25 millones de parametros aprendidos, 6,6 millones contando los tensores compilados) con un vocabulario de 272 tokens: 256 bytes crudos mas 16 tokens de control. Su proposito no es el lenguaje natural, sino el procesamiento de flujos de bytes de protocolos de red y criptografia directamente como entrada y salida.

El modelo combina un transformer entrenado desde cero sobre transcripciones sinteticas de tareas de E/S a nivel de byte con circuitos compilados en los pesos (estilo qwenputer) que implementan funciones exactas como SHA-256, SHA-512, SHA-1, SHA3-256, Base32, Ed25519, derivacion de direcciones Tor v3 y checksums RFC-1071. Ademas incorpora una capa holografica FHRR de 2048 dimensiones inspirada en leCore y una memoria DeltaRAM de 1024x32 incrustada en los pesos.

Es relevante como prueba de concepto de arquitecturas hibridas donde parte del comportamiento se aprende por gradiente y parte se compila como circuitos fijos en el checkpoint, con ejecucion en MLX (macOS) y NumPy puro (Windows/Linux/AMD). Su alcance es acotado y experimental: no es un modelo de proposito general ni compite con LLM conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de byte (holoio_byte_llama) con circuitos compilados en pesos, capa holografica FHRR y DeltaRAM |
| Parametros totales | 6.602.500 (5,25 M aprendidos + tensores de circuitos/holograma/DeltaRAM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento); no se especifica ventana de inferencia mayor |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (el modelo opera sobre bytes crudos, no sobre texto natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (79 tensores: embed, blocks, final_norm, lm_head, circ.*, holo.*, delta_ram.weight) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only a nivel de byte con vocabulario de 272 tokens (256 valores de byte mas 16 tokens de control como BOS, EOS, SEP y marcadores de tarea). Sobre esa base se anaden tres componentes: circuitos compilados en pesos (`circ.*`) que implementan funciones criptograficas y de protocolo de forma exacta y sin librerias externas en la ruta de inferencia; una capa holografica FHRR de 2048 dimensiones (`holo.*`) con codebook, posiciones y clave de chunk; y una DeltaRAM (`delta_ram.weight`, matriz 1024x32) con lecturas one-hot mediante `q @ M` y escrituras por regla delta, con filas persistentes y temporales.

El entrenamiento se realizo desde cero sobre un corpus sintetico de transcripciones de flujos de bytes con el formato `[BOS][TASK][SEP]<target bytes>[EOS]` para siete tareas: `echo`, `frame` (prefijo de longitud), `bt_hs` (handshake de BitTorrent), `bt_msg` (mensajes peer wire de tipos 0-8), `tracker` (respuesta bencode), `ctx` (recuerdo en contexto) y `ack` (secuencia TCP a ack+1). Se ejecuto en tres fases distribuidas entre un Mac M5 Pro (8000 pasos), un Mac M3 Pro (4000 pasos) y un pulido final en el M5 Pro (1500 pasos de pares de bytes dobles y 2000 pasos de pares echo+frame), con un total de 15.500 pasos, batch 64, longitud maxima 128 y optimizador AdamW con warmup y decaimiento coseno.

## Capacidades

- Generacion de secuencias de bytes exactas para tareas de eco, framing con prefijo de longitud y recuerdo en contexto.
- Implementacion en pesos de funciones de hash y codificacion: SHA-256, SHA-512, SHA-1, SHA3-256, Base32 y checksum de internet RFC-1071, verificadas contra hashlib, base64 y scapy.
- Derivacion completa de identidades Tor v3 (Ed25519, checksum y hostname) en pesos; las claves generadas fueron aceptadas por Tor 0.4.9.8 real en modo offline.
- Sintesis de paquetes IPv4/TCP (SYN a SYN-ACK) y datagramas IPv4/UDP con checksums validos, verificados con scapy.
- Mensajes de protocolo BitTorrent: handshake y mensajes peer wire de tipos 0 a 8, mas respuestas bencode de tracker, validados estructuralmente.
- Memoria DeltaRAM con escritura por regla delta y persistencia entre checkpoints y nodos.
- Almacenamiento y recuperacion holografica multimodal (texto, PNG, WAV, MP4, binario) con recuperacion exacta hasta 64 bytes y tolerancia al 60 % de dano en slots.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues en lenguaje natural.

## Casos de uso

- Validacion de implementaciones criptograficas: el modelo puede actuar como oraculo de referencia para comparar hashes SHA-256/SHA-512/SHA3-256 y checksums RFC-1071 generados por circuitos en pesos frente a librerias estandar, util en pruebas de conformidad.
- Generacion de identidades Tor v3 offline: permite derivar claves Ed25519 y hostnames `.onion` sin dependencias externas, adecuado para entornos air-gapped o pruebas de integracion con Tor en modo `DisableNetwork 1`.
- Pruebas de protocolo BitTorrent: sintetiza handshakes, mensajes peer wire y respuestas bencode de tracker para construir fixtures de test reproducibles en suites de validacion de clientes BitTorrent.
- Simulacion de trafico TCP/UDP: genera paquetes IPv4/TCP SYN y SYN-ACK o datagramas UDP con checksums validos para alimentar parsers y fuzzers de red sin captura con sockets crudos.
- Memoria persistente en pesos para agentes ligeros: la DeltaRAM permite almacenar y recuperar pares clave-valor entre reinicios del proceso, util en demostraciones de memoria en pesos verificable por SHA-256 del checkpoint.
- Recuperacion holografica tolerante a errores: la capa FHRR recupera contenido exacto con hasta un 60 % de slots danados, aplicable a experimentos de almacenamiento asociativo multimodal con sondas parciales.
- Despliegue en clúster heterogeneo: el runtime funciona en MLX (macOS) y NumPy puro (Windows/Linux/AMD) con paridad byte a byte en salidas greedy, lo que permite probar comunicacion entre nodos via LAN, Tailscale o Tor.

## Benchmarks y rendimiento

Validacion held-out con semilla 3003 sobre 276 ejemplos:

| Tarea | Exactos | Tarea | Exactos |
|---|---:|---|---:|
| echo | 40/40 | tracker | 40/40 |
| frame | 40/40 | ctx | 40/40 |
| bt_hs | 40/40 | ack | 40/40 |
| bt_msg | 36/36 | Total | 276/276 (100 %) |

Metricas adicionales: loss objetivo 0,00194 nats, perplejidad 1,00194, precision de token objetivo 99,98 %, y 300/300 en la prueba de estres de pares de bytes dobles en echo.

Rendimiento de componentes: la capa holografica FHRR alcanza recuperacion exacta del 100 % hasta 64 bytes, con capacidad 1,0 para 32/64/96 bytes, 0,45 para 128 bytes y 0,0 para 192 bytes; con un 60 % de slots danados mantiene 98,4 % de precision por byte. La prueba E2E en clúster (mac1 M5 Pro con MLX, mac2 M3 Pro con MLX, AMD Ryzen AI Max+ 395 con NumPy) supero 13/13 comprobaciones en cada nodo y 30/30 sondas cruzadas, con 653 peticiones en logs de daemon y 0 errores. La paridad MLX frente a NumPy greedy fue de 8/8.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para los pesos en safetensors (6,6 millones de parametros en precision de 32 bits serian aproximadamente 26 MB, mas overhead del runtime); no se publican cifras oficiales.
- GPU recomendadas: no se documenta ninguna GPU dedicada; el modelo esta pensado para CPU via NumPy y para Apple Silicon via MLX.
- Cabe en cualquier GPU consumer y en CPU modesta; el limite practico es el backend, no la memoria.
- Opciones de despliegue: runtime propio `holoio` con backend MLX (macOS) o NumPy puro (Windows/Linux/AMD); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en MLX, tareas de generacion multi-token tardan aproximadamente 10-180 ms; en NumPy puro, aproximadamente 0,1-1,5 s. Los circuitos compilados se ejecutan en milisegundos en todos los nodos. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada; HoloIO-1 no es un LLM de proposito general y su propuesta (transformer de byte con circuitos criptograficos y de protocolo compilados en pesos) no tiene equivalentes documentados en la ficha.

## Limitaciones y advertencias

- El transformer de 5,25 M de parametros se entrena solo sobre un corpus sintetico de siete tareas de bytes; no generaliza a lenguaje natural ni a tareas fuera de ese dominio.
- Los circuitos exactos (criptografia, red, RAM, holograma) son capas de pesos fijos compiladas en el checkpoint, no aprendidas por gradiente; su correccion depende de la implementacion de los circuitos, no del entrenamiento.
- Los paquetes IPv4/TCP/UDP se sintetizan como bytes y se validan con scapy; no hay captura con sockets crudos ni permisos de root. Los mensajes BitTorrent y bencode se validan estructuralmente, no contra un swarm en vivo.
- La validacion de Tor usa `tor` real con `DisableNetwork 1` (identidad y claves offline); no se ha establecido un circuito onion en vivo.
- El backend NumPy no tiene MLX y es sustancialmente mas lento en tareas multi-token (0,1-1,5 s frente a 10-180 ms en MLX), aunque mantiene paridad byte a byte en salidas greedy.
- La longitud de contexto de entrenamiento es de 128 tokens, lo que limita tareas que requieran secuencias mas largas.
- La metadata `step` en logs capturados de daemon indica 19500 por un error aritmetico temprano; el total real de pasos de entrenamiento es 15.500. Los pesos son identicos y la metadata corregida esta en el checkpoint publicado.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo es experimental y carece de garantias de robustez en produccion.
- Riesgo de alucinacion no evaluado en el dominio de lenguaje natural; en tareas de bytes, los fallos se manifiestan como salidas incorrectas en lugar de texto plausible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/HoloIO-1
- Perfil del autor: https://huggingface.co/staccs
- qwenputer (linea de circuitos compilados en pesos): https://github.com/divagr18/qwenputer
- leCore (objetos holograficos n-dimensionales): https://github.com/AnOversizedMooseWithSocks/leCore
