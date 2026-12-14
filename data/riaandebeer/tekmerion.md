# riaandebeer/tekmerion

## Resumen

Tekmerion es un sistema de investigacion escrito en Rust, desarrollado por el autor riaandebeer, orientado a la construccion de pruebas formales sobre codigo maquina, la verificacion independiente de certificados y la gestion del ciclo de vida de la evidencia formal. No es un modelo de lenguaje ni una red neuronal: es una herramienta de software de investigacion que automatiza la construccion de demostraciones de correccion para rutinas aritmeticas reales, explotando la estructura de la aritmetica multiprecision para reducir el coste de la prueba.

La idea central del proyecto es que construir una prueba, decidir si es valida y determinar si sigue aplicandose a un artefacto concreto son tres problemas distintos que deben tener fronteras de confianza separadas. Tekmerion vincula la evidencia a las afirmaciones, artefactos y dependencias a las que se refiere, de modo que un cambio pueda invalidar exactamente la garantia afectada y no mas.

El estado actual (version 0.5.1, etiqueta v0.5.1, preparada el 10 de diciembre de 2026 sobre la rama de desarrollo `staging`) reporta un teorema de codigo maquina aceptado y verificado por el kernel: el cierre de `bignum_madd` en x86. La solidez abstracta de los certificados se ha demostrado en Lean, pero el refinamiento hasta el verificador Rust en ejecucion sigue abierto. No se reclama ninguna certificacion de seguridad ni cualificacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (sistema de software en Rust para construccion y verificacion de pruebas formales; no es un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de codigo Rust; tamano del repo 0.1 GB) |

## Arquitectura y entrenamiento

Tekmerion no es un modelo entrenado, sino un sistema de software con tres fronteras de confianza explicitas. El kernel de HOL Light actua como autoridad final; el emisor de pruebas es un constructor no confiable; y "checked" significa un veredicto sellado por el kernel. El sistema explota carries, borrows, pesos de limb y residuos modulares antes de reducir un problema aritmetico a un solver de proposito general ("structure before search"), exige que la evidencia preceda a la autoridad ("evidence before authority") y vincula la evidencia a su sujeto y versiones de dependencia exactas ("identity before admission").

El hito actual es un teorema de codigo maquina verificado, el cierre de `bignum_madd` en x86, emitido integramente por `emit_x86` sin texto empalmado. Su veredicto sellado `CheckedVerdict` tiene `hyp=0`, `frees=0` y `axiom_mask=[1,2,3]`, con digests de termino/conclusion y de objeto registrados, y ejecuciones del kernel y del adjudicador con `rc=0`. La solidez abstracta del certificado esta probada en Lean; el refinamiento al verificador Rust ejecutable permanece abierto. El conteo honesto de plantillas reporta 1 texto escrito a mano especifico de rutina (`PASS_CLOSE_TACTIC`, 712 lineas, indexado sobre `VarArith::Madd`) y 0 elementos historicos aun suministrados a mano; la fila es "templated", no descubierta, y `independently_constructed` es falso.

## Capacidades

- Construccion de pruebas formales de correccion para rutinas aritmeticas reales sobre codigo maquina (x86), con un caso verificado (`bignum_madd`).
- Verificacion independiente de certificados mediante un camino de comprobacion nativo cuya solidez puede demostrarse a su vez.
- Emision de pruebas completa por parte del emisor (`emit_x86`), sin texto empalmado.
- Sellado de veredictos por el kernel con registro de digests de termino/conclusion y de objeto.
- Admision estricta a nivel de registro de observaciones (`bound-observation/v1`) mediante `--admit-observation`, con re-hash de todos los componentes.
- Verificacion de bundles portables con `--check-bundle`, que vincula cada rol (respuesta, objeto, enunciado, veredicto y transcripcion descomprimida) al digest ancla del manifiesto.
- Gestion del ciclo de vida de la evidencia: vinculacion a afirmaciones, artefactos y versiones de dependencia, con invalidacion precisa ante cambios.
- Restauracion reproducible de artefactos historicos mediante `tools/restore_historical_adjudicator.sh`, que rechaza la operacion salvo que los bytes restaurados coincidan con el hash esperado.

## Casos de uso

