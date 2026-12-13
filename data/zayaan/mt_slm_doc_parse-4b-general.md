# Zayaan/mt_slm_doc_parse-4b-general

## Resumen

`mt_slm_doc_parse-4b-general` es un ajuste fino de tipo vision-lenguaje desarrollado por el usuario Zayaan a partir de `Qwen/Qwen3.5-4B`, orientado especificamente a la extraccion estructurada de informacion en documentos. El modelo transforma imagenes de documentos (facturas, formularios, tablas, graficos, paginas escaneadas) en representaciones estructuradas como tablas HTML, diagramas Mermaid, LaTeX o coordenadas de bounding boxes, y esta pensado para la competicion Bittensor Subnet 129 Arena 2, perfil `P1` / `mt-5`.

El modelo conserva la arquitectura completa del Qwen3.5-4B original (incluida la torre de vision y las cabezas `mtp.*`), con 4.659.865.088 parametros totales y pesos en bf16. El ajuste se realizo mediante LoRA sobre todas las capas lineales (vision y lenguaje) y posteriormente se fusiono en float32 y se convirtio a bf16 puro, preservando los 738 tensores originales con nombres y formas exactas.

Su relevancia radica en que combina tres tareas de inteligencia documental en un solo modelo: parsing de layout y tablas, grounding pixel-exacto de campos y clasificacion/segmentacion de documentos multi-pagina. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo tiene cero descargas y cero likes en el Hub, lo que sugiere que es un artefacto reciente de competicion sin validacion externa publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-4B), con torre de vision y cabezas `mtp.*` |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y aplica un ajuste en tres etapas. La etapa 1 consistio en un LoRA all-linear sobre vision y lenguaje (`r=64`, `alpha=128`, 156,1 M parametros entrenables, un 3,33 % del total) sobre 10.677 ejemplos multi-tarea que combinan `allenai/olmOCR-mix-1025` con scan twins, el split de entrenamiento de `opendatalab/OmniDocBench`, `naver-clova-ix/cord-v2`, `nielsr/funsd-layoutlmv3` con grounding pixel-exacto y datos sinteticos de tablas HTML, graficos, ecuaciones y bundles multi-pagina. Se uso entropia cruzada ponderada por frontera y solo sobre tokens del asistente, con pesos de `3.0x` para tokens estructurales de tablas HTML, `2.3x` para tokens LaTeX/graficos/comentarios/checkboxes y `4.0x` para el token EOS `im_end`.

