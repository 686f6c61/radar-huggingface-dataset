# Welltech-AI/Drishti-2B-GGUF

## Resumen

Drishti-2B-GGUF es la distribución nativa para `llama.cpp` del modelo Drishti-2B, un modelo de lenguaje y visión de 2B parámetros desarrollado por Welltech AI (Shashank Rathore y Mayank Rathore). Se trata de un VLM construido sobre el backbone híbrido de Qwen3.5-2B, publicado en formato GGUF con un conjunto de cuantizaciones optimizadas y cuatro LoRAs especialistas en F16 que pueden intercambiarse en caliente (hot-swap) en aproximadamente 1 ms sin recargar el modelo base.

La propuesta diferencial del release no es el modelo base en sí, sino la ingeniería de cuantización y el sistema de adaptadores: un único GGUF cargado en VRAM permite alternar entre especialistas de DocVQA, OCR de fórmulas matemáticas, OCR de 22 escrituras índicas y tool calling estilo BFCL, con una cobertura de 228 de 228 tensores del LM y cero capas descartadas. Incluye además un drafter de decodificación especulativa por difusión de bloques (DFlash), derivado de `taobao-mnn/Qwen3.5-2B-Dflash`.

El conjunto de artefactos ocupa 7.9 GB en el repositorio y está publicado bajo licencia Apache-2.0. El modelo acumula 2.313 descargas desde su creación el 30 de noviembre de 2026, lo que sugiere interés en despliegues de OCR y extracción documental en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (backbone Qwen3.5 con capas recurrentes DeltaNet/SSM y capas de atención completa) más proyector visual ViT |
| Parametros totales | 48.365.568 (dato de safetensors del repo; la model card describe el modelo base como Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la calibracion de imatrix se hizo con ctx=1024) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL-opt (Q6_K + Q8_0 hibrido), Q4_K_M-opt (BPW-V2 + Q8_0 hibrido), Q4_K_M stock; proyector visual en Q8_0 y F16; LoRAs en F16; drafter en Q8_0 |
| Idiomas soportados | no disponible de forma explicita; el LoRA indic_ocr cubre 22 escrituras indicas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para vision y LoRAs en GGUF |

## Arquitectura y entrenamiento

El modelo base Drishti-2B (`welltech-vlm-main-v7-soup`) se construye sobre Qwen3.5-2B, un transformer híbrido que combina 18 capas recurrentes con compuertas DeltaNet (`ssm_beta_alpha`, `ssm_out`) y 6 capas de atención completa, con un vocabulario ligado de 248.320 tokens. Sobre ese backbone se añade un proyector visual derivado del ViT de Qwen3.5, distribuido por separado como `mmproj` en Q8_0 (347,8 MiB) o F16 (637,3 MiB). Los cuatro LoRAs especialistas se entrenaron con PEFT y se fusionaron mediante SVD para su conversión a GGUF: `doc_mmstar_v7` (r=64), `formula_hme_v7` (r=32), `indic_ocr_v7` (r=32) y `tool_bfcl_v7` (r=64).

