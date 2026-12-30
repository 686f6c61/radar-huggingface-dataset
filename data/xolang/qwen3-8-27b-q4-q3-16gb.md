# xolang/qwen3.8-27b-q4-q3-16gb

## Resumen

`xolang/qwen3.8-27b-q4-q3-16gb` es un repack cuantizado en formato MLX del modelo `Qwen/Qwen3.8-27B`, publicado por el usuario xolang. Se trata de una edicion de precision mixta (4 bits en tensores sensibles, 3 bits en las MLP intermedias) con un tamano en disco de 12,52 GiB, disenada para caber integramente en GPUs con 16 GB de VRAM fisica (por ejemplo RTX 3080 Ti 16GB, 4060 Ti 16GB, 4080, 5080) y en Macs Apple Silicon de 16-24 GB. El checkpoint es solo de texto: la torre de vision (`model.visual.*`) se ha eliminado para ahorrar 878 MiB.

La relevancia de esta variante esta en el presupuesto de memoria: los builds estandar de 4 bits del modelo base ocupan entre 15,0 y 16,4 GiB, lo que en Windows 11 supera el limite practico de VRAM utilizable (~13,8-14,3 GiB) y obliga a desbordar capas por el bus PCIe. Este repack incluye ademas un drador nativo de Multi-Token Prediction (`mtp.safetensors`, 299 MiB, K=2) para decodificacion especulativa sin perdida.

