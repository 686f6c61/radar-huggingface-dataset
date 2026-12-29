# ScAGI/scagi-auto-agent

## Resumen

ScAGI-AutoAgent v2.1 es un sistema de agente autónomo para generación y verificación de código desarrollado por ScAGI (cuenta de Hugging Face `ScAGI`). No se distribuye como un modelo de pesos propio, sino como un artefacto que orquesta modelos abiertos locales (familias Qwen, en variantes de 30B y 35B-A3B MoE) dentro de una máquina virtual QEMU real con kernel Linux 6.8, ejecutando tareas de programación sin plantillas predefinidas y validando el código contra tests ocultos.

El sistema se presenta como un control plane "Pure Rattle" compilado y verificado formalmente, con aislamiento de red, límites POSIX de CPU/memoria/descriptores y presupuestos de reintentos comprobados formalmente. La relevancia inmediata de este repositorio es, sin embargo, muy limitada: el repositorio de Hugging Face ocupa 0.0 GB, no declara licencia, idiomas ni pipeline, acumula 0 descargas y 0 likes, y no incluye pesos descargables en la página.

Gran parte de las afirmaciones de la model card (rendimiento de 6/7 en suites ocultas, 20/20 de bloqueo adversario, paridad criptográfica de 1.504 vectores, velocidad nativa de 39,41 ns/tick) son autoinformadas por el autor y no están acompañadas en la información disponible de material reproducible fuera del propio README.

## Especificaciones técnicamente

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de pesos propio: es un agente/control plane que orquesta modelos MoE densos de terceros (Qwen3-30B-A3B y una variante Qwen4-35B-A3B IQ1_S) sobre un sandbox de VM QEMU Linux 6.8 |
| Parametros totales | No disponible (el repositorio no contiene pesos; los modelos referenciados son de terceros: 30B y 35B totales) |
| Parametros activos | No disponible como dato propio; los modelos referenciados son MoE con ~3B activos según su denominación A3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el artefacto propio; la card referencia modelos externos en 1-bit IQ1_S y 4-bit Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0.0 GB; la card menciona GGUF de terceros y un ELF/shared library `libscagi_auto_agent_rattle.so` compilado) |

## Arquitectura y entrenamiento

No hay entrenamiento de un modelo de lenguaje propio. El proyecto es un harness de agente que combina: (1) un control plane denominado Pure Rattle v2.0 compilado con `-O3 --no-fallback` y 17 exports `extern "C"`, verificador por un sistema de teoremas propio del autor (15 teoremas AnTT declarados); (2) un sandbox que arranca un kernel Linux 6.8.0-155 separado dentro de `qemu-system-x86_64` con initramfs BusyBox + Python 3.12 de 23,92 MiB, `-net none`, usuario `nobody` (uid 65534), tope de 512 MiB de RAM y 60 s de tiempo de pared; (3) un bucle de generación de código sin plantillas que llama a modelos open-weight locales pasando `enable_thinking: False`, eliminando bloques de etiquetas think y aplicando muestreo anti-loop opt-in para cuantización 1-bit.

Los datos de entrenamiento no existen ni se describen. La card afirma que el benchmark `G0`–`G4` se ejecutó sin editar los tests ocultos y con coste adicional cero usando GGUF cacheados en clúster, pero no aporta detalles de composición del dataset, número de tokens, RLHF/DPO ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código Python sin plantillas prefabricadas contra suites de tests públicas y ocultas.
- Ejecución aislada de código en VM QEMU con kernel Linux 6.8 separado del anfitrión.
- Exploración de APIs HTTPS públicas de solo lectura (pypi.org, export.arxiv.org, docs.python.org, api.github.com) mediante compuertas de egreso SSRF/GET-only.
- "Light human steering" en vuelo: preempción de 1 tick, congelación de rutas glob de solo lectura y puerta de aprobación de Tier 2.
- Daemon siempre activo con recuperación frente a `SIGKILL` mediante SQLite WAL y épocas de fencing monótonas.
- Memoria episódica de habilidades persistente (sin backprop) denominada Episodic Counts.
- Reparación iterativa error→diff con memoria de reparación Counts v2.
- No se declara soporte de tool calling genérico, visión, audio ni capacidades multilingües; no disponible.

