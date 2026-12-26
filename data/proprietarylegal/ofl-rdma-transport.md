# ProprietaryLegal/ofl-rdma-transport

## Resumen

`ofl-rdma-transport` es una biblioteca de transporte en C (con bindings de Python vía ctypes) publicada por ProprietaryLegal (PLI Labs), el brazo de investigación abierta de Proprietary Legal Intelligence. No es un modelo de lenguaje, sino una pieza de infraestructura de comunicación de bajo nivel: implementa un protocolo petición/respuesta sobre RDMA (RoCE v2) o TCP que coloca los bytes de respuesta directamente en buffers de host propiedad del llamante. Se utilizó para trasladar búsquedas de Engram y peticiones del drafter entre dos nodos DGX Spark (GB10) y un host x86 con GPUs RTX 3090.

El objetivo del proyecto es acotar latencia y garantizar una ubicación exacta de la respuesta en memoria pre-registrada, reutilizando buffers registrados para evitar el coste de registro por petición y permitiendo transferencias de filas con pipeline. La semántica de timeout destructivo (rompe la cola RDMA antes de devolver el control) hace seguro el fallback local sin riesgo de una escritura remota tardía sobre buffers reutilizados.

Es relevante ahora para desarrolladores que despliegan inferencia de DeepSeek-V4.1-Flash en clústeres pequeños de DGX Spark con descarga a host x86: la model card declara el transporte como retirado (entró en servicio el 22 de octubre de 2026 y el build activo es ahora «DGX 2X AmPLIfy»). Es un artefacto de referencia metodológica, no un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo de IA; biblioteca de transporte RDMA (RoCE v2, ibverbs) y backend TCP en C/C++, con bindings Python (ctypes) |
| Parametros totales | no disponible (no es un modelo con pesos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (código fuente; no distribuye pesos) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos involucrados: el artefacto es código fuente. La arquitectura del protocolo es la siguiente: una única conexión cliente envía la tupla `(op, generation, payload)` y recibe `(status, bytes)`. El protocolo es little-endian, con cabecera versionada de 64 bytes. Un bootstrap por TCP intercambia la identidad del servicio, los parámetros del queue pair y los límites de buffer negociados. La petición RDMA es un SEND hacia un slot de recepción pre-posteado; el servidor escribe los datos de respuesta, opcionalmente con pipeline a medida que se generan piezas, y a continuación emite la cabecera de finalización con RDMA WRITE WITH IMMEDIATE sobre el mismo queue pair reliable-connected. El orden relajado está desactivado, por lo que la finalización sucede a la colocación de datos. El socket de bootstrap permanece abierto para liveness.

El cliente hace busy-poll contra un deadline: al vencer, rompe el queue pair antes de devolver el control, impidiendo escrituras tardías sobre buffers reutilizados. La reconexión crea un nuevo queue pair y re-registra las regiones. Cada cliente admite hasta 16 rangos de destino registrados; se exponen tickets de submission/wait para limitar peticiones en vuelo, y el manejado sigue siendo ordenado por conexión, aunque los handlers del servidor pueden ejecutarse concurrentemente en conexiones distintas. El backend TCP ofrece la misma API y copia los datos recibidos a los rangos indicados. `ofl_client_payload_buf` expone un área estable de payload para evitar una copia por petición.

## Capacidades

- Transporte de petición/respuesta con colocación exacta de la respuesta en hasta 16 rangos de memoria de host pre-registrados.
- Dos backends intercambiables bajo la misma API: RDMA (RoCE v2 sobre ibverbs) y TCP.
- Protocolo versionado con cabecera little-endian de 64 bytes.
- Negociación de capacidades y límites de buffer en el bootstrap.
- Pipelining de la respuesta por piezas y finalización con RDMA WRITE WITH IMMEDIATE y orden relajado desactivado.
- Semántica fatal de timeout: ruptura del queue pair para impedir escrituras tardías.
- Reconexión con nuevo queue pair y re-registro de regiones.
- Tickets de submission/wait para acotar el número de peticiones concurrentes.
- Descubrimiento de la GID RoCE v2 correspondiente a la dirección local, rechazando overrides incompatibles.
- Sondas de descubrimiento y tests de corrección incluidos en el repositorio.
- Bindings de Python mediante ctypes.
- No incluye autenticación de pares ni cifrado.

## Casos de uso

- Búsquedas de Engram en clústeres de inferencia partidos: el modelo se sirve en dos DGX Spark (GB10) y las tablas de Engram se consultan a través del transporte hacia un host x86 con RTX 3090, colocando las filas directamente en buffers de staging pre-registrados para evitar el registro por petición.
- Drafting especulativo entre nodos: las peticiones del drafter viajan por RoCE con la misma semántica de timeout destructivo, de modo que un fallo de red permite caer a un camino local sin aceptar una respuesta remota tardía.
- Enlaces directos privados en laboratorio: conexiones 40 Gb/s DAC entre ConnectX-7 (DGX Spark) y ConnectX-5 Ex (x86) con MTU Ethernet 9000 y MTU verbs activa 4096, escenario en el que se midieron 39,23 Gb/s de escritura RDMA de 64 MiB en cada sentido y 1,38 µs de latencia media por envío RDMA de 64 B con Perftest.
- Diagnóstico y fallback de aplicación: usar el backend TCP para depurar la misma API sin NICs RoCE, o como camino alternativo explícitamente implementado por la aplicación.
- Transferencia de filas en pipeline en un pipeline de inferencia multi-nodo: el servidor puede enviar piezas de la respuesta a medida que están listas, y el cliente las recibe en las regiones ya negociadas.
- Referencia de implementación para desarrolladores que necesiten un protocolo RDMA RC mínimo y auditable (cabecera versionada, tolerancia a timeouts y re-registro) en sus propios sistemas de inferencia distribuida.

## Benchmarks y rendimiento

Las cifras publicadas son mediciones de memoria de host del propio proyecto, no de inferencia. La model card advierte explícitamente de que la convención de latencia de mensajes pequeños de Perftest difiere del RTT completo de aplicación y de que ninguna fila debe leerse como una mejora de velocidad de inferencia.

| Carga / operación / concurrencia | Spark A link | Spark B link |
|---|---:|---:|
| Perftest RDMA send 64 B; un enlace a la vez | 1,38 µs de media | 1,38 µs de media |
| RDMA write 64 MiB Spark → x86; un enlace a la vez | 39,23 Gb/s | 39,23 Gb/s |
| RDMA write 64 MiB x86 → Spark; un enlace a la vez | 39,21 Gb/s | 39,21 Gb/s |

Suite de enlaces ejecutada el 22 de octubre de 2026 con ConnectX-7 ↔ ConnectX-5 Ex, enlaces de 40 Gb/s y MTU Ethernet 9000. Existen también casos simultáneos medidos en ventanas solapadas de tres segundos, cuyos resultados completos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; toda la biblioteca opera sobre memoria de host registrada.
- Requisitos de memoria de host: memoria con tiempo de vida que cubra todas las escrituras en vuelo, allowance de memory-lock suficiente y capacidades de petición/respuesta negociadas.
- Linux en x86 o aarch64, compiladores de C y C++, pthreads y paquetes de desarrollo y runtime de libibverbs.
- NICs con RoCE y enlace IPv4 directo configurado. Hardware probado: ConnectX-7 en DGX Spark y ConnectX-5 Ex en x86, enlaces DAC de 40 Gb/s, MTU Ethernet 9000 y MTU verbs activa 4096; la ruta usa la MTU verbs activa menor.
- No es transporte de memoria de GPU ni un fabric de mensajería general; añadir ancho de banda de hardware no elimina el overhead de planificación de la inferencia.
- Opciones de despliegue: biblioteca nativa C/C++ enlazada con libibverbs, o bindings Python mediante ctypes. No hay integración publicada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,38 µs de latencia media en envío RDMA de 64 B con Perftest y unas saturadas de 39,2 Gb/s en escrituras RDMA de 64 MiB sobre el enlace de 40 Gb/s.

## Comparativa con modelos similares

| Criterio | ofl-rdma-transport | DGX 2X AmPLIfy | DGX sPLIce |
|---|---|---|---|
| Tipo | Biblioteca de transporte RDMA/TCP | Build de inferencia para 2× DGX Spark | Build con drafter y descarga a x86 |
| Estado | Retirado (registro del método) | Build actual según la model card | Build alternativo citado |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Nodos | 2 DGX Spark + host x86 | 2 DGX Spark (TP2) | 2 DGX Spark + 2 RTX 3090 |
| Uso previsto | Transporte de búsquedas de Engram y peticiones del drafter | Servir DeepSeek-V4.1-Flash en TP2 | Servir con drafter y offload |

No están disponibles en la información proporcionada los datos de parámetros, contexto y licencia de los builds comparados, ni comparativas con otras bibliotecas de transporte RDMA (por ejemplo, libfabric o UCX).

## Limitaciones y advertencias

- Retirado: la model card indica que forma parte de un build que ya no se ejecuta y se conserva como registro del método; para dos DGX Spark se remite a otro build.
- Sin autenticación de pares ni cifrado: no debe exponerse a redes no confiables.
- No es un fabric de mensajería general ni un transporte de memoria de GPU.
- Las cifras publicadas son mediciones de memoria de host y de Perftest; no constituyen afirmaciones de aceleración de inferencia.
- El manejado es ordenado por conexión y cada cliente debe usarse desde un solo hilo a la vez; los handlers del servidor solo pueden ser concurrentes en conexiones distintas.
- El timeout rompe el queue pair de forma fatal; la política de reconexión y fallback es responsabilidad de la aplicación.
- La memoria de host de destino debe permanecer viva durante todas las escrituras en vuelo y necesita allowance de memory-lock suficiente.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de aviso y atribución; no se ofrecen garantías ni soporte.
- No se publican idiomas, benchmarks de modelo ni resultados de inferencia; este artefacto no es evaluable como modelo de IA.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/ofl-rdma-transport
- Código fuente y documentación: https://github.com/ProprietaryLegal/ofl-rdma-transport
- Build actual (DGX 2X AmPLIfy): https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- DGX 2X AmPLIfy en GitHub: https://github.com/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- DGX sPLIce en GitHub: https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Colección completa: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Archivo de código del 27 de octubre: https://github.com/ProprietaryLegal/dsv41-offload
- Harness de medición: https://github.com/ProprietaryLegal/dsv41-window-harness
- Sampled drafting: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe del proyecto (27 de octubre): https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
