# palmfuture/Qwen4-35B-A3B-EXL3-3.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.5bpw es una cuantizacion mixta de precision del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario comunitario palmfuture. No se trata de un modelo entrenado desde cero, sino de una conversion a formato EXL3 (ExLlamaV3) con un objetivo de 3,5 bits por peso (3,69 bpw efectivos) disenada para ejecutarse en configuraciones de 2 a 4 GPU de 12 GB de VRAM, como la RTX 3060. El modelo base es un transformer de tipo MoE (Mixture of Experts) con capacidades multimodales de imagen-texto, segun indican los tags de la model card.

La relevancia de esta publicacion radica en la receta de cuantizacion: pesos EXL3 de 17,93 GiB residentes en GPU mas 38,15 GiB de PLE (n-gram) en BF16 que se pueden descargar a disco, con un encoder de vision en BF16 sin cuantizar. El autor reporta una evaluacion directa contra el modelo BF16 exacto sobre 243 prompts (80.189 tokens de asistente), obteniendo un SQNR medio de 46,93 dB, un KL medio de 0,0794 y una coincidencia Top-1 del 93,13%.

Se distribuye bajo licencia Apache-2.0, igual que el modelo base, y soporta los idiomas ingles, tailandes, chino y multilingue. La model card incluye benchmarks de servicio sobre 4x y 2x RTX 3060 con decodificacion especulativa MTP adaptativa y KV cache compartida en NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con Gated DeltaNet, QSA y MTP |
| Parametros totales | 30.098.262.547 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 490K tokens verificados en benchmarks de servicio (needle 3/3); contexto de entrenamiento del base no disponible |
| Tipos de cuantizacion | EXL3 mixta: 3 bpw, 4 bpw, 8 bpw y BF16 sin cuantizar segun capa; objetivo 3,5 bpw / 3,69 bpw efectivos |
| Idiomas soportados | en, th, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades de vision (image-text-to-text), segun los tags `qwen4_moe`, `vision` y `mtp`. La model card menciona componentes especificos: Gated DeltaNet, QSA, `shared_expert`, `lm_head` y expertos MTP (Multi-Token Prediction), lo que sugiere una arquitectura hibrida con atencion lineal y decodificacion especulativa nativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

Esta publicacion concreta no entrena el modelo, sino que aplica una cuantizacion mixta con el cuantizador exllamav3 v1.7.1 (commit e79f70a), codebook `mul1`, `--out_scales always`, `--no_swap` y una calibracion de 256 x 2048 muestras en tailandes y multilingue (`calib-mix3-x4`). La asignacion de precision es: 3 bpw en `gate_proj`/`up_proj` de expertos de capas intermedias, 4 bpw en todos los `down_proj` y capas de borde (0..3, 34..39), 8 bpw en Gated DeltaNet, QSA, `shared_expert` y `lm_head`, expertos MTP a 3 bpw con `shared_expert` a 7 bpw, y BF16 sin cuantizar para el PLE n-gram (128 shards descargables a disco), embeddings de tokens y el encoder de vision (`model.visual.*`). La innovacion tecnica destacable es la separacion entre pesos residentes en GPU (17,93 GiB) y el PLE en disco, que permite desplegar el modelo en GPUs de consumo.

## Capacidades

- Generacion de texto y razonamiento, con modos con y sin etiquetas think (subconjuntos `think` y `nothink` evaluados por separado).
- Capacidades multimodales de imagen a texto: el encoder de vision se mantiene en BF16 sin cuantizar y la receta de servicio soporta hasta 48 imagenes por peticion (24.576 tokens, 512 tokens por imagen).
- Generacion de codigo, con KL de 0,0234 y coincidencia Top-1 del 97,02% frente a BF16 en el conjunto `code`.
- Matematicas: KL de 0,0181 y Top-1 del 97,63% en el conjunto `math`.
- Tool calling y function calling: KL de 0,0182 y Top-1 del 98,62% en el conjunto `tool`; los benchmarks de servicio reportan Tools 20/20 y JSON 12/12.
- Salida estructurada en JSON: Top-1 del 97,74% en el conjunto `json`.
- Capacidades multilingues en ingles, tailandes, chino y otros idiomas; el conjunto `multi` obtiene KL de 0,1027 y Top-1 del 92,59%.
- Decodificacion especulativa MTP adaptativa (k=1..3) en la receta de servicio SM86.
- Razonamiento multi-paso y agentes: soportado por el modelo base, aunque no se detalla explicitamente en la model card.

## Casos de uso

- Despliegue en hardware de consumo: el modelo cabe en 2x RTX 3060 (24 GiB) con pesos EXL3 de 17,93 GiB en GPU y PLE en disco, lo que permite servir un MoE de 30B parametros en estaciones de trabajo con GPUs de 12 GB.
- Atencion al cliente multilingue: con contexto verificado de hasta 490K tokens y soporte de tailandes, chino e ingles, puede gestionar conversaciones multi-turno largas con historial extenso.
- Generacion de codigo en produccion: el alto rendimiento en el conjunto `code` (Top-1 del 97,02% frente a BF16) y el soporte de tool calling lo hacen adecuado para pipelines de CI/CD y asistentes de programacion.
- Extraccion de datos estructurados: con JSON 12/12 y Top-1 del 97,74% en el conjunto `json`, es util para convertir documentos o conversaciones en esquemas JSON validos.
- Procesamiento de documentos con imagenes: la receta v1.0 soporta hasta 48 imagenes por peticion con 0,95 GiB de VRAM de vision en GPU 0, adecuado para OCR, analisis de capturas o documentos escaneados.
- Razonamiento matematico y cientifico: el bajo KL en `math` (0,0181) y `sci_th` (0,0572) permite usarlo en tutoria o resolucion de problemas con poca degradacion frente al BF16.
- Servicio de larga contexto en 4x RTX 3060: con 1.127.680 tokens de KV cache compartida en NVFP4 y prefill de 40K a 3.082 tok/s, es viable para analisis de repositorios o corpus extensos.

