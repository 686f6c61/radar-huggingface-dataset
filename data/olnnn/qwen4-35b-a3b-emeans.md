# olnnn/Qwen4-35B-A3B-EMEANS

## Resumen

`Qwen4-35B-A3B-EMEANS` es un conjunto de cuantizaciones GGUF del modelo base `Qwen/Qwen4-35B-A3B`, publicado por el usuario `olnnn`. El modelo original es un transformer de mezcla de expertos (MoE) con 56,38 mil millones de parametros totales y unos 3 mil millones activos por token, y esta redistribucion conserva los 256 expertos intactos mientras aplica un esquema de cuantizacion propio denominado E-Means.

La particularidad principal es que estos ficheros no funcionan con `llama.cpp` estandar: requieren el motor `roland-engine` (releases `v0.6.4-emeans`), que implementa kernels LUT para los tipos E-Means, cacheo LRU de expertos en GPU y verificacion especulativa optimizada. El paquete incluye ademas `LAD` (Look-Ahead Drafter), un cabezal MTP de 104 MB que sustituye a `blk.40` del modelo base para acelerar la decodificacion especulativa sin alterar las capas `blk.0-39`.

Es relevante porque propone una via para ejecutar un MoE de 56B con 3B activos en GPU de consumo de 12 GB con contextos de hasta 396K tokens mediante escalado automatico entre VRAM y RAM, con tres niveles de fidelidad: `EM-SMP` (22,08 GiB), `EM-Q4` (25,54 GiB) y `EM-Q6` (33,23 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 256 expertos, con cabezal MTP (`blk.40`) y decodificacion especulativa |
| Parametros totales | 56.378.232.736 (56,38B) |
| Parametros activos | ~3B (segun el nombre del modelo y la model card) |
| Longitud de contexto | Hasta 396K tokens con auto-fit y cache KV `q8_0` segun el autor; no se indica la longitud nativa del modelo base |
| Tipos de cuantizacion | E-Means propietarios: `EM-SMP` (Q3/Q4 mixto + Q8 en capas densas), `EM-Q4` (4 bits uniforme), `EM-Q6` (6 bits uniforme); cache KV `q8_0` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico) y safetensors para el drafter LAD (`LAD/Qwen4-35B-A3B-LAD-v5.1.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de mezcla de expertos con 256 expertos y aproximadamente 3B parametros activos sobre un total de 56,38B. Esta publicacion no entrena un modelo nuevo: redistribuye y cuantiza los pesos del base con un esquema E-Means que mantiene todos los expertos y ofrece tres perfiles de precision. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del corpus ni si el modelo base empleo RLHF o DPO; esa informacion no aparece en la model card.

La innovacion tecnica destacable es doble. Por un lado, los tipos E-Means nativos requieren `roland-engine` en lugar de `llama.cpp` estandar, con kernels LUT, cacheo LRU de expertos en GPU y escalado automatico VRAM/RAM. Por otro, `LAD` sustituye el cabezal MTP `blk.40` por un drafter de 104 MB y se aplica con un parche de unos 2 segundos; las capas `blk.0-39` permanecen identicas byte a byte y cada token propuesto se verifica contra los logits exactos del modelo base, por lo que el autor lo describe como matematicamente sin perdida.

## Capacidades

- Generacion de texto conversacional en un solo flujo (la model card indica `conversational`).
- Razonamiento con modo de pensamiento verificable: las metricas de velocidad distinguen entre ejecucion normal y ejecucion con etiquetas think.
- Generacion de codigo: el autor reporta evaluaciones en HumanEval, HumanEval+ y MBPP sobre `EM-SMP`.
- Decodificacion especulativa mediante `LAD` (MTP con ventana de especulacion configurable, ex. `len=3.19`).
- Soporte de contextos largos con auto-fit (hasta 396K con cache KV `q8_0` en 12 GB segun el autor).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Tool calling, capacidad de agentes, multilingue y visión: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en portatiles de gama media: con `EM-SMP` (22,08 GiB) y `LAD`, el autor reporta 69-71 tokens/s en una RX 6700 XT de 12 GB con prefill de 640,8 tokens/s, lo que permite completado de codigo en un IDE local sin nube.
- Atencion al cliente con contexto largo: los 396K tokens de contexto auto-ajustado permiten mantener historiales extensos de conversacion y documentacion de producto en un solo prompt sin troceado agresivo.
- Revision de bases de codigo extensas: la ventana de 396K y el prefill de 572-836 tokens/s permiten analizar modulos completos o repositorios pequenos en una pasada.
- Despliegue en servidor de 24 GB (`NVIDIA L4`): `EM-SMP` cabe al 100 % en VRAM y alcanza 77,46 tokens/s con `LAD`, adecuado para servicios concurrentes de generacion de codigo.
- Experimentacion con decodificacion especulativa: `LAD` funciona sobre otros GGUF de `Qwen4-35B-A3B`, incluido `Unsloth UD-IQ3_S`, que pasa de 20,27 a 30,04 tokens/s en 12 GB, lo que sirve para medir el impacto de MTP en pipelines existentes.
- Generacion con requisitos altos de fidelidad: `EM-Q6` con 0,0525 de KLD medio y 90,80 % de coincidencia Top-1 frente a BF16 es la opcion para tareas donde la cuantizacion agresiva no es aceptable.
- Evaluacion comparativa de cuantizaciones en investigacion: las tablas Tier 1 y Tier 2 con las mismas condiciones (prompt de ~8.750 tokens, 256 tokens generados, cache KV `q8_0`) facilitan reproducir experimentos de precision frente a velocidad.

## Benchmarks y rendimiento

Metricas de calidad frente a BF16 sin compresion (reportadas por el autor):

| Variante | Tamano en disco | Mean KLD | Top-1 match vs BF16 | Notas |
|---|---:|---:|---:|---|
| `EM-SMP` | 22,08 GiB | 0,1770 | 83,05 % | Perfil compacto |
| `EM-Q4` | 25,54 GiB | 0,1476 | 85,60 % | Perfil recomendado |
| `EM-Q6` | 33,23 GiB | 0,0525 | 90,80 % | Perfil de alta fidelidad |

Metricas de calidad de `EM-SMP` (sin degradacion al aplicar `LAD`, segun el autor): WikiText-2 PPL 7,980; HumanEval 95,7 %; HumanEval+ 90,2 %; MBPP 88,1 %.

Rendimiento Tier 1 en AMD RX 6700 XT (12 GB, 384 GB/s, NVMe, prompt de ~8.750 tokens, 256 tokens generados, `q8_0` KV, `-c 16384`):

| Modelo / motor | Tamano | Prefill `pp8k` | Sin MTP | MTP de Qwen estandar | MTP con `LAD` | Aceleracion `LAD` |
|---|---:|---:|---:|---:|---:|---:|
| `EM-SMP` | 22,08 GiB | 640,8 t/s | 53,92 t/s | 58,23 t/s | 69,01 t/s (71,32 con modo think) | +28,0 % (+32,3 %) |
| `EM-Q4` | 25,54 GiB | 572,1 t/s | 47,02 t/s | 48,27 t/s | 67,87 t/s (`len=3.19`) | +44,3 % |
| `EM-Q6` | 33,23 GiB | 429,6-481,2 t/s | 31,72 t/s | 40,98 t/s | 48,65 t/s (82,3 % acc) | +53,4 % |
| Strata Balanced (`Q4-Lite 0.1.75.1`) | 31,81 GiB (2 ficheros) | 240,4 t/s | 32,30 t/s | 27,17 t/s (-15,9 %) | No aplica (no GGUF) | No disponible |
| Unsloth `UD-IQ3_S` (`llama.cpp` estandar) | 28,60 GB (2 shards) | 214,4 t/s | 20,27 t/s | 25,68 t/s | 30,04 t/s (88,5 % acc) | +48,2 % |

En contexto largo, en la misma RX 6700 XT, `LAD v5.1` reporta 56,84 t/s a `32k_code` (`len=2.30`, 80,0/50,0 %) y 51,91 t/s a `32k_prose`.

Rendimiento Tier 2 en NVIDIA L4 (24 GB, 300 GB/s, mismas condiciones):

| Modelo / motor | Tamano | Ocupacion VRAM | Prefill `pp8k` | Sin MTP | MTP-2 de Qwen | MTP-2 con `LAD` | Aceleracion `LAD` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `EM-SMP` | 22,08 GiB | 100 % VRAM | 828,6-836,4 t/s | 45,53 t/s | 62,13 t/s (72,1 % acc) | 77,46 t/s (85,6 % acc) | +70,1 % |
| `EM-Q4` | 25,54 GiB | 87,4 % VRAM | 297,0 t/s | 41,31 t/s | 41,01 t/s (52,2 % acc) | 46,87 t/s (67,3 % acc) | +13,5 % |
| `EM-Q6` | 33,23 GiB | 59,4 % VRAM | 215,7 t/s | 34,60 t/s | 36,26 t/s (55,0 % acc) | 38,58 t/s (61,7 % acc) | +11,5 % |

No se han publicado resultados de benchmarks externos (MMLU, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: `EM-SMP` 22,08 GiB, `EM-Q4` 25,54 GiB, `EM-Q6` 33,23 GiB en disco. El motor escala automaticamente los expertos entre VRAM y RAM, por lo que el peso total no tiene que caber en la GPU.
- GPUs probadas por el autor: AMD RX 6700 XT (12 GB, 384 GB/s), NVIDIA L4 (24 GB, 300 GB/s). Por tamano, `EM-Q4` cabe al 87,4 % en 24 GB y `EM-Q6` al 59,4 %.
- Cabe en GPU de consumo: si, segun el autor, incluso en 12 GB con `EM-SMP`, `EM-Q4` y `EM-Q6` usando auto-fit de contexto y cache KV `q8_0`; en 24 GB, `EM-SMP` queda al 100 % en VRAM.
- Opciones de despliegue: exclusivamente `roland-engine` (`v0.6.4-emeans` o posterior), con binarios precompilados para Windows y Linux (AMD, NVIDIA y CPU). No funciona en `llama.cpp` estandar, vLLM, Ollama ni TGI segun la informacion proporcionada; `LAD` si es compatible con otros GGUF en `llama.cpp` estandar.
- Latencia y throughput estimados: prefill de 640,8 t/s (`EM-SMP`, RX 6700 XT) y 828,6-836,4 t/s (L4); generacion de 69,01 t/s y 77,46 t/s respectivamente con `LAD`. Se requiere almacenamiento NVMe rapido (el autor indica `8k_code` NVMe) para los pesos de 22-33 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `olnnn/Qwen4-35B-A3B-EMEANS` (`EM-SMP`) | 56,38B totales / ~3B activos | Hasta 396K con auto-fit | KLD 0,1770; 83,05 % Top-1; 69,01 t/s en RX 6700 XT y 77,46 t/s en L4 con `LAD` | Apache 2.0 | GGUF propio, motor `roland-engine` obligatorio |
| `Unsloth UD-IQ3_S` de `Qwen4-35B-A3B` | Mismo modelo base | No disponible | 20,27 t/s sin MTP y 30,04 t/s con `LAD` en RX 6700 XT | Apache 2.0 (heredada del base) | GGUF en 2 shards, funciona en `llama.cpp` estandar |
| `Strata Balanced` (`Q4-Lite 0.1.75.1`) | Mismo modelo base | No disponible | 32,30 t/s sin MTP, 27,17 t/s con MTP de Qwen (pierde 15,9 %) en RX 6700 XT; KLD y Top-1 no disponibles | No disponible en la informacion | Formato no GGUF, motor `strata-q4-lite` |
| `Qwen/Qwen4-35B-A3B` (BF16) | 56,38B totales / ~3B activos | No disponible | Referencia de calidad (KLD 0, Top-1 100 %) | Apache 2.0 | Checkpoint original; requisitos de VRAM muy superiores (no indicados) |

## Limitaciones y advertencias

- Dependencia critica del motor: los GGUF E-Means no arrancan en `llama.cpp` estandar; no hay integracion con vLLM, Ollama o TGI. El propio autor advierte que el motor se actualiza con frecuencia y hay que revisar la ultima release.
- Riesgo de obsoletizacion del ecosistema: al tratarse de un formato de cuantizacion propio con kernels especificos, las actualizaciones del modelo base o de `llama.cpp` no garantizan compatibilidad.
- Fidelidad reducida en los perfiles bajos: `EM-SMP` presenta 0,1770 de KLD medio y 83,05 % de coincidencia Top-1 frente a BF16, lo que implica divergencia acumulada en generaciones largas o tareas sensibles a tokens exactos.
- Datos de rendimiento procedentes unicamente del autor, en condiciones muy concretas (prompt de codigo de ~8.750 tokens, 256 tokens generados, cache `q8_0`); no hay evaluacion independiente publicada.
- La aceleracion con `LAD` degrada el porcentaje de aceptacion segun el contexto y el modelo: 52,2 % en `EM-Q4` con el MTP estandar o 80,0/50,0 % a `32k_code` con `LAD`, por lo que el beneficio no es uniforme.
- El repositorio ocupa 175,9 GB frente a los 22-33 GiB de un unico perfil; hay que seleccionar el fichero concreto al descargar.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Sesgos, tasas de alucinacion y comportamiento en tool calling no documentados en la informacion disponible.
- Licencia Apache 2.0 en el modelo base y en la cuantizacion: permite uso comercial, pero conviene verificar la licencia del motor `roland-engine`, no indicada en la informacion.
- El modelo base es un MoE con cacheo de expertos en GPU/RAM: el rendimiento dependera del ancho de banda de la GPU, la RAM y el NVMe, no solo del tamano del fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- `EM-Q4` (25,54 GiB): https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-Q4.gguf
- `EM-Q6` (33,23 GiB): https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-Q6.gguf
- `EM-SMP` (22,08 GiB): https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-SMP.gguf
- Drafter `LAD` (104 MB): https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/LAD/Qwen4-35B-A3B-LAD-v5.1.safetensors
- Script de parcheo `LAD`: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/LAD/patch_lad.py
- Motor `roland-engine` (release `v0.6.4-emeans`): https://github.com/olsn-bit/roland-engine/releases/tag/v0.6.4-emeans
- Ultimas releases de `roland-engine`: https://github.com/olsn-bit/roland-engine/releases/latest
