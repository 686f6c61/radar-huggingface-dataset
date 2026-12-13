# palmfuture/Qwen4-35B-A3B-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.0bpw es una cuantizacion comunitaria en formato EXL3 (ExLlamaV3) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por Alibaba. La publica el usuario palmfuture y no tiene afiliacion oficial con Qwen, con turboderp (autor de ExLlamaV3) ni con TensorFold. El objetivo es ofrecer una version de 4 bits del modelo original que quepa en GPU de consumo manteniendo una fidelidad alta respecto a los logits BF16 de referencia.

El modelo base es un MoE multimodal (image-text-to-text) con arquitectura qwen4_moe, vision encoder y pesos MTP (multi-token prediction). La cuantizacion fija un objetivo de 4.0 bpw (4.17 bpw efectivos) y deja en 8 bits o BF16 las capas sensibles: Gated DeltaNet, QSA, shared_expert, lm_head y el encoder visual. Los pesos EXL3 residentes en GPU ocupan 19.90 GiB, mientras que el PLE n-gram en BF16 (38.15 GiB) se puede descargar a disco.

Su relevancia es practica: permite servir un modelo de 31.157.733.907 parametros totales (etiquetado comercialmente como 35B-A3B) en configuraciones multi-GPU de gama consumer, con decodificacion especulativa MTP adaptativa y una calidad medida frente a BF16 (KL medio de 0.0536 y 94.38% de acuerdo top-1 sobre 80.189 tokens de evaluacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE multimodal con vision encoder, Gated DeltaNet, QSA y MTP) |
| Parametros totales | 31.157.733.907 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible en la model card; los benchmarks de serving validan 490K tokens con needle 3/3 |
| Tipos de cuantizacion | EXL3 4.0 bpw objetivo / 4.17 bpw efectivo; 8 bpw en capas sensibles; BF16 en PLE, embeddings y vision encoder |
| Idiomas soportados | en, th, zh, multilingual (calibracion centrada en tailandes y multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con componentes Gated DeltaNet y QSA, un encoder visual para entrada image-text-to-text y cabezas MTP para decodificacion especulativa. La cuantizacion aplica 4 bpw uniforme a los 40 expertos enrutados y a los expertos MTP, mientras que mantiene 8 bpw en Gated DeltaNet, QSA, shared_expert, MTP shared_expert y lm_head. El PLE n-gram (128 shards descargables a disco), los token embeddings y el encoder visual (model.visual.*) permanecen en BF16 sin cuantizar.

El proceso de cuantizacion se realizo con exllamav3 v1.7.1 (commit e79f70a), codebook mul1, opciones --out_scales always y --no_swap, y un conjunto de calibracion calib-mix3-x4 de 256 x 2048 muestras en tailandes y multilingue. La evaluacion se hizo con ExLlamaV3 (flash_attn_nc, KV en precision completa) sobre un suite de 243 prompts y 80.189 tokens de asistente, comparando directamente contra los logits BF16 exactos. No se detalla en la informacion el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con subconjuntos evaluados especificamente en modo think y nothink.
- Codigo: evaluado en categorias code y code_th con KL de 0.0143 y 0.0238 respectivamente.
- Matematicas: categoria math con KL de 0.0123 y 97.63% de acuerdo top-1.
- Vision: pipeline image-text-to-text con encoder visual BF16 sin cuantizar; soporta multiples imagenes simultaneas (48 verificadas).
- Tool calling: categoria tool con 98.44% de acuerdo top-1 y validacion Tools 20/20 en los benchmarks de serving.
- Salida JSON estructurada: categoria json con 98.87% de acuerdo top-1 y validacion JSON 12/12.
- Capacidades multilingues: ingles, tailandes, chino y mezclas multilingues; incluye categorias accent, vi_names, bi_th y en_th.
- Modo thinking con etiquetas think, evaluado por separado del modo nothink.
- MTP (multi-token prediction) con decodificacion especulativa adaptativa k=1..3 en el stack de serving SM86.

## Casos de uso

- Atencion al cliente multilingue: el modelo cubre conversaciones multi-turno en ingles, tailandes y chino con contexto validado de hasta 490K tokens y cache de prefijo que reduce el TTFT de 21.88 s a 0.087 s en turnos de 64K, lo que abarata el coste por turno en dialogos largos.
- Generacion de codigo en produccion: la categoria code muestra 97.70% de acuerdo top-1 frente a BF16 y el tool calling valida 20/20, por lo que puede integrarse en pipelines que necesiten llamadas a funciones y salida estructurada.
- Extraccion de datos con salida JSON: la categoria json alcanza 98.87% de acuerdo top-1 y la validacion JSON es 12/12, adecuado para tareas de parsing y enriquecimiento de documentos.
- Procesamiento de documentos con vision: al mantener el encoder visual en BF16 y soportar 48 imagenes simultaneas con 0.95 GiB de VRAM en GPU 0, sirve para pipelines de OCR, analisis de facturas o moderacion de imagenes.
- Razonamiento matematico y tutorizacion: la categoria math obtiene el mejor KL del suite (0.0123) y 97.63% de acuerdo top-1, apropiado para asistentes educativos o verificacion de calculos.
- Despliegue en hardware de consumo: con 19.90 GiB de pesos EXL3 en GPU y PLE descargable a disco, se puede servir en 2x o 4x RTX 3060 12 GB con throughput de 118-500 tok/s segun preset y longitud de salida.
- Traduccion y localizacion: las categorias trans (97.33%) y trans_big (96.06%) muestran buena fidelidad, util para traduccion EN-TH-ZH con contexto largo.
- Agentes con razonamiento multi-paso: el modo thinking (KL 0.0658 en el subconjunto think) y el soporte MTP permiten cadenas de razonamiento con decodificacion especulativa y menor latencia.

## Benchmarks y rendimiento

Calidad frente a BF16 (suite klset.json, 243 prompts, 80.189 tokens de asistente):

| Metrica | 3.5bpw | 4.0bpw (este) |
|---|---|---|
| BPW objetivo / efectivo | 3.50 / 3.69 | 4.00 / 4.17 |
| Pesos EXL3 en GPU | 17.93 GiB | 19.90 GiB |
| SQNR medio | 46.93 dB | 49.31 dB |
| KL medio vs BF16 | 0.0794 | 0.0536 |
| Acuerdo top-1 | 93.13% | 94.38% |

Desglose por categoria del 4.0bpw (KL / top-1): math 0.0123 / 97.63%; tool 0.0129 / 98.44%; code 0.0143 / 97.70%; code_th 0.0238 / 96.71%; trans 0.0271 / 97.33%; sci_th 0.0365 / 95.80%; think_th 0.0396 / 94.94%; tech_th 0.0418 / 94.76%; trans_big 0.0450 / 96.06%; json 0.0510 / 98.87%; bi_th 0.0541 / 94.26%; multi 0.0682 / 94.52%; ctrl 0.0691 / 92.76%; en_th 0.0726 / 91.97%; en 0.0859 / 92.06%; accent 0.1074 / 89.18%; vi_names 0.1234 / 90.13%. Subconjunto nothink: 0.0483 / 94.74%; subconjunto think: 0.0658 / 93.55%.

Serving en sm_86 (RTX 3060 12 GB, 512 tokens de salida):

| Preset | Pool KV NVFP4 | Prefill | EN tok/s | TH tok/s | Code tok/s |
|---|---|---|---|---|---|
| 4x RTX 3060 full | 836.096 tok | 2.840,1 (40K) | 131,5 / 250,3 / 356,7 | 117,4 / 237,0 / 321,2 | 165,5 / 352,7 / 428,4 |
| 4x RTX 3060 text-only | 965.120 tok | 3.081,0 (40K) | 135,5 / 272,7 / 388,3 | 122,4 / 247,9 / 359,4 | 177,4 / 378,8 / 500,9 |
| 2x RTX 3060 text-only | 55.552 tok | 1.857,2 (18K) | 118,0 / 162,3 | 106,1 / 150,4 | 161,3 / 234,4 |

Los valores EN/TH/Code se expresan como tok/s a 1/4/8 s (o 1/2 s en el preset de 2 GPU). En el preset de 4 GPU full se valida needle 490K con 3/3, Tools 20/20 y JSON 12/12.

## Requisitos de hardware

- VRAM estimada: 19.90 GiB de pesos EXL3 en GPU mas KV cache; el PLE BF16 (38.15 GiB) se puede descargar a disco. El repo completo ocupa 62.4 GB y el total en disco con shards PLE compartidos es 58.12 GiB.
- GPUs recomendadas: configuraciones multi-GPU de gama consumer como 2x o 4x RTX 3060 12 GB (sm_86); para uso en una sola GPU se requiere una tarjeta con al menos ~24 GiB para pesos mas margen de KV.
- Cabe en consumer GPU: si, en multi-GPU con RTX 3060 12 GB; en single-GPU consumer de 24 GB el margen es ajustado y depende del contexto.
- Opciones de despliegue: ExLlamaV3 con el stack palmfuture/Qwen4-35B-A3B-EXL3-SM86 (TensorFold parcheado, Shared Paged NVFP4 KV, MTP adaptativo k=1..3). No se mencionan vLLM, llama.cpp ni Ollama para este formato EXL3.
- Latencia y throughput: prefill de 2.840-3.081 tok/s a 40K en 4x RTX 3060; decodificacion de 131-500 tok/s segun preset e idioma. La cache de prefijo paged y de vision reduce el TTFT de 64K de 21.88 s a 0.087 s (251x) y de 490K de 213.56 s a 0.249 s (857x). El throughput multi-GPU se midio en PCIe Gen3 con una P2P_LIB aportada por el usuario, no incluida; sin P2P el rendimiento sera menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.0bpw | 31.157.733.907 | no disponible (validado 490K) | KL 0.0536 / top-1 94.38% | apache-2.0 | Hugging Face, 39 descargas |
| Qwen4-35B-A3B-EXL3-3.5bpw | 31.157.733.907 | no disponible | KL 0.0794 / top-1 93.13% | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 31.157.733.907 | no disponible | referencia | apache-2.0 | Hugging Face |

No se dispone en la informacion de comparaciones con modelos de otros fabricantes del mismo tamano o categoria.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: no esta afiliada a Qwen/Alibaba, turboderp/ExLlamaV3 ni TensorFold, y no debe presentarse como version oficial del modelo.
- La cuantizacion introduce degradacion medible: KL medio de 0.0536 y 5.62% de desacuerdo top-1 frente a BF16; las categorias accent (89.18%), vi_names (90.13%) y en (92.06%) son las mas afectadas.
- El calibrado esta sesgado hacia tailandes y multilingue (calib-mix3-x4), lo que puede penalizar ligeramente el rendimiento en ingles puro.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en contextos largos y categorias de baja fidelidad.
- La longitud de contexto oficial no se documenta en la model card; los 490K validados son un resultado empirico de serving, no una especificacion garantizada.
- Requiere el stack ExLlamaV3 y, para el rendimiento publicado, el repositorio SM86 con TensorFold parcheado; no es compatible de forma directa con vLLM, llama.cpp u Ollama.
- El throughput multi-GPU depende de P2P_LIB externa; sin ella el rendimiento cae respecto a las cifras publicadas.
- El PLE BF16 ocupa 38.15 GiB en disco y su offload condiciona el rendimiento y el consumo de RAM de host.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (ExLlamaV3 es MIT).
- Modelo con muy baja adopcion (39 descargas, 1 like) y creado en diciembre de 2026; no hay historial de produccion ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palmfuture/Qwen4-35B-A3B-EXL3-4.0bpw
- Variante 3.5bpw: https://huggingface.co/palmfuture/Qwen4-35B-A3B-EXL3-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de serving SM86: https://github.com/palmfuture/Qwen4-35B-A3B-EXL3-SM86
- ExLlamaV3 (herramienta de cuantizacion): https://github.com/turboderp-org/exllamav3
- TensorFold: https://github.com/ashhart/TensorFold
- Paper QTIP referenciado: https://arxiv.org/abs/2406.11235
- Perfil del autor: https://huggingface.co/palmfuture
