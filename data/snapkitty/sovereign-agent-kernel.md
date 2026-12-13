# Snapkitty/sovereign-agent-kernel

## Resumen

Sovereign Agent Kernel es un kernel operativo multiagente escrito en ensamblador para procesadores 6502, publicado por Snapkitty (autores Ahmad Ali Parr y Jessica L. Williams, SNAPKITTYWEST). No es un modelo de lenguaje: es un artefacto de sistemas embebidos que implementa cuatro agentes concurrentes bajo un planificador time-triggered, con runtime de Forth threaded code, pipeline criptografico SHA-512/K12 y dinamica orbital Clohessy-Wiltshire en punto fijo Q16.16. Su relevancia radica en que aplica verificacion formal con Idris 2 (15 obligaciones de prueba cerradas) sobre un objetivo de 8 bits sin asignacion dinamica de memoria.

El kernel se distribuye como repositorio con codigo fuente en ensamblador 6502, pruebas en Idris 2 y un compilador de Forth a 6502 tambien en Idris 2. El presupuesto de memoria es de 64 KB: cuatro agentes de 512 bytes cada uno, tablas criptograficas y de trigonometria en pagina fija, y hasta 60 KB de codigo de kernel. La licencia es tri-licencia propia (AGPL, BSL 1.1 o MIT) que requiere revision antes de uso comercial.

La ficha se elabora a partir de la model card y los metadatos de Hugging Face. No hay informacion sobre parametros, contexto, cuantizacion ni benchmarks, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel bare-metal para CPU 6502; planificador time-triggered con 4 agentes, runtime Forth threaded code, criptografia SHA-512/K12 y dinamica orbital CW en Q16.16 |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (el artefacto es codigo, no un modelo linguistico) |
| Licencia | snapkitty-tri-license (AGPL / BSL 1.1 / MIT, a elegir) |
| Formato de pesos | no aplica; se distribuye codigo fuente en ensamblador 6502 y modulos Idris 2 |

## Arquitectura y entrenamiento

El diseno se articula en torno a una interrupcion de temporizador a 100 Hz que dispara `SCHEDULER_TICK` (maximo 84 ciclos) y un `CONTEXT_SWITCH` round-robin de 156 ciclos para cuatro agentes: INSPECTOR (fotogrametria y hash de telemetria), MANIPULATOR (cinematica inversa orbital y asignacion de propulsores), TRANSPORT (propagacion CW y atraque) y RELAY (comunicaciones TDMA y ledger WORM). Cada agente dispone de 512 bytes divididos en diccionario (128 B), pila de datos (128 B), pila de retorno (128 B) y buzon (128 B); el diccionario y la pila de datos se reutilizan como estado Keccak y schedule W de SHA-512 durante las operaciones criptograficas.

No hay entrenamiento ni dataset: el artefacto se construye con un compilador Forth a 6502 escrito en Idris 2 (`idris/ForthTo6502.idr`) que verifica efectos de pila en tipos, calcula el numero de ciclos (`totalCycles : ThreadedCode -> Nat`) y comprueba que cada primitiva cabe en una pagina de 256 bytes. Las reglas NASA-10+ se imponen como tipos dependientes de Idris 2 (totalidad para prohibir recursion, indices `Fin n` para bucles acotados, tipos lineales para cero heap y uso unico de punteros). La innovacion principal es la verificacion formal de un kernel de 8 bits con contabilidad de ciclos y separacion de dominios criptografica.

## Capacidades

- Planificacion determinista de cuatro agentes concurrentes con presupuesto de ciclos acotado.
- Runtime Forth threaded code con compilacion verificada a ensamblador 6502.
- Pipeline criptografico post-cuantico: SHA-512 por hoja de 8192 bytes, Sentinel Break (0xFFFFFFFF), TurboSHAKE128 y tree hashing KangarooTwelve (RFC 8777).
- Atestacion de comandos Ed25519 mediante Sovereign Trust Deed.
- Telemetria sellada WORM, de solo anexado y a prueba de manipulacion.
- Dinamica orbital Clohessy-Wiltshire en Q16.16 con multiplicacion de matriz dispersa (412 ciclos, 248 bytes).
- Asignacion de propulsores y cinematica inversa para operaciones de brazo robotico.
- Comunicaciones con planificacion TDMA.
- No soporta tool calling, function calling, agentes LLM ni capacidades multilingues en el sentido habitual.

## Casos de uso