Requiere ejecutarse con el motor `xollm` (repositorio `xo-lang/llm`), no con `llama.cpp` ni `mlx-lm` estandar, porque combina tensores MLX de 3 y 4 bits con el verificador especulativo empaquetado. El modelo base esta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion GQA y capas Gated DeltaNet (linear attention), segun la model card; 64 capas de atencion/GDN |
| Parametros totales | no disponible (el ID indica 27B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como limite oficial; los benchmarks se ejecutaron con `--ctx 2048` y hasta 4096 tokens de generacion |
| Tipos de cuantizacion | MLX 4-bit y 3-bit mixto, group size 64 (bpw efectivo ~3,5 en las MLP de 3 bits); repo etiquetado 3bit y 4bit |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3 shards + `mtp.safetensors` |

## Arquitectura y entrenamiento

La model card describe un transformer hibrido de 64 capas que combina atencion GQA con capas Gated DeltaNet (`linear_attn`), un esquema de atencion lineal por estado que reduce el coste del KV cache. El repack mantiene los tensores de embeddings, `lm_head`, todas las capas de atencion y GDN, y las MLP externas (capas 0-1 y 62-63) en 4 bits MLX con group size 64. Las 180 matrices MLP intermedias de las capas 2 a 61 (`gate_proj`, `up_proj`, `down_proj`) se cuantizan a 3 bits con group size 64, usando una busqueda golden-section por grupo para minimizar el MSE (RMSE reportado de 0,002084).

Ademas se incluye un drador nativo de una capa Multi-Token Prediction (`mtp.safetensors`, 299 MiB, K=2) que `xollm` descubre automaticamente para decodificacion especulativa con verificacion de `n=3` filas y checkpoint/rollback del estado de Gated DeltaNet. La model card reporta paridad bit-exacta de 16/16 tokens codiciosos frente a la ejecucion sin MTP. No se aportan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no esta en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento de un solo turno o multiturno.
- Generacion de codigo en Python y Go, segun los problemas de la suite de evaluacion del autor.
- Resolucion de matematicas de competicion (5/5 en la suite de evaluacion).
- Consulta de hechos tecnicos y cientificos de cola larga (RFC, `io_uring`, limite TOV, Paz de Westfalia).
- Decodificacion especulativa sin perdida mediante el drador MTP empaquetado (K=2).
- Ejecucion en Vulkan (Windows/Linux) y Metal (macOS) a traves de `xollm`.
- Capacidades de vision: no disponibles (la torre visual fue eliminada en este repack).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistencia de programacion en entornos Windows con GPU de 16 GB: el modelo cabe integramente en VRAM sin desbordamiento a RAM, lo que permite autocompletado y generacion de codigo con latencia estable en equipos de gama media-alta.
- Generacion de codigo en pipelines de CI/CD: los resultados reportados en 6 pruebas de codigo (buffer concurrente con `go test -race`, parser de expresiones, matcher de regex, orden topologico con deteccion de ciclos, cache LRU O(1), fusion de intervalos) indican utilidad para tareas de codigo verificadas automaticamente.
- Analisis de documentacion tecnica y especificaciones: la suite de comprobacion de hechos sobre RFC y `io_uring` sugiere uso en consultas de referencia tecnica de cola larga.
- Resolucion de problemas matematicos en cuadernos o entornos de investigacion: 5/5 en la suite de competicion del autor permite usarlo como asistente de razonamiento matematico en local.
- Despliegue local como servidor HTTP: `xollm serve` expone una API en `0.0.0.0:8080` con presupuesto de VRAM configurable (`--vram-budget 13.5`), adecuado para prototipos y pruebas de integracion.
- Evaluacion de cuantizacion y decodificacion especulativa: el drador MTP y la cuantizacion mixta lo convierten en un banco de pruebas para investigar compromisos precision/memoria en modelos de ~27B.
- Uso en macOS Apple Silicon de 16-24 GB: la variante Metal permite ejecutar el modelo en portatiles con memoria unificada limitada.

## Benchmarks y rendimiento

| Plataforma / comprobacion | Resultado |
|---|---|
| Huella en disco | 12,52 GiB (12.519 MiB en 3 shards + 299 MiB de `mtp.safetensors`) |
| Windows Vulkan (`--vram-budget 13.5 --ctx 2048`) | VRAM = 13.337 MiB, host = 0 MiB, 487 MiB de margen bajo 13,5 GiB |
| Paridad MTP K=2 en Windows Vulkan | 16/16 tokens codiciosos bit-exactos frente a K=0 |
| Apple M5 Ultra, suite `atlus-h2h` de 15 tareas, 4096 max_tok | 14/15 (codigo 5/6, matematicas 5/5, hechos 4/4) |

La suite `atlus-h2h` se ejecuto con temperatura 0,0 y `max_tokens=4096`. Incluye 6 problemas de codigo en Python y Go con compilacion y pruebas unitarias, 5 problemas de matematicas de competicion y 4 comprobaciones de hechos de sistemas y ciencia. No figuran resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,52 GiB de pesos; en Windows Vulkan con `--ctx 2048` y presupuesto de 13,5 GiB, la medicion reportada es de 13.337 MiB de VRAM y 0 MiB de host.
- GPUs recomendadas: RTX 3080 Ti 16GB, RTX 4060 Ti 16GB, RTX 4070 Ti Super, RTX 4080, RTX 5070 Ti y RTX 5080, segun la model card.
- Apple Silicon: Macs con 16-24 GB de memoria unificada mediante Metal.
- Cabe en GPU de consumo con 16 GB de VRAM; no cabe en GPUs de 8 o 12 GB sin desbordamiento.
- Opciones de despliegue: obligatoriamente `xollm` (binarios precompilados incluidos en `bin/` para Windows x86_64 Vulkan y macOS arm64 Metal, o compilado desde `xo-lang/llm`). No es compatible con `llama.cpp` ni `mlx-lm` estandar segun la model card.
- Latencia y throughput: no disponibles para este checkpoint. La model card cita 149-154 tok/s para el modelo hermano `xo-atlas-95b-a3b-mxfp4` en un M5 Ultra de 96 GB, dato no aplicable a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xolang/qwen3.8-27b-q4-q3-16gb` | ~27B (no verificado) | MLX mixto 4/3 bits, 12,52 GiB | no disponible | Apache 2.0 | Hugging Face, requiere `xollm` |
| `Qwen/Qwen3.8-27B` (base) | ~27B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `mlx-community/Qwen3.8-27B-4bit` | ~27B | MLX 4-bit, 15,0-16,4 GiB | no disponible | Apache 2.0 | Hugging Face, `mlx-lm` |
| `xolang/xo-atlas-95b-a3b-mxfp4` | 95B A3B (MoE) | MXFP4 4-bit, ~50 GiB | no disponible | Apache 2.0 | Hugging Face, requiere `xollm` |

La ventaja diferencial de esta variante frente al 4-bit estandar de `mlx-community` es el tamano (12,52 GiB frente a 15,0-16,4 GiB), que permite ejecucion sin desbordamiento en GPUs de 16 GB. Su principal desventaja es la dependencia de un motor no estandar (`xollm`) y la ausencia de la torre de vision.

## Limitaciones y advertencias

- Requiere `xollm`: no funciona con `llama.cpp`, `mlx-lm` ni otros runners estandar, lo que limita la portabilidad y la integracion en ecosistemas existentes.
- Sin capacidades de vision: la torre `model.visual.*` fue eliminada.
- La cuantizacion a 3 bits de las MLP intermedias introduce degradacion no medida en tareas fuera de la suite `atlus-h2h`; el autor reporta 14/15 frente a 15/15 del 4-bit completo.
- Longitud de contexto efectiva no documentada; las pruebas se hicieron a 2048 y 4096 tokens, insuficiente para evaluar ventanas largas.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad factual fuera de 4 comprobaciones puntuales.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Idiomas: no se especifican los idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor `xollm` y su licencia deben verificarse en `xo-lang/llm`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados por el autor.
- El recuento de parametros no esta verificado y el tamano del repo (13,5 GB) se corresponde con el checkpoint cuantizado, no con el modelo en precision completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xolang/qwen3.8-27b-q4-q3-16gb
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repack 4-bit de referencia: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Motor `xollm`: https://github.com/xo-lang/llm
- Suite de benchmarks `atlus-h2h`: https://github.com/xo-lang/llm/blob/main/bench/atlus-h2h/main.xo
- Perfil del autor: https://huggingface.co/xolang
- Modelo hermano `xo-atlas-95b-a3b-mxfp4`: https://huggingface.co/xolang/xo-atlas-95b-a3b-mxfp4
- Modelo hermano `xo-atlas-95b-a3b-mxfp4-mx2`: https://huggingface.co/xolang/xo-atlas-95b-a3b-mxfp4-mx2
- Modelo hermano `xo-atlas-engram-mx2`: https://huggingface.co/xolang/xo-atlas-engram-mx2
