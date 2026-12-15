# Snapkitty/abzu-sovereign-ide

## Resumen

ABZU Sovereign BEAM IDE es un repositorio publicado en Hugging Face bajo el identificador `Snapkitty/abzu-sovereign-ide` que, pese a estar alojado en la plataforma de modelos, no contiene pesos de un modelo de lenguaje: se trata de una aplicación de IDE (entorno de desarrollo integrado) construida sobre Elixir/OTP, Phoenix LiveView, Nx y el lenguaje J, con un asistente denominado BOB AI y una cadena de integridad append-only llamada WORM Chain. El autor es el usuario Snapkitty y el código fuente se referencia en GitHub (`SNAPKITTYWEST/abzu-sovereign-ide`).

El proyecto resuelve un problema de trazabilidad y orquestación en flujos de desarrollo asistidos por IA: cada acción del asistente y cada evento de pipeline de GitLab se sella en un ledger DETS con identificadores SHA-256/DJB2, y las respuestas de BOB pasan por un filtro de integridad llamado CATCODE antes de mostrarse. La relevancia actual es limitada pero identificable: propone un patrón de auditoría inmutable y streaming en tiempo real (Phoenix PubSub) para pipelines de revisión de código asistidos por modelos, combinando un "Brain" remoto (Claude Sonnet 4.6) con un "Legs" local (Granite Code 3B sobre RTX 3080).

No se dispone de arquitectura de red neuronal, número de parámetros, longitud de contexto ni datos de entrenamiento, porque el artefacto no es un modelo entrenado sino una aplicación. El tamaño del repositorio en Hugging Face es de 0.0 GB, lo que confirma la ausencia de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicacion Elixir/OTP + Phoenix LiveView + Nx + lenguaje J (no es una red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la interfaz y el codigo del proyecto estan en ingles) |
| Licencia | sovereign-source-license (etiqueta `license: other` en Hugging Face) |
| Formato de pesos | no disponible (repositorio de 0.0 GB, sin artefactos de pesos) |

## Arquitectura y entrenamiento

El proyecto describe una arquitectura de aplicacion distribuida en tres planos. El primero es el IDE en el puerto 4000, con editor Monaco en el navegador, tres pestanas de ejecucion (ELIXIR mediante `Code.eval_string/1` en sandbox BEAM, NX ARRAYS con operaciones tensoriales y broadcasting estilo APL, y J Language mediante un `jRunner` opcional). El segundo es el plano de auditoria: una cadena WORM respaldada por DETS en `priv/worm-ledger.dets` con sellos identificados por SHA-256 y DJB2, que registra cada respuesta de BOB y cada evento de pipeline al llegar. El tercero es la integracion con GitLab mediante un conector separado (`snapkitty-gitlab`, puerto 4700) que expone un webhook y envia eventos firmados con `X-Sovereign-Sig` (SHA-256 de secreto, timestamp y cuerpo, truncado a 16 caracteres) y `X-Sovereign-Ts` a `POST /api/pipeline_event`.

El flujo de revision se organiza como "Frankenstein workflow" con cuatro etapas: Brain (especificacion de arquitectura generada por Claude Sonnet 4.6), Hands (recuperacion con FAISS y Neo4j), Legs (ejecucion local con Granite Code 3B sobre una RTX 3080) y Review (veredicto PASS/WARN/BLOCK). No hay informacion sobre datos de entrenamiento, tokens procesados, RLHF/DPO ni innovaciones de atencion, porque el componente generativo no se entrena en este repositorio: se delega en un backend externo configurado mediante la variable `BOB_ENDPOINT` (proxy de Bedrock) y en Granite Code 3B como modelo local.

## Capacidades

- Edicion de codigo en tres entornos: Elixir en sandbox BEAM, tensores Nx con broadcasting estilo APL y lenguaje J (instalacion opcional).
- Asistente BOB AI con tres modos: COMPLETE (extiende codigo), EXPLAIN (explica el codigo en cualquier lenguaje) y REPAIR (corrige errores en tiempo de ejecucion cuando el panel de errores esta activo).
- Filtro de integridad CATCODE que evalua cada respuesta de BOB antes de mostrarla en pantalla.
- Sellado WORM de cada respuesta de BOB y veredicto en un ledger append-only DETS con identificadores SHA-256/DJB2.
- Streaming en tiempo real de eventos de pipeline GitLab mediante Phoenix PubSub, sin polling, con contador de eventos en la pestana.
- Visualizacion diferenciada por etapa del pipeline: salida Brain en morado, salida Legs en cian y veredicto Review en verde.
- Recepcion de eventos firmados mediante cabeceras `X-Sovereign-Sig` y `X-Sovereign-Ts` en el endpoint `POST /api/pipeline_event`.
- Ejecucion de codigo Elixir en sandbox dentro del propio BEAM.
- No se documentan capacidades de tool calling generico, agentes multi-paso autonomos, vision, audio ni razonamiento matematico mas alla de lo que aporte el backend externo.

## Casos de uso

