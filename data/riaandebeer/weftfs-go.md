# riaandebeer/WeftFS-Go

## Resumen

WeftFS-Go es una implementación independiente en Go del almacén portable WeftFS v1 y de su frontend FUSE para Linux. El proyecto lo mantiene el usuario riaandebeer y se publica en Hugging Face bajo el identificador `riaandebeer/WeftFS-Go`, aunque no se trata de un modelo de inteligencia artificial sino de una pieza de infraestructura de almacenamiento: un sistema de ficheros con formato en disco propio y una capa de compatibilidad POSIX sobre FUSE.

El objetivo principal es la interoperabilidad binaria: WeftFS-Go lee y escribe exactamente el mismo formato en disco que la implementación de referencia en Rust, sin emplear Rust, cgo, FFI, subprocesos ni bibliotecas compartidas en ninguna ruta de producción. La compatibilidad cruzada se valida mediante oráculos en Rust que solo aparecen en pruebas y se omiten con un motivo explícito cuando no están compilados. El códec auxiliar (`WeftCodec-Go`) aporta el formato WCB, el hashing, los selectores, los límites y las clases de error.

El repositorio incluye lector portable, almacén escribible, recolección de basura mark-and-sweep, frontend FUSE en Go (basado en `github.com/hanwen/go-fuse/v2`) y una CLI (`weftfs`) con más de veinte subcomandos. La información disponible no incluye datos de arquitectura de red neuronal, parámetros, contexto ni benchmarks de inferencia, por lo que esta ficha documenta el proyecto como lo que es: software de sistema de ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (sistema de ficheros en Go con frontend FUSE; no es un modelo de IA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el artefacto es código fuente Go y un formato en disco propio, WeftFS v1) |

## Arquitectura y entrenamiento

No es un modelo entrenado. WeftFS-Go es una implementación en Go de un sistema de ficheros con formato en disco versionado (WeftFS v1) y una capa FUSE para Linux. El código se organiza en paquetes con responsabilidades separadas: `model` (identidades Hash32 y registros de objeto, entrada, relación, commit, manifiesto y estado), `store` (encuadre del formato, recuperación, replay, lecturas, escrituras y verificación), `auth` (predicado de permisos POSIX más `weft.acl.read`), `resolver` (evaluación de WeftQL sobre un estado fijado), `fusefs` (nodos, handles y vistas virtuales nativas de Go), `cmd/weftfs` (CLI) y `werr` (taxonomía de errores con mapeo a errno).

El diseño de durabilidad se apoya en generaciones válidas con selección de la más alta y fallback, verificación de CRC, hash y cadena de padres en cada commit, replay de ocho tipos de operación, checkpoints con regla de generación, ficheros puntero usados como cachés y verificación por chunk y de contenido completo en los manifiestos. La escritura usa bloqueo exclusivo `flock` para el escritor, aperturas en solo lectura sin bloqueo, pines de handles abiertos y `fsync` sobre fichero, directorio y raíz, además de la ranura de superbloque `gen % 2`. El recolector de basura es mark-and-sweep con raíces compatibles con Rust (estado actual, estados de snapshots, manifiestos de checkpoints válidos no publicados y pines de contenido), puerta de edad `gc_grace_secs`, ejecución en seco por defecto y barrido comprobado de ficheros regulares no simbólicos bajo `objects/` y `manifests/`.

## Capacidades