- Verificacion formal de rutinas aritmeticas de precision multiple: Tekmerion construye y verifica pruebas para rutinas como `bignum_madd` en x86, explotando carries, borrows y pesos de limb para reducir el coste frente a un solver general.
- Auditoria de cadenas de confianza en herramientas de prueba: separa el emisor (no confiable) del kernel (autoridad) y del adjudicador, permitiendo auditar que un veredicto "checked" procede realmente de un kernel con `rc=0`.
- Gestion de evidencia formal en entornos cambiantes: al vincular la evidencia a versiones de dependencia y artefactos concretos, un cambio en el binario o en una dependencia invalida solo la garantia afectada, lo que resulta adecuado para pipelines de integracion continua con requisitos de correccion.
- Distribucion reproducible de certificados: el bundle `research/evidence/x86.bignum_madd/` permite que un checkout limpio vuelva a verificar los bytes sin depender de `.bench/`, util para revision por terceros.
- Deteccion de manipulacion de artefactos: `--check-bundle` con cinco controles de manipulacion rechazados por nombre sirve como mecanismo de integridad en la entrega de evidencia.
- Investigacion en metodologia de pruebas: el conteo honesto de plantillas (`tools/hand_choices.py`) y la distincion explicita entre filas "templated" y "discovered" permiten estudiar cuanto de una prueba es automatizacion real y cuanto es texto escrito a mano.
- Restauracion de artefactos historicos para reproducibilidad: el adjudicador historico comprimido en `.xz` y restaurado con verificacion de hash permite reproducir capturas antiguas de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta resultados concretos del unico hito verificado, que se recogen a continuacion como datos de ejecucion, no como benchmarks comparativos:

| Metrica | Valor |
|---|---|
| Teorema verificado | x86 `bignum_madd` (cierre) |
| Digest de la respuesta emitida | `ac6c4c0ed89f6988a3a00245e19ddac55f641138b5bcc53dad856d311b9ca927` |
| Tamano de la respuesta | 169177 B |
| `hyp` / `frees` / `axiom_mask` | 0 / 0 / [1,2,3] |
| Digest termino/conclusion | `00dd0e4946766c22009fdb811c56ebef0327697c986dd2c0ba85e03184a0670f` |
| Digest de objeto | `2cd7c6ce06e319cc5a3f6150cb23ba0c430075d3aab95aa766e002862f461e80` |
| Kernel `rc` / adjudicador `rc` | 0 / 0 |
| Admision estricta a nivel de registro | `admitted 1` |
| Admision a tabla | Rechazada (`certificate-no-recorded-emission-row`; binding `xcii329` obsoleto) |
| Bundle portable | 6 ficheros, pasa `--check-bundle`; 5 controles de manipulacion rechazados |
| Transcripcion | 30672 B comprimida desde 792705 B |
| Adjudicador historico | `54a47815…`, 136705944 B; `.xz` de 14837688 B |
| Plantillas escritas a mano | 1 (`PASS_CLOSE_TACTIC`, 712 lineas); 0 historicas a mano |

## Requisitos de hardware

- No disponible: la informacion proporcionada no incluye requisitos de VRAM, GPU ni latencia, ya que Tekmerion no es un modelo neuronal.
- El sistema se distribuye como crate de Rust (crates.io) y repositorio de codigo; el despliegue consiste en compilar y ejecutar el binario Rust.
- El adjudicador historico descomprimido ocupa 136 MB y se restaura desde un `.xz` de aproximadamente 14,8 MB; el bundle de evidencia ocupa 0,1 GB en total.
- Opciones de despliegue: compilacion desde el crate `tekmerion` o desde el repositorio; verificacion de bundles con `--check-bundle` y admision con `--admit-observation`.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (sistemas de construccion y verificacion de pruebas formales sobre codigo maquina).

## Limitaciones y advertencias

- Es software de investigacion: no se reclama certificacion de seguridad ni cualificacion para produccion.
- La solidez abstracta del certificado esta probada en Lean, pero el refinamiento hasta el verificador Rust en ejecucion sigue abierto; existe por tanto una brecha entre la garantia abstracta y el codigo que se ejecuta.
- El unico resultado aceptado es un teorema verificado (`bignum_madd` en x86); el hermano renombrado por registros esta verificado por el kernel solo como prueba de generalidad, no como nueva fila de cobertura.
- La admision a tabla permanece pendiente: el fold rechaza por `certificate-no-recorded-emission-row` y por un binding de motor `xcii329` obsoleto; `evidence_key` sigue siendo `unknown`.
- La auditoria de identidad aceptada nombra una respuesta distinta (`1e78c583…`) de la que verifico la captura sellada (`ac6c4c0e…`), lo que impide la admision a tabla.
- La fila esta "templated", no descubierta, e `independently_constructed` es falso; la automatizacion real es limitada.
- Los dos hashes registrados no son intercambiables: el digest termino/conclusion y el sha256 del fichero de enunciado `query.txt` identifican objetos distintos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idiomas soportados no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/riaandebeer/tekmerion
- Crates.io: https://crates.io/crates/tekmerion
- Bundle de evidencia: `research/evidence/x86.bignum_madd/` (dentro del repositorio)
- Script de restauracion: `tools/restore_historical_adjudicator.sh`
- Herramienta de conteo de plantillas: `tools/hand_choices.py`
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos distintos de los enlaces anteriores.
