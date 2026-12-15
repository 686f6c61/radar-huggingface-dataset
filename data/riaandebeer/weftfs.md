# riaandebeer/WeftFS

## Resumen

WeftFS no es un modelo de lenguaje, sino un proyecto de infraestructura de almacenamiento para IA desarrollado por riaandebeer (repositorio infinityabundance/WeftFS en GitHub). Su propuesta es un protocolo portable de direccionamiento por contexto y reconstruccion sin perdida, junto con WeftCodec, un codec de tensores lossless. El objetivo es augmentar sistemas de almacenamiento de alto rendimiento (DeepSeek 3FS, DAOS, Lustre, BeeGFS, CephFS, JuiceFS) para entrenamiento, inferencia, checkpointing y gestion del ciclo de vida de modelos.

El repositorio de Hugging Face `riaandebeer/WeftFS` contiene artefactos del proyecto (0,1 GB, sin pipeline, licencia ni idiomas declarados) y no pesos de un modelo entrenado. Incluye filesystems de referencia en Rust y Go que actuan como especificacion ejecutable del protocolo, no como reemplazo de filesystems distribuidos maduros. La relevancia actual reside en la reduccion de bytes fisicos en checkpoints de modelos: en la medicion R25 sobre un subconjunto de 101 tensores de Qwen2.5-0.5B-Instruct (424.439.296 bytes logicos), la escritura planificada publica 282.106.049 bytes, un 33,53 % menos que la ruta nativa por tensor del mismo backend, con todas las restauraciones byte-exactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; protocolo de direccionamiento por contexto y codec de tensores (WeftCodec) con filesystems de referencia en Rust y Go |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (codec lossless, no cuantizacion con perdida) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefactos del proyecto, no pesos de modelo) |

## Arquitectura y entrenamiento

WeftFS define un plano de contexto que se situa por encima de un motor de almacenamiento existente: el backend sigue siendo responsable de entregar bytes de forma eficiente, consistente y duradera, mientras WeftFS gestiona que datos se seleccionan, como se relacionan, se representan, se reconstruyen, se verifican y se reutilizan. El protocolo se materializa en dos filesystems de referencia (Rust y Go) que demuestran semantica transaccional y de reconstruccion, permiten pruebas de conformidad independientes y conservan un registro reproducible del desarrollo. WeftCodec es el codec lossless tensor-aware asociado.

No hay datos de entrenamiento porque no es un modelo entrenado. La evidencia tecnica se documenta como un short paper falsable con afirmaciones numeradas y sus receipts (`docs/PAPER.md`), documentos normativos indexados en `docs/RFC.md`, una distribucion de conformidad de terceros generada por `scripts/package-conformance.sh` y una auditoria adversarial de las afirmaciones del README en `docs/CLAIM-AUDIT.md`. La medicion actual (R25, staging) usa un backend con y sin la augmentacion, seis brazos y siete repeticiones intercaladas: la escritura planificada (`weftfs checkpoint write`, sin flags) tarda 974,1 ms en el caso menos contendido y 1.175,3 ms en p50 sobre 4 CPUs en el entorno de 3 GiB, frente a 327,2 ms de la ruta nativa por tensor (2,98x el tiempo nativo). La frontera de aproximadamente 592,6 ms en `bench/RESULTS-pareto.md` es una fila de store-API, no el comportamiento por defecto distribuido.

## Capacidades

- Direccionamiento por contexto y reconstruccion sin perdida de tensores para checkpoints de modelos.
- Codec tensor-aware lossless (WeftCodec) con publicacion de menos bytes fisicos que la ruta nativa por tensor.
- Semantica transaccional y de reconstruccion demostrada en filesystems de referencia en Rust y Go.
- Pruebas de conformidad independientes y distribucion de conformidad de terceros.
- Integracion prevista con DeepSeek 3FS, DAOS, Lustre, BeeGFS, CephFS y JuiceFS mediante capas de integracion especificas por backend.
- Trazabilidad y provenance del ciclo de vida del modelo (seleccion, relacion, representacion, verificacion y reutilizacion de datos).
- No es un modelo generativo: no ofrece generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Checkpointing de modelos durante entrenamiento: el protocolo reduce los bytes fisicos publicados (33,53 % menos en la medicion R25 sobre 101 tensores de Qwen2.5-0.5B-Instruct) manteniendo restauraciones byte-exactas, lo que rebaja el coste de almacenamiento de checkpoints frecuentes.
- Gestion del ciclo de vida de modelos: la maquinaria de identidad contextual y provenance permite rastrear que datos se seleccionaron y como se reconstruyeron en cada version del modelo.
- Recuperacion tras fallos en clusters de entrenamiento: las garantias de reconstruccion y verificacion permiten restaurar tensores verificados byte a byte, reduciendo el coste de recuperacion.
- Capa de augmentacion sobre filesystems distribuidos existentes: se despliega como capa de integracion sobre DeepSeek 3FS, DAOS, Lustre, BeeGFS, CephFS o JuiceFS sin sustituir el plano de datos del backend.
- Investigacion en almacenamiento para IA: los filesystems de referencia en Rust y Go sirven como especificacion ejecutable para validar el protocolo y ejecutar pruebas de conformidad independientes.
- Evaluacion de reduccion de movimiento de datos y computo repetido: el marco A/B con brazos N (backend solo), M (baseline de metadatos a nivel de aplicacion con zstd-3, manifiesto canonico, indice clave-valor, validacion completa, TTL/eviction y seleccion de subconjuntos) y W (backend mas plano de contexto) permite medir el delta de la augmentacion de forma reproducible.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Fixture | Subconjunto de 101 tensores de Qwen2.5-0.5B-Instruct, 424.439.296 bytes logicos |
| Escritura nativa por tensor (brazo A) | 327,2 ms, 424.439.296 bytes |
| Escritura planificada WeftFS (brazo C, sin flags) | 974,1 ms menos contendido / 1.175,3 ms p50, 282.106.049 bytes |
| Reduccion de bytes fisicos | 33,53 % |
| Coste en tiempo frente a nativo | 2,98x |
| Restauraciones byte-exactas | 101 de 101 |
| Entorno | 4 CPUs, 3 GiB, seis brazos, siete repeticiones intercaladas |
| Frontera store-API (no por defecto) | aproximadamente 592,6 ms |