- Lector portable con validación de `FORMAT`, `LOCK` y superbloque, selección de la generación válida más alta con fallback, verificación de CRC, hash y cadena de padres, y replay de los ocho tipos de operación.
- Checkpoints con regla de generación y ficheros puntero empleados como cachés.
- Lectura de chunks de manifiesto con verificación de hash por chunk y del contenido completo.
- Evaluación exacta de selectores WeftQL: universo autorizado primero, relaciones de un salto, etiquetas, ordenación con desempate por `object_id`, `offset`/`limit` y evidencia.
- Autorización basada en modo POSIX más `weft.acl.read`, sin revelar recuentos ni evidencia cuando no procede.
- Verificación completa mediante `verify --full`.
- Almacén escribible con bytes y orden de publicación idénticos a la implementación de referencia: `init` (generación 1, objeto raíz de 32 bytes a cero), create, write, truncate, mkdir, rmdir, unlink, rename (incluidos `RENAME_NOREPLACE` y `RENAME_EXCHANGE`), link, symlink, setattr y xattr.
- Relaciones, snapshots, checkpoints, bloqueo exclusivo de escritor con `flock`, pines de handles abiertos y `fsync` en fichero, directorio y raíz.
- Recolección de basura mark-and-sweep mediante `store.GC`, `store.GCBounded`, `store.GCWatch` y el subcomando `gc`, con modo `--apply --watch` bajo bloqueo exclusivo y `mount --gc-watch` dentro de un montaje vivo escribible, serializado con cada petición FUSE.
- Frontend FUSE en Go con `lookup`, `getattr`, `readdir(+)`, `open`, `create`, `read`, `write`, `flush`, `fsync`, `release`, `mkdir`, `rmdir`, `unlink`, `rename`, `link`, `symlink`, `readlink`, `setattr`, `statfs`, xattrs y `access`.
- Soporte de `mknod` para ficheros regulares (FIFO, socket y dispositivo rechazados con `EPERM`), `tmpfile` (`O_TMPFILE`, enlazable a través de `/proc/self/fd`), `fallocate` en modos 0, `KEEP_SIZE`, `PUNCH_HOLE` y `ZERO_RANGE`, `copy_file_range`, `lseek` con `SEEK_DATA`/`SEEK_HOLE` y bloqueos en memoria `getlk`/`setlk`/`setlkw` para rangos de bytes POSIX y flock.
- Vistas virtuales `/.weft/id/<64hex>` para acceso exacto a objetos y vistas de contexto guardado con nombres de visualización escapados de forma determinista.
- CLI `weftfs` con `init`, `info`, `create`, `write`, `cat`, `ls`, `stat`, `mkdir`, `unlink`, `rmdir`, `rename`, `link`, `symlink`, `readlink`, `setattr`, `xattr`, `relation`, `query`, `snapshot`, `verify`, `gc` (con `--watch`), `checkpoint`, `pin` y `mount` (con `--gc-watch`).
- Compatibilidad cruzada verificada con oráculos en Rust en ambas direcciones (Rust→Go, Go→Rust), generaciones alternas y recuperación tras `SIGKILL` durante un commit.

## Casos de uso