El trabajo técnico más destacable está en la cuantización. La variante `Q4_K_M-opt` corrige un punto ciego de `llama-quantize` con Qwen3.5, que omite `ssm_beta.weight` y no cubre el tensor fusionado `ssm_beta_alpha.weight` (2,36 MB); la build optimizada lo fija en F16, mantiene las 18 proyecciones `ssm_out` (80,2 MB) y las 6 capas de atención completa (93,6 MB) en Q8_0, y aplica un solver `BPW-V2` ponderado por activaciones sobre `ffn_down`, `ffn_gate`, `ffn_up` y `attn_qkv_gate`. La matriz de importancia se calibró con 90 chunks a ctx=1024 sobre datos held-out (12 escrituras índicas, LaTeX, JSON de facturas, esquemas `<tool_call>`, coordenadas GUI y código Python), sin solapamiento con el conjunto de test. El resultado es una reducción del 41,6% en KLD medio frente al Q4_K_M stock con idéntico tamaño en disco, y un Q6_K_XL-opt que iguala la perplejidad de Q8_0 en 1,62 GiB. Adicionalmente se incluye un drafter DFlash de 5 capas con `block_size=16` para decodificación especulativa sin pérdida.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y documentos.
- Comprensión de documentos (DocVQA) mediante el LoRA `doc_mmstar_v7`.
- OCR de expresiones matemáticas y fórmulas (OCRBench/HME) mediante `formula_hme_v7`.
- OCR de 22 escrituras índicas mediante `indic_ocr_v7`.
- Tool calling y function calling en formato BFCL mediante `tool_bfcl_v7`, con soporte de esquemas `<tool_call>`.
- Intercambio en caliente de especialistas vía `POST /lora-adapters` en aproximadamente 1 ms, con 228/228 tensores del LM y 0 capas descartadas.
- Decodificación especulativa sin pérdida emparejando cualquier GGUF objetivo con el drafter DFlash.
- Capacidades multilingües: no disponible de forma explícita; la cobertura documentada se limita a las 22 escrituras índicas del LoRA de OCR.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y albaranes en local: cargar `drishti-2b-Q4_K_M-opt.gguf` con el `mmproj` y el LoRA `doc_mmstar_v7`, y extraer campos estructurados en JSON sin salida a la nube, aprovechando el calibrado de imatrix sobre JSON de facturas.
- OCR de documentación matemática y científica: con `formula_hme_v7` activo, transcribir ecuaciones LaTeX de PDFs escaneados o capturas, útil en pipelines de publicación académica y bases de conocimiento técnico.
- Procesamiento de documentos en escrituras índicas: con `indic_ocr_v7`, digitalizar formularios y registros en devanagari, tamil, telugu y otras escrituras del conjunto de 22, en despliegues de administración pública o banca regional.
- Agentes locales con tool calling: usar `tool_bfcl_v7` para que el modelo emita llamadas a funciones conforme a esquemas BFCL en asistentes de escritorio o automatizaciones de sistema, con el especialista cambiado en caliente según la fase del flujo.
- Asistente documental multi-propósito en una sola GPU: mantener un único modelo base en VRAM y alternar entre OCR, fórmulas y tool calling según el tipo de petición, reduciendo el footprint frente a desplegar cuatro modelos separados.
- Servicio de inferencia de baja latencia en hardware consumer: con el drafter DFlash y `Q4_K_M-opt` (1,20 GiB), desplegar un endpoint de visión y OCR en una estación de trabajo con GPU de gama media.
- Extracción de datos de interfaces gráficas: el calibrado incluye coordenadas GUI, lo que permite usar el modelo para localizar elementos en capturas de pantalla dentro de flujos de automatización RPA.

## Benchmarks y rendimiento

| Variante | Tamano | PPL WikiText-2 (580 chunks) | Delta PPL vs F16 | KLD medio | KLD 99% | KLD max | Top-1 coincidente | RMS delta p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| F16 (referencia) | 3,52 GiB | 12,6082 ± 0,09349 | 0,0000 | 0,000000 | — | — | 100,000% | 0,000% |
| Q8_0 | 1,87 GiB | 12,6226 ± 0,09363 | +0,0144 | 0,001312 ± 0,000013 | 0,006920 | 0,042822 | 97,751 ± 0,116% | 0,961 ± 0,013% |
| Q6_K_XL-opt | 1,62 GiB | 12,6204 ± 0,09362 | +0,0122 | 0,002644 ± 0,000034 | 0,016040 | 0,224201 | 97,175 ± 0,130% | 1,324 ± 0,020% |
| Q4_K_M-opt | 1,20 GiB | 12,8241 ± 0,09524 | +0,2159 | 0,023501 ± 0,000271 | 0,153226 | 0,835270 | 91,581 ± 0,217% | 3,878 ± 0,071% |
| Q4_K_M stock | 1,20 GiB | 12,9812 ± 0,09655 | +0,3730 | 0,040249 ± 0,000432 | 0,250030 | 1,753358 | 89,890 ± 0,236% | 4,918 ± 0,091% |

