# staccs/HoloIO-4

## Resumen

HoloIO-4 es un modelo de generacion de texto de 143.825.760 parametros desarrollado por staccs dentro del proyecto HoloIO Lab. Su rasgo diferencial es que opera a nivel de byte ("byte-native"): el vocabulario tiene 272 tokens y el modelo trabaja directamente sobre secuencias de bytes, orientado a la generacion y validacion de traficos de protocolo (HTTP, DNS, framing, mensajes binarios y tareas de eco/ack) en lugar de conversacion general.

Arquitectura transformer de 16 capas, dimension 864, 12 cabezas de atencion, capa feed-forward de 2304 y longitud maxima de secuencia de 176 tokens. Es el cuarto escalon ("rung") de una escalera de modelos con incrementos de aproximadamente 3x por nivel (5,25M, 14,37M, 48,1M, ~150M y ~500M de parametros).

Su relevancia es experimental y acotada: el propio autor documenta que, en la semilla de evaluacion 9109, HoloIO-4 obtiene 428/436 (98,17%) frente a 432/436 (99,08%) de HoloIO-3 v4, por lo que no supera el requisito de promocion y no se publica como base por encima de HoloIO-3 v4. Todos los resultados son auto-evaluados y no verificados externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer byte-native (16 capas, dim 864, 12 cabezas, ff 2304) |
| Parametros totales | 143.825.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 176 tokens (max_len) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a bytes de protocolo, no a lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato de checkpoint `holoio-1`) |

## Arquitectura y entrenamiento

Transformer denso con vocabulario de 272 tokens y ventana maxima de 176 tokens, disenado para entrada y salida a nivel de byte. El entrenamiento utiliza datos frescos en cada paso (`fresh-data-harder-mix-v3-prefetch`, data_seed 9301) hasta el paso de optimizador 20000. El autor indica un control de solapamiento basado en estricta limpieza de 13-gramas variables, con excepcion de las constantes fijas de plantilla de protocolo para cobertura exacta de bytes.

El conjunto de semillas de evaluacion se filtra para evitar contaminacion (3003, 7007, 8008, 8501, 8601, 9109). No se documentan datos sobre numero total de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. El checkpoint se distribuye como `model.safetensors` de 575.317.984 bytes con sha256 `abe0c2e2a644eef5ecd81eba7807ab8b6928e8fed208561d14f09de1914602a2`, acompanado de `config.json` y de un JSON de evidencia de evaluacion.

## Capacidades

- Generacion de texto a nivel de byte, no de lenguaje natural: el modelo produce y completa secuencias de bytes de protocolos.
- Tareas de protocolo especificas documentadas en la evaluacion: `ack`, `bt_ext`, `bt_hs`, `bt_msg`, `ctx`, `dns_q`, `echo`, `frame`, `http_req`, `http_resp` y `tracker`.
- Razonamiento multi-paso y tool calling: no disponible.
- Capacidades multilingues: no disponibles; el modelo no esta orientado a idiomas naturales.
- Modo thinking, vision o audio: no disponibles.
- Longitud de contexto muy reducida (176 tokens), lo que limita tareas que requieran contexto extenso.

## Casos de uso

- Generacion de respuestas HTTP sinteticas: el modelo puede producir peticiones y respuestas HTTP byte a byte (`http_req`, `http_resp`) para generar trafico de prueba en entornos de laboratorio o fuzzing de parsers.
- Generacion de consultas DNS: la tarea `dns_q` (90,00% exacto en la semilla 9109) permite construir paquetes de consulta DNS para validar resolutores o generar corpus de pruebas.
- Construccion de tramas binarias: la tarea `frame` (100% exacto) lo hace util para generar tramas de protocolo con estructura fija en pruebas de interoperabilidad.
- Pruebas de handshake y mensajes de protocolo binario: las tareas `bt_hs` y `bt_msg` cubren mensajes de establecimiento de conexion y mensajes de datos, aplicables a test de clientes/servidores.
- Generacion de paquetes de eco y confirmacion: las tareas `echo` y `ack` (ambas cercanas al 100%) sirven para construir secuencias de verificacion de ida y vuelta en bancos de pruebas de red.
- Investigacion sobre modelos byte-native: por su tamano reducido (143,8M de parametros) y su contexto de 176 tokens, es adecuado como banco de pruebas para experimentos de tokenizacion a nivel de byte y evaluacion de exactitud byte a byte.

