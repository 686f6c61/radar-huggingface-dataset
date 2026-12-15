# riaandebeer/WeftCodec

## Resumen

WeftCodec v1 es un códec determinista y sin pérdida para tensores de pesos, deltas de checkpoints, vistas por bloques (*tiled views*) y estado de inferencia en tiempo de ejecución. Lo desarrolla el usuario riaandebeer y se publica en Hugging Face bajo el identificador `riaandebeer/WeftCodec`, aunque el proyecto se distribuye como una caja (*crate*) de Rust integrada en el repositorio WeftFS, con especificaciones normativas y vectores de conformidad congelados en el propio repositorio.

No es un modelo de lenguaje ni una red neuronal: es una herramienta de infraestructura para comprimir y serializar artefactos de IA de forma exacta. Su relevancia radica en que aborda un problema real de los pipelines de entrenamiento e inferencia: almacenar y transportar checkpoints, deltas entre versiones, tensores cuantizados y estado intermedio sin pérdida y con verificación criptográfica. Ofrece modos de carga especializados (RAW, ZSTD, REFERENCE, DELTA, DICTIONARY, STRUCTURED, TENSOR, TOKEN_SEQUENCE y QUANTIZED_TENSOR), marcos WFT1 con cabecera de 96 bytes, tablas de dependencias y chunks, CRC32C y hashes BLAKE3 con separación de dominio, además de archivos WFA1 autocontenidos con orden topológico forzado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (códec de datos, no red neuronal); formato de marcos WFT1 con cabecera de 96 bytes y archivos WFA1 |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modo QUANTIZED_TENSOR (mode 8): empaquetado i8/u8 con bits exactos de escala f64 y punto cero i64 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica; formatos propios WFT1 (marcos), WFA1 (archivos), WCB (bytes canónicos) y payloads RAW/ZSTD |

## Arquitectura y entrenamiento

WeftCodec no se entrena: es un códec determinista implementado en Rust sin código `unsafe`, con errores tipados (`Result`) para el parseo de entradas no confiables y comprobación de límites antes de reservar memoria. El formato se articula en torno a marcos WFT1 con cabecera de 96 bytes, tablas de dependencias y de chunks, CRC32C y hashes BLAKE3 con separación de dominio (`H("weft/chunk/v1", bytes)`). Los payloads admiten varios modos: RAW, ZSTD, REFERENCE, DELTA (con un emparejador COPY/INSERT acotado), DICTIONARY, STRUCTURED (bytes WCB canónicos), TENSOR (mode 6, payload exacto en little-endian por filas con descriptor WCB), TOKEN_SEQUENCE (mode 7, delta zigzag sobre u64 en LEB128 mínimo con descriptor WCB) y QUANTIZED_TENSOR (mode 8).

Los archivos WFA1 son autocontenidos y fuerzan un orden topológico de dependencias. El proyecto incluye además un parser de selectores WeftQL con normalización, bytes canónicos y `SelectorId`. Para acceso aleatorio, los modos RAW y ZSTD se dividen en chunks que permiten lecturas de rango que solo decodifican los chunks intersectados. La construcción y las pruebas se ejecutan exclusivamente en un contenedor Docker con protección contra OOM (`scripts/docker-court.sh`), nunca en el host.

## Capacidades

- Codificación y decodificación sin pérdida de tensores de pesos en varios dtypes (por ejemplo `f32` con forma explícita `--dtype f32 --shape 2,3`).
- Compresión de deltas entre checkpoints mediante el modo DELTA con emparejador COPY/INSERT acotado.
- Serialización canónica de estructuras mediante WCB con ordenación de claves codificadas.
- Codificación de secuencias de tokens en modo TOKEN_SEQUENCE a partir de un JSON con `vocab_schema` y `token_ids`.
- Soporte de tensores cuantizados en modo QUANTIZED_TENSOR con escala f64 y punto cero i64 exactos.
- Empaquetado en archivos WFA1 autocontenidos con orden topológico forzado.
- Lecturas de rango aleatorio sobre chunks RAW/ZSTD sin decodificar el resto del marco.
- Inspección y verificación de integridad de marcos mediante `inspect` y `verify` con CRC32C y BLAKE3.
- Parser de selectores WeftQL con normalización, canonicalización e identificación (`SelectorId`).
- Interfaz de línea de comandos (`weftcodec`) con subcomandos `encode`, `decode`, `inspect`, `verify`, `archive` y `selector`.

