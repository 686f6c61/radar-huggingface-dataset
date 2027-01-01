# pepijndevos/noemaj-elf-5m

## Resumen

Noemaj `detzip-elf-5m` (identificador en el Hub `pepijndevos/noemaj-elf-5m`, versión `v2`) es un transformer byte-level de 5.313.280 parámetros, con arquitectura Qwen3, desarrollado por pepijndevos y entrenado específicamente para la compresión sin pérdidas y determinista de binarios ELF. No es un modelo de propósito general: no genera texto libre, sino distribuciones de probabilidad sobre bytes (vocabulario de 256 símbolos) que alimentan el motor de compresión `detzip` del propio autor.

Resuelve un problema acotado pero muy técnico: los binarios ELF compilados tienen una estructura (cabeceras, tablas de símbolos, secciones de código y datos con patrones de instrucciones) que los compresores LZ genéricos explotan de forma subóptima. Con solo 8 capas, dimensión oculta 256 y ventana de 1024 bytes, el modelo supera a `xz -9` y `zstd -19` en conjuntos de validación no vistos, según los datos publicados en la model card.

Su relevancia ahora es doble: por un lado, demuestra que un modelo de 5 millones de parámetros entrenado con cuantización consciente (QAT W4A8) puede ser competitivo en una tarea industrial concreta; por otro, su motor de inferencia es exacto a nivel entero y bit-reproducible entre CPU escalar, AVX2, AVX-512 VNNI, CUDA e HIP, lo que permite descomprimir en cualquier plataforma sin diferencias de un solo bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 byte-level (`V=256`, embeddings atados, QK-Norm, SwiGLU, RoPE `base=10000`) |
| Parametros totales | 5.313.280 (5.242.880 en el backbone) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 1024 bytes (`max_seq_len`) |
| Tipos de cuantizacion | W4A8 (`G=64`, pesos simétricos `[-7,+7]`, activaciones INT8 por token) y W8A8; GGUF en F16 cuantizado a W4A8 en carga |
| Idiomas soportados | No disponible (modelo byte-level; no procesa lenguaje natural, sino bytes de binarios ELF) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (`detzip_elf_5m_v2_w4a8.gguf`, 10,15 MB) y checkpoint PyTorch (`.pt`, 20,3 MB) |

Capas: 8. `d_model`: 256. `d_ff`: 640. Cabezas de atención: 8 (`n_heads`) / 2 (`n_kv_heads`), `head_dim = 32`. Huella en tiempo de ejecución: 2,57 MB en W4A8 y 5,07 MB en W8A8.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en una variante byte-level: tokenizador trivial de 256 entradas (un token por byte), embeddings atados a la cabeza de salida, normalización de consultas y claves (QK-Norm), activación SwiGLU en la FFN y RoPE con base 10000. Con 8 capas, 256 dimensiones ocultas y una ventana de 1024 bytes, el coste de inferencia es mínimo, algo crítico para un compresor. Un pre-filtro BCJ de x86 (transformación de las llamadas `E8`/`E9`) se aplica únicamente a ELF de x86 y x86-64; para AArch64 y RISC-V 64 se comprime el flujo de bytes en bruto.

El corpus de entrenamiento tiene 2,00 GB, estrictamente deduplicado por SHA-256 y disjunto de todos los binarios de validación. Procede de Arch Linux (`x86_64`), Arch Linux ARM (`aarch64`) y Arch Linux RISC-V (`riscv64`), repartido en siete shards: `x86_64_ccpp` (1000 MB, peso 0,30), `x86_64_rust` (162 MB, 0,18), `x86_64_haskell` (138,5 MB, 0,14), `x86_64_go` (104,5 MB, 0,12), `x86_64_other` con Zig, OCaml, Nim, FPC, LDC, SBCL y Clang (200 MB, 0,08), `aarch64` con 617 ELF (200 MB, 0,13) y `riscv64` con 868 ELF (198,5 MB, 0,05). Cubre por tanto C/C++ (GCC y Clang), Rust, Haskell, Go, Zig, OCaml, Nim, Fortran, Free Pascal, D y Common Lisp.

