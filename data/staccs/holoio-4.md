# staccs/HoloIO-4

## Resumen

HoloIO-4 es un modelo de lenguaje de 143.825.760 parametros desarrollado por staccs (proyecto HoloIO Lab) y publicado en Hugging Face bajo licencia MIT. Se trata de un transformer byte-native de 16 capas, dimension 864, 12 cabezas de atencion, capa feed-forward de 2304 y longitud maxima de 176 tokens, con un vocabulario de 272 tokens. Su proposito no es la generacion de texto abierta, sino el modelado de protocolos de E/S (I/O) a nivel de byte: tareas como peticiones y respuestas HTTP, DNS, tramas binarias, mensajes y seguimiento de contexto.

El modelo se presenta como un "rung" (escalon) de una escalera de modelos HoloIO (HoloIO-1 a HoloIO-4), donde cada version aumenta el numero de parametros (48,1M en HoloIO-3 frente a 143,8M en HoloIO-4). En una evaluacion propia sobre la semilla retenida 9109, HoloIO-4 obtiene 428/436 aciertos exactos (98,17%), ligeramente por debajo de HoloIO-3 v4 (432/436, 99,08%) en la misma semilla, un resultado que el autor reporta explicitamente sin ocultarlo.

Su relevancia es limitada pero especifica: demuestra un enfoque de "I/O verificable byte-native" con recibos Ed25519 y una arquitectura de protocolo, aunque todos los resultados son auto-evaluados y no existe verificador externo. No dispone de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer byte-native (16 capas, dim 864, 12 cabezas, FF 2304) |
| Parametros totales | 143.825.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 176 tokens (max_len) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a protocolos byte-level, no a lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato de checkpoint `holoio-1`) |
| Vocabulario | 272 tokens |
| Tamano del repo | 0,6 GB |
| Libreria | custom |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

HoloIO-4 es un transformer byte-native con 16 capas, dimension de modelo 864, 12 cabezas de atencion y capa feed-forward de 2304, con una longitud maxima de secuencia de 176 tokens y un vocabulario de 272 tokens. El checkpoint se almacena en safetensors con formato `holoio-1` (575.317.984 bytes, sha256 `abe0c2e2a644eef5ecd81eba7807ab8b6928e8fed208561d14f09de1914602a2`).

