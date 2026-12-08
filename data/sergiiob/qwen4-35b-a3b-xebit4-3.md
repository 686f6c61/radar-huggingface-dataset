# SergiioB/Qwen4-35B-A3B-XeBit4.3

## Resumen

Qwen4-35B-A3B-XeBit4.3 es una cuantizacion del checkpoint Qwen4-35B-A3B (modelo MoE multimodal de Qwen) realizada por el desarrollador independiente SergiioB para su propio runtime de inferencia, xe-serve v0.5.0, orientado especificamente a GPUs Intel Arc Xe2 (Battlemage: B50, B60, B65, B70, B580). El objetivo no es servir en CUDA, sino ofrecer un checkpoint "nativo" que explote las unidades INT8 VNNI y el ancho de banda de las Arc de consumo y profesional para ejecutar un modelo de mezcla de expertos con vision a velocidades interactivas.

El modelo base es un MoE de 35.0376B parametros de decoder con aproximadamente 3B activos por token (denominacion A3B), de ahi su pipeline image-text-to-text y su capacidad multimodal. La cuantizacion emplea una receta mixta: W8A16 INT8 para densos y expertos compartidos, XeBit3 para el `gate_up` enrutado y XeBit4 para el `down_proj` enrutado, con Hyper-Connections y `lm_head` en W8A16 por fila. El resultado son 4.29 bits efectivos por peso, 17.5 GiB de shards en disco y 16.24 GiB de pesos en VRAM.

Es relevante porque demuestra que un MoE de 35B con contexto de hasta 448K en una sola Arc B65/B70, o 1M en dos GPUs, cabe en hardware que no es NVIDIA, y publica metricas de fidelidad frente a la referencia BF16 (KL medio de 0.11106 en WikiText-2 y 0.18396 en codigo). La licencia Apache 2.0 del base se mantiene, aunque el runtime y el ecosistema de addons son propios del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con vision; cuantizacion XeBit4.3 para xe-serve |
| Parametros totales | 35.0376B en decoder (excluye tabla PLE host/NVMe); safetensors del repo: 6.911.239.331 |
| Parametros activos | ~3B por token (denominacion A3B; no se detalla el reparto exacto) |
| Longitud de contexto | 448K verificado en 1x B65/B70; 1M en 2x B65/B70; 224K en 1x B60 (256K con `--no-mtp`); 128K en 2x B580 |
| Tipos de cuantizacion | XeBit4.3 (4.29 bpw efectivos): W8A16 INT8 denso + experto compartido, XeBit3 `gate_up`, XeBit4 `down_proj`, W8A16 VNNI Hyper-Connections y `lm_head` por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards del decoder + `qwen4_vision.safetensors` de 851.8 MiB + `tensor_sha256_manifest.json`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del Qwen4-35B-A3B original; no se ha reentrenado ni afinado. La arquitectura subyacente es un transformer de mezcla de expertos con vision (pipeline image-text-to-text) y un mecanismo de "PLE" (tabla de n-gramas en INT8 por fila, `ngram_int8_row128.bin`) que se descarga aparte y se comparte entre las cuatro variantes de la escalera XeBit. El decoder se sirve con pesos cuantizados en un esquema por capas: las partes densas y el experto compartido en W8A16, y los expertos enrutados en XeBit3/XeBit4 segun el tensor, con Hyper-Connections y `lm_head` en W8A16 para preservar fidelidad.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable esta en el runtime: decodificacion especulativa DFlash-2 con drafter externo (K=7), grafo de replay precargado (32 grafos en ~37 ms), carga en frio de ~6.86 s con `mmap-fast`, soporte opcional de Looped Adapter (`--loop --loop-depth 2|3`) y verificacion fail-closed mediante manifiesto SHA-256 por tensor. La cuantizacion se valida con `--eval-seq-logits` frente a referencia BF16 sin cuantizar.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con pipeline declarado image-text-to-text.
- Entrada multimodal de imagen cuando se activa `--vision` (modulo de vision empaquetado de 851.8 MiB, +1.0 GiB de VRAM).
- Capacidad de codigo: la evaluacion publicada incluye un dominio de codigo con KL 0.18396 y Top-1 90.82% frente a BF16.
- Contexto largo: hasta 448K en una sola Arc B65/B70 y 1M en dos, lo que habilita resumenes de repositorios y documentos extensos.
- Decodificacion especulativa DFlash-K7 para acelerar la generacion (hasta 224.67 tok/s a 0K en B70).
- Soporte de Looped Adapter experimental para profundidad de razonamiento iterativa.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Idiomas: no disponible; la model card no enumera coberturas linguisticas.