El entrenamiento se calienta desde `detzip-elf-5m-v1` (196 MB vistos) y continúa durante 12.000 pasos con `batch_size=64`, `seq_len=1024` (750 MB adicionales vistos) y una tasa de aprendizaje coseno de `1.5e-3` a `1e-4`. La innovación técnica destacable es la cuantización consciente durante el entrenamiento (QAT) que replica exactamente el motor de inferencia entero de `detzip`, garantizando una diferencia de 0 bits entre implementaciones de CPU escalar, AVX2, AVX-512 VNNI, CUDA e HIP.

## Capacidades

- Modelado probabilístico byte a byte para compresión sin pérdidas (bits por byte) de binarios ELF, no generación de texto libre.
- Compresión multiarquitectura: x86-64, AArch64 (ARM64) y RISC-V 64 con un único modelo de 5,31 M de parámetros.
- Multilenguaje de origen compilado: C/C++ (GCC y Clang), Rust, Haskell, Go, Zig, OCaml, Nim, Fortran, Free Pascal, D y Common Lisp.
- Integración directa con `detzip`, que enruta automáticamente modelo, cuantización W4A8 y pre-filtro BCJ según la arquitectura del ELF.
- Formato de archivo autodescriptivo con verificación SHA-256: la descompresión no requiere flags.
- Inferencia determinista y exacta a nivel entero, bit-reproducible entre plataformas (CPU escalar, AVX2, AVX-512 VNNI, NVIDIA CUDA, AMD HIP).
- No soporta tool calling, function calling, agentes, razonamiento multietapa, visión, audio ni etiquetas think.

## Casos de uso

- Empaquetado de binarios en distribución de software: `detzip` comprime ejecutables y bibliotecas ELF de x86-64, AArch64 o RISC-V 64 con un único modelo; gracias a la verificación SHA-256 del archivo, la descompresión en la máquina del usuario es segura y autodescriptiva.
- Reducción del tamaño de imágenes de contenedor: los ELF presentes en `/usr/bin` y `/usr/lib` de imágenes Debian, Alpine o Arch pueden reempacarse con `detzip`, con la ventaja de que el modelo ocupa solo 2,57 MB en RAM en W4A8 frente a la sobrecarga de compresores LZ.
- Distribución de firmware y software embebido: los conjuntos de validación incluyen binarios RISC-V 64 (`zstd`, `busybox`, `ripgrep`) que se benefician de una compresión más agresiva que `xz -9` sin requerir hardware de gama alta.
- Almacenamiento de artefactos de compilación en CI/CD: archivado de binarios de distintas cadenas de compilación (Rust, Go, Haskell) con la ventaja de una descompresión determinista que permite verificar reproducibilidad bit a bit.
- Investigación en compresión neuronal de datos binarios: el checkpoint PyTorch (`.pt`, 20,3 MB) y un corpus de entrenamiento conocido permiten reproducir y extender el experimento con nuevos shards o arquitecturas de destino.
- OTA en sistemas Linux con múltiples arquitecturas: un único modelo sirve para actualizaciones de dispositivos x86-64, ARM64 y RISC-V, simplificando el pipeline y evitando mantener modelos distintos por plataforma.
- Compresión de cara a transporte en redes de bajo ancho de banda: la ventana de 1024 bytes y el coste mínimo de inferencia permiten flujos de compresión en tiempo real en CPU sin GPU.

## Benchmarks y rendimiento

La model card publica resultados en bits por byte (menor es mejor) sobre conjuntos no vistos. Tabla 1: conjunto original de validación x86-64 de Arch (10,23 MB, 11 binarios):

| Métrica (media ponderada) | Tamaño | v1 (+Match) | v2 (LLM) | v2 (+Match) | `zstd -19` | `xz -9 --x86` |
|---|---:|---:|---:|---:|---:|---:|
| x86-64 Arch no visto (11 ELF) | 9992,9 KB | 1,665 | 1,761 | **1,560** | 2,474 | 2,213 |

Tabla 2: conjunto extendido multi-lenguaje y multi-arquitectura (63,16 MB, 20 binarios):

| Métrica (media ponderada) | Tamaño | v1 (+Match) | v2 (+Match) | `zstd -19` | `xz -9` |
|---|---:|---:|---:|---:|---:|
| Multi-arquitectura y multi-lenguaje | 63,2 MB | 2,250 | **1,726** | 2,464 | 2,256 |

