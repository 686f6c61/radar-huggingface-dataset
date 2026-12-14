# Snapkitty/sovereign-dual-runtime

## Resumen

Sovereign Dual Runtime es un repositorio publicado en Hugging Face bajo el identificador `Snapkitty/sovereign-dual-runtime`, atribuido al autor Snapkitty. A pesar de su alojamiento en la plataforma, no se trata de un modelo de inteligencia artificial en el sentido habitual: es un entorno de ejecucion multi-runtime compuesto por un sandbox WASM con Python (Pyodide/iPython), una maquina virtual del procesador 6502 implementada en Rust y un puente HTTP en Axum que comunica ambos componentes. El proyecto se presenta como una infraestructura de ejecucion aislada y auditable, con una cadena WORM (write-once-read-many) que sella cada evento mediante SHA-256.

El sistema resuelve el problema de ejecutar codigo generado por agentes en un entorno controlado sin acceso a red ni escritura en el sistema de ficheros, registrando cada accion en una cadena append-only verificable. La arquitectura se distribuye en tres puertos: 8788 para el sandbox WASM, 9090 para la VM 6502 y 9091 para el puente M5. Opcionalmente incluye un emulador QEMU ARM64 de un dispositivo Android con Termux.

Es relevante para desarrolladores interesados en sandboxing de agentes, trazabilidad criptografica de ejecuciones y entornos de compilacion experimentales (WASM, Python y ensamblador 6502). No contiene pesos de modelo, no realiza inferencia y no expone pipeline de NLP, por lo que las secciones de especificaciones de modelo se completan con "no disponible" cuando el dato no aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-runtime: sandbox WASM (Pyodide/iPython), VM 6502 en Rust y puente HTTP Axum (M5) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | SnapKitty Tri-License (AGPL-3.0 para uso open source; licencia comercial propietaria bajo pago) |
| Formato de pesos | no disponible (no contiene pesos; el artefacto distribuible es codigo fuente y contenedores Docker) |

## Arquitectura y entrenamiento

No hay entrenamiento ni datos de entrenamiento: el proyecto no es un modelo de lenguaje. La arquitectura descrita en la model card consta de tres runtimes. El primero es un sandbox WASM basado en Pyodide que ejecuta Python en el navegador con la unica herramienta iPython, sin red ni escritura en disco, y expone `sandbox.seal()` para registrar entradas WORM. El segundo es la VM 6502 Sovereign, una implementacion en Rust del latido T0-T10 procedente del proyecto `sovereign-agent-kernel`, con tick de 12 ps por puerta, sellado WORM y recepcion de doorbell por MMIO. El tercero es el puente M5, una API HTTP en Axum que expone `/api/runtime-status`, `/api/doorbell/kick` y `/api/worm/latest` y comunica con la VM mediante IPC por socket Unix.

Como innovacion tecnica destacable, todos los eventos de los tres runtimes se sellan en una unica cadena append-only en `/sovereign/worm/chain.jsonl` con encadenamiento SHA-256 (cada entrada referencia el hash previo). Se inyecta una constante denominada soberana, `THETA = 89/2462`, en el entorno Python y se usa en la VM 6502 para alineacion de fase TDMA. Opcionalmente se levanta un emulador QEMU ARM64 de un telefono Android con Termux, accesible por ADB en `localhost:5555`, que envia doorbells a la VM por virtio-serial.

## Capacidades

- Ejecucion de codigo Python en sandbox WASM aislado, sin acceso a red ni escritura en el sistema de ficheros.
- Sellado criptografico de eventos en cadena WORM append-only con SHA-256 y encadenamiento por hash previo.
- Emulacion de una VM 6502 con latido T0-T10 y recepcion de doorbell por MMIO.
- Puente HTTP para consulta de estado de runtime, envio de doorbell y lectura del ultimo sello WORM.
- Despliegue en contenedores Docker mediante `docker-compose`.
- Emulacion opcional de un dispositivo Android ARM64 con Termux a traves de QEMU.
- No incluye generacion de texto, razonamiento, codigo generativo, vision, tool calling de LLM, agentes conversacionales ni capacidades multilingues propias de un modelo.