## Benchmarks y rendimiento

Resultados auto-evaluados en semilla retenida 9109 (backend `torch-cpu`, tiempo de evaluacion 1051,5 s):

| Tarea | Exacto |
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

Comparacion directa en la misma semilla 9109: HoloIO-3 v4 obtiene 432/436 (99,08%), es decir, 4 items mas que HoloIO-4. Los fallos de HoloIO-4 se concentran en `dns_q` (4/40), `bt_msg` (1/36), `echo` (1/40), `http_req` (1/40) y `http_resp` (1/40). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 143,8M de parametros en fp32 el peso ocupa aproximadamente 575 MB, y en fp16/bf16 alrededor de 288 MB, mas el estado de atencion para contexto de 176 tokens.
- GPU recomendadas: no documentadas; el autor evalua con backend `torch-cpu`.
- Cabe en GPU de consumo: si, por tamano de pesos cabe en cualquier GPU consumer moderna con al menos 1 GB de VRAM libre, aunque no hay datos publicados de rendimiento en GPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo usa `library_name: custom` y formato de checkpoint `holoio-1` sobre safetensors, por lo que requiere el codigo del proyecto (repositorio `staccDOTsol/holoio`).
- Latencia y throughput: no disponibles; la evaluacion completa de 436 items tardo 1051,5 s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en semilla 9109 | Licencia | Estado |
|---|---|---|---|---|---|
| HoloIO-4 | 143.825.760 | 176 tokens | 428/436 (98,17%) | MIT | Escalon medido, no promocionado |
| HoloIO-3 v4 | no disponible | no disponible | 432/436 (99,08%) | no disponible | Base publicada del proyecto |
| HoloIO-1 | no disponible | no disponible | no disponible | no disponible | Endpoint de recibos en produccion |

No se dispone de comparativas con modelos de proposito general de tamano similar; el dominio de evaluacion (exactitud byte a byte en protocolos) no es directamente comparable con benchmarks de lenguaje natural.

## Limitaciones y advertencias

- Todos los resultados son auto-evaluados por el proyecto HoloIO (chi-1, referencia en torch CPU) y no han sido verificados de forma independiente.
- El registro en vivo marca `canonical: false` y no existe verificador externo.
- HoloIO-4 no supera a HoloIO-3 v4 en la semilla 9109 (98,17% frente a 99,08%); el autor indica que no cumple el requisito de promocion como base publicada.
- Contexto maximo de 176 tokens: inviable para tareas que requieran contexto largo.
- El modelo esta especializado en generacion de bytes de protocolo; no hay evidencia de capacidades de lenguaje natural, razonamiento general, codigo o matematicas.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de distribucion.
- La licencia MIT permite uso comercial, pero el formato de checkpoint `holoio-1` y la libreria `custom` implican dependencia del codigo del proyecto para cargar y ejecutar el modelo.
- El modelo depende de un endpoint y de un registro en vivo externos (`rpc.holosol.xyz`) cuya disponibilidad y verificacion no estan garantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/HoloIO-4
- Modelo previo HoloIO-3: https://huggingface.co/staccs/HoloIO-3
- Modelo HoloIO-2: https://huggingface.co/staccs/HoloIO-2
- Modelo HoloIO-1: https://huggingface.co/staccs/HoloIO-1
- Coleccion HoloIO Lab: https://huggingface.co/collections/staccs/holoio-lab-6b23317ef521ad6f1d8c5e5e
- Repositorio de codigo y evidencia: https://github.com/staccDOTsol/holoio
- Registro de modelos en vivo: https://rpc.holosol.xyz/v1/models
- Comprobacion en vivo (tarea ack): https://rpc.holosol.xyz/holoio/v1/run?task=ack&src=000000070040