Comparación agregada: en x86-64 no visto, `v2 (+Match)` es un 29,5% menor que `xz -9 --x86` y un 36,9% menor que `zstd -19`. En el conjunto extendido, la reducción es del 23,5% frente a `xz -9` y del 30,0% frente a `zstd -19`.

Algunos resultados individuales del conjunto extendido (v2 +Match): Haskell `shellcheck` (x86-64) 0,850 bpb frente a 1,520 de `xz -9`; Rust `fd` (x86-64) 1,497 frente a 2,464; Go `fzf` (x86-64) 1,733 frente a 2,562; C `zstd` (AArch64) 1,520 frente a 2,187; C `busybox` (AArch64) 2,837 frente a 3,523; Rust `ripgrep` (RISC-V 64) 2,322 frente a 2,652.

No se han publicado resultados de benchmarks de texto (MMLU, HumanEval, GSM8K y similares), ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,57 MB en W4A8 y 5,07 MB en W8A8. Cabe en cualquier memoria, incluso en entornos embebidos y CPU sin GPU.
- GPU recomendadas: no requiere GPU. El motor `detzip` es compatible con CPU escalar, AVX2, AVX-512 VNNI, NVIDIA CUDA y AMD HIP con resultados idénticos bit a bit.
- Cabe en cualquier GPU de consumo y en la práctica en cualquier microcontrolador con unos pocos megabytes libres.
- Opciones de despliegue: la vía principal es `detzip` (repositorio del autor), que carga el GGUF W4A8 y aplica el pre-filtro BCJ cuando corresponde. El checkpoint `.pt` permite fine-tuning e investigación. No se documenta soporte en vLLM, Ollama ni TGI, ni es previsible que sea útil en ellos: no es un modelo de chat.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Herramienta | Tipo | Parámetros | Contexto | Licencia | Rendimiento (bpb, conjunto extendido) |
|---|---|---|---:|---|---:|
| Noemaj `detzip-elf-5m v2` | Compresor neuronal | 5,31 M | 1024 bytes | MIT | 1,726 |
| `xz -9` | Compresor LZMA2 | — | — | Dominio público / GPL | 2,256 |
| `zstd -19` | Compresor Zstandard | — | — | BSD/GPL | 2,464 |

No se conocen modelos neuronales comparables de uso público específicos para compresión de ELF en la información disponible; la alternativa real son los compresores genéricos de la tabla, que no usan modelo neuronal ni tienen coste de inferencia asociado.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado solo con binarios de Arch Linux y Arch Linux ARM/RISC-V; su comportamiento con binarios de otras distribuciones (Debian, Fedora, binaries comerciales) no se documenta.
- Riesgo de alucinacion no aplica como generación de texto, pero sí existe riesgo de compresión subóptima (o de fallo silencioso de ratio) con formatos no contemplados, como ELF de otras arquitecturas (MIPS, PowerPC) o binarios altamente empaquetados.
- La ventana de 1024 bytes limita el modelado de dependencias a largo alcance; el componente `+Match` del pipeline compensa parcialmente esta limitación.
- Requiere `detzip` para usar el modelo de forma práctica: no hay soporte documentado en servidores de inferencia genéricos, y el archivo `.detz` no es interoperable con otros compresores.
- La model card no documenta idiomas soportados porque el modelo opera a nivel de byte; no es aplicable a tareas de PNL.
- El repositorio tiene 0 descargas y 0 likes, y la documentación procede únicamente de la model card del autor; no hay revisión independiente publicada.
- Licencia MIT: uso comercial permitido con atribución, sin restricciones específicas de redistribución documentadas.
- El modelo exige cuantización W4A8 (o W8A8) exacta con el esquema `G=64` y pesos simétricos `[-7,+7]`; alterar el esquema de cuantización rompería la reproducibilidad bit a bit anunciada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pepijndevos/noemaj-elf-5m
- Repositorio `detzip` / Noemaj: https://github.com/pepijndevos/noemaj
- Ficheros del repositorio: `detzip_elf_5m_v2_w4a8.gguf` (10,15 MB), `detzip_elf_5m_v2_w4a8.pt` (20,3 MB), `results/*.json`
- Paper, blog o demo no disponibles en la información proporcionada