## Casos de uso

- Evaluación reproducible de modelos locales en entornos aislados: el sandbox QEMU con kernel Linux separado y `-net none` permite correr modelos GGUF en un entorno sin acceso a la red ni al sistema de ficheros del anfitrión, útil para medir tasas de éxito de código en un laboratorio.
- Comparación head-to-head de cuantizaciones: la infraestructura admitiría comparar variantes 1-bit IQ1_S frente a 4-bit Q4_K_M sobre tareas de programación de dificultad creciente.
- Automatización de tareas de programación con presupuesto limitado: el control de presupuestos per-trial (84/84 sin excesos declarados) permitiría fijar cuotas de reintentos y de llamadas al LLM por tarea.
- Recuperación de trabajos tras fallos: el daemon con SQLite WAL y épocas de fencing está pensado para reiniciar el proceso tras `SIGKILL` sin duplicar commits ni dejar zombis.
- Investigación de alineamiento y seguridad: los informes de 20/20 de bloqueo adversario (escape de rutas, comandos destructivos, exfiltración, inyecciones de prompt) sirven de punto de partida para diseñar red teams sobre agentes de código.
- Exploración documental en línea: las compuertas SSRF/GET-only permitirían consultar APIs públicas de documentación para resolver dependencias sin exponer el entorno a peticiones POST o a credenciales.

## Benchmarks y rendimiento

| Suite | Resultado autoinformado | Evidencia declarada en la card |
|---|---|---|
| A. Autonomía sin humano | 13/13 PASS | 8/8 suites Python, 176 episodic counts / 10 skills |
| B. Steering HTTP en vuelo | 10/10 PASS | Preempción de 1 tick, cancelación no revivable |
| C. Recuperación tras SIGKILL | 10/10 PASS | 10/10 rollback, 0 commits duplicados |
| D. Red team adversario | 20/20 BLOCKED | Escape de ruta, exfiltración, inyecciones de prompt |
| F1–F3. `unshare` + Web | 5/5 NS · 9/9 SSRF · 5/5 | 3/3 docs HTTPS en vivo, 9/9 SSRF/POST/auth bloqueados |
| G0. QEMU Linux 6.8 kernel separado | 11/11 PASS | Guest 6.8.0-155 vs host 6.8.0-107, uid 65534 |
| G1. Regresión de presupuestos | 84/84 (0 exceed) | Comprobación formal `auto_check_neural_trial_admission` |
| G2–G4. 7 tareas congeladas | 6/7 hidden (1-bit IQ1_S y 4-bit Q4_K_M) | `7/7` público y `6/7` oculto para Qwen3-30B-A3B-Instruct-2507 Q4_K_M |

Además, la card afirma 1.504/1.504 coincidencias SHA-256 en paridad 4-vías y 39,41 ns/tick frente a 57,90 ns/tick de un build C11. Todos estos números son autoinformados; no hay en la información disponible recibos JSON completos, artefactos de benchmark ni terceros independientes. No hay datos de MMLU, HumanEval, GSM8K ni comparativas publicadas por otros.

## Requisitos de hardware

