# PolytechCyInstitute/cyber-range

## Resumen

Cyber Range Virtual Lab es un repositorio publicado por PolytechCyInstitute bajo el identificador `PolytechCyInstitute/cyber-range`. No es un modelo de lenguaje: es un entorno de laboratorio de ciberseguridad basado en perfiles que combina servicios Docker aislados, un analista SOC local con IA en modo consultivo y pistas soportadas de máquinas virtuales y plataformas externas. El repositorio agrupa diez recursos de seguridad (Wazuh SIEM, WAF con OWASP ModSecurity CRS, Juice Shop, MobSF, Nmap, Security Onion, GOAD, PortSwigger Academy y un copiloto SOC con Ollama).

El componente de IA es un analista SOC local que consume alertas de Wazuh y logs del WAF, produce informes JSONL y expone una interfaz web en `127.0.0.1:8082`. Por defecto utiliza el modelo `llama3.2:3b` servido mediante Ollama, con descarga opcional; sin modelo descargado, el copiloto genera triaje determinista. La IA es estrictamente consultiva: no puede ejecutar acciones de contención ni respuesta a incidentes.

Su relevancia radica en ofrecer un laboratorio reproducible, con límites de memoria por perfil (2,5 GiB para `core`, 9 GiB para `blue`, 6,5 GiB para `ai`, 19 GiB para `all-containers`), aislamiento de red (`range_net`, sin socket de Docker ni namespaces privilegiados) y todas las interfaces ligadas a localhost. La licencia es MIT y la fecha de creación del repositorio es el 26 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: entorno de laboratorio basado en Docker Compose con servicios multiples; el componente de IA usa Ollama con modelo por defecto `llama3.2:3b` |
| Parametros totales | No disponible (no es un modelo; el LLM por defecto tiene 3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (gestionada por Ollama para `llama3.2:3b`) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de codigo y configuracion Docker; pesos del LLM descargados por Ollama) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Su arquitectura es un orquestador en Python (`lab.py`) que despliega perfiles de servicios Docker Compose sobre una red interna llamada `range_net`. El flujo principal es: el trafico entra por `localhost:8080`, pasa por el WAF con OWASP ModSecurity CRS, llega a OWASP Juice Shop (no expuesto directamente al host) y los logs del WAF se escriben en un volumen nombrado que consume el gestor de Wazuh en el perfil `blue`. Las alertas se comparten en modo solo lectura mediante `alerts.json` con el copiloto SOC, que puede invocar a Ollama de forma local y opcional. Las salidas se publican en `127.0.0.1:8082` y como ficheros JSONL.

El componente de IA no tiene entrenamiento propio: es un pipeline de triaje que, con modelo disponible, usa `llama3.2:3b` y, sin el, aplica reglas deterministas. Ollama no expone puerto al host, de modo que el contenido de las alertas permanece local. Las pistas que no deben contenerizarse (Security Onion, GOAD, PortSwigger Academy) se documentan como guias separadas en `docs/`.

## Capacidades

- Despliegue por perfiles (`core`, `blue`, `mobile`, `ai`, `all-containers`) con techos de memoria configurados.
- Wazuh SIEM en contenedores oficiales de nodo unico fijados a la version 4.14.10.
- WAF con OWASP ModSecurity CRS delante de Juice Shop, con inspeccion de peticiones y respuesta `403` ante patrones de ataque.
- Analisis estatico de APK Android mediante MobSF y crackmes de OWASP MAS.
- Reconocimiento con Nmap en contenedor bajo demanda y con lista de permitidos.
- Triaje de alertas SOC con salida JSONL e interfaz web local (`127.0.0.1:8082`).
- Fallback determinista de triaje sin modelo descargado (`python lab.py triage examples/alerts.json`).
- Pistas soportadas de VM y externas: Security Onion (modos Import y Evaluation), GOAD-Light y PortSwigger Academy.
- Aislamiento: sin socket de Docker, sin namespace PID del host, sin servicios privilegiados; interfaces en `127.0.0.1`.
- Validacion estatica y de unidades sin motor Docker (`python lab.py preflight`).

## Casos de uso