## Casos de uso

- Inferencia local en estaciones Intel Arc: desplegar un MoE de 35B con vision en una unica Arc Pro B70 (32 GB) o B65, sin depender de CUDA, usando `xe-serve serve` con `--max-seq 229376`.
- Analisis de documentos largos y repositorios: con 448K de contexto en una GPU se pueden procesar contratos, informes o arboles de codigo completos en una sola pasada sin trocear.
- Asistente de codigo en el escritorio: el checkpoint mantiene Top-1 del 90.82% frente a BF16 en el dominio de codigo y ofrece 115.59 tok/s en serial a 0K, suficiente para autocompletado y explicacion de codigo en local.
- Procesamiento multimodal de capturas y diagramas: activando `--vision` el modelo acepta imagen y texto, util para extraer informacion de diagramas de arquitectura, tablas escaneadas o capturas de interfaz.
- Servicio de chat multi-turno con contexto largo: 1M de tokens en 2x B65/B70 permite conversaciones con historial extenso o memoria de proyecto sin truncar.
- Evaluacion y prototipado de cuantizaciones: la escalera de cuatro niveles (4.29 / 4.91 / 6.11 / 8.56 bpw) con metricas KL y Top-1 permite medir el compromiso calidad-VRAM en el mismo hardware.
- Aceleracion de pipelines de generacion con DFlash: en cargas de decodificacion sostenida (189.72 tok/s a 8K con DFlash-K7) para resumenes por lotes o generacion de documentacion.
- Investigacion sobre adaptadores iterativos: el soporte `--loop` con Looped-Qwen4-35B-A3B permite experimentar con profundidad de computo recurrente a coste de VRAM conocido (+2.27 GiB a 128K con T=3).

## Benchmarks y rendimiento

Calidad de runtime frente a referencia BF16 sin cuantizar (`xe-serve v0.5.0 --eval-seq-logits`, n=2.048 tokens por dominio, 4 ventanas de 512):

| Dominio | Mean KL | Top-1 | Top-5 | Top-10 |
|---|---:|---:|---:|---:|
| WikiText-2 | 0.11106 | 85.99% | 98.93% | 99.56% |
| Codigo | 0.18396 | 90.82% | 98.73% | 99.37% |

Velocidad medida en 1x Arc Pro B70 (`bmg_g31`, 32 GB, 230 W; `--max-seq 12288`, `chunk=2048`, `--no-vision`, `--no-prefix-cache`, mediana de n=3):

| Metrica | 0K | 8K |
|---|---:|---:|
| Prefill | 7.392,0 tok/s (0,18% spread) | 6.175,7 tok/s (0,16% spread) |
| Generacion serial | 115,59 tok/s | 104,11 tok/s |
| Generacion DFlash-K7 | 224,67 tok/s | 189,72 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son de fidelidad de cuantizacion y throughput, no de calidad absoluta de tarea.

## Requisitos de hardware