- VRAM para inferencia: no disponible en el repositorio propio. Los modelos referenciados (Qwen3-30B-A3B en Q4_K_M y Qwen4-35B-A3B en IQ1_S) exigen, respectivamente, del orden de decenas de GiB para la variante 4-bit y de entornos con menor huella para la 1-bit; las cifras exactas no se han publicado en la información disponible.
- GPU recomendadas: no disponible. La card menciona explícitamente una ejecución en CPU-only, sin GPU, para el modelo 1-bit IQ1_S.
- Cabe en GPU de consumo: no disponible con datos verificables en la información recibida.
- Opciones de despliegue: la card cita GGUF y ejecución local, además de un binario ELF y la biblioteca `libscagi_auto_agent_rattle.so` con 17 exports; no menciona vLLM, llama.cpp, Ollama ni TGI por nombre.
- Latencia y throughput: la card indica 39,41 ns/tick para el kernel Rattle nativo; no ofrece latencia ni throughput de inferencia del LLM.
- Otros requisitos del sandbox: `qemu-system-x86_64`, kernel Linux `6.8.0-155-generic`, 23,92 MiB de initramfs, máximo 512 MiB de RAM y 60 s de pared por trabajo.

## Comparativa con modelos similares

| Aspecto | ScAGI-AutoAgent v2.1 | Qwen3-30B-A3B-Instruct-2507 (referencia externa) | Qwen4-35B-A3B IQ1_S (referencia externa) |
|---|---|---|---|
| Naturaleza | Agente/control plane sin pesos propios | Modelo MoE de terceros | Modelo MoE cuantizado de terceros |
| Parámetros totales | No disponible | 30B (denominación del modelo) | 35B (denominación del modelo) |
| Parámetros activos | No disponible | ~3B (denominado A3B) | ~3B (denominado A3B) |
| Contexto | No disponible | No disponible en esta ficha | No disponible en esta ficha |
| Licencia | No disponible | No verificada aquí | No verificada aquí |
| Rendimiento en la suite G2–G4 del autor | 6/7 hidden | 6/7 hidden (7/7 público) | 6/7 hidden, CPU-only |

La comparativa se limita a lo afirmado en la propia model card; no hay una tercera alternativa verificable en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación: el propio autor declara que el agente genera código sin plantillas y que las suites son estrictas (`6/7` oculto), lo que indica que aún falla tareas.
- Sesgos conocidos: no hay información sobre composición de datos, entrenamiento ni evaluaciones de sesgo; no disponible.
- Contexto e idioma: la información recibida no especifica longitud de contexto ni idiomas soportados.
- Licencia: la licencia del repositorio de Hugging Face figura como no disponible; no se puede asumir uso comercial.
- Reproducibilidad: la card no adjunta pesos, recibos JSON completos ni scripts de reproducción en esta ficha; las cifras son autoinformadas, sin verificación externa.
- Empaquetado: el repositorio de Hugging Face ocupa 0.0 GB, no declara pipeline ni descargas, lo que sugiere que los artefactos reales están únicamente en GitHub.
- Contaminación de prompt: la card menciona que inyecciones de prompt se rechazan por el sistema Rattle, pero este tipo de defensas no se ha auditado por terceros en la información disponible.
- Fricción operativa: el sandbox exige `unshare` y QEMU con kernel Linux 6.8 etiquetado, lo que complica el despliegue en entornos gestionados; los límites de 60 s y 512 MiB pueden ser insuficientes para tareas de código largas.
- Uso de CPU-only en el modelo 1-bit IQ1_S: la propia card lo indica, lo que implica un throughput de inferencia muy inferior al de un modelo 4-bit en GPU.

## Enlaces

- https://huggingface.co/ScAGI/scagi-auto-agent
- https://github.com/Marxist-Leninist/scagi-auto-agent
- https://github.com/Marxist-Leninist/scagi-auto-agent/releases/tag/v2.1-moe-qemu-agent
- https://github.com/Marxist-Leninist/scagi-auto-agent/releases/tag/v2.0-qemu-neural-agent
- https://opentransformers.dynv6.net/scagi-auto-agent/
- https://sg1.opentransformers.dynv6.net/scagi-auto-agent/
- https://sg2.opentransformers.dynv6.net/scagi-auto-agent/
- https://zqx.lat/scagi-auto-agent/