La etapa 2 (ceiling polish) trabajo sobre 12.170 ejemplos hard-mined con tablas HTML compactas sin indentacion, tablas columnares sin bordes, checkboxes, diagramas Mermaid, grounding multi-linea `[x, y, w, h]` y ejemplos combinados de Split+Classify (`lr=4e-5` coseno, 320 pasos). La etapa 3 alineo el modelo con 18.078 ejemplos derivados del dataset oficial `microtensor-io/doc-parse-4b-general`, incluyendo `DocLayNet`, `PubTables-1M`, `ChartNet`, `SynthChartNet`, listas largas de SEC 10-Q con extraccion por chunks, needle-in-haystack sobre Federal Register/PMC/arXiv, formularios densos de CORD-v2, packets multi-documento y grounding multi-linea (`lr=5e-5` coseno, 420 pasos, 90 % de prompt especialista verbatim de PR #54). Finalmente, los deltas LoRA de las tres etapas se fusionaron en float32 y se aplicaron directamente sobre los shards safetensors originales en bf16 puro.

## Capacidades

- Parsing de documentos a tablas HTML, incluyendo tablas compactas sin indentacion y tablas columnares sin bordes.
- Extraccion de ecuaciones y contenido matematico en LaTeX.
- Generacion de diagramas Mermaid a partir de graficos e imagenes.
- Grounding pixel-exacto multi-linea de campos mediante coordenadas `[x, y, w, h]`.
- Deteccion de checkboxes y estados marcados (`[x]` / `[ ]`).
- Clasificacion y segmentacion de documentos multi-pagina (tarea Split+Classify sobre `packets.jsonl`).
- Extraccion de listas largas y needle-in-haystack en documentos extensos (SEC 10-Q, Federal Register, PMC, arXiv).
- Procesamiento de formularios densos (CORD-v2).
- Capacidades de vision-lenguaje heredadas del Qwen3.5-4B base.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede convertir imagenes de facturas en tablas HTML estructuradas, aprovechando el entrenamiento sobre CORD-v2 y tablas sin bordes para extraer lineas de concepto, importes e impuestos.
- Extraccion de tablas financieras de informes SEC 10-Q: gracias al entrenamiento con listas largas y extraccion por chunks, puede procesar secciones extensas de estados financieros y devolver tablas HTML normalizadas.
- Grounding de campos en formularios escaneados: el modelo devuelve coordenadas `[x, y, w, h]` pixel-exactas para cada campo, lo que permite integrarlo en pipelines de OCR con verificacion visual o anotacion automatica.
- Conversion de graficos a diagramas Mermaid: a partir de imagenes de diagramas de flujo o charts, genera representacion Mermaid editable, util para documentacion tecnica y wikis internas.
- Clasificacion y separacion de packets multi-documento: en entornos de back office (seguros, legal, administracion) puede segmentar un PDF escaneado con varios documentos en sus componentes y clasificar cada uno.
- Extraccion de ecuaciones en articulos cientificos: convierte formulas de papers arXiv o PMC a LaTeX, facilitando su reutilizacion en publicaciones o bases de conocimiento.
- Procesamiento de formularios administrativos densos: con el entrenamiento sobre formularios CORD-v2 y field rules, puede extraer campos clave de formularios complejos para automatizar la entrada de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 16-24 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque no se han publicado versiones GGUF oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para produccion; RTX 4090 (24 GB) viable en bf16 para inferencia con contexto limitado.
- GPU de consumo: cabe en RTX 4090 y potencialmente en RTX 3090 (24 GB) en bf16; en GPUs de 12-16 GB requeriria cuantizacion, no publicada oficialmente.
- Opciones de despliegue: vLLM, TGI o transformers con soporte de vision; llama.cpp/Ollama requeririan conversion a GGUF no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Zayaan/mt_slm_doc_parse-4b-general` | 4,66 B | no disponible | Document intelligence (tablas, grounding, clasificacion) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-4B` (base) | ~4 B | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| `allenai/olmOCR` (referencia de datos) | no disponible | no disponible | OCR y parsing documental | no disponible en la informacion | Hugging Face |
| `naver-clova-ix/donut-base` (referencia de datos) | ~0,2 B | no disponible | Parsing de documentos | no disponible en la informacion | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible porque el autor no publica benchmarks ni metricas de evaluacion.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes ni benchmarks; el rendimiento real en produccion es desconocido.
- El modelo tiene cero descargas y cero likes en el Hub, lo que indica ausencia de validacion por parte de la comunidad.
- No se especifican los idiomas soportados; aunque herede el multilingueismo del Qwen3.5-4B base, no hay confirmacion para tareas de parsing documental en castellano.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos largos.
- Riesgo de alucinacion en tablas y grounding: el ajuste con pesos de perdida agresivos en tokens estructurales puede producir tablas HTML sintacticamente validas pero con contenido inventado si la imagen es de baja calidad.
- El modelo esta especializado en tareas de document intelligence; su rendimiento en conversacion general o codigo puede haberse degradado respecto al base.
- No hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de los datasets de entrenamiento (olmOCR, OmniDocBench, CORD-v2, DocLayNet, PubTables-1M) para uso comercial.
- El modelo se creo para una competicion concreta (Bittensor Subnet 129 Arena 2) y su mantenimiento futuro no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Zayaan/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de alineacion: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general
- Dataset olmOCR: https://huggingface.co/datasets/allenai/olmOCR-mix-1025
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd-layoutlmv3
- Dataset DocLayNet: no disponible como enlace directo en la informacion
- Dataset PubTables-1M: no disponible como enlace directo en la informacion
