# rufinonewton/hy4.1-flash-iq2r-t3-v4-bf16ple-radiance

## Resumen

Hy4.1-flash IQ2R-T3-V4 es una cuantización de precisión ultra baja del modelo multimodal `tencent/Hy4.1-flash`, publicada por el usuario rufinonewton y empaquetada en el formato propio del runtime Radiance (`.rad`). Se trata de una arquitectura MoE con 41 capas de mezcla de expertos (512 expertos por capa, 16 activos) y capacidad de procesamiento imagen-texto, pensada para ejecutarse en configuraciones de consumo o prosumer con dos GPUs de 24 GB.

El objetivo del trabajo es reducir el peso del modelo hasta 172,41 GiB totales (54,4 GiB sin contar la tabla Engram), aplicando una cuantización por rangos y por capa (rank-tiered) con medias de 2,44 bpw y 3,00 bpw ponderado por tráfico de decodificación. La tabla Engram/PLE de 118,02 GiB se mantiene íntegramente en BF16 y se sirve desde NVMe mediante `O_DIRECT` e `io_uring`.

Es relevante porque demuestra que un MoE de gran escala puede ejecutarse con aproximadamente el 77,3 % de los expertos enrutados residentes simultáneamente en 48 GiB de VRAM, logrando mejoras medibles de velocidad frente a cuantizaciones de mayor precisión del mismo modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (41 capas MoE, 512 expertos por capa, 16 activos) con torre de visión y drafter DFly2.1 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens (configuración de prueba del runtime) |
| Tipos de cuantización | Rank-tiered u4/u3/u2 por experto (IQ2R-T3-V4, 2,44 bpw medio / 3,00 bpw ponderado); tronco y expertos compartidos en i8 g128 fwht128; Engram en BF16; drafter DFly2.1 en i8 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" definida por Tencent en el archivo LICENSE) |
| Formato de pesos | Contenedor Radiance `.rad` de 172,41 GiB (172,39 GiB de pesos); receta `.recipe` con 14.043 reglas por capa |

## Arquitectura y entrenamiento

El modelo base es un MoE con 41 capas, cada una con 512 expertos enrutados y 16 activos, complementado por una torre de visión y un drafter de decodificación especulativa DFly2.1. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento, únicamente las relativas a la cuantización del checkpoint.

La cuantización se construye con un perfil de enrutamiento de 230.383 tokens y 3,68 millones de selecciones por capa, ponderando un 0,45 decodificación, un 0,30 mixto y un 0,25 prefill. Los expertos se ordenan por popularidad en cada capa y se asignan tres niveles: los más calientes en u4/u4, los intermedios en u3/u3 y la cola fría en u2/u2, con parámetros de trellis quantisation (tcq) escalonados (tcq=16 con ganancia 1,12; tcq=16 con ganancia 1,08; tcq=15 con ganancia 1,04). Las capas tempranas y tardías (blk.1 a blk.4 y blk.30 a blk.39) reciben rangos u4 más amplios (hasta el rango 64) que las capas estándar (hasta el rango 48). Se aplica GPTQ con `fwht128` como transformada, y se mantienen intactos en BF16 la tabla Engram/PLE (118,02 GiB), `blk.0.*`, `attn_kv_a/b`, `index_*`, `output.weight` y la torre de visión.

## Capacidades

- Generación de texto y procesamiento multimodal imagen-texto, según el pipeline declarado (`image-text-to-text`).
- Razonamiento y tareas de codificación, con evaluaciones registradas sobre los dominios `code_cpp`, `code_py`, `code_hip`, `docs` y `long_doc`.
- Contexto extenso de hasta 1M tokens en la configuración de pruebas publicada.
- Decodificación especulativa integrada mediante el drafter DFly2.1 en i8, con correcciones de logits en BF16.
- Ejecución con caché KV en i8 y expertos parcialmente residentes en host por overflow de VRAM.
- No se documenta soporte explícito de tool calling, function calling, agentes, audio ni otros idiomas aparte de los soportados por el modelo base (no disponibles).

## Casos de uso

