# riaandebeer/WeftFS

## Resumen

WeftFS es un proyecto de infraestructura de almacenamiento para IA, no un modelo de lenguaje. Lo desarrolla el usuario riaandebeer y se publica en Hugging Face como un repositorio de código y documentación de 0,1 GB, sin pesos de modelo ni pipeline asociado. El proyecto define un protocolo portable de direccionamiento de contexto y reconstrucción sin pérdida, junto con WeftCodec, un códec de tensores que preserva la identidad lógica de los tensores independientemente de su codificación física.

El problema que aborda es el coste de almacenamiento y movimiento de datos en ciclos de vida de modelos de IA: checkpoints de entrenamiento, cachés de inferencia, sesiones de agentes y evaluaciones. La propuesta combina identidad contextual, linaje causal, procedencia y verificación con motores de almacenamiento consolidados (DeepSeek 3FS, DAOS, Lustre, BeeGFS, CephFS, JuiceFS, S3, GCS, Azure), mediante capas de integración específicas por backend. Incluye dos sistemas de ficheros de referencia, en Rust y Go, que actúan como especificación ejecutable del protocolo.

Su relevancia radica en que separa el plano de contexto del plano de almacenamiento y demuestra reducciones de bytes físicos en un caso medido: un checkpoint de 101 tensores de Qwen2.5-0.5B-Instruct (424.439.296 bytes lógicos) se publica en 282.106.049 bytes, un 33,53 % menos, con reconstrucción exacta byte a byte de las 101 restauraciones. El coste es un aumento de latencia de escritura de 2,98 veces respecto a la ruta nativa por tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA: protocolo de direccionamiento de contexto y codec de tensores (WeftCodec) con sistemas de ficheros de referencia en Rust y Go |
| Parametros totales | No aplica (no es un modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el termino "contexto" se refiere a Context Roots y relaciones tipadas del protocolo, no a ventana de tokens) |
| Tipos de cuantizacion | No aplica; el codec soporta codificaciones raw, zstd, mode-9 float, tiled y delta |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica; el repositorio contiene código, especificaciones y documentacion (0,1 GB) |

## Arquitectura y entrenamiento

WeftFS se organiza en dos planos. El plano de contexto gestiona relaciones tipadas, Context Roots, linaje causal, capacidades y una gramática de seleccion llamada WeftQL, compilada a un AST canónico y a un SelectorId. El plano de almacenamiento es un almacen transaccional direccionado por contenido, con cotas de memoria, snapshots, group commit, recoleccion de basura, recuperacion tras fallos, separacion opcional entre BlobPlane y CommitPlane, transportes S3/GCS/Azure y 3FS, y un frontend POSIX FUSE.

WeftCodec separa identidad de representacion: el LogicalTensorRoot de un tensor es invariante entre codificaciones raw, zstd, mode-9 float, tiled y delta, de modo que un mismo estado puede recodificarse, rebasarse o transcodificarse sin invalidar referencias. Existen cuatro implementaciones independientes que comparten un formato normativo; los formatos de cable v1 congelados son identicos byte a byte entre los codecs Rust y Go en las partes que ambos implementan. Las carencias conocidas de Go (nivel de prefijo KV, verificacion de sobres Ed25519 y planificador de grafo padre) estan documentadas en docs/STATUS.md, WeftFS-Go/NOTES.md y los receipts.

No hay entrenamiento de modelo ni datos de preentrenamiento. La evidencia de ingenieria se presenta como un articulo corto falsable con afirmaciones numeradas y sus receipts (docs/PAPER.md), documentos normativos indexados en docs/RFC.md, distribucion de conformidad de terceros generada por scripts/package-conformance.sh y una auditoria adversaria de afirmaciones en docs/CLAIM-AUDIT.md. Cada afirmacion del repositorio esta respaldada por un receipt de ejecucion bajo limites estrictos de memoria, CPU y PID. La retencion se define como un registro mutable weft.retention.v1 (volatile, session, ephemeral, durable) que referencia el content root existente del artefacto, de forma que cambiar la politica no bifurca la deduplicacion.

