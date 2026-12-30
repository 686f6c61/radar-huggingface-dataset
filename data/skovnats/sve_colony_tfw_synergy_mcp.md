# skovnats/sve_colony_tfw_synergy_mcp

## Resumen

SVE × TFW Synergy v1.2.0 es un repositorio de integracion que combina el runtime SVE (Sovereign Verification Engine) del Dr. Artiom A. Kovnatsky con el starter Trace-First Workflow (TFW) de Sanzhar Aubakirov. No es un modelo de lenguaje en sentido estricto: es una capa de orquestacion, verificacion y gobernanza humana sobre modelos LLM y proveedores gestionados ya existentes, empaquetada como runtime autoalojado con licencia propia (SVE License v6.0).

El sistema implementa un flujo de trabajo acotado con autoridad canonica humana: ingesta de material con originales inmutables, planes TFW congelados, diarios de tareas encadenados por hash, revision separada por un par, certificado Ed25519 y escrow de efectos antes de cualquier ejecucion de modelo o mutacion de estado. Incluye una capa de misiones "Hive" con seleccion explicita de AntClass, fan-out ordenado por etapas, protocolo de resultado por hormiga y verificador final independiente.

Su relevancia actual radica en que propone un patron concreto de "trabajo en sombra acotado" (bounded shadow work) frente a estado ya aceptado, con verificacion explicita y sin consenso P2P ni autoridad activa-activa. El repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB, lo que indica que se trata de un paquete de codigo y documentacion, no de pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (runtime de orquestacion sobre LLM y proveedores externos; no es un modelo de lenguaje) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la documentacion operativa incluye guia en ruso y entrada `START_HERE_RU.md`; el README esta en ingles) |
| Licencia | SVE License v6.0 (`license_name: sve-meta-license-v6.0`, `license: other`); el starter TFW subyacente retiene MIT |
| Formato de pesos | No aplica (distribucion de codigo y artefactos de release; sin pesos) |

## Arquitectura y entrenamiento

El paquete no entrena ni distribuye un modelo. Su arquitectura es un runtime en Python 3.11+ desplegado con Docker Compose v2, orientado a Linux y WSL. Los componentes descritos en la model card incluyen ingestion local y compatible con S3 de "food" (materiales) con originales inmutables, chunks citados, snapshots exactos y lecturas MCP con alcance restringido; planes TFW congelados con diarios de tareas encadenados por hash y sin ejecucion de modelo antes de la aprobacion del propietario; una celda local P0 activa para candidato, evidencia, revision separada, certificado Ed25519, promocion de cuerpo y escrow de efectos.

La ejecucion de modelos se delega a terceros (LLM, Hermes gestionado y Core-Wasm acotado) bajo politicas explicitas de privacidad y presupuesto. La capa de persistencia usa PostgreSQL para leasing de tareas y artefactos direccionados por contenido, con adaptadores de rol Paperclip y resolucion humana. Las misiones Hive se basan en seleccion de AntClass, fan-out ordenado de etapas, protocolo estricto de resultado por hormiga, reclamaciones de intento append-only por clave exacta, colas socraticas selladas y un verificador final separado.

No hay datos de entrenamiento, tokens, composicion de dataset ni procesos de RLHF/DPO, porque el artefacto no es un modelo entrenado.

## Capacidades

- Orquestacion de tareas con aprobacion previa obligatoria del propietario antes de ejecutar cualquier modelo.
- Verificacion per-ant dentro de misiones Hive, con protocolo de resultado estricto y verificador final independiente.
- Certificacion criptografica de candidatos mediante Ed25519.
- Ingesta de materiales heterogeneos: dialogos (`dialogue`), PDF (`pdf`), codigo comprimido (`software`), con hashes de envoltura para referencias en `payload.food_refs`.
- Gestion de tareas de cuerpo (`payload.body: {project, expected_head}`) que devuelven exactamente `state`, `outputs` y `effects`.
- Escrow de efectos con despacho explicito y concesion de conector requerida; los efectos no inciertos nunca se reproducen automaticamente.
- Memorias exactas por `attempt_key` + `data_class`, con feedback programado que registra `next_due`.
- Despliegue autoalojado con comandos `colony.sh` para instalacion, validacion, diagnostico, provisionado Paperclip y sincronizacion de materiales.
- Ejecucion acotada de Core-Wasm y soporte de proveedores externos (LLM y Hermes) tras politicas de privacidad y presupuesto.

## Casos de uso

