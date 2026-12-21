# xero0000/NemoChonk-Nano-95B-A7B-Preview-ESE-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ESE-GGUF es una cuantización mixta asimétrica en formato GGUF del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario xero0000. El modelo base es un transformer disperso (MoE) de Mistral con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones de parámetros activos por token (A7B), más una capa MTP nativa de 3 tokens reciclados (`blk.40.*`) para decodificación especulativa.

La aportación técnica de esta ficha es una receta de cuantización consciente de la no linealidad ReLU² de los expertos enrutados: mantiene intactos en Q8_0/F32 los tensores densos, GDP, MQA, shared expert, router, normas, embeddings y salida; conserva `ffn_up_exps` en MXFP4 nativo; y cuantiza únicamente `ffn_down_exps` a IQ3_K con subescalas no lineales cada 16 canales, calibrado con una imatrix de 64 chunks y cobertura del 100 % de los 704 expertos. El resultado son dos ficheros GGUF (47,13 GiB recomendado y 41,19 GiB compacto) que caben en un único fichero sin dividir y están pensados para el motor Expert Streaming Engine (ESE) v2.5.0+, que permite inferencia con streaming de expertos desde RAM/NVMe en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (GDP `r=2`, NoPE MQA, MoE con ReLU²-softcap) más capa MTP nativa de 3 tokens |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7.000 millones (A7B, según nomenclatura del modelo base) |
| Longitud de contexto | 131.072 tokens (128K) con FlashKV y streaming híbrido CPU; 65.536 en modo MTP con offload completo |
| Tipos de cuantizacion | Q8_0 / F32 (densos, GDP, MQA, shared, router, normas, embeddings, salida), MXFP4 (ffn_up_exps), IQ3_K con subescalas por 16 canales (ffn_down_exps); variante compacta con IQ3_K en up y down |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | GGUF (fichero único sin dividir); plantilla de chat `nemochonk.jinja` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con atención NoPE MQA, capas GDP con `r=2` y expertos enrutados que aplican una activación ReLU al cuadrado con softcap, `relu(16 * tanh(x / 16))²`, en lugar de SwiGLU. Incluye además una capa MTP nativa de 3 tokens reciclados (`blk.40.*`) con NoPE MQA, shared expert y 512 expertos enrutados en MXFP4, destinada a decodificación especulativa.

La cuantización de esta ficha explota una propiedad numérica de esa activación: el error de cuantización en `ffn_up_exps` se eleva al cuadrado y concentra aproximadamente el 73 % de la degradación de perplejidad, mientras que `ffn_down_exps` es lineal y aporta el 27 % restante. Por eso se deja `ffn_up_exps` en MXFP4 nativo y solo se cuantiza `ffn_down_exps` a IQ3_K con subescalas no lineales cada 16 canales, usando una imatrix de 64 chunks con 704/704 entradas (cobertura del 100 % de los 512 expertos enrutados por capa MoE). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de hasta 131.072 tokens en modo streaming y 65.536 en modo MTP con offload completo.
- Razonamiento y generación de código: el modelo base es un MoE de propósito general de Mistral; no se han publicado evaluaciones específicas en la información disponible.
- Decodificación especulativa nativa mediante la capa MTP de 3 tokens (`--spec-type mtp:n_max=3`), con aceleración declarada de 2,2 a 2,7 veces cuando los expertos caben en VRAM.
- Streaming de expertos desde RAM/NVMe con ESE v2.5.0+, lo que permite ejecutar un modelo de 95B en GPUs de consumo de 8 a 10 GB.
- Soporte de plantilla de chat oficial de Mistral 5 (`nemochonk.jinja`) para `--jinja --chat-template-file`.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia local de un MoE de 95B en un equipo de consumo: con ESE v2.5.0+ y streaming híbrido CPU (`ESE_EXPERT_HYBRID_CPU=1`, `--n-cpu-moe 41`, `--defer-experts`, `--expert-l2-ram-mib 28000`) el modelo se ejecuta en configuraciones con GPUs de 8 a 10 GB y 46 GiB de RAM, algo inviable con un GGUF convencional de 47 GiB.
- Servidor de chat con contexto largo: la combinación de FlashKV y streaming híbrido permite `--ctx-size 131072` con `--parallel 1`, adecuado para asistentes que deben mantener conversaciones muy largas o procesar documentos extensos.
- Aceleración de generación en GPUs con VRAM suficiente: cuando los expertos caben en VRAM, `--spec-type mtp:n_max=3` aprovecha la capa MTP para obtener entre 2,2 y 2,7 veces de speedup especulativo, útil en servicios de generación interactiva con baja latencia percibida.
- Requantización comunitaria: el repositorio incluye `nemochonk_95b.imatrix.dat` (271 MiB, 64 chunks, 704/704 entradas), lo que permite reproducir o ajustar recetas de cuantización con cobertura completa de expertos.
- Despliegue con presupuesto de memoria ajustado: la variante `Q8_IQ3K` de 41,19 GiB reduce el espacio en disco y aumenta el throughput (`31,04 tok/s` en `tg256` frente a `26,26 tok/s`), a cambio de un aumento de perplejidad de `+0,277` (+4,49 %) y una coincidencia top-1 del 91,49 %.
- Evaluación de técnicas de cuantización consciente de la arquitectura: la matriz de calidad y velocidad publicada (PPL, KLD, top-1 y tok/s para cinco recetas) sirve como referencia reproducible para estudiar el impacto de cuantizar `ffn_up_exps` frente a `ffn_down_exps` en MoE con ReLU².