## Casos de uso

- Sandboxing de codigo generado por agentes: el runtime WASM ejecuta Python sin red ni escritura en disco, lo que permite validar scripts producidos por un LLM en un entorno sin efectos laterales sobre el host.
- Auditoria de ejecuciones: la cadena WORM en `/sovereign/worm/chain.jsonl` registra cada evento con hash y referencia al anterior, lo que facilita la verificacion posterior de la secuencia de acciones de un agente.
- Orquestacion de agentes con control de plano separado: el puente M5 en el puerto 9091 permite consultar el estado del runtime y disparar doorbells sin exponer la VM 6502 directamente.
- Investigacion en emulacion de hardware clasico: la VM 6502 con latido T0-T10 sirve para experimentar con temporizacion a nivel de puerta y MMIO en un entorno reproducible.
- Pruebas de integracion en CI/CD: el despliegue con `docker-compose up --build` permite levantar los tres runtimes de forma reproducible para tests de humo sobre el sandbox y la cadena WORM.
- Emulacion de entorno movil: la opcion QEMU ARM64 con Termux y ADB en `localhost:5555` permite probar flujos que requieren una shell Linux en un dispositivo Android emulado.
- Docencia de arquitecturas de sandboxing: el proyecto ilustra de forma concreta la separacion entre plano de datos (WASM) y plano de control (VM 6502), con trazabilidad criptografica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un tick de 12 ps por puerta en la VM 6502, pero no aporta metricas de throughput, latencia ni comparativas medibles.

## Requisitos de hardware

- VRAM: no aplica; el proyecto no ejecuta inferencia de modelos neuronales.
- CPU y memoria: no especificados en la informacion disponible. El despliegue recomendado es Docker con `docker-compose`.
- GPU: no se requiere ninguna GPU dedicada.
- Cabe en hardware de consumo: si, al tratarse de contenedores con cargas de CPU; no se detallan minimos de RAM ni nucleos.
- Opciones de despliegue: Docker y Docker Compose; el sandbox WASM se sirve en el puerto 8788, la VM 6502 en el 9090 y el puente M5 en el 9091. QEMU ARM64 es opcional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El proyecto no es un modelo de lenguaje y no se han identificado en la informacion proporcionada alternativas comparables de la misma categoria (runtimes de sandboxing con cadena WORM integrada). Las comparaciones con modelos como Llama, Mistral o Qwen no serian pertinentes por diferencia de naturaleza del artefacto.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no responde a prompts y no debe evaluarse con benchmarks de NLP.
- La licencia es SnapKitty Tri-License: AGPL-3.0 para uso open source, con obligaciones de compartir codigo y de red; el uso comercial propietario requiere una licencia de pago contactando con el autor.
- El repositorio no tiene descargas ni likes y fue creado en 2026, por lo que no hay evidencia de adopcion ni de mantenimiento por parte de la comunidad.
- La cadena WORM se describe como append-only, pero la model card no detalla mecanismos de proteccion frente a manipulacion del fichero subyacente ni verificacion externa de la cadena.
- El sandbox WASM se limita a Python via Pyodide, sin red ni escritura en disco; cualquier flujo que requiera persistencia o llamadas externas no es posible dentro de ese runtime.
- La constante `THETA = 89/2462` y el resto de terminologia del proyecto no cuentan con justificacion tecnica publicada en la informacion disponible.
- No se especifican idiomas soportados ni documentacion de seguridad mas alla de la descripcion del aislamiento.
- Los datos de autor, entidad titular y direccion de contacto aparecen en la model card; conviene verificar su vigencia antes de cualquier tramite de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-dual-runtime
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-dual-runtime
- Licencia: https://huggingface.co/Snapkitty/sovereign-dual-runtime/blob/main/LICENSE
- Proyecto relacionado (kernel): https://github.com/SNAPKITTYWEST/sovereign-agent-kernel
- Proyecto relacionado (hipervisor ARM64): https://github.com/SNAPKITTYWEST/sovereign-hypervisor-arm64
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
