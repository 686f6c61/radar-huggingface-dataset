# qwegnai/Hy4.1-flash-QWP_4

## Resumen

Hy4.1-flash-QWP_4 es un empaquetado cuantizado del modelo multimodal `tencent/Hy4.1-flash-INT4` en el formato propietario QWP1, publicado por el usuario qwegnai para el runtime Qwegn (v0.57.1 o superior), escrito en Swift 6.2 nativo con Metal 4 para Apple Silicon. El paquete incluye el backbone Latent-MoE de 42 capas (220,2B parámetros totales y unos 11,3B activos), cuatro tablas Engram QNGRAM v3 de 63,4B parámetros en total que se pueden leer desde NVMe en streaming, un ViT SigLIP2 2D-RoPE de 27 capas y un borrador especulativo DFly2.1 integrado de 5 capas.

Resuelve el problema de ejecutar un modelo multimodal de gran tamaño en memoria unificada de Apple Silicon: reduce la huella en disco de 200,6 GiB del checkpoint de origen a 101,14 GiB, manteniendo los pesos en base estándar para que los kernels Metal 4 `Tile16` se ejecuten sin rotaciones en tiempo de ejecución. Su relevancia está en la combinación de inferencia multimodal, decodificación especulativa integrada y streaming de tablas de engramas desde SSD, con ganancias medidas de entre 1,4× y 2,24× en velocidad de generación sobre el modo serial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone Latent-MoE de 42 capas, con tablas Engram QNGRAM v3, ViT SigLIP2 2D-RoPE de 27 capas y borrador especulativo DFly2.1 de 5 capas |
| Parámetros totales | 220,2B (backbone) más 63,4B en tablas Engram |
| Parámetros activos | Aproximadamente 11,3B (MoE latente) |
| Longitud de contexto | Hasta 73.728 tokens en las pruebas de conformidad; 65,6K probados en contexto largo |
| Tipos de cuantización | `Tile16_W4A8_G128`, `Tile16_W8A8_G128`, `AQ8_G128`, `BF16`, `F32` y `QNGRAM v3 VQ4_G32` para las tablas Engram |
| Idiomas soportados | No disponible |
| Licencia | `tencent-hy-1.0` (licencia personalizada, etiquetada como "other") |
| Formato de pesos | QWP1 (`model.qwp`, `dfly.qwp`, `engram_l{1,11,21,31}.bin`) |

Inventario del paquete:

| Artefacto | Formato y contenido | Tamaño |
|---|---|---|
| `model.qwp` | Mezcla de W4A8, W8A8, AQ8, BF16 y F32 | 81,64 GiB |
| `dfly.qwp` | Borrador DFly2.1 de 5 capas con KV e índice compartidos | 0,98 GiB |
| `engram_l1.bin`, `engram_l11.bin`, `engram_l21.bin`, `engram_l31.bin` | Tablas QNGRAM v3 `VQ4_G32` | 4,63 GiB cada una (18,51 GiB en total) |
| Total en SSD | — | 101,14 GiB |

Desglose interno de `model.qwp`: 1.784 tensores, de los cuales 82 son `W4A8_G128` (expertos LatentMoE `gate_up` y `down`, con offset `-8.0`), 463 son `W8A8_G128` (tronco denso, `lm_head` y proyecciones compartidas y latentes), 42 son `AQ8_G128` (`kv_b_proj`), 719 son `BF16` (`embed_tokens`, normas y `vit.*`) y 478 son `F32` (tensores de control exactos: `iHC`, `hc_head`, puertas, sinks e indexador).

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de arquitectura latente: 42 capas con expertos dispersos de los que se activan unos 11,3B parámetros de un total de 220,2B. A esto se suman cuatro tablas Engram de 63,4B parámetros cuantizadas con vector quantization de 4 dimensiones `VQ4_G32`, que se transmiten desde NVMe por defecto o se residencian con `mmap` si hay margen en memoria unificada. El componente de visión es un ViT SigLIP2 2D-RoPE de 27 capas y 0,43B parámetros. La decodificación especulativa la realiza un borrador DFly2.1 de 5 capas con compartición de KV e índice, fusión `fuse012` y `confidence_head`, que alcanza 2,23 tokens por ronda de media en código en caliente con lecturas de KV compartidas en 4 ranuras y fusión Top-K paralela en etapa 2.

