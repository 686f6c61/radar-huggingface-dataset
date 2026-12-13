# Snapkitty/sovereign-addr

## Resumen

`Snapkitty/sovereign-addr` no es un modelo de inteligencia artificial, sino una herramienta criptografica publicada en Hugging Face bajo el identificador `Snapkitty/sovereign-addr`. Se trata de una utilidad escrita en Rust (edicion 2021) que implementa un esquema de direccionamiento canonico de artefactos JSON para el ecosistema SnapKitty. Su funcion es transformar un artefacto JSON en una direccion determinista con prefijo `snapaddr:` seguida de un digest SHA-256 de 64 caracteres hexadecimales en minusculas, junto con un recibo WORM (write once, read many) sellado y con marca temporal.

El problema que resuelve es la identidad estable de artefactos digitales: garantizar que el mismo contenido semantico produzca siempre los mismos bytes canonicos y, por tanto, la misma direccion, independientemente del orden de las claves o de la forma Unicode de las cadenas. Para ello aplica validacion de admisibilidad JSON, normalizacion Unicode NFC, serializacion canonica con claves ordenadas y sin espacios en blanco, y hashing SHA-256.

Es relevante en contextos de trazabilidad, auditoria y verificacion de integridad de artefactos, no como modelo generativo. No dispone de parametros, ventana de contexto ni capacidades de inferencia. La informacion disponible sobre el proyecto es escasa: cero descargas y cero likes en el momento de la consulta, y la model card esta incompleta (la tabla de invariantes aparece truncada). Cualquier uso como "modelo" en el sentido de IA seria un error de categorizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta criptografica en Rust, no red neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 (segun metadatos de Hugging Face); la model card referencia ademas una "Sovereign Source" en `SOVEREIGN.md` |
| Formato de pesos | No aplica (crate de Rust distribuido via `cargo install`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de red neuronal. El proyecto es una libreria y CLI en Rust que implementa un pipeline determinista de seis pasos: validacion de admisibilidad JSON mediante recorrido por etapas no recursivo, normalizacion de cadenas a Unicode NFC, serializacion JSON canonica (claves ordenadas, sin espacios en blanco), hashing SHA-256, emision de la direccion `snapaddr:<64hex>` y generacion de un recibo WORM sellado con SHA-256 y marca temporal.

La model card incluye reglas en sintaxis tipo Datalog que formalizan la relacion entre artefacto, admisibilidad, normalizacion, serializacion, digest y direccion, asi como la generacion del recibo y la nocion de artefacto aceptado o rechazado. El repositorio declara 12 tests en estado "passing" y un estandar de recibo denominado `SNAPKITTY-SOVEREIGN-ADDR-1` con algoritmo `snap-sha256-v1`. No se documenta composicion de dataset, tokens de entrenamiento ni tecnicas de RLHF/DPO porque no aplican.

## Capacidades

- Calculo de direcciones canonicas de artefactos JSON con prefijo `snapaddr:` y digest SHA-256 de 64 caracteres hexadecimales.
- Invariancia frente al orden de claves: `{"b":2,"a":1}` y `{"a":1,"b":2}` producen la misma direccion.
- Equivalencia Unicode NFC: formas precompuestas y descompuestas de una misma cadena generan la misma direccion.
- Validacion de admisibilidad JSON con recorrido no recursivo por etapas.
- Generacion de recibos WORM sellados con SHA-256 y marca temporal, con estado `accepted`.
- Verificacion de direcciones y de recibos mediante API Rust (`verify_address`, `verify_receipt`).
- Interfaz CLI con subcomandos `encode`, `receipt`, `verify` y `validate`.
- API Rust publica con funciones `sovereign_address`, `sovereign_address_bytes`, `canonical_bytes`, `worm_receipt`, `verify_address` y `verify_receipt`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues en el sentido de un modelo de lenguaje.

## Casos de uso

- Verificacion de integridad de artefactos en pipelines de build: calcular la direccion canonica de cada JSON generado y compararla con la esperada para detectar alteraciones de contenido, orden de claves o codificacion Unicode.
- Auditoria y trazabilidad con recibos WORM: emitir un recibo sellado y con marca temporal por cada artefacto aceptado, de modo que un tercero pueda verificar posteriormente que el contenido no ha cambiado.
- Deduplicacion de artefactos semanticamente identicos: dos ficheros JSON con distinto formateo pero mismo contenido produciran la misma direccion, lo que permite almacenar una sola copia.
- Cache y direccionamiento de contenido en sistemas distribuidos: usar la direccion `snapaddr:` como clave de cache o identificador de contenido inmutable en lugar de rutas o nombres de fichero.
- Integracion en CI/CD como paso de validacion: ejecutar `snapaddr validate` y `snapaddr verify` sobre artefactos de configuracion para bloquear merges que rompan invariantes de canonicalidad.
- Firma y sellado de registros de configuracion o metadatos: generar recibos verificables para configuraciones de despliegue, manifiestos o registros de auditoria que requieran prueba de no modificacion.
- Normalizacion de datos de entrada en sistemas que reciben JSON de multiples fuentes: aplicar la canonicalizacion antes de comparar o almacenar para evitar duplicados por diferencias de orden de claves o de forma Unicode.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara 12 tests en estado "passing"; no se ofrecen metricas de throughput, latencia ni comparaciones de rendimiento.

## Requisitos de hardware

- No requiere GPU: es una herramienta de CPU que ejecuta hashing SHA-256 y serializacion JSON.
- VRAM estimada: no aplica.
- GPU recomendadas: no aplica.
- Cabe en cualquier maquina con toolchain de Rust; el consumo de memoria depende del tamano del artefacto JSON procesado.
- Despliegue: instalacion como binario o crate de Rust mediante `cargo install snapkitty-sovereign-addr`; puede integrarse como dependencia en proyectos Rust.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del tamano del artefacto y del hardware.

## Comparativa con modelos similares

| Herramienta | Enfoque | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Snapkitty/sovereign-addr | Canonicalizacion JSON + SHA-256 + recibo WORM | `snapaddr:<64hex>` y recibo sellado | AGPL-3.0 | Hugging Face y GitHub |
| jq + sha256sum | Canonicalizacion manual y hashing generico | Hash sin formato de direccion ni recibo | MIT / GPL segun herramientas | Ampliamente disponible |
| JSON Canonicalization Scheme (RFC 8785) | Canonicalizacion JSON estandarizada | Bytes canonicos para hashing | Especificacion abierta | Implementaciones varias |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de IA: no genera texto, no razona ni procesa lenguaje natural. Categorizarlo como modelo seria incorrecto.
- La model card esta truncada: la tabla de invariantes aparece incompleta, lo que impide verificar todas las garantias declaradas.
- La licencia presenta ambiguedad: los metadatos indican AGPL-3.0, pero la model card referencia una licencia "Sovereign Source" en `SOVEREIGN.md`; conviene revisar ambos documentos antes de un uso comercial.
- AGPL-3.0 impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; es una restriccion relevante para integracion en productos propietarios o servicios SaaS.
- No hay evidencia de adopcion: cero descargas y cero likes en el momento de la consulta, y un unico autor; el proyecto no cuenta con validacion externa.
- El algoritmo `snap-sha256-v1` es propio del ecosistema SnapKitty y no esta estandarizado; la interoperabilidad con otras herramientas depende de reimplementar la canonicalizacion exacta.
- Riesgo de dependencia de un unico mantenedor y de un ecosistema cerrado ("SnapKitty ecosystem"), con posible falta de soporte a largo plazo.
- No se documentan sesgos ni alucinaciones porque no aplica, pero si existe riesgo de falsa confianza si se usa como unica garantia de integridad sin verificar el sellado del recibo.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-addr
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-addr
- Documento de licencia soberana referenciado en la model card: `SOVEREIGN.md` (dentro del repositorio de GitHub)
