# OsaurusAI/Muse-Glimmer-1.5-30B-JANG_4M

## Resumen

Muse-Glimmer-1.5-30B-JANG_4M es una cuantizacion de 4 bits del modelo multimodal Muse-Glimmer-1.5-30B (29,78B parametros en BF16), publicada por OsaurusAI para ejecucion en Apple Silicon mediante el runtime Osaurus (v1.0.24 o superior, `model_version: 2`). El modelo base es un vision-language transformer de 52 capas con 1.048.576 tokens de contexto maximo, orientado a razonamiento, uso de herramientas (tool calling nativo ATEM) y tareas de codigo, terminal y diseno de interfaces.

La cuantizacion emplea el esquema JANG con GPTQ de Hessiana completa calibrado sobre aproximadamente 1,08 millones de tokens: atencion, embeddings y `lm_head` en 8 bits afines (`g64`), las 52x3 proyecciones MLP en 4 bits afines (`g64`) y la torre de vision en 6 bits. El paquete ocupa 20,80 GB en 5 shards (5,59 bits por peso) e incluye un drafter especulativo DFlash-2 pre-cuantizado de 1,71 GB, lo que reduce la descarga total a 22,51 GB.

Su relevancia practica radica en que permite ejecutar un modelo de casi 30.000 millones de parametros con vision, video y decodificacion especulativa en equipos Apple Silicon con memoria unificada, manteniendo una fidelidad frente a BF16 de KL media 0,0107 y 96,87% de acuerdo top-1 en un conjunto de evaluacion disjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (39 de ventana deslizante de 2048 con RoPE 500000 + 13 capas globales NoPE en las posiciones 3, 7, ..., 51) |
| Parametros totales | 29,78B en BF16 (modelo base); el paquete cuantizado pesa 5,59 bits por peso |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | JANG (`jang_affine`): 8-bit affine g64 en atencion, embeddings y `lm_head`; 4-bit affine g64 con GPTQ de Hessiana completa en las proyecciones MLP; 6-bit affine g64 en la torre de vision; BF16 sin perdida en patch embedding, tabla de posiciones, normas y sesgos |
| Idiomas soportados | Ingles y multilingue (sin lista detallada) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 5 shards alineados a 4 KiB; drafter DFlash-2 en `dflash2/` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 52 capas con un patron hibrido de atencion: 39 capas usan ventana deslizante de 2048 tokens con RoPE de base 500000 y 13 capas globales sin codificacion posicional (NoPE) intercaladas en las posiciones 3, 7, ..., 51. Esta combinacion permite un contexto efectivo de hasta 1.048.576 tokens sin degradar las capas globales. Acepta texto, imagenes y video (`use_ij_pos_encoding: true`, `video_compression_ratio: 4`).