## Capacidades

- Almacenamiento transaccional direccionado por contenido con snapshots, group commit, GC y recuperacion tras fallos.
- Direccionamiento de contexto con relaciones tipadas, Context Roots, linaje causal y procedencia.
- Lenguaje de seleccion WeftQL compilado a AST canónico con SelectorId determinista.
- Codec de tensores sin perdida con identidad logica invariante entre codificaciones (raw, zstd, mode-9 float, tiled, delta).
- Deduplicacion y reduccion de bytes fisicos en checkpoints (33,53 % medido en el caso R25).
- Reconstruccion byte-exacta verificada (101 de 101 restauraciones exactas en el caso R25).
- Politicas de retencion mutables sin bifurcar la deduplicacion.
- Transportes S3, GCS, Azure y 3FS, con separacion opcional de BlobPlane y CommitPlane.
- Frontend POSIX mediante FUSE.
- Verificacion de sobres Ed25519 (implementada en Rust; carencia documentada en Go).
- Sistemas de ficheros de referencia en Rust y Go como especificacion ejecutable y base de pruebas de conformidad.

## Casos de uso

- Checkpointing de entrenamiento: escribir checkpoints de modelos con WeftCodec reduce los bytes fisicos publicados (33,53 % menos en el caso medido de 101 tensores de Qwen2.5-0.5B-Instruct) manteniendo restauracion byte-exacta, lo que resulta adecuado para ciclos frecuentes de guardado donde el coste de almacenamiento domina.
- Reanudacion de entrenamientos tras fallo: los snapshots y la recuperacion tras fallos del almacen permiten reanudar desde un checkpoint verificado sin reconstruir manualmente el estado.
- Gestion de cache de sesiones de agentes: el protocolo de contexto y las politicas de retencion (volatile, session, ephemeral, durable) permiten clasificar artefactos efimeros frente a durables sin duplicar datos.
- Deduplicacion en evaluaciones y CI: checkpoints y artefactos repetidos entre ejecuciones se almacenan una sola vez gracias al direccionamiento por contenido, reduciendo el consumo de caches de CI.
- Integracion sobre almacenamiento distribuido existente: las capas de integracion para 3FS, DAOS, Lustre, BeeGFS, CephFS y JuiceFS permiten anadir identidad contextual y reconstruccion sin sustituir el plano de datos del sistema subyacente.
- Transcodicacion y rebase de estados de modelo: como el LogicalTensorRoot es invariante entre codificaciones, un tensor puede recodificarse o transcodificarse sin invalidar referencias existentes, util en migraciones de formato.
- Verificacion de procedencia en pipelines de modelos: el linaje causal y los sobres Ed25519 permiten auditar que artefacto produjo que estado y verificar su integridad.

## Benchmarks y rendimiento

Resultado medido R25 (staging), un backend con y sin la augmentacion, seis brazos, siete repeticiones intercaladas, 4 CPUs, cota de 3 GiB:

| Metrica | Arm C (WeftFS checkpoint write, sin flags) | Arm A (ruta nativa por tensor) |
|---|---|---|
| Bytes logicos | 424.439.296 | 424.439.296 |
| Bytes fisicos publicados | 282.106.049 | 424.439.296 |
| Reduccion de bytes fisicos | 33,53 % | referencia |
| Latencia (menos contencion) | 974,1 ms | 327,2 ms |
| Latencia p50 | 1.175,3 ms | no disponible |
| Ratio de latencia frente a nativa | 2,98x | 1x |
| Restauraciones byte-exactas | 101 de 101 | no aplica |

La frontera de aproximadamente 592,6 ms en bench/RESULTS-pareto.md corresponde a una fila de la API de almacen y no es la ruta por defecto distribuida. La paridad de latencia con la ruta nativa no se alcanza. Fuente del resultado: bench/receipts/augmentation-local-20261113T004000Z.json (sello 20261113T004503Z, revision 0a01606e2654).

## Requisitos de hardware