## Benchmarks y rendimiento

Los datos publicados corresponden a WikiText-2 (24 chunks) con KLD frente a la referencia canónica `Q8_0 + MXFP4`, y a un equipo de streaming con tres GPUs de consumo (Ryzen 9 5950X, 46 GiB de RAM, RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB) con ESE v2.5.0:

| Fichero / receta | Tamano | WikiText-2 PPL | ΔPPL | KLD media | Top-1 igual | `tg256` (ESE v2.5.0) | Estado |
|---|---:|---:|---:|---:|---:|---:|---|
| Canonico `Q8_0 + MXFP4` (referencia) | 49,70 GiB | 6,175 | base | 0,0000 | 100,0 % | 17,20 tok/s | Referencia |
| `NemoChonk-Nano-95B-A7B-ESE-Q8_MXFP4Up_IQ3KDown-MTP.gguf` | 47,13 GiB | 6,230 | +0,055 (+0,90 %) | 0,0106 | 95,65 % | 26,26 tok/s (~32-34 en caliente) | Recomendado |
| `Q8_0 + MXFP4 (down) + IQ3_K (up)` (estilo SwiGLU, invertido) | 45,43 GiB | 6,378 | +0,203 (+3,29 %) | 0,0356 | 92,68 % | no disponible | Descartado |
| `NemoChonk-Nano-95B-A7B-ESE-Q8_IQ3K.gguf` (compacto) | 41,19 GiB | 6,452 | +0,277 (+4,49 %) | 0,0454 | 91,49 % | 31,04 tok/s (~38-40 en caliente) | Compacto / rapido |
| `Q8_0 + MXFP4 (up) + IQ3_S (down)` (escalas lineales 4-bit) | 45,43 GiB | 6,789 | +0,614 (+9,94 %) | 0,1005 | 86,54 % | no disponible | Descartado |
| `Q8_0 + IQ3_KT` | 38,15 GiB | 7,042 | +0,867 (+14,0 %) | 0,1427 | 84,49 % | no disponible | Descartado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero recomendado ocupa 47,13 GiB en disco (45,43 GiB de tronco más 1,70 GiB de la capa MTP `blk.40.*`). Con streaming de expertos y `--n-cpu-moe 41` se ejecuta en GPUs de 8 a 10 GB; con offload completo y decodificación especulativa MTP se recomienda VRAM suficiente para alojar los expertos (no se especifica cifra exacta).
- GPUs recomendadas: el autor valida el despliegue en un equipo de consumo con RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB; no se publican resultados en A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, mediante streaming de expertos con ESE v2.5.0+ y RAM del sistema (46 GiB en la configuración de referencia, con `--expert-l2-ram-mib 28000`).
- Opciones de despliegue: ESE v2.5.0+ es requisito obligatorio (`llama-server` con soporte para `nemochonk` híbrido GDP `r=2`, NoPE MQA, MoE ReLU²-softcap, pre-tokenizador nativo `tekken-num3`, cuantización `IQ3_K` con subescalas por 16 y rollback MTP `per-step` consciente de Householder). No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp estándar.
- Latencia y throughput: `tg256` de 26,26 tok/s (32-34 en caliente) para el fichero recomendado y 31,04 tok/s (38-40 en caliente) para el compacto, medidos en el equipo de tres GPUs descrito. Con MTP y `n_max=3` se declara un speedup especulativo de 2,2 a 2,7 veces cuando los expertos caben en VRAM; con streaming en 24-25 GiB se recomienda `n_max=1` para evitar presión de evicción de L1.
- Parámetros de muestreo recomendados por Mistral: `--temp 1.0 --top-p 1.0 --top-k 0 --min-p 0.005 --repeat-penalty 1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-ESE-GGUF (esta ficha) | 95,19B totales / ~7B activos | 131.072 (streaming) / 65.536 (MTP) | PPL 6,230 en WikiText-2 (24 chunks), KLD 0,0106, top-1 95,65 %; 26,26 tok/s en rig de 3 GPUs de consumo | Mistral 5 Ecosystem Open-Weight License | Hugging Face, GGUF en fichero único |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (modelo base) | 95,19B totales / ~7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Referencia canónica `Q8_0 + MXFP4` del mismo modelo | 95,19B totales / ~7B activos | no disponible | PPL 6,175, KLD 0,0000, 17,20 tok/s en el mismo rig | Mistral 5 Ecosystem Open-Weight License | Receta de cuantización en el mismo repositorio |
| Variante compacta `Q8_IQ3K` del mismo modelo | 95,19B totales / ~7B activos | no disponible | PPL 6,452, KLD 0,0454, 31,04 tok/s | Mistral 5 Ecosystem Open-Weight License | Incluida en el mismo repositorio |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE de ~95B con ~7B activos) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del motor: el fichero requiere ESE v2.5.0+ con soporte para `nemochonk` híbrido GDP `r=2`, NoPE MQA, MoE ReLU²-softcap, pre-tokenizador `tekken-num3`, cuantización `IQ3_K` con subescalas por 16 y rollback MTP `per-step`. No se garantiza su funcionamiento en llama.cpp estándar, Ollama, vLLM ni TGI.
- Pérdida de calidad medible: el fichero recomendado presenta un aumento de perplejidad de +0,90 % y una coincidencia top-1 del 95,65 % frente a la referencia; la variante compacta sube a +4,49 % y 91,49 %. En tareas sensibles a la precisión numérica conviene validar antes de desplegar.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación para el modelo base ni para esta cuantización.
- Idiomas: la información disponible no detalla los idiomas soportados; no se puede asumir cobertura multilingüe más allá de lo que declare el modelo base.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con condiciones específicas de uso comercial que deben revisarse en `LICENSE.md` antes de un despliegue en producción.
- Sesgos: no hay información publicada sobre sesgos del modelo base ni sobre cómo la cuantización IQ3_K de `ffn_down_exps` puede afectar a la coherencia en dominios especializados.
- Rendimiento dependiente del hardware: las cifras de throughput (26,26 y 31,04 tok/s) se midieron en un rig concreto de tres GPUs de consumo y PCIe mixto; en configuraciones con menos VRAM o peor ancho de banda el streaming de expertos puede degradar notablemente la velocidad.
- Contexto: el modo MTP con offload completo se documenta con 65.536 tokens, no con los 131.072 del modo streaming híbrido; la ventana efectiva depende de la configuración de despliegue.
- La capa MTP `blk.40.*` solo se carga si se pasa `--spec-type mtp`; sin esa opción ESE la omite en tiempo de carga, con 0 de sobrecarga adicional de VRAM/RAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xero0000/NemoChonk-Nano-95B-A7B-Preview-ESE-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Expert Streaming Engine (ESE): https://github.com/xero00000/expert-streaming-engine
- Licencia: `LICENSE.md` en el repositorio de Hugging Face (Mistral 5 Ecosystem Open-Weight License)
- Plantilla de chat: `nemochonk.jinja` en el repositorio de Hugging Face
- Imatrix de calibración: `nemochonk_95b.imatrix.dat` (271 MiB) en el repositorio de Hugging Face