## Benchmarks y rendimiento

Calidad frente a BF16 exacto (243 prompts, 80.189 tokens de asistente, ExLlamaV3 con flash_attn_nc y KV en precision completa):

| Modelo | BPW objetivo / efectivo | Pesos EXL3 (GPU) | SQNR medio | KL medio vs BF16 | Top-1 |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.5bpw | 3,50 / 3,69 | 17,93 GiB | 46,93 dB | 0,0794 | 93,13% |
| Qwen4-35B-A3B-EXL3-4.0bpw | 4,00 / 4,17 | 19,90 GiB | 49,31 dB | 0,0536 | 94,38% |

Desglose por categoria del modelo 3.5bpw (seleccion):

| Categoria | Tokens | KL vs BF16 | Top-1 |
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
| multi | 5.653 | 0,1027 | 92,59% |
| en | 6.801 | 0,1305 | 89,77% |
| accent | 3.901 | 0,1698 | 86,90% |
| vi_names | 4.548 | 0,1704 | 87,84% |
| Overall | 80.189 | 0,0794 | 93,13% |

Benchmarks de servicio (sm_86, RTX 3060 12 GB, 512 tokens de salida, MTP adaptativa k=1..3):

| Preset | KV compartida NVFP4 | Prefill 40K | EN (tok/s) | TH (tok/s) | Code (tok/s) | Comprobaciones |
|---|---:|---:|---:|---:|---:|---|
| 4x RTX 3060 (48 GiB) | 1.127.680 tok | 3.082,0 | 137,5 / 267,6 / 391,5 (1/4/8s) | 123,4 / 254,1 / 349,1 | 180,2 / 369,1 / 492,0 | needle 490K 3/3, Tools 20/20, JSON 12/12 |
| 2x RTX 3060 (24 GiB) | 89.600 tok | 2.335,7 | 122,5 / 168,0 / 253,6 (1/2/4s) | 105,6 / 149,1 / 229,5 | 159,6 / 243,8 / 337,6 | GPUs 2-3 sin usar, Tools 20/20, JSON 12/12 |

## Requisitos de hardware

- VRAM estimada: 17,93 GiB de pesos EXL3 residentes en GPU mas 0,95 GiB de vision en GPU 0; el PLE en BF16 (38,15 GiB) se descarga a disco.
- Configuracion minima: 2x RTX 3060 12 GB (24 GiB totales), con 89.600 tokens de KV cache compartida en NVFP4.
- Configuracion recomendada: 4x RTX 3060 12 GB (48 GiB totales), con 1.127.680 tokens de KV cache y prefill de 40K a 3.082 tok/s.
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB (multiples unidades); no se reportan pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: ExLlamaV3 (libreria nativa), receta patcheada TensorFold del autor (`palmfuture/Qwen4-35B-A3B-EXL3-SM86`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 137,5-391,5 tok/s en ingles, 123,4-349,1 tok/s en tailandes y 180,2-492,0 tok/s en codigo sobre 4x RTX 3060, segun concurrencia (1/4/8 sesiones).
- Tamano en disco: 56,15 GiB totales incluyendo shards PLE compartidos sin cuantizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / BPW | Calidad vs BF16 | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.5bpw | 30,1B (MoE) | hasta 490K verificado | EXL3, 3,69 bpw efectivos | KL 0,0794, Top-1 93,13% | Apache-2.0 |
| Qwen4-35B-A3B-EXL3-4.0bpw | 30,1B (MoE) | no disponible | EXL3, 4,17 bpw efectivos | KL 0,0536, Top-1 94,38% | Apache-2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | 30,1B (MoE) | no disponible | BF16 | referencia | Apache-2.0 |

No se dispone de datos de otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion no oficial de la comunidad; no esta afiliada a Qwen/Alibaba, turboderp/ExLlamaV3 ni TensorFold.
- La degradacion frente a BF16 es mayor en ingles (KL 0,1305, Top-1 89,77%), acentos (KL 0,1698) y nombres vietnamitas (KL 0,1704); conviene validar estos casos en produccion.
- El PLE en BF16 (38,15 GiB) requiere almacenamiento en disco y offload, lo que anade latencia y complejidad de despliegue.
- La receta de servicio solo se ha validado en sm_86 (RTX 3060); no hay datos para otras arquitecturas de GPU.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo en la informacion disponible.
- El soporte de idiomas declarado se limita a en, th, zh y multilingue; el rendimiento en castellano no se ha evaluado y el conjunto `multi` muestra mayor degradacion (KL 0,1027).
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la cuantizacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/palmfuture/Qwen4-35B-A3B-EXL3-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4.0bpw: https://huggingface.co/palmfuture/Qwen4-35B-A3B-EXL3-4.0bpw
- Receta de servicio SM86: https://github.com/palmfuture/Qwen4-35B-A3B-EXL3-SM86
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TensorFold: https://github.com/ashhart/TensorFold
- Paper QTIP (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
- Perfil del autor: https://huggingface.co/palmfuture