Fuente: `bench/receipts/augmentation-local-20261113T004000Z.json` (stamp 20261113T004503Z, revision 0a01606e2654). Los ratios de escritura mayores de secciones historicas (v1.4.0 y anteriores) corresponden a mediciones de auto-mejora sobre el pipeline prepare/publish acotado (`bench/RESULTS-pareto.md`, receipt `bench/receipts/r22-pareto-20261112T230000Z.json`, revision ccc6d695b114) y no son afirmaciones vigentes.

## Requisitos de hardware

- No es un modelo de inferencia: no requiere VRAM ni GPU para su funcionamiento basico.
- La medicion de referencia se ejecuto en un entorno de 3 GiB de memoria y 4 CPUs.
- No se dispone de datos de latencia o throughput para configuraciones con GPU ni para backends distribuidos concretos.
- Opciones de despliegue: como capa de integracion sobre DeepSeek 3FS, DAOS, Lustre, BeeGFS, CephFS o JuiceFS; paquetes publicados en PyPI (`weftcodec 1.4.2`) y crates.io (`weftcodec 1.4.2`, `weftfs 1.4.2`).
- La compatibilidad con una interfaz no implica que un despliegue nativo haya sido benchmarkeado, segun indica la propia documentacion.

## Comparativa con modelos similares

No disponible. WeftFS no es un modelo de lenguaje, por lo que no hay comparativa directa con modelos de la misma categoria. Como referencia de categoria (filesystems distribuidos sobre los que se integra), el proyecto cita DeepSeek 3FS, DAOS, Lustre, BeeGFS, CephFS y JuiceFS, pero no publica comparativas de rendimiento frente a ellos en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse como tal ni usarse para generacion de texto, codigo o tareas de razonamiento.
- Los filesystems en Rust y Go son implementaciones de referencia para investigacion y conformidad, no estan pensados para competir con el plano de datos de filesystems distribuidos maduros.
- El coste en tiempo de la ruta planificada por defecto es 2,98x el nativo (974,1 ms frente a 327,2 ms); la paridad nativa no se alcanza.
- Los ratios de reduccion mayores citados en secciones historicas del README (v1.4.0 y anteriores) no son el comportamiento por defecto distribuido ni afirmaciones vigentes.
- La madurez de integracion y los resultados medidos se documentan por separado; la compatibilidad de interfaz no implica benchmark de despliegue nativo.
- Licencia no disponible en la informacion proporcionada: no se puede confirmar el uso comercial.
- No hay datos de sesgos, alucinacion ni limitaciones de idioma porque no aplica a un modelo generativo.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes, sin pipeline declarado, lo que sugiere un proyecto en fase temprana o de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/riaandebeer/WeftFS
- Repositorio GitHub: https://github.com/infinityabundance/WeftFS
- Releases: https://github.com/infinityabundance/WeftFS/releases/latest
- Paper: docs/PAPER.md (en el repositorio GitHub)
- RFC: docs/RFC.md (en el repositorio GitHub)
- Auditoria de afirmaciones: docs/CLAIM-AUDIT.md (en el repositorio GitHub)
- Resultados pareto: bench/RESULTS-pareto.md (en el repositorio GitHub)
- Contrato de contexto: bench/CONTRACTS-context-advantage.md (en el repositorio GitHub)
- Notas de release v1.4.2: docs/RELEASE-v1.4.2.md (en el repositorio GitHub)
- PyPI: weftcodec 1.4.2
- crates.io: weftcodec 1.4.2 y weftfs 1.4.2
