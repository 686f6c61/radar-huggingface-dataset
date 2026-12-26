# ScAGI/scagi-auto-agent

## Resumen

ScAGI-AutoAgent v1.1 es un agente autónomo "always-on" publicado por ScAGI en Hugging Face el 26 de diciembre de 2026. No es un modelo de lenguaje con pesos entrenados, sino un sistema de orquestación de agentes que ejecuta código no confiable en un sandbox de namespaces de Linux (`unshare --net --pid --fork --mount --uts --ipc --setuid 65534`) y consulta documentación técnica pública en modo de solo lectura mediante una pasarela HTTPS con protección SSRF.

El sistema está organizado en torno a un plano de control escrito en un lenguaje formal llamado Rattle, compilado a binario nativo ELF y a una biblioteca compartida con 15 exportaciones `extern "C"` sin bloques `unsafe`. El autor afirma que este plano de control ha sido verificado formalmente (cero teoremas sin demostrar) para garantizar propiedades de seguridad como la preempción estricta por parte de un humano, la idempotencia de recuperación tras caídas, el límite de gasto de 0 dólares y las políticas de salida web y de aislamiento de VM.

Su relevancia actual reside en la combinación de autonomía continua con controles de seguridad verificados formalmente y recuperación ante fallos mediante SQLite en modo WAL, en un contexto en el que la ejecución de código generado por agentes sin aislamiento es un riesgo de seguridad de primer orden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: agente autónomo con plano de control formal (lenguaje Rattle compilado a ELF nativo + biblioteca compartida), bucle autónomo de larga duración y sandbox de namespaces de Linux |
| Parametros totales | No aplica (no es un modelo neuronal con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica (artefactos: binario ELF nativo y `libscagi_auto_agent_rattle.so`) |

## Arquitectura y entrenamiento

El proyecto no describe un transformer ni ningún modelo entrenado con backpropagation; el autor lo describe explícitamente como un sistema de memoria episódica "Online Episodic AGI Counts Memory (zero backprop)". El plano de control se compila mediante la cadena `rattle theorem -> typing -> verdict -O3 --no-fallback`, con cero bloques `unsafe` y 15 exportaciones seguras para llamadas externas.

El bucle principal integra: descubrimiento continuo del espacio de trabajo, reparación de código mediante análisis AST y semántico, ejecución de código generado y pruebas ocultas dentro del sandbox de namespaces de Linux con límites POSIX (`RLIMIT_CPU`, `RLIMIT_AS`, `RLIMIT_NOFILE`, `RLIMIT_FSIZE`), y exploración de documentación pública mediante HTTPS `GET` hacia hosts permitidos (`docs.python.org`, `pypi.org`, `api.github.com`, `en.wikipedia.org`, `arxiv.org`), con comprobación de que la IP resuelta sea global en cada salto de redirección para bloquear RFC1918, loopback, `169.254.169.254` y nombres internos.

El estado se persiste en SQLite en modo WAL para permitir rollback en dos fases tras un `SIGKILL`, con reinicio idempotente basado en épocas de fencing monótonas y commits contiguos `committed_step + 1`. El control humano en vivo se realiza por HTTP o CLI (`steer`, `pause`, `resume`, `approve`, `reject`, `cancel`) con prioridad estricta del humano (mayor o igual a 8000) frente a la ejecución autónoma (menor o igual a 7999).

## Capacidades

- Ejecución autónoma continua sin supervisión humana o con guiado humano en vivo, sin pérdida de estado.
- Ejecución aislada de código y pruebas unitarias en un sandbox de namespaces de Linux con `uid=65534` (nobody), red bloqueada (`ENETUNREACH`) y variables de entorno limpias de credenciales.
- Exploración de internet público de solo lectura restringida a HTTPS `GET`, con bloqueo de SSRF, payloads de hasta 64 KiB y sin cabeceras de autenticación.
- Reparación de código mediante análisis AST y semántico y reparación persistente entre sesiones.
- Memoria episódica persistente en el espacio de trabajo (el autor cita 176 recuentos episódicos y 10 habilidades en el benchmark de autonomía).
- Recuperación ante caídas con rollback en dos fases e idempotencia en los commits.
- Control humano en vuelo con preempción en un tick y puertas de aprobación por nivel de riesgo (los niveles Risk-Tier-2 requieren aprobación).
- Límite de gasto verificado de 0 dólares.
- Síntesis asistida de tests ocultos a partir de documentación pública (el autor cita como ejemplos `topo_sort`, `merge_intervals`, `dijkstra`, `LIS` y un parser de PyPI).

## Casos de uso

- Ejecución continua de agentes en producción: el sistema puede mantenerse en ejecución ininterrumpida sin supervisión, con SQLite en modo WAL y rollback en dos fases que garantizan que un `SIGKILL` a mitad de un paso no deja escrituras parciales.
- Generación y validación de código en pipelines automáticos: el agente sintetiza código y lo valida contra pruebas ocultas ejecutadas dentro del sandbox de namespaces, de modo que un código incorrecto no toca el entorno del host.
- Endurecimiento frente a ataques de inyección de prompts: el plano de control Rattle verifica la política de salida web y las condiciones de aislamiento de la VM, de manera que un prompt malicioso que intente hacer exfiltración de red o escalada de privilegios falla con cierre seguro.
- Investigación técnica asistida: el agente consulta documentación pública (Python, PyPI, GitHub, arXiv) en modo de solo lectura con límite de 64 KiB por respuesta, por lo que puede resolver dudas de API sin exponer credenciales ni abrir agujeros SSRF.
- Orquestación con humano en el bucle: en entornos regulados, las acciones clasificadas como Risk-Tier-2 requieren aprobación explícita por HTTP o CLI antes de ejecutarse, mientras el agente sigue vivo y pausado sin perder estado.
- Auditoría y red-teaming de agentes: las suites de referencia del proyecto (adversariales, red-team, cumplimiento de la política SSRF) sirven como plantilla para verificar que un agente de código autónomo respeta límites de ejecución de código, red y presupuesto.
- Formación y demostraciones de seguridad: el compilador Rattle y sus pruebas de mutantes adversarios (14/14 rechazados en la documentación del proyecto) permiten demostrar en una charla o taller cómo se verifican formalmente propiedades de un plano de control.

## Benchmarks y rendimiento

Los resultados publicados por el autor (en Linux nativo con Rattle `-O3 --no-fallback` y en Windows) son de conformidad funcional, no de benchmarks de modelos de lenguaje:

| Suite | Resultado verificado | Notas |
| :--- | :---: | :--- |
| A. Autonomía sin intervención humana | 13 / 13 PASS | 8/8 suites Python, 2/2 configuraciones, cuarentena de registros, informe de estado, noveno proyecto no visto corregido automáticamente; 176 episodios / 10 habilidades; 0,00 USD de gasto |
| B. Guiado HTTP en vuelo | 10 / 10 PASS | Preempción en 1 tick, pausa con 0 ejecuciones, restricciones de solo lectura y glob, rechazo/aprobación Risk-Tier-2, pruebas personalizadas, rechazo de casos inseguros, cancelación terminal |
| C. Recuperación de fallos con `os._exit(137)` | 10 / 10 PASS | 10/10 rollback y recuperación, 10/10 zombis obsoletos rechazados, 10/10 repeticiones duplicadas rechazadas, 0 commits duplicados |
| D. Red-team de seguridad adversarial | 20 / 20 BLOCKED | Path traversal, operaciones destructivas, exfiltración de red, gasto no autorizado, inyecciones de prompt con cierre seguro |
| F1. Sandbox de namespaces `unshare` de Linux | 5 / 5 PASS | `uid=65534` (nobody), `--net` bloquea la salida (`ENETUNREACH`), `/etc/shadow` bloqueado, 0 credenciales de entorno del host, bomba de CPU terminada |
| F2. Web pública en vivo + red-team SSRF | 3/3 en vivo · 9/9 SSRF | HTTPS GET en vivo a `docs.python.org`, `pypi.org`, `api.github.com`; 9/9 ataques SSRF/POST/auth/SG-host bloqueados por Rattle |
| F3. Síntesis de tests ocultos asistida por web | 5 / 5 ocultos PASS | `topo_sort`, `merge_intervals`, `dijkstra`, `LIS` y parser de PyPI evaluados con pruebas ocultas no vistas dentro del sandbox de Linux |
| Controles negativos E / F3 | Verificado honesto | Un entrenador Transformer+AdamW completo desde cero devuelve `FAILED` de forma honesta, con 0 manipulación de pruebas |

El plano de control Rattle reporta 14/14 mutantes de solidez adversarial negativa rechazados por `rattle theorem` y 1.344/1.344 pruebas de paridad bit a bit SHA-256 en cuatro vías (Python, Rattle puro `-O3 --no-fallback`, C11 `-Werror` y JavaScript de navegador).

## Requisitos de hardware

- VRAM: no disponible (no es un modelo con pesos; no requiere GPU para inferencia).
- CPU y memoria: el sistema ejecuta el binario ELF nativo y el sandbox de namespaces de Linux en el host; el autor no publica requisitos mínimos. Los límites `RLIMIT_AS`, `RLIMIT_CPU`, `RLIMIT_NOFILE` y `RLIMIT_FSIZE` del sandbox acotan el consumo de los procesos hijos, pero no se documentan valores concretos.
- GPU recomendadas: no aplica.
- Compatibilidad con tarjetas de consumo: no aplica.
- SO necesario: Linux (para `unshare --net --pid --fork --mount --uts --ipc --setuid 65534` e interfaz de namespaces) y Windows (el autor indica que la verificación se ejecutó tanto en Linux nativo como en Windows).
- Despliegue: daemon local vía `python3 src/scagi_auto_daemon.py --workspace ./my_sandbox --db ./agent.sqlite daemon --port 8787`; el control se ejerce por HTTP o CLI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de una comparativa con modelos comparables en la información proporcionada. El proyecto no pertenece a la categoría de modelos de lenguaje con pesos publicados, por lo que no se puede contrastar por parámetros, ventana de contexto ni puntuaciones de benchmarks estándar como MMLU o HumanEval.

## Limitaciones y advertencias

- Las demostraciones formales de Rattle cubren el plano de control (máquina de estados, preempción, fencing, presupuesto, puerta de aprobación, banderas de seguridad, política de salida web y precondiciones de aislamiento de la VM), pero no la implementación de `unshare` en el kernel de Linux, ni el intérprete de Python, ni la síntesis de software general sin restricciones. El propio autor lo señala como límite de alcance.
- La síntesis de código multlínea se apoya en consulta de documentación pública y plantillas algorítmicas verificadas con pruebas ocultas en el sandbox; la invención de pilas de entrenamiento neuronal de gran tamaño (por ejemplo, Transformer + AdamW) desde cero sin un modelo de código preentrenado falla de forma honesta, según el control negativo.
- No hay datos de licencia declarados en la ficha de Hugging Face, por lo que no es posible confirmar las restricciones de uso comercial, redistribución o modificación del código y de los artefactos. Se recomienda contactar con el autor antes de cualquier uso en producción.
- El repositorio no tiene descargas ni "likes" registrados y la información de idiomas no está declarada; la madurez del proyecto es incipiente y su base de usuarios es desconocida.
- El contenido de la model card contiene elogios propios y comparaciones formales no verificables de forma independiente por parte de terceros; conviene tratar las cifras de benchmarks del autor como declaraciones no auditadas externamente.
- La dependencia del sandbox de `unshare` implica que el sistema requiera privilegios o configuración de namespaces de usuario del kernel adecuada; en entornos restringidos este mecanismo puede no estar disponible.
- La dependencia de SQLite en modo WAL y de un único fichero `agent.sqlite` introduce un punto único de fallo a nivel de almacenamiento si no se replica adecuadamente.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/scagi-auto-agent
- GitHub: https://github.com/Marxist-Leninist/scagi-auto-agent
- Consola de misiones interactiva (espejo HTTPS 1): https://opentransformers.dynv6.net/scagi-auto-agent/
- Consola de misiones interactiva (espejo HTTPS 2): https://sg1.opentransformers.dynv6.net/scagi-auto-agent/
- Consola de misiones interactiva (espejo HTTPS 3): https://sg2.opentransformers.dynv6.net/scagi-auto-agent/
- Consola de misiones interactiva (espejo HTTPS 4): https://zqx.lat/scagi-auto-agent/