- Formacion de equipos azules: el perfil `blue` levanta Wazuh junto con WAF y Juice Shop (techo de 9 GiB) para practicar deteccion de ataques web reales sobre logs de ModSecurity y reglas de Wazuh.
- Analisis de aplicaciones Android: el perfil `mobile` (3 GiB) despliega MobSF para analisis estatico de APK propios o de entrenamiento, con los crackmes de OWASP MAS como material de practica.
- Triaje asistido de alertas: el copiloto SOC lee `alerts.json` en solo lectura, genera informes JSONL y los publica en `127.0.0.1:8082`; el modelo `llama3.2:3b` es opcional y el fallback determinista garantiza funcionamiento sin GPU.
- Reconocimiento controlado: `python lab.py scan waf -- -sV --top-ports 100` ejecuta Nmap bajo demanda contra el objetivo aislado, util para practicar enumeracion sin salir de la red del laboratorio.
- Evaluacion de WAF: peticiones de prueba como `?q=%27%20OR%201%3D1--` permiten verificar que CRS inspecciona y bloquea, consultando los logs en lugar de fiarse solo del codigo de estado.
- Practica de Active Directory: la pista GOAD-Light sobre Vagrant/VM (host de 32 GiB, con el resto de cargas pesadas detenidas) sirve para ejercicios de ataque y defensa en dominio.
- Analisis forense de red: Security Onion en modo Import procesa PCAP y EVTX; en modo Evaluation aporta visibilidad de red en vivo.
- Formacion web guiada: la pista de PortSwigger Academy sigue la secuencia oficial de inyeccion SQL, XSS, autenticacion y control de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Perfil `core`: techo configurado de 2,5 GiB (WAF y Juice Shop; Nmap bajo demanda).
- Perfil `blue`: techo de 9 GiB (Wazuh, WAF y Juice Shop).
- Perfil `mobile`: techo de 3 GiB (MobSF).
- Perfil `ai`: techo de 6,5 GiB (Ollama y copiloto; el uso varia segun el modelo).
- Perfil `all-containers`: techo de 19 GiB y requiere al menos 30 GiB de RAM fisica detectada.
- GOAD-Light: host de 32 GiB con el resto de cargas pesadas detenidas.
- Sistema operativo: Windows 11 con Docker Desktop, o Linux/macOS con Docker Engine.
- Software: Docker Compose v2, Python 3.11 o superior, Git (solo para la configuracion de Wazuh y GOAD), PyYAML para validacion estatica.
- GPU: no disponible; el modelo por defecto (`llama3.2:3b`) puede ejecutarse en CPU mediante Ollama.
- Despliegue: Docker Compose orquestado por `lab.py`; Ollama local sin puerto expuesto al host.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje, por lo que no existe una categoria de modelos comparables directa. Como referencias de laboratorios de ciberseguridad containerizados podrian citarse entornos como Juice Shop aislado o Wazuh en Docker, pero no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Uso autorizado exclusivamente: Juice Shop y GOAD son deliberadamente vulnerables; solo deben escanearse y explotarse sistemas propios o con autorizacion explicita.
- Todas las interfaces deben permanecer en localhost y las VM de ataque en red host-only.
- Credenciales por defecto de Wazuh (`admin` / `SecretPassword`) y MobSF (`mobsf` / `mobsf`) no deben reutilizarse fuera del laboratorio desechable ni exponerse.
- La IA es consultiva: no ejecuta contencion ni respuesta a incidentes.
- Los techos de memoria son limites configurados, no consumo en regimen estable.
- La primera ejecucion de `wazuh-setup` descarga varios gigabytes y clona el release oficial `wazuh-docker` v4.14.10 en `.vendor/`.
- La ausencia de motor Docker bloquea el despliegue, aunque no la validacion estatica y de unidades.
- El modelo `llama3.2:3b` es opcional; sin el, el triaje es determinista y no genera analisis en lenguaje natural.
- Los detalles de cuantizacion, contexto y rendimiento del LLM no estan documentados en el repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/PolytechCyInstitute/cyber-range
- DOI: 10.57967/hf/12032
- Guia de Security Onion: docs/SECURITY_ONION.md (dentro del repositorio)
- Guia de GOAD: docs/GOAD.md (dentro del repositorio)
- Guia de PortSwigger Academy: docs/PORTSWIGGER.md (dentro del repositorio)
- Runbook de ejercicios: docs/RUNBOOK.md (dentro del repositorio)
- Pista Android: docs/ANDROID.md (dentro del repositorio)