## Casos de uso

- Almacenamiento eficiente de checkpoints en un registro de modelos: el modo DELTA permite guardar solo las diferencias entre versiones sucesivas de un checkpoint, reduciendo el espacio en disco frente a almacenar copias completas.
- Distribución de pesos cuantizados: el modo QUANTIZED_TENSOR empaqueta tensores i8/u8 con su escala y punto cero exactos, lo que permite reconstruir el tensor original bit a bit al decodificar.
- Transporte de tensores en pipelines de entrenamiento distribuido: el modo TENSOR con descriptor WCB y forma explícita permite serializar y verificar cada tensor con CRC32C y BLAKE3 antes de enviarlo entre nodos.
- Lectura aleatoria de pesos en inferencia: los chunks RAW/ZSTD con decodificación selectiva permiten cargar solo las porciones de un checkpoint necesarias para una capa o un rango de filas, sin descomprimir el archivo completo.
- Versionado de vocabularios y secuencias de tokens: el modo TOKEN_SEQUENCE con delta zigzag y LEB128 mínimo comprime listas de `token_ids` asociadas a un `vocab_schema`, útil para registrar datasets tokenizados.
- Verificación de integridad de artefactos en CI: `weftcodec verify` comprueba CRC32C y hashes BLAKE3 de un marco o archivo WFA1, integrándose en pipelines que deben rechazar artefactos corruptos o manipulados.
- Empaquetado reproducible de bundles de artefactos: `archive create` genera un WFA1 autocontenido con orden topológico forzado, adecuado para distribuir conjuntos de marcos relacionados (pesos, deltas y metadatos) como una única unidad.
- Serialización canónica de estructuras de configuración: el modo STRUCTURED valida que la entrada sea WCB canónica y rechaza entradas no canónicas, lo que permite usar el códec como capa de normalización en sistemas que requieren bytes reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; WeftCodec es una herramienta de compresión y serialización, no un modelo que se ejecute en GPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: binario `weftcodec` compilado con `cargo build --release` en Rust; el proyecto se construye y prueba en un contenedor Docker con protección contra OOM (`scripts/docker-court.sh rust "cd WeftCodec && cargo test --all-targets"`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a herramientas comparables ni datos de rendimiento frente a otros códecs.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni responde consultas; cualquier uso como modelo de IA sería un error de categoría.
- La licencia no está declarada en la información disponible, por lo que no puede confirmarse el permiso de uso comercial o redistribución.
- El modo STRUCTURED exige que la entrada sea ya bytes WCB canónicos; el CLI valida y rechaza entradas no canónicas, lo que puede requerir un paso previo de canonicalización.
- Los directorios de dependencias deben contener archivos en texto plano nombrados por el digest hexadecimal en minúsculas (`H("weft/chunk/v1", bytes)`); un nombrado incorrecto impedirá la resolución de dependencias.
- Los archivos WFA1 imponen un orden topológico forzado, lo que restringe el orden en que pueden decodificarse los marcos.
- El proyecto se compila y prueba exclusivamente dentro de un contenedor Docker con protección contra OOM; ejecutar las pruebas en el host no está soportado según la documentación.
- El repositorio incluye un registro de "limits, ambiguities" en `NOTES.md`, lo que sugiere que existen límites y ambigüedades documentadas que conviene revisar antes de adoptar el formato en producción.
- La información disponible no detalla el rendimiento de compresión ni el coste computacional de cada modo, por lo que no puede evaluarse su idoneidad frente a alternativas como zstd puro o safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/riaandebeer/WeftCodec
- Especificación del formato: `../spec/WEFTCODEC-FORMAT.md` (referencia relativa dentro del repositorio WeftFS)
- Especificación de selectores: `../spec/WEFT-SELECTORS.md` (referencia relativa dentro del repositorio WeftFS)
- Notas de implementación y registro de verificación: `NOTES.md` (relativo al repositorio)
- Vectores de conformidad congelados: `conformance/v1/` (relativo al repositorio)
- Documentación de conformidad: `conformance/README.md` (relativo al repositorio)
- Especificación del códec para IA: `../spec/WEFT-AI-CODEC.md`, secciones 2.5 y 3.6 (referencia relativa dentro del repositorio WeftFS)