El entrenamiento alcanza el paso de optimizador final 20000 con el conjunto de datos `fresh-data-harder-mix-v3-prefetch` (data_seed 9301), con datos frescos en cada paso. El alcance de solapamiento se define como "variable bytes strict 13-gram clean", con constantes de plantilla de protocolo fijas exentas para cobertura byte-exacta. Los seeds de evaluacion se filtraron limpios (3003, 7007, 8008, 8501, 8601, 9109) y la evaluacion final usa el seed 9109 con backend `torch-cpu`. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion y prediccion de secuencias byte-level orientadas a protocolos de red y formatos binarios.
- Tareas evaluadas: `ack`, `bt_ext`, `bt_hs`, `bt_msg`, `ctx`, `dns_q`, `echo`, `frame`, `http_req`, `http_resp`, `tracker`.
- Procesamiento de peticiones y respuestas HTTP a nivel de byte.
- Consultas DNS (`dns_q`).
- Tramas y mensajes binarios (`bt_msg`, `frame`).
- Seguimiento de contexto (`ctx`, `tracker`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Validacion de peticiones HTTP: el modelo puede predecir o completar peticiones y respuestas HTTP byte a byte, util para generar fixtures de prueba en suites de integracion de proxies o servidores.
- Generacion de consultas DNS sinteticas: con una precision auto-reportada del 90% en `dns_q`, sirve para construir corpus de pruebas de resolvers y parsers DNS.
- Construccion de tramas binarias de protocolo: las tareas `bt_ext`, `bt_hs` y `bt_msg` (100%, 100% y 97,22%) permiten generar mensajes binarios bien formados para pruebas de parsers.
- Seguimiento de contexto de sesion: la tarea `tracker` (100%) lo hace adecuado para experimentos de estado conversacional o de flujo de protocolo en ventanas cortas de 176 tokens.
- Verificacion de recibos y comprobaciones de protocolo: el ecosistema HoloIO incluye recibos Ed25519 y un endpoint de comprobacion en vivo, orientado a auditoria de E/S.
- Investigacion en modelos byte-native: como checkpoint de referencia de 143,8M parametros para estudiar transformers con vocabulario minimo (272 tokens) y contexto corto.
- Generacion de eco y comprobaciones de round-trip (`echo`, 97,50%): util en tests de eco de red y validacion de framing.

## Benchmarks y rendimiento

Resultados auto-evaluados sobre el seed retenido 9109 (backend `torch-cpu`, tiempo de evaluacion 1051,5 s):

| Tarea | Exact |
|---|---|
| ack | 40/40 (100,00%) |
| bt_ext | 40/40 (100,00%) |
| bt_hs | 40/40 (100,00%) |
| bt_msg | 35/36 (97,22%) |
| ctx | 40/40 (100,00%) |
| dns_q | 36/40 (90,00%) |
| echo | 39/40 (97,50%) |
| frame | 40/40 (100,00%) |
| http_req | 39/40 (97,50%) |
| http_resp | 39/40 (97,50%) |
| tracker | 40/40 (100,00%) |
| Overall | 428/436 (98,17%) |

Comparacion con HoloIO-3 v4 en la misma semilla 9109: 432/436 (99,08%), cuatro items por encima de HoloIO-4. Los fallos de HoloIO-4 se concentran en `dns_q` (4/40), `bt_msg` (1/36), `echo` (1/40), `http_req` (1/40) y `http_resp` (1/40). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en precision de checkpoint (143,8M parametros en safetensors de 575 MB); en cuantizacion de 8 bits rondaria 0,15 GB y en 4 bits unos 0,08 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el checkpoint cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer y tambien en CPU: la evaluacion reportada se ejecuto en `torch-cpu`.
- Opciones de despliegue: al usar libreria `custom` y formato `holoio-1`, no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el despliegue requiere el codigo del repositorio HoloIO.
- Latencia y throughput: no disponibles; el unico dato temporal es el tiempo total de evaluacion de 1051,5 s para 436 items en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloIO-4 | 143,8M | 176 tokens | 428/436 (98,17%) seed 9109 | MIT | Hugging Face, 0 descargas |
| HoloIO-3 v4 | 48,1M | no disponible | 432/436 (99,08%) seed 9109 | MIT (segun coleccion) | Hugging Face |
| HoloIO-1 | no disponible | no disponible | endpoint de recibos en vivo | MIT (segun coleccion) | Hugging Face |

No se dispone de comparacion con modelos de proposito general de tamano similar (por ejemplo, modelos de ~150M parametros) porque HoloIO-4 esta especializado en tareas de protocolo byte-level y no en generacion de lenguaje natural; los benchmarks no son comparables.

## Limitaciones y advertencias

- Todos los resultados son auto-evaluados por el proyecto HoloIO (chi-1, torch CPU) y no han sido verificados de forma independiente.
- El registro en vivo marca `canonical: false` y no existe verificador externo; la moneda no esta acunada.
- HoloIO-4 obtiene una puntuacion inferior a HoloIO-3 v4 en la misma semilla (428/436 frente a 432/436), pese a tener casi el triple de parametros.
- Contexto muy limitado: 176 tokens, insuficiente para conversaciones o documentos largos.
- Vocabulario de 272 tokens y entrenamiento byte-native: no es un modelo de lenguaje natural general; no se documentan idiomas soportados.
- La tarea con peor rendimiento es `dns_q` (90,00%), con 4 fallos de 40.
- Licencia MIT: permite uso comercial, pero el codigo y el formato de checkpoint son personalizados (`holoio-1`), lo que puede limitar la portabilidad a herramientas estandar.
- No hay cuantizaciones oficiales publicadas ni soporte documentado en frameworks de inferencia populares.
- Riesgo de alucinacion en generacion abierta no evaluado; el modelo esta pensado para tareas acotadas de protocolo.
- El modelo tiene 0 descargas y 0 likes, sin evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/HoloIO-4
- HoloIO-1: https://huggingface.co/staccs/HoloIO-1
- HoloIO-2: https://huggingface.co/staccs/HoloIO-2
- HoloIO-3: https://huggingface.co/staccs/HoloIO-3
- Qwen4 Specialists: https://huggingface.co/staccs/Qwen4-35B-A3B-HoloIO-Specialists
- Qwen3.5 Specialists: https://huggingface.co/staccs/Qwen3.5-0.8B-HoloIO-Specialists
- Coleccion HoloIO Lab: https://huggingface.co/collections/staccs/holoio-lab-6b23317ef521ad6f1d8c5e5e
- Codigo y evidencia: https://github.com/staccDOTsol/holoio
- Registro de modelos en vivo: https://rpc.holosol.xyz/v1/models
- Comprobacion en vivo: https://rpc.holosol.xyz/holoio/v1/run?task=ack&src=000000070040