Mediciones realizadas en NVIDIA RTX A5000 (24 GiB) con `llama-perplexity` (build 12823, `-c 512 -b 512 -ub 512 -ngl 999 -fa on`) sobre `wikitext-2-raw/wiki.test.raw`; KLD calculada sobre los primeros 64 chunks (16.320 tokens puntuados). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, DocVQA, OCRBench) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,20 GiB para el base en Q4_K_M-opt, 1,62 GiB en Q6_K_XL-opt y 1,87 GiB en Q8_0; sumar 347,8 MiB del proyector visual en Q8_0 (o 637,3 MiB en F16), 46-93 MiB por LoRA activo y 276,2 MiB del drafter DFlash si se usa decodificación especulativa. Un despliegue completo con base Q4, mmproj Q8_0, un LoRA y drafter ronda los 1,9 GiB.
- GPU recomendadas: NVIDIA RTX A5000 (24 GiB) es la plataforma de referencia de las mediciones; cualquier GPU con al menos 4 GiB libres es suficiente para el conjunto base más proyector.
- Cabe holgadamente en GPU consumer: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090, e incluso iGPU con memoria unificada suficiente.
- Opciones de despliegue: `llama.cpp` (servidor con endpoint `POST /lora-adapters`, `llama-mtmd-cli` para multimodal, `llama-perplexity` para validación) y cualquier frontend compatible con GGUF y mmproj.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; el hot-swap de LoRAs se documenta en aproximadamente 1 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Drishti-2B-GGUF | 48.365.568 (safetensors del repo) | no disponible | Apache-2.0 | GGUF + mmproj + LoRAs GGUF | Hot-swap de 4 especialistas, drafter DFlash incluido |
| Qwen3.5-2B (base) | 2B (nominal) | no disponible | no disponible | safetensors, GGUF | Modelo base sin especializacion ni LoRAs |
| Qwen3.5-2B-Dflash | no disponible | no disponible | Apache-2.0 | safetensors | Drafter de decodificación especulativa del que deriva el DFlash de Drishti |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento de Drishti-2B frente a alternativas de la misma categoría; la comparación disponible se limita a la fidelidad de cuantización interna recogida en la sección anterior.

## Limitaciones y advertencias

- El dato de "parámetros totales" de safetensors (48.365.568) no es coherente con la denominación "2B" del modelo base; conviene verificar el recuento real antes de dimensionar despliegues.
- No se documentan idiomas soportados de forma general; el multilingüismo probado se limita a las 22 escrituras índicas del LoRA de OCR.
- No hay resultados publicados de benchmarks de tareas (DocVQA, OCRBench, BFCL, MMLU), por lo que el rendimiento real en producción no está cuantificado más allá de la perplejidad y la divergencia KL.
- La longitud de contexto no se especifica; la calibración de imatrix a ctx=1024 no implica que el modelo rinda correctamente en ventanas largas.
- Los LoRAs especialistas están en F16 y deben cargarse junto al base correcto; mezclar versiones o cuantizaciones no verificadas puede degradar la calidad.
- Riesgo de alucinación inherente a modelos de 2B, especialmente en OCR de documentos degradados y en tool calling con esquemas complejos; se recomienda validación posterior en pipelines críticos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B y el drafter DFlash deben verificarse por separado para confirmar compatibilidad de términos.
- El repositorio declara 1 like y 2.313 descargas; es un release reciente (diciembre de 2026) con poca validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Welltech-AI/Drishti-2B-GGUF
- Modelo BF16: https://huggingface.co/Welltech-AI/Drishti-2B
- LoRAs especialistas: https://huggingface.co/Welltech-AI/Drishti-2B-LoRAs
- Demo interactiva: https://huggingface.co/spaces/Welltech-AI/Drishti-2B-Demo
- GitHub (código, scripts e informe técnico): https://github.com/Welltech-AI/Drishti-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Drafter origen: https://huggingface.co/taobao-mnn/Qwen3.5-2B-Dflash