- Auditoria de cambios asistidos por IA en repositorios: el flujo `tfw create/approve-plan/evidence/review/accept` obliga a que una persona apruebe el plan antes de que el modelo ejecute nada y exige revision separada, con exportacion del rastro completo (`tfw export`) para trazabilidad posterior.
- Trabajo en sombra sobre estado ya aceptado: el sistema permite generar candidatos contra un `expected_head` concreto de un proyecto sin tocar la rama principal, y solo promueve tras certificado Ed25519 y aceptacion humana explicita.
- Ingesta y lectura controlada de documentacion interna: `material add` con tipos `dialogue`, `pdf` y `software`, junto con `food sync` y lecturas MCP con alcance, permite alimentar al modelo con material acotado y citado sin exponer todo el corpus.
- Misiones multi-etapa con fan-out ordenado: `hive create` con `first_calibration.yaml` y ejecucion repetida de `status` y `step` hasta `candidate_ready` o `blocked` sirve para pipelines donde cada etapa debe completarse antes de la siguiente.
- Automatizacion con efectos sujetos a escrow: tareas que producen cambios en sistemas externos declaran `effects` y requieren concesion de conector y despacho explicito, lo que evita reproducciones accidentales ante incertidumbre.
- Verificacion local de integridad antes de produccion: `check_release.py`, `colony.sh test` y `doctor --live` proporcionan controles de salud reproducibles para entornos de staging.
- Cumplimiento de separacion de credenciales: los proveedores mantienen credenciales separadas y se distingue explicitamente entre suscripcion (ChatGPT/Claude) y clave de API, lo que facilita configuraciones empresariales con control de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica carga de pesos propios: el repositorio ocupa 0.0 GB y no contiene parametros de modelo.
- Entorno base documentado: Linux o WSL, Python 3.11+ y Docker Compose v2.
- Los requisitos de VRAM dependen exclusivamente de los modelos externos que se conecten (LLM, Hermes, Core-Wasm), no del paquete en si; no se especifican modelos concretos ni cuantizaciones.
- Persistencia y servicios descritos: PostgreSQL para leasing de tareas y artefactos direccionados por contenido; objeto S3-compatible para almacenamiento de "food".
- Despliegue mediante Docker Compose y scripts `colony.sh` (`runtime-install`, `init`, `validate`, `doctor`, `up`, `paperclip-provision`, `models-pull`).
- Latencia y throughput estimados: no disponibles.
- No se documentan GPU recomendadas (A100, H100, RTX 4090 u otras) ni si cabe en GPU de consumo, porque la carga de inferencia la realizan terceros.

## Comparativa con modelos similares

No disponible: no hay informacion sobre pesos, parametros ni benchmarks que permita comparar con modelos de la misma categoria. Como referencias estructurales (no comparativas) la model card cita el starter Trace-First Workflow (`saubakirov/trace-first-starter`, MIT) y documentos historicos de diseno y conformance del preprint SLE, sin aportar metricas.

| Proyecto | Tipo de artefacto | Licencia | Metrica de rendimiento |
|---|---|---|---|
| SVE × TFW Synergy v1.2.0 | Runtime de orquestacion y verificacion | SVE License v6.0 | No disponible |
| Trace-First Workflow starter | Starter de flujo de trabajo | MIT | No disponible |
| Preprint SLE (referencia citada) | Documento de diseno | No disponible | No disponible |

## Limitaciones y advertencias

- El propio README advierte que el baseline actual no prueba una flota de hormigas distribuida: Hive envia cada etapa antes de esperar, pero el proceso de integracion local tiene un unico worker secuencial.
- Soporta etapas ordenadas, no un DAG general.
- La busqueda en memoria es exacta por `attempt_key` + `data_class`, sin recuperacion semantica.
- El feedback programado registra `next_due` pero no hay daemon ni promocion automatica.
- `doctor` sin `--live` no verifica contenedores en ejecucion, acceso a proveedores, flota remota, Paperclip, Hermes ni almacenamiento de objetos.
- SQLite y PostgreSQL no constituyen una transaccion distribuida; la idempotencia del receptor sigue siendo responsabilidad del receptor.
- No se reivindica autoridad activa-activa, failover automatico, planificacion de flota completa, conformidad total con el preprint SLE, consenso P2P ni verdad cientifica derivada del acuerdo entre modelos.
- La licencia no es un estandar OSI abierto: es una licencia propia (`sve-meta-license-v6.0`) con texto operativo en `LICENSE`; deben revisarse las condiciones de uso comercial antes de adoptarla en produccion.
- La infraestructura en vivo requiere aceptacion especifica del entorno antes de confiar en los resultados.
- El modelo no declara representatividad multilingue: solo hay guia operativa en ruso y README en ingles.
- La model card pertenece a un repositorio con 0 descargas y 0 likes publicados el 27 de diciembre de 2026, por lo que el ecosistema de usuarios y el historial de validacion son inexistentes o minimos.

## Enlaces

- Hugging Face: https://huggingface.co/skovnats/sve_colony_tfw_synergy_mcp
- Trace-First Workflow starter: https://github.com/saubakirov/trace-first-starter
- Documentacion referenciada en el repo: `docs/ARCHITECTURE.md`, `docs/OPERATOR_RU.md`, `docs/PROTOCOL.md`, `docs/REFERENCE.md`, `START_HERE_RU.md`, `docs/dao/v1_2/INDEX.md`, `docs/archive/`
- Procesos legales del repo: `LICENSE`, `PROVENANCE.json`, `THIRD_PARTY_NOTICES.md`, `RUNTIME_DEPENDENCIES.json`