El empaquetado es obra de terceros (qwegnai) sobre el checkpoint `tencent/Hy4.1-flash-INT4`; la model card no detalla el entrenamiento original del modelo (número de tokens, composición del dataset ni uso de RLHF o DPO), por lo que esos datos no están disponibles. Las tablas Engram presentan una similitud coseno de 0,9970 frente a BF16. El paquete está pensado para los kernels Metal 4 Apple10 NAX `Tile16` y dispone de alternativas para Metal 3.2 sin sobrecarga de rotación en tiempo de ejecución. El runtime documenta serialización nativa de chat y tool calls con etiquetas think y `tool_calls`, caché de prefijo multirronda en modo caliente y muestreo estocástico Gumbel-max en GPU.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text` con torre de visión SigLIP2 que codifica una imagen de 128×128 en 28,5 ms en Metal.
- Razonamiento en varios modos configurables: desactivado, `medium` con tope de 1.024 tokens y `xhigh` con tope de 8.192 tokens, usando etiquetas think.
- Serialización nativa de tool calling y chat (`tool_calls`).
- Flujos agénticos de varios pasos con evaluación específica de agenticidad.
- Decodificación especulativa DFly2.1 con paridad exacta SHA-256 en código y paridad bit a bit en KV `q4`, `q8` y `f16`.
- Contexto largo con recuperación de agujas en el pajar (needles) a distancias de 1,8K a 18,1K tokens y throughput mantenido a 65,6K.
- Procesamiento por lotes: `B=4` y `B=8` con muestreo estocástico.
- Streaming de tablas Engram desde NVMe para reducir la memoria residente.

## Casos de uso

- Asistente multimodal en local para macOS: el modelo acepta imagen y texto con la torre SigLIP2 y el runtime nativo Swift/Metal, ideal para aplicaciones de escritorio en Apple Silicon que no pueden depender de APIs en la nube.
- Generación de código asistida en caliente: con 48,18 tokens/s y paridad SHA-256 exacta en decodificación especulativa sobre código, es apto para autocompletado y revisión de código en editores locales.
- Atención al cliente con contexto largo: el soporte de hasta 73.728 tokens y las pruebas de needles a 65,6K permiten mantener conversaciones extensas con historial de producto.
- Agentes automatizados con herramientas: la serialización nativa de `tool_calls` y los resultados de agenticidad (67 de 88 en modo `xhigh`, 8 de 8 en el estándar) lo situan como opción para pipelines de agentes en local.
- Procesamiento por lotes de documentos: con 61,1 tokens/s en `B=4` y 118,18 tokens/s en `B=8` estocástico, es viable clasificar y resumir lotes de texto o imágenes.
- Orquestación de memoria en equipos con disco NVMe rápido: el streaming de Engram permite desplegar el modelo en un M5 Max de 128 GB con 80,77 GiB residentes en UMA, lo que deja margen para otras cargas.
- Evaluación y prototipado de investigación: el modo `xhigh` con razonamiento extendido y los informes de conformidad (100% en `llmprobe` estándar) facilitan tareas de benchmarking interno.

## Benchmarks y rendimiento

Rendimiento medido en Apple M5 Max (128 GB de memoria unificada, GPU de 40 núcleos Apple10 NAX, 585 GB/s de DRAM, 950 GB/s de SLC, macOS 26.2 o superior, KV `q4`, sin perfilado ni torre de visión):

| Carga | Serial (`d=0`) | DFly2.1 (`d=3`) | Ganancia o paridad | UMA residente |
|---|---|---|---|---|
| Código en caliente (128 tokens, greedy, pares A B B A) | 34,39 tok/s | 48,18 tok/s | 1,40× (paridad SHA-256 exacta) | 80,77 GiB |
| Factual greedy (KV `q4`) | 31,96 tok/s | 71,72 tok/s | 2,24× (bit a bit en `q4`/`q8`/`f16`) | 80,77 GiB |
| Factual greedy (KV `f16`) | 32,86 tok/s | 71,98 tok/s | 2,19× (bit a bit en `q4`/`q8`/`f16`) | No disponible |
| Contexto largo (65,6K, KV `q4`) | No disponible | 38,9 tok/s | +64% frente a decodificación previa | No disponible |
| Lote `B=4` (KV `q4`) | No disponible | 61,1 tok/s | Agregado multisecuencia | No disponible |
| Lote `B=8` estocástico (`temp=0.9`, `top_p=1.0`, `top_k=0`) | No disponible | 118,18 tok/s | Muestreo Gumbel-max en GPU, 0 errores | No disponible |

Conformidad y calidad (`llmprobe`, KV `q4`, DFly2.1 `d=3`, contexto 73.728):

| Modo de razonamiento | Conformidad | Capacidad | Agentic | Fidelidad | Code-100 | Needles |
|---|---|---|---|---|---|---|
| `off` | 282/282 (100%) | 100% | 58/88 (65,9%) | 100% | 79/100 | No disponible |
| `medium` (tope 1.024) | No disponible | No disponible | No disponible | No disponible | 83/100 | No disponible |
| `xhigh` (tope 8.192) | 215/215 (100%) estándar | 100% | 67/88 (76,1%), 8/8 estándar | 99,3% | No disponible | 5/5 (1,8K–18,1K) |

Otros datos medidos: tiempo de carga de 12 a 14 s con 0 fallos de PSO tras el congelado y 0 asignaciones en estado estacionario; codificación de imagen de 128×128 en 28,5 ms.

## Requisitos de hardware

- Memoria unificada residente de referencia: 80,77 GiB en Apple M5 Max de 128 GB con KV `q4` y tablas Engram en streaming (sin cargar la torre de visión).
- Huella en disco: 101,14 GiB en total (81,64 GiB de `model.qwp`, 0,98 GiB de `dfly.qwp` y 18,51 GiB de tablas Engram).
- Hardware de referencia: Apple M5 Max, Mac17,6, CPU de 18 núcleos, GPU Apple10 NAX de 40 núcleos, 585 GB/s de DRAM y 950 GB/s de SLC; macOS 26.2 o superior.
- Compatibilidad: exclusivamente el runtime Qwegn v0.57.1 o superior en Apple Silicon con Metal 4 (hay rutas de respaldo para Metal 3.2). No se indica soporte en GPU NVIDIA, AMD ni en CUDA.
- Opciones de despliegue: runtime propietario Qwegn; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,18 tok/s en código, 71,72 tok/s en tareas factuales, 38,9 tok/s a 65,6K de contexto y 118,18 tok/s en lote `B=8`; carga de 12 a 14 s.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; los únicos datos de referencia son los del checkpoint de origen `tencent/Hy4.1-flash-INT4` (200,6 GiB frente a los 101,14 GiB de este paquete), del que no se publican resultados de benchmarks propios en la información disponible.

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Hy4.1-flash-QWP_4 | 220,2B / ~11,3B más 63,4B Engram | Hasta 73.728 | `tencent-hy-1.0` | QWP1 | Empaquetado QWP1 para Apple Silicon |
| `tencent/Hy4.1-flash-INT4` | No disponible | No disponible | No disponible | Checkpoint INT4 de 200,6 GiB | Origen del paquete |

## Limitaciones y advertencias

- El repositorio no declara idiomas soportados; el comportamiento multilingüe no está verificado.
- El formato QWP1 y el runtime Qwegn son propietarios: el modelo no se puede ejecutar con vLLM, llama.cpp, Ollama, TGI ni en GPU NVIDIA sin herramientas de conversión no documentadas.
- La licencia `tencent-hy-1.0` es personalizada e impone condiciones que deben revisarse antes de cualquier uso comercial.
- El paquete es una modificación de terceros no oficial: el autor es qwegnai y no Tencent, por lo que la trazabilidad de los cambios respecto al checkpoint original depende de las sumas SHA-256 declaradas.
- La cuantización de las tablas Engram es con pérdida (similitud coseno de 0,9970 frente a BF16) y la carga en streaming desde NVMe puede degradar la latencia si el SSD no sostiene la tasa requerida.
- El modo serial sin borrador especulativo rinde entre 1,40 y 2,24 veces menos que DFly2.1, de modo que el rendimiento declarado depende de usar la decodificación especulativa activada.
- Los pesos en `W4A8` y `W8A8` introducen errores de cuantización cuyo impacto en alucinación y sesgos no está medido en la información disponible.
- Los resultados de conformidad y calidad provienen de `llmprobe`, una herramienta propia del ecosistema del paquete, y no de benchmarks independientes.
- Con `--no-load-vision` no hay capacidades de visión; las mediciones de rendimiento presentadas se hicieron sin cargar la torre de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwegnai/Hy4.1-flash-QWP_4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Runtime Qwegn: https://github.com/qwegnai/qwegn
