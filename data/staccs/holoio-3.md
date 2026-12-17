# staccs/HoloIO-3

## Resumen

HoloIO-3 es un modelo de lenguaje de tipo transformer byte-native desarrollado por el proyecto HoloIO (cuenta de Hugging Face `staccs`) como tercer escalon de una "escalera" de checkpoints (HoloIO-1 a HoloIO-4). No es un modelo conversacional generalista: esta especializado en tareas de E/S (I/O) verificables a nivel de byte, como tramas binarias, peticiones y respuestas HTTP, consultas DNS, mensajes y protocolos de red, donde la salida debe ser exacta byte a byte.

Con 48.103.488 parametros, 12 capas, dimension 576, 9 cabezas de atencion, capa feed-forward de 1536 y una longitud maxima de contexto de 176 tokens sobre un vocabulario de 272 tokens, el modelo esta disenado para generar y validar estructuras de protocolo con precision exacta. Su relevancia radica en que propone un enfoque poco comun: modelos pequenos, entrenados con datos frescos en cada paso y evaluados con semillas reservadas, orientados a tareas de I/O reproducibles y auditables en lugar de generacion abierta.

El checkpoint publicado corresponde al paso de optimizador 20000 y reporta un 99,08% de exactitud (432/436) en una semilla reservada (9109), superando la linea base de HoloIO-2 (390/436, 89,45%). Todos los resultados son auto-evaluados por el proyecto y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer byte-native (12 capas, dim 576, 9 cabezas, FF 1536) |
| Parametros totales | 48.103.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 176 tokens (max_len) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | no disponible (modelo byte-level, sin idiomas declarados) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato de checkpoint `holoio-1`) |

## Arquitectura y entrenamiento

HoloIO-3 es un transformer byte-native de 12 capas con dimension de modelo 576, 9 cabezas de atencion y capa feed-forward de 1536. Opera sobre un vocabulario de 272 tokens y una ventana maxima de 176 tokens, lo que refleja su orientacion a secuencias cortas y estructuradas (tramas de protocolo, cabeceras, mensajes) mas que a texto largo. El checkpoint se almacena en safetensors con formato interno `holoio-1` (192.425.256 bytes, sha256 `7bdf916fbbdf7239f69984ffdf8255eb815d9884a6ae07311b2ea0bff164523c`).

El entrenamiento llego al paso de optimizador 20000 con la mezcla de datos `fresh-data-harder-mix-v2` (data_seed 9201), generando datos frescos en cada paso. El control de solapamiento se realizo con limpieza estricta de 13-gramas a nivel de byte, con excepcion de las constantes fijas de plantilla de protocolo para permitir cobertura exacta a nivel de byte. Las semillas de evaluacion se filtraron para evitar contaminacion (3003, 7007, 8008, 8501, 8601, 9109). No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion exacta de tramas y mensajes de protocolo a nivel de byte (tareas `frame`, `bt_ext`, `bt_hs`, `bt_msg`).
- Generacion de peticiones y respuestas HTTP (`http_req`, `http_resp`).
- Consultas y respuestas DNS (`dns_q`).
- Tareas de reconocimiento y eco (`ack`, `echo`).
- Resolucion de contexto dentro de la ventana de 176 tokens (`ctx`).
- Seguimiento de estado en tareas de tipo `tracker`.
- Salida byte-native: el modelo trabaja directamente sobre bytes, lo que facilita la verificacion exacta de la salida.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingueismo general.

## Casos de uso

- Generacion de tramas binarias de protocolo: el modelo puede producir estructuras `bt_ext`, `bt_hs` y `bt_msg` exactas byte a byte, util en pruebas de interoperabilidad y generacion de fixtures para clientes de bajo nivel.
- Validacion y sintesis de peticiones HTTP: con `http_req` y `http_resp` al 100% en la semilla evaluada, sirve para generar casos de prueba de parsers HTTP y comprobar conformidad de servidores.
- Generacion de consultas DNS: la tarea `dns_q` (40/40) permite construir paquetes DNS de prueba para suites de resolucion y fuzzing estructurado.
- Pruebas de eco y acuse de recibo en protocolos de transporte: `ack` y `echo` cubren la generacion de respuestas de confirmacion, util en emuladores de dispositivos y bancos de pruebas de red.
- Seguimiento de estado en flujos de protocolo: la tarea `tracker` (40/40) permite mantener y emitir el estado esperado en secuencias cortas de mensajes, aplicable a validadores de sesion en protocolos ligeros.
- Generacion de datos sinteticos para entrenamiento de parsers: al ser byte-native y exacto en plantillas, puede alimentar corpus de entrenamiento para modelos o reglas de analisis sintactico de protocolos.
- Verificacion de contexto en ventanas cortas: la tarea `ctx` (38/40) lo hace adecuado para comprobar coherencia de campos dentro de mensajes de hasta 176 tokens.