- Revision de merge requests con trazabilidad auditable: el conector GitLab envia el evento `Merge Request Hook` a `POST /api/pipeline_event` y el IDE muestra el veredicto PASS/WARN/BLOCK en tiempo real; cada evento queda sellado en el ledger DETS, lo que permite reconstruir quien aprobo que y cuando.
- Auditoria de acciones asistidas por IA en entornos regulados: la cadena WORM con sellos SHA-256/DJB2 y la barra lateral con los ultimos cinco sellos permiten demostrar que una sugerencia de codigo concreta se genero y se acepto en un instante determinado.
- Orquestacion hibrida remoto-local para reducir coste de inferencia: el Brain (Claude Sonnet 4.6) produce la especificacion de arquitectura y el Legs (Granite Code 3B en RTX 3080) ejecuta la generacion de codigo local, de modo que solo la fase de planificacion consume API externa.
- Prototipado y formacion en programacion tensorial: la pestana NX ARRAYS con broadcasting estilo APL y la pestana J permiten ejecutar y comparar expresiones array sin salir del navegador, con Monaco como editor.
- Integracion continua con feedback en el editor: el conector `snapkitty-gitlab` publica resultados de pipeline via PubSub y el IDE los muestra sin polling, lo que reduce la latencia percibida frente a consultar la UI de GitLab.
- Depuracion asistida de errores en tiempo de ejecucion: el modo REPAIR se activa cuando el panel de errores muestra una excepcion de Elixir, y la respuesta pasa por CATCODE antes de aplicarse.
- Base para construir un IDE autoalojado ("sovereign"): todo el stack (Phoenix LiveView, DETS, Nx) se ejecuta en una maquina propia con `mix setup && mix phx.server`, sin dependencia de servicios gestionados salvo el endpoint opcional de BOB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El IDE en si es una aplicacion Elixir/OTP: no requiere GPU para funcionar; basta una maquina con Elixir y OTP instalados y el puerto 4000 libre.
- El modelo local de la etapa Legs es Granite Code 3B, que la model card asocia a una RTX 3080; con 3B parametros en cuantizacion de 4 bits el requisito estimado ronda los 2-3 GB de VRAM, aunque el dato exacto de cuantizacion no esta disponible.
- El conector GitLab (`snapkitty-gitlab`) se ejecuta en el puerto 4700 y depende de FAISS y Neo4j para la etapa Hands, lo que anade requisitos de memoria y almacenamiento no cuantificados en la informacion disponible.
- El backend BOB (`BOB_ENDPOINT`, proxy de Bedrock) es remoto, por lo que no consume VRAM local.
- Opciones de despliegue documentadas: arranque nativo con `mix setup` y `mix phx.server`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles. La model card solo incluye tiempos de ejemplo en el payload de prueba (`"ms": 12000` para BRAIN y `"ms": 800` para LEGS), que son valores ilustrativos del evento, no mediciones del sistema.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje y no se han identificado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene un tamano de 0.0 GB y no contiene pesos: no puede cargarse con `transformers`, `vLLM` ni `llama.cpp`. Cualquier intento de usarlo como modelo fallara.
- La licencia es `sovereign-source-license` (`license: other`), un texto personalizado alojado en el propio repositorio; no se dispone de analisis juridico de sus restricciones para uso comercial, por lo que debe revisarse el archivo LICENSE antes de cualquier despliegue productivo.
- El backend BOB depende de un proxy de Bedrock (`BOB_ENDPOINT`) y de Claude Sonnet 4.6, lo que introduce dependencia de un proveedor externo y de sus condiciones de uso, aunque el proyecto se presente como "sovereign".
- La firma de eventos usa `sha256(secret:ts:body)[0:16]`, es decir, solo 16 caracteres hexadecimales (64 bits) del digest; el ejemplo de la model card envia `X-Sovereign-Sig: test`, lo que sugiere que la validacion puede desactivarse o no estar aplicada por defecto en el endpoint.
- El ledger WORM se almacena en DETS local (`priv/worm-ledger.dets`), sin replicacion ni mecanismo de consenso distribuido descrito; la inmutabilidad es logica, no criptograficamente verificable por terceros con la informacion disponible.
- La ejecucion de codigo Elixir mediante `Code.eval_string/1` en sandbox BEAM debe revisarse con cuidado: el aislamiento del sandbox no se detalla en la documentacion.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face y fue creado en 2026-09-03, con ultima actualizacion en 2026-10-07; no hay evidencia de adopcion ni de mantenimiento continuado.
- No se especifican idiomas soportados ni se documentan sesgos, riesgo de alucinacion o limitaciones de contexto del componente generativo, que quedan delegados en los modelos de terceros (Claude Sonnet 4.6 y Granite Code 3B).

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/abzu-sovereign-ide
- Codigo fuente en GitHub: https://github.com/SNAPKITTYWEST/abzu-sovereign-ide
- Conector GitLab: https://github.com/SNAPKITTYWEST/snapkitty-gitlab
- Licencia: https://huggingface.co/Snapkitty/abzu-sovereign-ide/blob/main/LICENSE
