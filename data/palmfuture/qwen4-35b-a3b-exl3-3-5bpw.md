# palmfuture/Qwen4-35B-A3B-EXL3-3.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.5bpw es una cuantizacion EXL3 de precision mixta del modelo base Qwen/Qwen4-35B-A3B, realizada por el usuario de la comunidad palmfuture. El modelo base es un transformer MoE (mixture of experts) multimodal de Qwen/Alibaba con aproximadamente 30.098 millones de parametros totales segun los safetensors del repo, orientado a tareas image-text-to-text, razonamiento, codigo y soporte multilingue. La cuantizacion busca reducir el peso en VRAM de los pesos del modelo a unos 17,93 GiB en GPU, manteniendo parte de los componentes en BF16 sin cuantizar (encoder de vision, embeddings, PLE n-gram).

La relevancia de esta ficha es que permite ejecutar un modelo MoE multimodal de ~30B parametros en configuraciones de 2x o 4x GPU consumer de 12 GB (por ejemplo, RTX 3060), algo inviable con los pesos BF16 completos. La receta usa precision mixta: 3 bpw en las proyecciones gate/up de expertos intermedios, 4 bpw en down_proj y capas de borde, 8 bpw en Gated DeltaNet, QSA, shared_expert y lm_head, y BF16 sin cuantizar en el encoder visual y el PLE n-gram. Se distribuye bajo licencia Apache-2.0 y esta pensada para servir con ExLlamaV3.