El proceso de cuantizacion de OsaurusAI se apoya en GPTQ con Hessianas completas acumuladas en FP64 sobre unos 1,08 millones de tokens de calibracion que cubren los cuatro niveles de `reasoning_effort`, 32 lenguajes de programacion, tool calling agente ATEM, flujos de terminal, diseno de UI, capturas reales de interfaz web, graficos, tablas, OCR de codigo, clips de video de 8 fotogramas y secuencias de contexto largo superiores a 2048 tokens. Cada matriz cuantizada selecciona la mejor opcion entre GPTQ y RTN. El paquete incluye un drafter de decodificacion especulativa DFlash-2 (`block_size: 16`, capas de tap `[1, 13, 25, 37, 49]`) cuantizado a 4 bits, con codebooks Markov de predecesor y sucesor en BF16 para los kernels Metal fusionados.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`), con etiquetas think en el flujo del asistente (`to=self`) y respuesta visible en `to=user`.
- Comprension de imagenes y video (pipeline `image-text-to-text`), con torre de vision cuantizada en 6 bits.
- Tool calling nativo mediante la gramatica ATEM, orientado a flujos agente.
- Razonamiento multi-paso y uso de herramientas en entornos de terminal y agentes.
- Generacion de codigo en 32 lenguajes de programacion (segun la composicion del conjunto de calibracion).
- Capacidades multilingues (el paquete declara `en` y `multilingual`, sin detalle de idiomas).
- Decodificacion especulativa integrada mediante el drafter DFlash-2 incluido.
- Contexto largo de hasta 1.048.576 tokens.

## Casos de uso

- Agentes de terminal en macOS: el modelo puede orquestar comandos, interpretar salidas y encadenar pasos gracias al tool calling ATEM y al contexto de 1M tokens, ejecutandose localmente en Apple Silicon con el runtime Osaurus.
- Asistencia de programacion integrada en el IDE: genera y revisa codigo en 32 lenguajes con una fidelidad de cuantizacion de KL 0,0098 en el dominio `coding` y 96,44% de acuerdo top-1 frente a BF16.
- Automatizacion de diseno de interfaces: a partir de capturas de pantalla o descripciones, el modelo puede generar maquetas y codigo frontend; el dominio `vl_gui_design` presenta KL 0,0107 y 96,30% de acuerdo top-1.
- OCR y analisis de documentos: extrae texto de imagenes, tablas y graficos (dominio `vl_design_ocr`, KL 0,0086) para pipelines de digitalizacion en local.
- Analisis de video corto: con `video_compression_ratio: 4` y soporte de clips de 8 fotogramas, puede resumir o etiquetar contenido de video sin enviar datos a la nube.
- Razonamiento de contexto largo: analisis de repositorios, contratos o registros extensos aprovechando la ventana de 1.048.576 tokens y las 13 capas globales NoPE.
- Atencion al cliente multilingue: conversaciones multi-turno con memoria extensa y generacion controlada por `reasoning_effort` para equilibrar latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas de fidelidad de la cuantizacion frente a BF16 sobre 28.408 tokens de evaluacion disjuntos:

| Metrica global | Valor |
|---|---|
| KL media | 0,0107 |
| KL mediana | 0,0003 |
| KL p95 | 0,0505 |
| Acuerdo top-1 | 96,87% |
| Delta NLL medio | +0,0088 |
| Similitud coseno minima en capas tap DFlash-2 | 0,9918 |

| Dominio | Tokens | KL media | Top-1 | Delta NLL |
|---|---:|---:|---:|---:|
| `agentic_atem` | 1381 | 0,0019 | 98,77% | +0,0017 |
| `coding` | 7454 | 0,0098 | 96,44% | +0,0078 |
| `design_ui` | 1792 | 0,0207 | 94,59% | +0,0176 |
| `longctx_gt2048` | 474 | 0,0054 | 98,31% | -0,0032 |
| `multilingual` | 1792 | 0,0367 | 92,58% | +0,0277 |
| `reasoning` | 8064 | 0,0050 | 98,34% | +0,0041 |
| `terminal` | 2151 | 0,0145 | 96,19% | +0,0152 |
| `vl_design_ocr` | 2304 | 0,0086 | 98,22% | +0,0061 |
| `vl_gui_design` | 2996 | 0,0107 | 96,30% | +0,0095 |

| Capa tap | Coseno medio | Rel-L2 medio |
|---|---:|---:|
| L01 | 0,999663 | 0,02677 |
| L13 | 0,999103 | 0,04289 |
| L25 | 0,998429 | 0,05448 |
| L37 | 0,993345 | 0,09051 |
| L49 | 0,991806 | 0,11158 |

## Requisitos de hardware

- Memoria: el paquete pesa 22,51 GB en disco (20,80 GB de shards + 1,71 GB de drafter). Para inferencia hay que sumar la cache KV de 52 capas y los buffers del runtime; con contexto largo la memoria unificada necesaria crece de forma significativa.
- Plataforma: exclusivamente Apple Silicon mediante el runtime Osaurus 1.0.24 o superior (`vmlx-swift`). El campo `inference: false` y la libreria `mlx` indican que no esta pensado para GPUs NVIDIA ni para servidores CUDA.
- GPU consumer: cabe en equipos Apple Silicon con 32 GB de memoria unificada o mas; con 24 GB el margen es muy ajustado y con 16 GB no es viable.
- Despliegue: Osaurus; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa DFlash-2 con `block_size: 16` esta incluida para acelerar la generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JANG_4M (este) | 29,78B (BF16 base) | 1.048.576 | MLX safetensors, 5,59 bpw | Apache-2.0 | KL 0,0107, top-1 96,87%, drafter incluido |
| Muse-Glimmer-1.5-30B-JANG_6M | 29,78B (BF16 base) | 1.048.576 | MLX safetensors, 6,98 bpw | Apache-2.0 | 25,98 GB de shards; KL 0,0021, top-1 98,83% |
| Muse-Glimmer-1.5-30B-JANGH2 | 29,78B (BF16 base) | 1.048.576 | MLX safetensors, 3,85 bpw | Apache-2.0 | 14,32 GB de shards; KL 0,1626, top-1 88,13% |
| meta-models/Muse-Glimmer-1.5-30B | 29,78B | 1.048.576 | BF16 | no disponible | Modelo base sin cuantizar |

La variante JANG_4M ocupa un punto intermedio entre JANG_6M (mayor fidelidad, 25,98 GB) y JANGH2 (menor huella, 14,32 GB pero con degradacion notable: KL 0,1626 y 88,13% de acuerdo top-1).

## Limitaciones y advertencias

- La cuantizacion introduce perdida frente a BF16, especialmente en el dominio multilingue (KL 0,0367, top-1 92,58%) y en `design_ui` (KL 0,0207). Para tareas sensibles a la precision conviene valorar JANG_6M.
- El modelo esta restringido al runtime Osaurus en Apple Silicon; no hay rutas de despliegue en CUDA ni en servidores Linux con GPU.
- Los pesos de RMSNorm se conservan sin desplazamiento en BF16; el runtime debe aplicar el `+1` en la carga. Un runtime incompatible produce resultados incorrectos.
- El muestreo recomendado es `do_sample: true`, `temperature: 1.0`, `top_p: 0.95`, `top_k: 64`; desviarse puede degradar la calidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de seguridad.
- El modelo base no tiene ficha de licencia detallada en la informacion disponible; la cuantizacion se publica bajo Apache-2.0.
- La lista de idiomas soportados no esta detallada mas alla de `en` y `multilingual`.
- No se han publicado benchmarks estandar de capacidad, solo metricas de fidelidad de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANG_4M
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante JANG_6M: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANG_6M
- Variante JANGH2: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2
- Runtime Osaurus: https://osaurus.ai
