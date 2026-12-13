# Snapkitty/sovereign-prism

## Resumen

Snapkitty/sovereign-prism, publicado bajo el nombre snap-prism-ocaml, no es un modelo de lenguaje: es un compilador no recursivo escrito en OCaml 5.0 para el ecosistema SnapKitty. Su funcion es transformar artefactos JSON en representaciones canonicas deterministas, calcular etiquetas SHA-256 dobles (prefijo `snapsha256d:`) y sellar testigos WORM (write-once, read-many) que permiten verificar la admision de un artefacto frente a un indice primo objetivo.

El proyecto resuelve un problema de trazabilidad e integridad: dado un artefacto de entrada, produce una huella reproducible e independiente del orden de claves, junto con un testigo sellado que puede auditarse. La tuberia interna, denominada psi-pipeline, recorre cuatro etapas (Nerve, PostnikovTower, HomotopyGroups, KInvariants) inspiradas en topologia algebraica, aunque la model card no detalla la fundamentacion matematica de cada paso.

Es relevante en el nicho de compiladores verificables y gobernanza de artefactos, no en el de IA generativa. No incluye pesos neuronales, tokenizador ni pipeline de Hugging Face; el repositorio aloja codigo fuente y documentacion. Cualquier evaluacion como modelo de lenguaje carece de sentido con los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Compilador no recursivo por etapas (psi-pipeline) en OCaml 5.0; no es una red neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0, con licencia comercial propietaria opcional de Snapkitty Collective LLC |
| Formato de pesos | no disponible; el artefacto distribuido es codigo fuente OCaml (build con dune) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline determinista de cuatro etapas: `Nerve` toma una matriz de adyacencia y produce un 1-esqueleto; `PostnikovTower` lo convierte en una filtracion de k-invariantes; `HomotopyGroups` calcula grupos pi_k(B); y `KInvariants` genera vectores invariantes. Antes del pipeline, un modulo `Carrier` tipa la entrada JSON y produce bytes canonicos, sobre los que se aplica SHA-256 doble. El resultado se sella en un testigo WORM y se valida contra `allowed_prime_indices` mediante un validador de admision.

Los invariantes declarados son: ausencia de recursion (todo el calculo es por etapas), I/O tipada en cada frontera, determinismo (misma entrada, misma salida), sellado WORM y comportamiento fail-closed ante cualquier error. No hay entrenamiento, datos ni RLHF: el proyecto no es un modelo aprendido. La model card reporta 10 tests pasando con `dune test`, sin detallar su cobertura.

## Capacidades

- Canonicalizacion de artefactos JSON con invariancia al orden de claves (demostrada en la model card con dos ordenaciones distintas que producen la misma etiqueta).
- Calculo de etiquetas SHA-256 dobles con formato `snapsha256d:<hex>`.
- Verificacion de etiquetas contra un artefacto (`snap-prism verify`).
- Generacion de testigos WORM sellados en JSON con campos `standard`, `algorithm`, `artifact_hash`, `label`, `status`, `witness_hash` y `timestamp`.
- Validacion de admision frente a un indice primo objetivo.
- Interfaz CLI (`infer`, `verify`, `witness`) y API OCaml embebible.
- No dispone de generacion de texto, razonamiento, codigo generativo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Integridad de artefactos en CI/CD: ejecutar `snap-prism witness` sobre cada artefacto generado en un pipeline y archivar el testigo sellado como evidencia de build reproducible.
- Deduplicacion de configuraciones: la invariancia al orden de claves permite comparar ficheros JSON semanticamente equivalentes mediante su etiqueta, sin normalizar manualmente.
- Auditoria de cadena de custodia: el sello WORM y el campo `timestamp` sirven como registro append-only de artefactos aceptados por el validador de admision.
- Gobernanza de despliegues: usar el validador de admision con `allowed_prime_indices` como puerta fail-closed antes de promover un artefacto a produccion.
- Verificacion de terceros: distribuir la etiqueta `snapsha256d:` junto al artefacto para que cualquier parte recalcule y confirme la huella con `snap-prism verify`.
- Herramienta interna para equipos OCaml: integrar `Snap_prism_ocaml` como biblioteca en servicios existentes que necesiten canonicalizacion y sellado sin salir del ecosistema opam/dune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es "10 tests passing" en la model card, sin datos de latencia, throughput ni comparacion con otras implementaciones.

## Requisitos de hardware

- No requiere GPU ni VRAM: es codigo OCaml que se compila con dune y se ejecuta en CPU.
- Dependencias de build: OCaml 5.0, opam y dune; instalacion via `opam install snap-prism` o `dune build && dune install`.
- Cabe en cualquier maquina capaz de ejecutar OCaml 5.0; no hay requisitos de memoria publicados.
- Opciones de despliegue: binario CLI `snap-prism` o biblioteca embebida en aplicaciones OCaml.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Funcion principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| Snapkitty/sovereign-prism | Compilador OCaml | Canonicalizacion, hash SHA-256d y sellado WORM | AGPL-3.0 + comercial | Hugging Face y GitHub |
| jq / jcs | Utilidades JSON | Canonicalizacion JSON (RFC 8785) | MIT / varias | Amplia |
| sha256sum (coreutils) | Utilidad CLI | Hash SHA-256 simple | GPL | Estandar en sistemas Unix |
| in-toto | Framework de supply chain | Atestacion y verificacion de artefactos | Apache-2.0 | Amplia |

La comparacion con modelos de lenguaje no procede: sovereign-prism no compite en la categoria de modelos generativos. Frente a utilidades de canonicalizacion y hashing, su diferencial es el sellado WORM y el validador de admision, a costa de una licencia AGPL-3.0 con obligaciones de red.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no procesa lenguaje natural; evaluarlo como tal es un error categorico.
- La licencia AGPL-3.0 impone obligaciones de comparticion de codigo, incluido el uso en red; para uso propietario se requiere licencia comercial de Snapkitty Collective LLC.
- El repositorio registra 0 descargas y 0 likes, sin adopcion externa verificable ni auditoria independiente publicada.
- La model card no documenta la fundamentacion matematica de las etapas Nerve, PostnikovTower, HomotopyGroups y KInvariants; la terminologia topologica puede no corresponder a construcciones formales.
- Solo se reportan 10 tests; no hay informacion sobre cobertura, fuzzing ni analisis de seguridad del codigo.
- El comportamiento fail-closed implica que cualquier error termina el procesamiento, lo que exige gestion de errores robusta en integraciones de produccion.
- No hay datos publicados de rendimiento, latencia ni escalabilidad.
- Idiomas soportados: no disponible; la interfaz es CLI y API OCaml, sin soporte linguistico declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-prism
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-prism
- OCaml: https://ocaml.org/
- Licencia AGPL-3.0 (referenciada en el repositorio como LICENSE)
- Licencia comercial: contacto via Snapkitty Collective LLC (correo indicado en la model card)
