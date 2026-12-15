# riaandebeer/WeftCodec-Go

## Resumen

WeftCodec-Go es una implementación independiente en Go puro del formato de cable WeftCodec v1, que define tramas WFT1, bytes canónicos WCB, selectores WeftQL y archivos WFA1 según las especificaciones `spec/WEFTCODEC-FORMAT.md` y `spec/WEFT-SELECTORS.md`. El proyecto lo mantiene el autor riaandebeer y no es un binding, envoltorio de subproceso, llamada FFI ni generador de código de la implementación de referencia en Rust: cada byte se produce y se verifica en Go.

La relevancia del proyecto radica en que proporciona una segunda implementación independiente del formato, validada contra un corpus de conformidad congelado de 117 vectores de Rust y contra pruebas de interoperabilidad entre lenguajes (Rust codifica y Go decodifica, y viceversa). Implementa ocho modos de codificación (RAW, ZSTD, REFERENCE, DELTA, DICTIONARY, STRUCTURED, TENSOR y TOKEN_SEQUENCE), resolución de DAG de dependencias, archivos WFA1 y un CLI completo. No obstante, el propio autor indica que no se han ejecutado campañas de fuzzing, benchmarks ni pruebas de inyección de fallos, y no se hacen afirmaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: biblioteca y CLI de códec de formato de cable en Go puro (no es un modelo de IA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (incluye un modo TENSOR y vectores QUANTIZED_TENSOR, pero no es un formato de cuantización de modelos) |
| Idiomas soportados | No disponible (implementación en Go; el formato es independiente del idioma) |
| Licencia | No disponible |
| Formato de pesos | No aplica: tramas WFT1, bytes canónicos WCB, archivos WFA1 |

## Arquitectura y entrenamiento

No se trata de un modelo de aprendizaje automático, sino de una implementación de un códec de formato de cable. El código se organiza en paquetes Go: `hash` (BLAKE3-256 con separación de dominio), `varint` (LEB128 mínimo y zigzag), `wcb` (codificación y validación canónica de Weft Canonical Bytes), `frame` (cabecera de 96 bytes, entradas de dependencia y chunk de 48 bytes, CRC32C de cabecera y cola, lectura de tramas con `io.Reader`), `modes` (los ocho modos de codificación, decodificación por chunks y decodificación de DAG), `dependency` (resolvedores `Resolver`, `MapResolver`, `DirectoryResolver` y `FrameSource`), `archive` (creación, análisis y decodificación de WFA1 con orden topológico determinista), `selector` (lexer y parser de WeftQL, normalización, WCB canónico y `SelectorId`), `stream` (codificación por chunks y lecturas de rango aleatorio), `limits` (límites normativos v1 y aritmética comprobada) y `werrors` (clases de error normativas con método `Class()`).

La validación se basa en un corpus de conformidad congelado de Rust v1 con 117 vectores (49 de códec, 20 estructurados, 22 de selectores, 16 de contexto y 10 causales), todos reproducidos con éxito. La re-codificación byte a byte idéntica se verifica para RAW (con y sin chunks), REFERENCE, DELTA, STRUCTURED, TENSOR y TOKENS. En las pruebas entre lenguajes, los 10 modos de fixture pasan la equivalencia de decodificación Rust→Go y Go→Rust; Go utiliza `github.com/klauspost/compress/zstd`, cuyos bytes de trama ZSTD y DICTIONARY difieren de los de Rust según permite la especificación §12, aunque ambas direcciones decodifican exactamente. Las tramas TENSOR y TOKENS son byte a byte idénticas en ambos sentidos. Todas las suites de pruebas unitarias y de vectores de Go pasan, incluidas las 28 de modo IA (TENSOR, TOKENS y QUANTIZED_TENSOR). No se han ejecutado campañas de fuzzing, benchmarks ni pruebas de inyección de fallos.

## Capacidades

- Codificación y decodificación de tramas WFT1 con cabecera de 96 bytes, entradas de dependencia y chunk de 48 bytes, y CRC32C de cabecera y cola.
- Ocho modos de codificación: RAW, ZSTD, REFERENCE, DELTA, DICTIONARY, STRUCTURED, TENSOR y TOKEN_SEQUENCE, además de un modo `auto` en el CLI.
- Codificación por chunks y lecturas de rango aleatorio mediante el paquete `stream`.
- Resolución de DAG de dependencias con límites de ciclo, profundidad y obtención.
- Creación, análisis y decodificación de archivos WFA1 con ordenamiento topológico determinista.
- Canonicalización WCB y validación canónica.
- Análisis de WeftQL con normalización, WCB canónico y cálculo de `SelectorId`.
- CLI con subcomandos `encode`, `decode`, `inspect --json`, `verify`, `archive create/decode` y `selector id/canonicalize`.
- Interoperabilidad verificada con la implementación de referencia en Rust en ambos sentidos.
- Compilación en Go puro con `CGO_ENABLED=0`, sin dependencias de Rust ni FFI.

## Casos de uso

- Interoperabilidad entre servicios escritos en Go y Rust: el paquete permite que un servicio Go codifique tramas que un servicio Rust decodifica y viceversa, con equivalencia verificada en los 10 modos de fixture, lo que facilita migraciones graduales de componentes.
- Almacenamiento y transporte de datos estructurados con deduplicación: el modo REFERENCE resuelve dependencias mediante un DAG con límites de ciclo y profundidad, adecuado para almacenar objetos que comparten subestructuras sin duplicarlas.
- Compresión de registros y series temporales: los modos DELTA y ZSTD permiten codificar diferencias entre elementos consecutivos y aplicar compresión, útil en pipelines de telemetría donde la re-codificación byte a byte idéntica está verificada.
- Empaquetado de artefactos: el formato WFA1 con ordenamiento topológico determinista permite crear archivos reproducibles de conjuntos de tramas, con verificación de integridad mediante CRC32C.
- Distribución de tensores y secuencias de tokens: los modos TENSOR, TOKEN_SEQUENCE y los vectores QUANTIZED_TENSOR (28 vectores de modo IA en la suite) permiten serializar datos de modelos de forma byte a byte idéntica entre implementaciones.
- Consulta y selección de datos con WeftQL: el parser de selectores con normalización y `SelectorId` canónico sirve para identificar de forma determinista consultas y rangos sobre datos codificados, con lecturas de rango aleatorio sobre flujos con chunks.
- Herramientas de inspección y verificación en CI: los subcomandos `inspect --json` y `verify` permiten validar artefactos WFT1 y WFA1 en pipelines, con clases de error normativas y códigos de salida no nulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se han ejecutado benchmarks ni campañas de fuzzing y que no se hacen afirmaciones de rendimiento.

## Requisitos de hardware

- No es un modelo de IA: no requiere VRAM ni GPU. Es una biblioteca y CLI en Go puro que se ejecuta en CPU.
- Requiere Go 1.23 o superior; funciona con `CGO_ENABLED=0`.
- Dependencias: `github.com/klauspost/compress/zstd` para el modo ZSTD.
- Despliegue: binario `cmd/weftcodec` compilado con `go build`; las pruebas se ejecutan con `go test ./...` y `go test -race ./...`, y el análisis estático con `go vet ./...`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Nota de entorno del autor: las compilaciones y pruebas deben ejecutarse dentro de un contenedor con protección OOM desde la raíz del programa (`/mnt/1tb_kingston/WeftFS`), nunca en el host, con `GOTMPDIR=/work/.docker-cache/go-tmp` y `GOFLAGS=-buildvcs=false` por limitaciones del entorno (tmpfs `noexec` y propietario del repositorio Git).

## Comparativa con modelos similares

| Aspecto | WeftCodec-Go | Implementación de referencia Rust de WeftCodec v1 | Otras implementaciones de WeftCodec v1 |
|---|---|---|---|
| Lenguaje | Go puro | Rust | No disponible |
| Relación con la especificación | Implementación independiente | Implementación de referencia | No disponible |
| Conformidad | 117 vectores congelados de Rust reproducidos | Origen del corpus congelado | No disponible |
| Interoperabilidad | Verificada en ambos sentidos (10 modos) | Verificada en ambos sentidos (10 modos) | No disponible |
| Tramas ZSTD/DICTIONARY | Bytes distintos de Rust, permitido por §12; decodificación exacta | Bytes propios | No disponible |
| Tramas TENSOR/TOKENS | Byte a byte idénticas a Rust | Byte a byte idénticas a Go | No disponible |
| Fuzzing y benchmarks | No ejecutados | No disponible | No disponible |
| Licencia | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se han ejecutado campañas de fuzzing, benchmarks ni pruebas de inyección de fallos; el autor no hace afirmaciones de rendimiento ni de robustez frente a entradas malformadas más allá de los vectores de conformidad.
- Los bytes de trama ZSTD y DICTIONARY difieren de los de la implementación de Rust, algo permitido por la especificación §12; ambas direcciones decodifican exactamente, pero la igualdad byte a byte no se garantiza en esos dos modos.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido.
- El estado declarado corresponde a la rama `staging` a fecha de 2026-11-03; la implementación puede no ser estable para producción.
- El proyecto depende de un corpus de conformidad congelado de la implementación de Rust; si la especificación evoluciona, la cobertura de conformidad deberá actualizarse.
- Los requisitos de ejecución descritos por el autor (contenedor con protección OOM, `GOTMPDIR` y `GOFLAGS=-buildvcs=false`) son específicos de su entorno y no son correcciones de comportamiento del códec, pero deben tenerse en cuenta al reproducir las pruebas.
- No se proporcionan datos sobre sesgos, alucinación o limitaciones de idioma porque no es un modelo de lenguaje; el formato es independiente del idioma.

## Enlaces

- Hugging Face: https://huggingface.co/riaandebeer/WeftCodec-Go
- Especificación del formato: `spec/WEFTCODEC-FORMAT.md` (referenciada en la model card, sin URL directa)
- Especificación de selectores: `spec/WEFT-SELECTORS.md` (referenciada en la model card, sin URL directa)
- Notas del proyecto: `NOTES.md` (referenciado en la model card, sin URL directa)
- Corpus de conformidad: `conformance/v1/` (referenciado en la model card, sin URL directa)
- Driver de pruebas entre lenguajes: `hack/cross.sh` (referenciado en la model card, sin URL directa)
- Dependencia ZSTD: `github.com/klauspost/compress/zstd`