- Inferencia local de un MoE multimodal en dos GPUs de 24 GB: el diseño mantiene un 77,3 % de los expertos en VRAM y deriva el resto a host, permitiendo ejecutar el modelo completo en un equipo de gama prosumer con 48 GiB de VRAM.
- Evaluación rápida de prompts de código con contexto largo: con 1M tokens de ventana y 80,3 tok/s en un solo stream, sirve para revisar ficheros extensos o repositorios en una única pasada.
- Procesamiento por lotes de documentos largos (`long_doc`): la cuantización conserva una KLD media de 0,0965 en ese dominio frente al baseline IQ4R-V4, y la caché KV en i8 permite mantener prefijos extensos en memoria.
- Servicio concurrente ligero: el benchmark a concurrencia 2 arroja 126–129 tok/s agregados, adecuado para un pequeño número de sesiones simultáneas en un entorno de desarrollo o interno.
- Edición de ficheros asistida (`file_edit`): con 81,3 tok/s y 319 ms de TTFT en ese escenario, el modelo puede integrarse en herramientas de edición de código o asistentes de línea de comandos.
- Pipeline de razonamiento interactivo (`reasoning`): 84,3 tok/s y 239 ms de TTFT lo hacen viable para tareas de cadena de pensamiento donde se requiere baja latencia entre pasos.
- Flujos imagen-pregunta sobre hardware modesto: la torre de visión se mantiene en BF16 sin cuantizar, ofreciendo calidad completa en la rama visual a cambio de mayor uso de espacio.
- Prototipado de investigación sobre cuantización rank-tiered: el repo expone receta, gramáticas de calibración y métricas de verificación, lo que permite reproducir y ajustar asignaciones u4/u3/u2 por capa.

## Benchmarks y rendimiento

KLD frente al baseline `IQ4R-V4` (21.958 posiciones, 12 documentos multidominio, top-512, dentro de Radiance con indicadores limpios idénticos: `tp: 2`, `tp-wire: exact`, `kv-cache-dtype: i8`, `RADIANCE_HY4_ENGRAM_EPS=f32`):

| Cuantización | `.rad` total | No-Engram | KLD medio | KLD mediano | Top-1 agreement | PPL (ratio vs IQ4R-V4) |
|---|---:|---:|---:|---:|---:|---:|
| `IQ4R-V4` (ref) | 212,1 GiB | 94,1 GiB | 0,0000 | 0,0000 | 100,00 % | 7,200 (1,000×) |
| `IQ3R-S-V4` | 188,5 GiB | 70,3 GiB | 0,0738 | 0,0104 | 91,80 % | 7,152 (0,993×) |
| **`IQ2R-T3-V4`** | **172,4 GiB** | **54,4 GiB** | **0,1633** | **0,0283** | **86,84 %** | **7,683 (1,067×)** |

Desglose por dominio de `IQ2R-T3-V4`:

| Dominio | Posiciones | KLD medio | KLD mediano | Top-1 agreement | Ratio PPL |
|---|---:|---:|---:|---:|---:|
| Todos (12 docs) | 21.958 | 0,1633 | 0,0283 | 86,84 % | 1,067× |
| `code_cpp` | 5.036 | 0,1524 | 0,0003 | 92,53 % | 1,150× |
| `code_py` | 1.419 | 0,0816 | 0,0061 | 89,78 % | 1,035× |
| `code_hip` | 2.809 | 0,1363 | 0,0638 | 84,09 % | 1,016× |
| `docs` | 6.837 | 0,1935 | 0,0643 | 83,05 % | 1,074× |
| `long_doc` | 5.004 | 0,0965 | — | — | — |

Velocidad en 2 × RX 7900 XTX (48 GiB VRAM, PCIe 3.0 x16, EPYC 7302 16C/32T, 8 canales DDR4, contexto de 1M, 2 ejecuciones de diagnóstico, DFly2.1 ns=2, expert-pin-top 0,18, kv-resident 49152, cola CPU con `SHARE=75 THREADS=8`):

| Prueba | `IQ4R-V4` (94,1 GiB) | `IQ3R-S-V4` (70,3 GiB) | **`IQ2R-T3-V4` (54,4 GiB)** | Ganancia vs IQ3R-S-V4 |
|---|---:|---:|---:|---:|
| RAM spill (`experts-from-host`) | ~31 GiB/rank | 19,25 GiB/rank | **11,06 GiB/rank** (77,3 % en VRAM) | -42,5 % |
| Concurrencia 1 (un stream) | ~45 tok/s | 65,5 tok/s (65,5–74,9) | **80,3 tok/s** (80,3–80,6) | +22,6 % |
| Concurrencia 2 (agregado) | 55,3–58,7 tok/s | 95,6–101 tok/s | **126–129 tok/s** (62,8–64,6/stream) | +31,8 % |
| `reasoning` (un stream) | 44,8 tok/s | 75,6 tok/s (544 ms TTFT) | **84,3 tok/s** (80,5–86,2; 239 ms TTFT) | +11,5 % TG; 2,3× TTFT |
| `file_edit` (un stream) | ~45 tok/s | 69,1 tok/s (777 ms TTFT) | **81,3 tok/s** (79,1–83,4; 319 ms TTFT) | +17,7 % TG; 2,4× TTFT |