- Control de vuelo en CubeSats: el kernel puede ejecutar la propagacion orbital CW y la asignacion de propulsores en un microcontrolador 6502 de bajo consumo, con ciclos acotados y sin heap, lo que simplifica la certificacion de tiempo real.
- Telemetria a prueba de manipulacion: el pipeline SHA-512/K12 con sellado WORM permite registrar eventos de a bordo de forma append-only y verificable, adecuado para auditoria posterior en tierra.
- Carga util de fotogrametria: el agente INSPECTOR puede calcular hashes de imagenes y telemetria asociada para garantizar integridad de los datos cientificos transmitidos.
- Demostrador educativo de verificacion formal: sirve para ensenar tipos dependientes de Idris 2 aplicados a un kernel real, con 15 obligaciones de prueba cerradas y trazabilidad de ciclos.
- Simulacion y prototipado de sistemas espaciales: el codigo puede ejecutarse en emuladores 6502 para validar algoritmos de encuentro y atraque antes de portarlos a hardware certificado.
- Experimentacion con criptografia post-cuantica en recursos minimos: la implementacion de KangarooTwelve y TurboSHAKE128 en 6502 permite medir costes reales de ciclos en plataformas restringidas.
- Entorno de referencia para compiladores Forth verificados: el compilador `ForthTo6502.idr` puede reutilizarse para generar codigo con anotaciones de ciclos en otros proyectos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta cifras de ciclos internos: `SCHEDULER_TICK` 84 ciclos, `CONTEXT_SWITCH` 156 ciclos, SHA-512 44.800 ciclos por bloque de 8192 bytes, TurboSHAKE128 21.600 ciclos y multiplicacion CW 412 ciclos.

## Requisitos de hardware

- VRAM: no aplica; el artefacto no requiere GPU.
- CPU objetivo: 6502 bare metal (64 KB de espacio de direcciones).
- Memoria: mapa fijo con zero page para registros, cuatro agentes de 512 B, tablas criptograficas y de trigonometria, y hasta 60 KB de codigo.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Despliegue: emuladores 6502 o hardware real; no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: deterministas por diseno; el planificador se ejecuta a 100 Hz con un maximo de 84 ciclos por tick.

## Comparativa con modelos similares

| Artefacto | Objetivo | Memoria | Verificacion formal | Licencia |
|---|---|---|---|---|
| Sovereign Agent Kernel | 6502 bare metal | 64 KB, cero heap | 15/15 obligaciones en Idris 2 | Tri-licencia AGPL/BSL 1.1/MIT |
| FreeRTOS | MCU de 32 bits | Configurable, con heap | No | MIT |
| Zephyr RTOS | MCU de 32/64 bits | Configurable | Parcial (analisis estatico) | Apache 2.0 |
| seL4 | ARM/RISC-V | Configurable | Si (kernel formal) | BSD-2-Clause |

La comparacion es orientativa: los tres alternativos son sistemas operativos o microkernels de proposito general, mientras que este artefacto es un kernel de agentes especializado en 6502 con criptografia y dinamica orbital integradas. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling de LLM.
- La licencia tri-licencia (AGPL, BSL 1.1 o MIT) exige revisar los terminos concretos antes de cualquier uso comercial; la model card enlaza a un fichero LICENSE separado.
- El objetivo 6502 impone severas restricciones de memoria y velocidad; no es portable directamente a arquitecturas modernas sin reescritura.
- La verificacion formal cubre 15 obligaciones declaradas, pero no consta auditoria externa independiente.
- Las afirmaciones de la model card (reglas NASA-10+, pruebas cerradas, criptografia post-cuantica) deben validarse contra el codigo fuente del repositorio antes de usarse en produccion.
- No hay informacion sobre sesgos, alucinacion ni idiomas porque el artefacto no es linguistico.
- El proyecto tiene cero descargas y cero likes en Hugging Face en la fecha de consulta, lo que indica ausencia de adopcion o validacion por la comunidad.
- La fecha de creacion indicada (2026-09-03) es posterior a la fecha actual, lo que sugiere metadatos inconsistentes que conviene contrastar.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-agent-kernel
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-agent-kernel
- Licencia: https://huggingface.co/Snapkitty/sovereign-agent-kernel/blob/main/LICENSE
- Sovereign Hypervisor ARM64: https://github.com/SNAPKITTYWEST/sovereign-hypervisor-arm64
- Pruebas criptograficas Idris: https://github.com/SNAPKITTYWEST/sovereign-agent-kernel/blob/main/idris/CryptoVerify.idr
- Reglas NASA-10+: https://github.com/SNAPKITTYWEST/sovereign-agent-kernel/blob/main/idris/NASA10Plus.idr
- Compilador Forth a 6502: https://github.com/SNAPKITTYWEST/sovereign-agent-kernel/blob/main/idris/ForthTo6502.idr
- Kernel en ensamblador: https://github.com/SNAPKITTYWEST/sovereign-agent-kernel/blob/main/src/kernel.asm
- SHA-512 en ensamblador: https://github.com/SNAPKITTYWEST/sovereign-agent-kernel/blob/main/src/sha512.asm
- Runtime Forth: https://github.com/SNAPKITTYWEST/sovereign-agent-kernel/tree/main/forth