## Benchmarks y rendimiento

Resultados auto-evaluados en la semilla reservada 9109 (backend `torch-cpu`, 421,9 s de evaluacion):

| Tarea | Exact |
|---|---|
| ack | 39/40 (97,50%) |
| bt_ext | 40/40 (100,00%) |
| bt_hs | 40/40 (100,00%) |
| bt_msg | 36/36 (100,00%) |
| ctx | 38/40 (95,00%) |
| dns_q | 40/40 (100,00%) |
| echo | 39/40 (97,50%) |
| frame | 40/40 (100,00%) |
| http_req | 40/40 (100,00%) |
| http_resp | 40/40 (100,00%) |
| tracker | 40/40 (100,00%) |
| **Total** | **432/436 (99,08%)** |

Comparacion interna en la misma semilla 9109: HoloIO-2 obtuvo 390/436 (89,45%) y HoloIO-4 obtuvo 428/436 (98,17%). Los fallos de HoloIO-3 se concentran en `ack` (1/40), `ctx` (2/40) y `echo` (1/40).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 192.425.256 bytes (aproximadamente 0,18 GB) en safetensors; en fp32 serian unos 0,19 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU (la evaluacion se ejecuto en `torch-cpu`). Cualquier GPU consumer (GTX 1060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: la model card no documenta integracion con vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es `custom` y el formato de checkpoint es `holoio-1` sobre safetensors, por lo que el despliegue requiere el codigo del proyecto (repositorio de GitHub enlazado).
- Latencia y throughput: no disponibles; la evaluacion completa de 436 items tardo 421,9 s en CPU, lo que da una referencia aproximada de menos de 1 s por item en ese entorno.

## Comparativa con modelos similares

No se conocen modelos publicos directamente comparables en la categoria de transformers byte-native especializados en I/O de protocolo. La comparacion mas cercana es interna a la propia escalera HoloIO:

| Modelo | Parametros | Contexto | Exact (seed 9109) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloIO-2 | no disponible | no disponible | 390/436 (89,45%) | MIT | Hugging Face |
| HoloIO-3 | 48.103.488 | 176 tokens | 432/436 (99,08%) | MIT | Hugging Face |
| HoloIO-4 | no disponible | no disponible | 428/436 (98,17%) | MIT | Hugging Face |

## Limitaciones y advertencias

- Todos los resultados son auto-evaluados por el proyecto HoloIO (chi-1, referencia torch CPU) y no han sido verificados de forma independiente.
- El registro en vivo marca `canonical: false` y no existe verificador externo; el endpoint de recibos en vivo sigue siendo HoloIO-1, no HoloIO-3.
- La ventana de contexto es muy corta (176 tokens), lo que limita su uso a mensajes y estructuras breves.
- No es un modelo conversacional ni generalista: no hay evidencia de capacidades de lenguaje natural, codigo general, matematicas o multilingueismo.
- Riesgo de alucinacion en el sentido de generar bytes incorrectos fuera de las plantillas entrenadas; la tasa de exactitud del 99,08% no es perfecta (fallos en `ack`, `ctx` y `echo`).
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero la ausencia de verificacion externa y de documentacion de despliegue estandar (vLLM, llama.cpp, etc.) supone un coste de integracion en produccion.
- El modelo se publico con fecha de creacion 2026-12-17 segun metadatos del Hub; la madurez del ecosistema asociado es limitada (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/HoloIO-3
- Coleccion HoloIO Lab: https://huggingface.co/collections/staccs/holoio-lab-6b23317ef521ad6f1d8c5e5e
- HoloIO-1: https://huggingface.co/staccs/HoloIO-1
- HoloIO-2: https://huggingface.co/staccs/HoloIO-2
- HoloIO-4: https://huggingface.co/staccs/HoloIO-4
- Codigo y evidencia: https://github.com/staccDOTsol/holoio
- Registro en vivo de modelos: https://rpc.holosol.xyz/v1/models
- Endpoint de comprobacion en vivo: https://rpc.holosol.xyz/holoio/v1/run?task=ack&src=000000070040