Verificación de corrección: `--autodiagnose` con 4/4 PASS (`greedy_determinism` 16/16 idéntico, `op_repeat` 512/512, `op_oracle` 128/128 sin discrepancias frente a `libref`, `prefix_cache_consistency` PASS). `RADIANCE_CPU_TAIL_CHECK=1`: 12.267 filas de cola verificadas frente a GPU con error L2 relativo de 8,67e-3/8,75e-3 y máximo absoluto de 1,56e-2, sin timeouts de merge. La medición `prose` está truncada en la información disponible.

## Requisitos de hardware

- VRAM: 48 GiB es el objetivo declarado (dos GPUs de 24 GiB); con el contenedor de 172,41 GiB la tabla Engram en BF16 de 118,02 GiB se sirve desde NVMe, y 11,06 GiB/rank de expertos rebosan al host.
- GPU recomendadas según los datos disponibles: 2 × RX 7900 XTX (configuración medida). No se han publicado pruebas en A100, H100 ni RTX 4090.
- En GPU de consumo: encaja en dos GPUs de 24 GB; en una sola GPU de 24 GB no hay datos publicados sobre ejecución, ya que el diseño apunta a 48 GiB.
- Despliegues: el formato `.rad` requiere el runtime Radiance (codeberg.org/StillDeadcode/radiance). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 80,3 tok/s en un stream, 126–129 tok/s agregados a concurrencia 2, TTFT de 239 ms en `reasoning` y de 319 ms en `file_edit`.
- Almacenamiento: contenedor de 172,41 GiB, más el dataset de calibración y las dependencias; se recomienda NVMe para la tabla Engram servida con `O_DIRECT` e `io_uring`.
- Memoria de sistema: EPYC 7302 con 8 canales DDR4; la cola CPU está pensada para aprovechar el ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Tamaño contenedor | No-Engram | KLD medio | Top-1 agreement | Rendimiento (1 stream) | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|
| `IQ4R-V4` (`gostar77`) | 212,1 GiB | 94,1 GiB | 0,0000 | 100,00 % | ~45 tok/s | Hugging Face |
| `IQ3R-S-V4` (`rufinonewton`) | 188,5 GiB | 70,3 GiB | 0,0738 | 91,80 % | 65,5 tok/s | Hugging Face |
| **`IQ2R-T3-V4` (este repo)** | **172,4 GiB** | **54,4 GiB** | **0,1633** | **86,84 %** | **80,3 tok/s** | **Hugging Face** |

Todas las comparativas pertenecen al mismo modelo base (`tencent/Hy4.1-flash`) con distinto nivel de cuantización y todas usan la licencia `tencent-hy-license`. No se dispone de comparativas frente a checkpoints de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Pérdida de fidelidad notable frente al baseline IQ4R-V4: KLD medio de 0,1633, ratio de perplejidad de 1,067× y solo 86,84 % de acuerdo top-1.
- El dominio `docs` es el más afectado (KLD medio 0,1935, acuerdo 83,05 %) y `code_cpp` muestra la mayor degradación en perplejidad (1,150×).
- El formato `.rad` solo funciona en Radiance; es incompatible con los principales runners estándar (vLLM, llama.cpp, Ollama, TGI) salvo conversión no documentada.
- Requiere al menos dos GPUs de 24 GiB y almacenamiento NVMe rápido para servir la tabla Engram; en equipos de una sola GPU o con HDD la viabilidad es dudosa.
- La licencia `tencent-hy-license` es de tipo "other" y no se adjuntan en el repo los términos completos; es obligatorio consultar el archivo LICENSE del proyecto base antes de uso comercial.
- No se dispone de información sobre idiomas soportados ni sobre sesgos del modelo base.
- Riesgo de alucinación inherente a las cuantizaciones de muy baja precisión por experto y a la degradación de top-1 agreement.
- La cuantización se calibró con un perfil de enrutamiento concreto (230.383 tokens, reparto 0,45/0,30/0,25); el comportamiento en cargas muy distintas a esa mezcla no está evaluado.
- La sección de benchmarks del autor está truncada en la prueba `prose`; no hay datos completos de esa categoría.
- El repositorio no registra descargas ni likes en el momento de la ficha, lo que indica un estado experimental sin validación externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/rufinonewton/hy4.1-flash-iq2r-t3-v4-bf16ple-radiance
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Cuantización hermana IQ3R-S-V4: https://huggingface.co/rufinonewton/hy4.1-flash-iq3r-s-v4-bf16ple-radiance
- Baseline IQ4R-V4: https://huggingface.co/gostar77/hy4.1-flash-iq4r-v4-bf16ple-radiance
- Dataset de calibración: https://huggingface.co/datasets/gostar77/hy4.1-flash-iq4r-v4-calibration
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