- VRAM de pesos: 16.24 GiB en GPU (16.98 GiB totales con contexto de 12K y `--no-vision`); shards en disco de 17.5 GiB mas vision de 851.8 MiB.
- GPU objetivo: Intel Arc Xe2 Battlemage (B50, B60, B65, B70, B580). Una sola B60 (24 GB) alcanza 224K de contexto (256K con `--no-mtp`); una B65/B70 alcanza 448K; 2x B580 llega a 128K; 2x B50 a 320K; 2x B65/B70 a 1M.
- Cabe en GPU de consumo Intel Arc; no esta pensado para CUDA ni para GPUs NVIDIA en este formato.
- Despliegue: exclusivamente mediante xe-serve v0.5.0 o superior (servidor compatible con API en `--port 8000`); requiere compilar los 19 packs de kernels AOT (`bash kernels/build_all.sh` o `./install.sh --install-bin`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: tabla PLE compartida `ngram_int8_row128.bin` (variante reducida de 9.54 GiB `ngram_lm4_row128.bin` para hosts con poca RAM o NVMe pequeno).
- Latencia y throughput: carga en frio de ~6.86 s con `mmap-fast` y 32 grafos de replay en ~37 ms; prefill de 6.175-7.392 tok/s y generacion de 104-224 tok/s segun modo y contexto en B70.
- Vision: +1.0 GiB de VRAM y ~44K menos de KV en 1 GPU; sin penalizacion a 1M en 2x B65/B70.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL WT2) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| XeBit4.3 (este) | 35B MoE, 4.29 bpw | 448K (1 GPU B65/B70) | 0.11106 | Apache 2.0 | HF, runtime xe-serve |
| XeBit4.9 | 35B MoE, 4.91 bpw | 384K (1 GPU B65/B70) | 0.06581 | Apache 2.0 | HF, runtime xe-serve |
| XeBit6.1 | 35B MoE, 6.11 bpw | 192K (1 GPU B65/B70) | 0.05206 | Apache 2.0 | HF, runtime xe-serve |
| XeBit8.6 | 35B MoE, 8.56 bpw | no disponible | 0.03194 | Apache 2.0 | HF, runtime xe-serve (TP=2) |

Las alternativas de la misma categoria fuera del ecosistema xe-serve (otras cuantizaciones del Qwen4-35B-A3B para CUDA o CPU) no estan documentadas en la informacion disponible; no se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Dependencia total de xe-serve v0.5.0+: el checkpoint no es cargable en vLLM, llama.cpp, Ollama ni TGI, y requiere recompilar los kernels AOT al actualizar desde v0.4.x.
- Solo hardware Intel Arc Xe2 Battlemage; no hay soporte declarado para otras GPUs.
- La cuantizacion introduce degradacion medible: KL de 0.11106 en WikiText-2 y Top-1 del 85.99%, inferior al modelo BF16; para tareas sensibles a exactitud conviene subir a XeBit4.9 o superior.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar calidad fuera del ingles y chino habituales en la familia Qwen.
- La tabla PLE se descarga aparte y consume RAM/NVMe adicional; la variante completa no cabe en hosts con pocos recursos.
- El drafter DFlash-2 es de un repositorio de terceros (RadixArk) sin archivo de licencia y no se empaqueta; se instala con SHA-256 fijado y su uso comercial queda sin garantias claras.
- El Looped Adapter es experimental (MIT, `--loop-depth 2|3`) y anade VRAM proporcional al contexto.
- Vision desactivada por defecto; con `--vision` se pierden ~44K de contexto KV en 1 GPU.
- Licencia Apache 2.0 del base, pero el runtime xe-serve y sus addons tienen condiciones propias que deben revisarse antes de un despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion xe-serve Qwen4-35B-A3B: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-intel-arc-battlemage-6b13db5dbb20ee56eb44363f
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- Guia de actualizacion v0.5.0: https://github.com/SergiioB/xe-serve/blob/main/docs/AGENT-UPGRADE-v0.5.0.md
- Niveles de cuantizacion: https://github.com/SergiioB/xe-serve/blob/main/docs/QUANTIZATION-TIERS.md
- Benchmarks: https://github.com/SergiioB/xe-serve/blob/main/docs/BENCHMARKS.md
- Looped-Qwen4-35B-A3B: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
