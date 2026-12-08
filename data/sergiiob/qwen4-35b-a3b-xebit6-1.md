# SergiioB/Qwen4-35B-A3B-XeBit6.1

## Resumen

Qwen4-35B-A3B-XeBit6.1 es una cuantizacion de 6,11 bits por peso del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario SergiioB dentro del ecosistema xe-serve. No se trata de un modelo nuevo, sino de un checkpoint optimizado especificamente para GPUs Intel Arc Xe2 (Battlemage), lo que permite ejecutar un MoE de vision y lenguaje de 35 mil millones de parametros en tarjetas de consumo profesional como la Arc Pro B70 de 32 GB.

El modelo base es una arquitectura MoE multimodal (image-text-to-text) con 35.0376B parametros en el decoder y 851,8 MiB adicionales del codificador de vision. La cuantizacion emplea una receta mixta: INT8 W8A16 para capas densas, shared experts, todas las 40 capas de down_proj enrutadas y el lm_head; y XeBit4 para gate_up enrutadas. El resultado ocupa 24,9 GiB en disco y 23,66 GiB de VRAM de pesos en GPU.

Es relevante ahora porque demuestra que es posible servir un modelo MoE multimodal de 35B con contexto verificado de 192K en una unica GPU Intel Arc de 32 GB, con velocidades de prefill de 7.504 tok/s a 2K y decodificacion de 114 tok/s en modo serial, alcanzando 197 tok/s con decodificacion especulativa DFlash-K7. Esto abre el despliegue local de modelos grandes fuera del ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), base Qwen4-35B-A3B |
| Parametros totales | 35.0376B en decoder (16.872.711.331 en safetensors del repo cuantizado) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | 192K por defecto en 1x B65/B70; 224K maximo verificado; 768K en 2x B60; 1M + Vision en 2x B65/B70 |
| Tipos de cuantizacion | XeBit6.1 (6.11 bpw): W8A16 INT8 densas + XeBit4 en gate_up enrutadas + W8A16 VNNI Hyper-Connections + W8A16 per-row lm_head |
| Idiomas soportados | no disponible (heredados del modelo base Qwen4-35B-A3B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards), manifiesto tensor_sha256_manifest.json, vision en qwen4_vision.safetensors |
| Tamano del repo | 32,8 GB |
| Tamano en disco (decoder) | 24,9 GiB + 851,8 MiB de vision |
| VRAM de pesos en GPU | 23,66 GiB |
| VRAM total a 12K | 24,40 GiB (sin vision) |
| Libreria de inferencia | xe-serve v0.5.0+ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO, ya que la model card del checkpoint cuantizado no los detalla.

La innovacion tecnica de este checkpoint reside en la receta de cuantizacion XeBit6.1, disenada para el backend VNNI de las GPUs Intel Arc Xe2. Emplea INT8 W8A16 en las capas densas, expertos compartidos, todas las 40 capas de down_proj enrutadas y el lm_head (con cuantizacion per-row), mientras que las proyecciones gate_up enrutadas usan XeBit4. Las Hyper-Connections se mantienen en W8A16 sin perdida. El checkpoint incluye un manifiesto SHA-256 fail-closed para verificar la integridad de los tensores y una tabla PLE (host/NVMe) separada que se descarga una sola vez y se comparte entre las cuatro variantes de la escalera (XeBit4.3, 4.9, 6.1 y 8.6). Ademas, soporta decodificacion especulativa DFlash-K7 con un drafter sin perdida de terceros (RadixArk) y un adaptador Looped opcional compatible con sliderforthewin/Looped-Qwen4-35B-A3B.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 192K por defecto en una sola GPU).
- Razonamiento y generacion de codigo, con calidad medida frente a referencia BF16 (Top-1 del 92,38% en dominio Code).
- Comprension de imagenes (image-text-to-text) mediante el codificador de vision incluido, activable con el flag --vision.
- Soporte de decodificacion especulativa DFlash-K7 para acelerar la generacion (hasta 197,83 tok/s a 0K).
- Compatibilidad con adaptador Looped para profundidad recursiva configurable (--loop-depth 2 o 3).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre GPU Intel Arc: el modelo permite autocompletado y generacion de funciones en un unico Arc Pro B70 con 114 tok/s seriales y 197 tok/s con DFlash, suficiente para integracion en editores y pipelines de CI/CD sin depender de la nube.
- Analisis de documentos largos con contexto de 192K: informes, contratos o bases de codigo que caben en una sola ventana, sin necesidad de chunking ni recuperacion externa.
- Procesamiento multimodal de imagenes y texto: con --vision activado se pueden enviar capturas, diagramas o documentos escaneados junto a instrucciones textuales, usando los 851,8 MiB del codificador de vision incluidos.
- Servicio de inferencia en estaciones de trabajo con multiples GPUs Arc: en configuracion 2x B65/B70 se alcanza 1M de contexto con vision, adecuado para resumen de corpus extensos o agentes con memoria de largo plazo.
- Despliegue en clústeres de bajo coste con 2x B60: permite 768K de contexto con hardware de gama media Intel, util para atencion al cliente automatizada con historial extenso.
- Evaluacion e investigacion de cuantizacion: la escalera de cuatro niveles (4.3, 4.9, 6.1, 8.6 bpw) con metricas KL y Top-1/5/10 frente a BF16 permite estudiar el compromiso entre tamano y calidad en hardware Intel.
- Prototipado de agentes multi-paso: la combinacion de contexto largo, vision y decodificacion especulativa facilita iteraciones rapidas en entornos de desarrollo con una sola GPU.

## Benchmarks y rendimiento

Calidad runtime-faithful medida con xe-serve v0.5.0, n=2.048 (4x512 ventanas) frente a referencia BF16 sin cuantizar:

| Dominio | Mean KL | Top-1 | Top-5 | Top-10 |
|---|---:|---:|---:|---:|
| WikiText-2 | 0,05206 | 90,53% | 99,71% | 99,90% |
| Code | 0,10755 | 92,38% | 99,56% | 99,76% |

Velocidad medida en Arc Pro B70 (32 GB, 230 W), n=3 mediana, --max-seq 12288, chunk=2048, --no-vision, --no-prefix-cache:

| Metrica | 0K | 2K | 8K |
|---|---:|---:|---:|
| Prefill (tok/s) | no disponible | 7.504,7 | 6.256,9 |
| Serial (tok/s) | 114,12 | no disponible | 103,20 |
| DFlash-K7 (tok/s) | 197,83 | no disponible | 158,17 |

Carga en frio por CLI: ~6,86 s con mmap-fast PLE y 32 grafos de replay pregrabados en ~37 ms.

## Requisitos de hardware

- VRAM de pesos: 23,66 GiB; VRAM total a 12K: 24,40 GiB sin vision.
- Vision anade +1,0 GiB de VRAM y reduce ~44K de KV en 1 GPU.
- GPU objetivo: Intel Arc Xe2 Battlemage (B50, B60, B65, B70, B570, B580).
- Configuracion minima verificada: 1x Arc B65 o B70 para 192K de contexto (224K maximo).
- 2x B60: 768K de contexto.
- 2x B65/B70: 1M de contexto con vision.
- En B60 de 24 GB y 2x B580 se recomienda --no-mtp para recuperar ~0,72 GiB de VRAM.
- No cabe en GPUs de consumo de 16 GB ni en NVIDIA/AMD con xe-serve; requiere backend Intel Arc.
- Despliegue: exclusivamente mediante xe-serve v0.5.0+ (no compatible con vLLM, llama.cpp, Ollama ni TGI).
- Requiere descargar aparte la tabla PLE (ngram_int8_row128.bin o la variante reducida ngram_lm4_row128.bin de 9,54 GiB).
- Recompilacion obligatoria de 19 packs de kernels AOT al actualizar desde v0.4.x (bash kernels/build_all.sh o ./install.sh --install-bin).
- Throughput: prefill 7.504 tok/s a 2K y 6.256 tok/s a 8K; decodificacion serial 114 tok/s a 0K y 103 tok/s a 8K; con DFlash-K7 197 tok/s a 0K y 158 tok/s a 8K.

## Comparativa con modelos similares

Comparativa dentro de la propia escalera XeBit del mismo modelo base:

| Version | bpw | Disco / VRAM pesos | WT2 Mean KL | Code Mean KL | Contexto verificado |
|---|---:|---:|---:|---:|---|
| XeBit4.3 | 4,29 | 17,5 / 16,24 GiB | 0,11106 | 0,18396 | 1x B60 224K; 1x B65/B70 448K |
| XeBit4.9 | 4,91 | 20,0 / 18,74 GiB | 0,06581 | 0,11622 | 1x B65/B70 384K; 2x B65/B70 1M |
| XeBit6.1 | 6,11 | 24,9 / 23,66 GiB | 0,05206 | 0,10755 | 1x B65/B70 192K; 2x B65/B70 1M + Vision |
| XeBit8.6 | 8,56 | 34,9 / 32,22 GiB | 0,03194 | no disponible | TP=2 |

Frente a alternativas fuera del ecosistema Intel (por ejemplo, cuantizaciones GGUF del mismo Qwen4-35B-A3B para llama.cpp), no se dispone de datos comparativos en la informacion proporcionada, ya que este checkpoint solo funciona con xe-serve.

## Limitaciones y advertencias

- Dependencia total de xe-serve v0.5.0+: no es compatible con vLLM, llama.cpp, Ollama, TGI ni ninguna otra libreria de inferencia.
- Requiere hardware Intel Arc Xe2 (Battlemage); no funciona en NVIDIA, AMD ni en Arc de generacion anterior.
- La tabla PLE se descarga aparte y consume espacio en host o NVMe; la version completa no esta incluida en el repo.
- El drafter DFlash-2 es de terceros (RadixArk) y no tiene fichero de licencia, por lo que no se incluye en el paquete y debe instalarse manualmente.
- El adaptador Looped es experimental y su uso anade VRAM (+0,2 GiB de pesos y 16,5 KiB/token de KV, equivalente a +2,27 GiB a 128K).
- Idiomas soportados no documentados en la model card; se heredan del modelo base sin verificacion explicita.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base Qwen4-35B-A3B.
- La cuantizacion introduce perdida medible (Mean KL 0,052 en WikiText-2 y 0,108 en Code) frente a BF16.
- El contexto maximo depende de la configuracion de GPU: 192K en una sola B65/B70, 224K maximo verificado; contextos mayores requieren multiples GPU.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El checkpoint fue creado el 5 de diciembre de 2026 y actualizado el 7 de diciembre de 2026, con solo 80 descargas y 0 likes; no hay validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit6.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo xe-serve: https://github.com/SergiioB/xe-serve
- Guia de actualizacion v0.5.0: https://github.com/SergiioB/xe-serve/blob/main/docs/AGENT-UPGRADE-v0.5.0.md
- Tiers de cuantizacion: https://github.com/SergiioB/xe-serve/blob/main/docs/QUANTIZATION-TIERS.md
- Benchmarks: https://github.com/SergiioB/xe-serve/blob/main/docs/BENCHMARKS.md
- Coleccion Qwen4-35B-A3B para Intel Arc: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-intel-arc-battlemage-6b13db5dbb20ee56eb44363f
- Tabla PLE: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- XeBit4.3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- XeBit4.9: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9
- XeBit8.6: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit8.6
- Adaptador Looped: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
