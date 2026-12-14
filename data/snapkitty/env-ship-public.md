# Snapkitty/env-ship-public

## Resumen

`env-ship-public` no es un modelo de lenguaje: es una utilidad de linea de comandos escrita en Bash y Python, publicada por el usuario Snapkitty en Hugging Face bajo el identificador `Snapkitty/env-ship-public`. Su funcion es envolver scripts de shell en sobres JSON estructurados que incluyen el hash SHA-256 del payload, firmas opcionales Ed25519, referencias a pruebas formales (Lean/Isabelle) y metadatos de procedencia, de modo que ningun script se ejecute sin un recibo verificable asociado.

El proyecto responde a un problema de gobernanza en pipelines de despliegue: la ejecucion de scripts arbitrarios sin trazabilidad ni verificacion criptografica. Env-ship propone un flujo encapsular, verificar, extraer y ejecutar, con validacion de esquema y soporte para procesamiento por lotes. La model card lo describe como una "utilidad de sobre de scripts verificable para ejecucion gobernada".

La relevancia actual es limitada dentro del ecosistema de IA: no contiene pesos, no realiza inferencia y no dispone de pipeline declarado en Hugging Face. Su interes es como herramienta de infraestructura para equipos que necesiten auditar la ejecucion de scripts en entornos regulados. El repositorio registra cero descargas y cero likes en el momento de la consulta, y la licencia cambio de MIT a AGPL-3.0 con fecha de corte 2026-10-07.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (utilidad CLI en Bash y Python; no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 (las versiones publicadas antes del 2026-10-07 eran MIT) |
| Formato de pesos | No disponible (no hay pesos; el artefacto es un sobre JSON con payload en base64) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El proyecto es una herramienta de linea de comandos que transforma un script de shell en un sobre JSON mediante una cadena de operaciones: codificacion base64 del script, calculo del hash SHA-256, construccion del JSON con metadatos (autor, infraestructura, protocolo de confianza, especificacion de auditoria, marca temporal), firma opcional con Ed25519 via OpenSSL y validacion contra un esquema. La extraccion invierte el proceso y verifica el hash antes de escribir el script resultante.

El sobre sigue un formato versionado (`envelope_version` 1.0.0) con campos como `envelope_id`, `hash`, `proof_ref`, `payload_b64` y `signature`. La innovacion tecnica destacable es la integracion de referencias a pruebas formales (identificadores de teoremas Lean/Isabelle y recibos WORM) junto a la firma criptografica, lo que permite encadenar la ejecucion de un script con una justificacion formal verificable. Las dependencias son `jq`, `sha256sum`, `base64` y `openssl`.

## Capacidades

- Encapsulacion de scripts de shell en sobres JSON con hash SHA-256 del payload.
- Firma y verificacion de sobres con Ed25519 mediante OpenSSL.
- Adjuncion de referencias a pruebas formales (Lean/Isabelle) y recibos WORM.
- Validacion de esquema del sobre antes de la extraccion.
- Extraccion verificada del script original a partir del sobre.
- Inspeccion de metadatos del sobre.
- Procesamiento por lotes de todos los ficheros `.sh` de un directorio.
- Configuracion mediante variables de entorno (`ENVELOPE_AUTHOR`, `ENVELOPE_INFRASTRUCTURE`, `TRUST_PROTOCOL`, `ENVELOPE_AUDIT_SPEC`).
- Integracion con CI/CD mediante un workflow de GitHub Actions que ejecuta encapsular, verificar, extraer y comparar diferencias.
- No dispone de generacion de texto, razonamiento, codigo generativo, vision, audio, tool calling de modelos ni capacidades multilingues.

## Casos de uso

- Gobernanza de despliegues: encapsular cada script de despliegue antes de ejecutarlo en produccion, de modo que quede un recibo con hash y autor que permita auditar quien ejecuto que y cuando. Es adecuado porque el hash SHA-256 detecta cualquier modificacion posterior del script.
- Cadena de custodia en entornos regulados: firmar los sobres con Ed25519 y verificar la firma antes de la extraccion, lo que permite demostrar que el script ejecutado procede de un autor concreto y no ha sido alterado.
- Verificacion formal en pipelines criticos: adjuntar referencias a teoremas Lean o Isabelle al sobre de un script que implemente una transformacion sensible, vinculando la ejecucion con una prueba formal del comportamiento esperado.
- Migracion masiva de scripts: usar el comando `batch` para encapsular y firmar todos los `.sh` de un directorio con referencias de prueba, facilitando la adopcion progresiva en repositorios grandes.
- Auditoria de CI/CD: integrar el workflow de GitHub Actions que encapsula, verifica, extrae y compara diferencias en cada push, detectando scripts que no pasan la validacion de esquema o cuya firma no cuadra.
- Reproducibilidad de entornos: distribuir scripts como sobres JSON autoverificables en lugar de ficheros sueltos, de forma que el receptor pueda comprobar integridad y procedencia antes de ejecutar nada.
- Formacion y demostraciones: el directorio `demo` incluye un recorrido interactivo (`interactive.sh`) y un ejemplo rapido (`quick.sh`) utiles para explicar el flujo de verificacion a equipos nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No requiere GPU ni VRAM: es una utilidad CLI que opera sobre ficheros de texto.
- CPU suficiente para calcular SHA-256 y firmas Ed25519; el coste es despreciable para scripts de tamano tipico.
- Dependencias de sistema: `jq`, `sha256sum` (coreutils), `base64` y `openssl`. En Ubuntu/Debian se instalan con `sudo apt-get install jq coreutils openssl`; en macOS, `brew install jq`.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; dependen del tamano de los scripts y del numero de ficheros procesados en lote.

## Comparativa con modelos similares

| Herramienta | Funcion | Verificacion criptografica | Referencias a pruebas formales | Licencia |
|---|---|---|---|---|
| env-ship-public | Sobres JSON para scripts de shell | SHA-256 y Ed25519 opcional | Si (Lean/Isabelle, WORM) | AGPL-3.0 (MIT en versiones anteriores al 2026-10-07) |
| Sigstore/cosign | Firma de artefactos y contenedores | Si (claves efimeras, transparencia) | No | Apache-2.0 |
| in-toto | Atestacion de la cadena de suministro de software | Si (firmas sobre metadatos) | No de forma nativa | Apache-2.0 |
| SLSA provenance | Marco de procedencia de artefactos | Depende de la implementacion | No | Especificacion abierta |

La comparativa se ofrece a titulo orientativo; no se han publicado mediciones comparativas en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no procesa lenguaje natural. Cualquier expectativa de inferencia es erronea.
- La licencia AGPL-3.0 impone obligaciones de compartir el codigo fuente, incluida la clausula de uso en red, lo que puede afectar a productos comerciales que lo integren; el autor ofrece una licencia comercial alternativa previa solicitud por correo.
- Las versiones publicadas antes del 2026-10-07 estaban bajo MIT; las copias obtenidas bajo esos terminos conservan esa licencia, lo que genera una situacion de licencias mixtas que conviene documentar.
- La verificacion depende de la correcta gestion de las claves privadas Ed25519; una clave comprometida invalida la garantia de autoria.
- La firma es opcional: un sobre sin firma solo garantiza integridad frente a modificaciones accidentales, no autoria.
- El proyecto registra cero descargas y cero likes, y no tiene pipeline declarado en Hugging Face; la madurez y el mantenimiento no pueden evaluarse a partir de los datos disponibles.
- Los enlaces del README apuntan a rutas genericas (`your-org`, `your-name`) en varios ejemplos, lo que sugiere que parte de la documentacion no esta adaptada al repositorio real.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma porque no aplican a una utilidad CLI.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/env-ship-public
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/env-ship-public
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Contacto para licencia comercial: mailto:A.parr@belespritdaccord.uk