Esta es una cuantizacion no oficial de la comunidad, no afiliada a Qwen/Alibaba, a ExLlamaV3 ni a TensorFold. El repo ocupa 60,3 GB en disco (incluyendo shards BF16 compartidos), tiene 29 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-09.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con Gated DeltaNet, QSA y encoder de vision; soporte MTP |
| Parametros totales | 30.098.262.547 (~30,1B) segun safetensors del repo; el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible en la model card; los benchmarks de serving prueban hasta 490K tokens con pool KV compartido NVFP4 |
| Tipos de cuantizacion | EXL3 mixta: 3 bpw, 4 bpw, 7 bpw, 8 bpw y BF16 sin cuantizar segun componente; objetivo 3,5 bpw / efectivo 3,69 bpw |
| Idiomas soportados | en, th, zh, multilingual (la calibracion incluye tailandes y multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora componentes Gated DeltaNet y QSA, ademas de un encoder de vision para tareas image-text-to-text y pesos MTP (multi-token prediction). La model card de esta cuantizacion no detalla el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo RLHF/DPO; esos datos corresponden a la model card original de Qwen/Qwen4-35B-A3B, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta ficha es la receta de cuantizacion: EXL3 v1.7.1 (commit e79f70a) con codebook mul1, `--out_scales always`, `--no_swap` y una calibracion de 256 x 2048 muestras en tailandes y multilingue (calib-mix3-x4). La asignacion de precision es mixta: 3 bpw en gate_proj/up_proj de expertos intermedios, 4 bpw en todos los down_proj y capas de borde (0..3 y 34..39), 8 bpw en Gated DeltaNet, QSA, shared_expert y lm_head, 3 bpw en expertos MTP y 7 bpw en su shared_expert. Se mantienen en BF16 sin cuantizar el PLE n-gram (128 shards descargables a disco), los token embeddings y el encoder de vision (model.visual.*). La calibracion se evaluo contra logits BF16 exactos con ExLlamaV3 (flash_attn_nc, KV a precision completa).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Razonamiento matematico y resolucion de problemas (categoria math evaluada con KL 0,0181 y Top-1 97,63%).
- Generacion de codigo, incluido codigo en tailandes (code_th con KL 0,0333 y Top-1 95,72%).
- Tool calling / function calling (categoria tool con KL 0,0182 y Top-1 98,62%; Tools 20/20 en benchmarks de serving).
- Salida estructurada JSON (JSON 12/12 en benchmarks de serving).
- Capacidades multimodales image-text-to-text: encoder de vision BF16 sin cuantizar, hasta 48 imagenes por peticion (24.576 tokens, 512 tok/img fijo) con 0,95 GiB de VRAM en GPU 0.
- Soporte multilingue: ingles, tailandes, chino y multilingue general.
- Modo de razonamiento con etiquetas think (subconjunto think evaluado con KL 0,0947 y Top-1 92,18%).
- MTP (multi-token prediction) con decodificacion especulativa adaptativa k=1..3 en la receta de serving.

## Casos de uso

- Asistente de atencion al cliente multilingue: el modelo gestiona conversaciones multi-turno en ingles, tailandes y chino con contexto largo (hasta 490K tokens probados con pool KV compartido), adecuado para historiales extensos y usuarios en varios idiomas.
- Generacion de codigo en produccion: soporta tool calling y salida JSON validada (20/20 y 12/12 en pruebas), por lo que puede integrarse en pipelines de CI/CD o agentes que invocan APIs y devuelven estructuras parseables.
- Analisis de documentos con imagenes: el encoder de vision permite procesar hasta 48 imagenes por peticion (24.576 tokens), util para extraer informacion de facturas, capturas o diagramas junto con texto.
- Despliegue en laboratorio con GPU consumer: con 2x RTX 3060 (24 GiB) se obtienen 122,5 tok/s en ingles y 159,6 tok/s en codigo a 1 segundo de salida, lo que permite prototipado y evaluacion a bajo coste.
- Razonamiento matematico y cientifico asistido: la baja degradacion en math (Top-1 97,63%) y sci_th (Top-1 94,57%) lo hace apto para tutoria o resolucion de problemas con verificacion humana.
- Traduccion y localizacion: las categorias trans y trans_big mantienen Top-1 de 94,17% y 94,77%, adecuadas para traduccion asistida entre ingles, tailandes y chino.
- Agentes multi-paso con herramientas: la combinacion de tool calling, MTP especulativo y contexto largo permite orquestar tareas de varios pasos con latencia reducida en configuraciones de 4x RTX 3060.

## Benchmarks y rendimiento

Calidad frente a BF16 exacto (suite klset.json, 243 prompts, 80.189 tokens de asistente, ExLlamaV3 con flash_attn_nc y KV a precision completa):

| Metrica | Este quant (3.5bpw) | Quant 4.0bpw |
|---|---|---|
| BPW objetivo / efectivo | 3,50 / 3,69 | 4,00 / 4,17 |
| Pesos EXL3 en GPU | 17,93 GiB | 19,90 GiB |
| SQNR medio | 46,93 dB | 49,31 dB |
| KL medio vs BF16 | 0,0794 | 0,0536 |
| Top-1 agreement | 93,13% | 94,38% |

Desglose por categoria (Top-1 agreement y KL):

| Categoria | Tokens | KL | Top-1 |
|---|---:|---:|---:|
| math | 1.939 | 0,0181 | 97,63% |
| tool | 1.090 | 0,0182 | 98,62% |
| json | 177 | 0,0197 | 97,74% |
| code | 6.471 | 0,0234 | 97,02% |
| code_th | 7.900 | 0,0333 | 95,72% |
| trans | 412 | 0,0545 | 94,17% |
| think_th | 2.510 | 0,0551 | 94,10% |
| sci_th | 7.710 | 0,0572 | 94,57% |
| tech_th | 16.054 | 0,0590 | 93,93% |
| bi_th | 4.219 | 0,0716 | 93,53% |
| trans_big | 1.243 | 0,0766 | 94,77% |
| en_th | 3.363 | 0,0995 | 91,58% |
| multi | 5.653 | 0,1027 | 92,59% |
| ctrl | 6.198 | 0,1136 | 91,22% |
| en | 6.801 | 0,1305 | 89,77% |
| accent | 3.901 | 0,1698 | 86,90% |
| vi_names | 4.548 | 0,1704 | 87,84% |
| nothink | 55.827 | 0,0727 | 93,55% |
| think | 24.362 | 0,0947 | 92,18% |
| Overall | 80.189 | 0,0794 | 93,13% |

Rendimiento de serving (sm_86, RTX 3060 12 GB, receta SM86 v1.0, Text-Only VISION=0, KV NVFP4 compartido, MTP adaptativo k=1..3, 512 tokens de salida):

| Preset | Pool KV | Prefill 40K | EN tok/s | TH tok/s | Code tok/s | Comprobaciones |
|---|---:|---:|---:|---:|---:|---|
| 4x RTX 3060 (48 GiB) | 1.127.680 tok | 3.082,0 | 137,5 / 267,6 / 391,5 | 123,4 / 254,1 / 349,1 | 180,2 / 369,1 / 492,0 | needle 490K 3/3, 490K + 6x 2K pass, Tools 20/20, JSON 12/12 |
| 2x RTX 3060 (24 GiB) | 89.600 tok | 2.335,7 | 122,5 / 168,0 / 253,6 | 105,6 / 149,1 / 229,5 | 159,6 / 243,8 / 337,6 | GPUs 2-3 sin uso, Tools 20/20, JSON 12/12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son metricas de fidelidad de cuantizacion y de serving.

## Requisitos de hardware

- VRAM para pesos EXL3 en GPU: 17,93 GiB (3.5bpw). El PLE n-gram BF16 (38,15 GiB) se puede descargar a disco; el total en disco es 56,15 GiB para esta variante (60,3 GB de repo).
- Configuracion minima probada: 2x RTX 3060 12 GB (24 GiB totales), con pool KV NVFP4 de 89.600 tokens (64K x 4).
- Configuracion recomendada: 4x RTX 3060 12 GB (48 GiB), pool KV de 1.127.680 tokens (512K x 8) y prefill de 40K a 3.082 tok/s.
- Vision: 0,95 GiB adicionales en GPU 0 para hasta 48 imagenes por peticion con filas por slot en RAM host.
- GPU profesionales (A100, H100) no se mencionan en la informacion proporcionada; el modelo esta optimizado para sm_86 (Ampere consumer).
- Despliegue: ExLlamaV3 (libreria exllamav3) con la receta palmfuture/Qwen4-35B-A3B-EXL3-SM86 v1.0, basada en TensorFold. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido con P2P_LIB aportado por el usuario sobre PCIe Gen3; sin P2P el rendimiento multi-GPU sera menor.
- Latencia: a 1 segundo de salida, 122,5 tok/s en ingles con 2 GPUs y 137,5 tok/s con 4 GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.5bpw (este) | ~30,1B (MoE) | no disponible (probado hasta 490K) | KL 0,0794 / Top-1 93,13% | Apache-2.0 | Hugging Face, 29 descargas |
| Qwen4-35B-A3B-EXL3-4.0bpw | ~30,1B (MoE) | no disponible | KL 0,0536 / Top-1 94,38% | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | ~30,1B (MoE) | no disponible | referencia exacta | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes. La diferencia principal entre las dos cuantizaciones es el compromiso entre VRAM (17,93 vs 19,90 GiB) y fidelidad (KL 0,0794 vs 0,0536).

## Limitaciones y advertencias

- Cuantizacion no oficial de la comunidad: no afiliada a Qwen/Alibaba, ExLlamaV3 ni TensorFold; el soporte y las garantias dependen del autor.
- Perdida de fidelidad medible frente a BF16: KL medio 0,0794 y Top-1 93,13%; las categorias con mayor degradacion son accent (86,90%), vi_names (87,84%) y en (89,77%).
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en tareas de nombres propios, acentos y traduccion fina.
- Idiomas oficialmente declarados: en, th, zh y multilingue; el rendimiento en castellano no se ha evaluado en la informacion disponible.
- El modelo esta empaquetado para exllamav3 y GPU sm_86; no hay soporte documentado para otros backends (llama.cpp, vLLM, Ollama, TGI).
- El PLE n-gram BF16 requiere 38,15 GiB adicionales en disco si se descarga; el repo completo ocupa 60,3 GB.
- El rendimiento multi-GPU depende de P2P; sin P2P_LIB el throughput sera inferior al reportado.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B y el cumplimiento de sus terminos.
- El modo vision requiere la receta SM86 v1.0; en configuracion Text-Only (VISION=0) las capacidades de imagen no estan activas.
- Fecha de creacion 2026-12-09 y solo 29 descargas: ecosistema y validacion externa muy limitados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/palmfuture/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante 4.0bpw: https://huggingface.co/palmfuture/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de serving SM86: https://github.com/palmfuture/Qwen4-35B-A3B-EXL3-SM86
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TensorFold: https://github.com/ashhart/TensorFold
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Perfil del autor: https://huggingface.co/palmfuture