- VRAM: no aplica; no es un modelo de IA y no requiere GPU para su funcionamiento basico.
- CPU: el caso medido se ejecuta en 4 CPUs con una cota de memoria de 3 GiB.
- GPU: no se especifican GPU recomendadas; el proyecto no gestiona GPU-direct I/O, que queda del lado del sistema de almacenamiento.
- Memoria: el almacen esta acotado en memoria (OOM-bounded) y las pruebas se ejecutan bajo limites estrictos de memoria, CPU y PID.
- Despliegue: sistemas de ficheros de referencia en Rust y Go, frontend POSIX FUSE, transportes S3, GCS, Azure y 3FS, y capas de integracion para DeepSeek 3FS, DAOS, Lustre, BeeGFS, CephFS y JuiceFS.
- Latencia y throughput: 974,1 ms en el percentil menos contendido y 1.175,3 ms en p50 para la escritura del checkpoint de 424.439.296 bytes logicos en el caso R25; throughput no disponible de forma explicita.

## Comparativa con modelos similares

No es un modelo de lenguaje, por lo que la comparativa se establece frente a sistemas de almacenamiento y codecs de tensores. Los datos de los sistemas de almacenamiento citados no estan disponibles en la informacion proporcionada.

| Sistema | Enfoque | Deduplicacion de tensores | Reconstruccion byte-exacta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeftFS | Protocolo de contexto y codec de tensores sobre almacenamiento existente | Si (33,53 % medido en R25) | Si (101/101) | No disponible | Repositorio en Hugging Face y GitHub |
| DeepSeek 3FS | Sistema de ficheros distribuido de alto rendimiento | No disponible | No disponible | No disponible | No disponible |
| DAOS | Almacen de objetos distribuido | No disponible | No disponible | No disponible | No disponible |
| Lustre | Sistema de ficheros paralelo | No disponible | No disponible | No disponible | No disponible |
| CephFS | Sistema de ficheros distribuido | No disponible | No disponible | No disponible | No disponible |
| JuiceFS | Sistema de ficheros distribuido sobre objetos | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni realiza razonamiento; cualquier evaluacion como modelo de IA es improcedente.
- Los sistemas de ficheros en Rust y Go son implementaciones de referencia para investigacion y conformidad, no competidores del plano de datos de sistemas distribuidos maduros.
- La compatibilidad con una interfaz no implica que un despliegue nativo haya sido medido con benchmarks.
- La latencia de escritura con la augmentacion es 2,98 veces la ruta nativa; la paridad no se alcanza.
- El resultado de 33,53 % corresponde a un unico caso (101 tensores de Qwen2.5-0.5B-Instruct, 4 CPUs, cota de 3 GiB) y no debe generalizarse sin medir.
- Carencias conocidas en la implementacion Go: nivel de prefijo KV, verificacion de sobres Ed25519 y planificador de grafo padre.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido.
- Idiomas soportados no disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion.
- Las fechas del repositorio (creado 2026-12-15, actualizado 2026-11-13) son incoherentes entre si; conviene verificarlas antes de citarlas.
- Riesgo de alucinacion no aplica al no ser un modelo generativo; el riesgo relevante es interpretar las afirmaciones del proyecto sin consultar los receipts y la auditoria de afirmaciones.

## Enlaces

- Hugging Face: https://huggingface.co/riaandebeer/WeftFS
- Repositorio GitHub: https://github.com/infinityabundance/WeftFS
- Releases: https://github.com/infinityabundance/WeftFS/releases/latest
- Articulo tecnico: docs/PAPER.md (en el repositorio)
- Documentos normativos: docs/RFC.md (en el repositorio)
- Auditoria de afirmaciones: docs/CLAIM-AUDIT.md (en el repositorio)
- Resultados Pareto: bench/RESULTS-pareto.md (en el repositorio)
- Receipt del resultado R25: bench/receipts/augmentation-local-20261113T004000Z.json (en el repositorio)
- Especificacion de retencion: spec/WEFT-RETENTION.md (en el repositorio)
- Estado de implementacion: docs/STATUS.md y WeftFS-Go/NOTES.md (en el repositorio)
- Script de conformidad: scripts/package-conformance.sh (en el repositorio)
