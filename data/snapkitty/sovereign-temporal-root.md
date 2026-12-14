# Snapkitty/sovereign-temporal-root

## Resumen

Sovereign Temporal Root es un artefacto publicado en Hugging Face bajo el identificador `Snapkitty/sovereign-temporal-root` que, segun su model card, no contiene pesos de un modelo de lenguaje sino un protocolo criptografico de comunicacion. El autor declarado es Ahmad Ali Parr, vinculado al Bel Esprit D'Accord Irrevocable Trust, y el repositorio se presenta como una implementacion de un canal cifrado con clave derivada de hardware y de un epoch temporal, con cifrado ChaCha20 y KDF SHA-512.

El problema que dice resolver es la coordinacion de claves entre cliente y servidor: ambas partes derivan la misma clave de 256 bits a partir de un compuesto de identificadores de hardware (UUID de placa base, CPU ID y machine ID) y del epoch calculado como `floor(unix_time / window_seconds)`, sincronizado por NTP. No hay intercambio de claves, handshake ni certificados, y la rotacion por epoch invalida automaticamente las claves capturadas (efecto que el autor denomina "ghost port").

Es relevante ahora unicamente como objeto de evaluacion critica: el repositorio tiene cero descargas y cero likes, no declara pipeline, no declara idiomas y no contiene ningun modelo entrenado. La ficha se redacta con los datos disponibles y marca explicitamente como no disponible todo lo que la model card no especifica. No debe confundirse con un LLM ni evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; protocolo criptografico (ChaCha20 + SHA-512) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (AGPL-3.0 para uso open source; licencia comercial propietaria de pago para uso comercial) |
| Formato de pesos | no disponible (el repositorio contiene un `index.html` autocontenido y codigo Python, no pesos) |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. La "arquitectura" descrita es un esquema de derivacion de claves: `composite = MB_UUID | CPU_ID | MACHINE_ID`, `epoch = floor(time.time() / window_seconds)`, `digest = SHA-512(SOVEREIGN_SALT || composite || epoch)` y `key = digest[:32]` para ChaCha20 de 256 bits. Los nonces se separan por direccion (`nonce_tx = 0 || packet_counter`, `nonce_rx = 1 || packet_counter`) para evitar reutilizacion de nonce entre flujos.

Los parametros operativos declarados son: rotacion de clave por epoch con ventana por defecto de 86400 segundos, escucha en `0.0.0.0:4433` sin SNI ni certificados, buffer de deriva opcional que acepta el epoch actual y el anterior, y sincronizacion exclusivamente por NTP. El repositorio incluye una demo web que ejecuta `crypto.subtle.digest('SHA-512')` en el navegador y un `index.html` sin dependencias ni paso de build.

## Capacidades

- Derivacion determinista de claves de 256 bits a partir de hardware y tiempo, sin intercambio de material secreto.
- Cifrado de flujo con ChaCha20 y nonces ortogonales para TX y RX.
- Rotacion automatica de clave por epoch temporal.
- Ausencia de handshake, SNI y certificados TLS en el canal descrito.
- Demo en navegador con SHA-512 nativo (`crypto.subtle`).
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion de seguridad de esquemas de clave derivada de hardware: util para analizar en un laboratorio como se comporta la derivacion ante cambios de placa, CPU o clonado de maquina.
- Estudio de rotacion temporal de secretos: sirve como referencia didactica de ventanas de epoch y buffers de deriva en sistemas con relojes sincronizados por NTP.
- Analisis de reutilizacion de nonce: el esquema de nonces ortogonales TX/RX es un caso concreto para revisar en auditorias de cifrado de flujo.
- Prototipo de canal en entornos con conectividad intermitente: la ausencia de handshake simplifica el arranque, aunque requiere evaluar la dependencia de NTP.
- Docencia sobre criptografia aplicada: la demo en `index.html` permite reproducir la derivacion SHA-512 en el navegador sin dependencias.
- Revision de modelos de licenciamiento dual: el esquema AGPL-3.0 mas licencia comercial es un ejemplo practico para equipos que evaluan obligaciones de red.

No se recomienda su uso en produccion sin una auditoria criptografica independiente; la model card no aporta analisis formal ni resultados de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye latencias, throughput, resistencia a ataques ni comparaciones medidas.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos ni inferencia de red neuronal.
- GPU: no aplica.
- Consumer GPU: no aplica.
- Despliegue: servidor Python con el codigo del repositorio y demo estatica servida con `python -m http.server 8000` o abriendo `index.html` directamente.
- Dependencia de hardware: la clave se ata al compuesto UUID de placa base, CPU ID y machine ID, por lo que el traslado de maquina o la virtualizacion pueden romper la derivacion.
- Dependencia de red: sincronizacion NTP; la deriva de reloj entre extremos debe quedar dentro de la ventana de epoch o del buffer opcional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Sovereign Temporal Root | WireGuard | TLS 1.3 (con certificados) | SSH |
|---|---|---|---|---|
| Tipo | Protocolo de clave derivada de hardware y tiempo | VPN con intercambio de claves | Canal cifrado autenticado | Acceso remoto autenticado |
| Intercambio de claves | Ninguno (derivacion por NTP) | Si (Curve25519) | Si (ECDHE) | Si (ECDHE) |
| Rotacion de clave | Por epoch (86400 s por defecto) | Rekey periodico | Por sesion | Por sesion |
| Dependencia de hardware | Si (UUID, CPU ID, machine ID) | No | No | No |
| Certificados / SNI | No | No | Si | No |
| Licencia | AGPL-3.0 + comercial | GPLv2 | Estandar abierto | Estandar abierto |
| Madurez y auditoria | No disponible | Ampliamente auditado | Ampliamente auditado | Ampliamente auditado |

La comparacion se ofrece solo como referencia de categoria; no hay datos medidos que permitan comparar rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier evaluacion como LLM carece de sentido.
- Cero descargas y cero likes; sin evidencia de uso, auditoria ni revision por terceros.
- La seguridad depende de la sincronizacion NTP: un atacante con control del reloj o del epoch puede alinear o desalinear la derivacion.
- El binding por hardware (UUID, CPU ID, machine ID) puede ser clonable en entornos virtualizados y dificulta la migracion y la recuperacion ante fallos.
- La ausencia de handshake y de certificados elimina la autenticacion mutua explicita; el modelo de amenaza no esta formalizado en la model card.
- No hay analisis criptografico publicado, pruebas de resistencia a ataques ni especificacion formal del protocolo.
- La licencia es dual: AGPL-3.0 impone obligaciones de comparticion de codigo, incluidas las de uso en red; el uso comercial propietario requiere licencia de pago.
- La model card menciona "patent pending" sin numero de solicitud ni jurisdiccion.
- El repositorio declara autor, trust y EIN, pero no aporta verificacion independiente de identidad ni de la entidad.
- No se declaran idiomas soportados ni pipeline; los metadatos de Hugging Face estan incompletos.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-temporal-root
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-temporal-root
- Demo en vivo: https://snapkittywest.github.io/sovereign-temporal-root/
- Licencia: https://huggingface.co/Snapkitty/sovereign-temporal-root/blob/main/LICENSE
- Contacto de licencia comercial: A.parr@belespritdaccord.uk