- Despliegue de un sistema de ficheros FUSE en Linux con montaje de solo lectura o de snapshot: el frontend rechaza mutaciones en esos modos y mantiene disponibles los bloqueos de lectura, lo que permite servir vistas inmutables de un almacén sin riesgo de escritura accidental.
- Interoperabilidad entre servicios escritos en Rust y en Go sobre el mismo almacén: al producir bytes idénticos en disco y respetar el mismo orden de publicación, un proceso Rust y otro Go pueden alternar generaciones sobre el mismo store, algo validado por las pruebas de handoff bidireccional.
- Recuperación tras fallos abruptos: la verificación de CRC, hash y cadena de padres junto con la selección de la generación válida más alta con fallback y la cobertura de `SIGKILL` durante commit permiten reabrir el almacén tras un corte sin corrupción silenciosa.
- Control de acceso en entornos multiusuario: la combinación de modo POSIX y el predicado `weft.acl.read` permite autorizar lecturas sin filtrar recuentos ni evidencia de las consultas denegadas, útil en servicios que exponen consultas filtradas a clientes no confiables.
- Consultas estructuradas sobre un estado fijado: el paquete `resolver` evalúa WeftQL con universo autorizado, relaciones de un salto, etiquetas, ordenación determinista y paginación, adecuado para construir índices o catálogos sobre el contenido del almacén.
- Mantenimiento de espacio en montajes vivos: `mount --gc-watch` ejecuta pasadas acotadas y cancelables del recolector serializadas con las peticiones FUSE, lo que permite recuperar objetos huérfanos en producción sin desmontar.
- Integración en pipelines de CI con contenedores: las pruebas se ejecutan dentro de "courts" Docker con protección OOM y requieren `/dev/fuse`, de modo que la validación de FUSE y de la CLI puede automatizarse en un entorno aislado.
- Migración progresiva desde la implementación de referencia: el oráculo en Rust solo se usa en pruebas y se omite con un motivo explícito si no está compilado, lo que facilita introducir WeftFS-Go en un repositorio existente sin arrastrar dependencias de Rust a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se hacen afirmaciones de rendimiento ("No performance claims are made").

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo de IA.
- GPU recomendadas: no aplica.
- Cabida en GPU de consumo: no aplica.
- Requisitos de sistema: Linux con `/dev/fuse` disponible para las pruebas y el montaje FUSE; compilación con `CGO_ENABLED=0`; Go toolchain acorde con el `go.mod` del repositorio.
- Dependencias de compilación: `github.com/hanwen/go-fuse/v2` y `github.com/infinityabundance/WeftCodec-Go`, resuelto en el monorepo mediante una directiva `replace` hacia `../WeftCodec-Go`; el repositorio independiente sustituye esa directiva por un requisito versionado normal.
- Oráculo opcional: binario Rust `weftfs` compilado con `cargo build --release --features fuse --locked --bin weftfs`, localizado en `../.docker-cache/target-rust/release/weftfs` o en `$WEFTFS_RUST_BIN`; si falta, las pruebas de handoff se omiten con la orden de compilación.
- Opciones de despliegue: ejecución directa de la CLI `weftfs` o montaje mediante el frontend FUSE; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no son aplicables.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada alternativas comparables de sistemas de ficheros FUSE con formato en disco versionado y verificación criptográfica por commit. La única referencia cruzada explícita es la implementación de referencia en Rust del mismo formato WeftFS v1, que actúa como oráculo de compatibilidad y no como producto alternativo documentado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene parámetros, contexto, cuantizaciones ni capacidades de generación; cualquier uso como modelo de IA sería un error de categoría.
- `ioctl` no está implementado: go-fuse responde `ENOTTY`.
- No hay writeback de `mmap`.
- No se persisten `atime` ni `ctime`.
- `COLLAPSE_RANGE` e `INSERT_RANGE` no son alcanzables a través del límite del kernel FUSE 7.3.1, que los rechaza antes de `FUSE_FALLOCATE`, aunque las implementaciones y pruebas del store existen.
- Los bloqueos son advisory y por proceso de montaje: no coordinan daemons independientes ni hosts distintos.
- `PUNCH_HOLE` y `ZERO_RANGE` definen contenido pero no recuperan chunks físicos, porque los ficheros v1 son densos; no debe asumirse liberación de espacio.
- `mknod` solo admite ficheros regulares; FIFO, socket y dispositivo se rechazan con `EPERM`.
- El recolector de basura es opt-in tanto en CLI (`gc --apply --watch`) como en montaje (`mount --gc-watch`) y se ejecuta en seco por defecto.
- Las pruebas deben ejecutarse dentro de los "courts" Docker con protección OOM, no en el host, según indica la documentación del proyecto.
- Licencia no disponible: no se especifica en la información proporcionada, por lo que no puede confirmarse el régimen de uso comercial ni de redistribución.
- El estado documentado corresponde a la rama `staging` con fecha 2026-11-03; el repositorio de Hugging Face aparece creado el 2026-12-15 con 0 descargas y 0 likes, sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/riaandebeer/WeftFS-Go
- Repositorio relacionado citado en la model card: `WeftCodec-Go` (`github.com/infinityabundance/WeftCodec-Go`), sin URL completa en la información disponible
- Documento de notas del proyecto: `NOTES.md`, sin URL completa en la información disponible
- Procedencia de los fixtures de conformidad: `conformance/store/v1/PROVENANCE.md`, sin URL completa en la información disponible
- Dependencia FUSE: `github.com/hanwen/go-fuse/v2`, sin URL completa en la información disponible
