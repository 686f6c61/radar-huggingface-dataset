# Uzhi-AI/Uzhi-OCR-Luma-3.1

## Resumen

Uzhi-OCR-Luma-3.1 (v3.1.3) es un modelo de vision-lenguaje ultracompacto de 0,85 mil millones de parametros (852.985.920 segun los metadatos del Hub), desarrollado por KingdomAI (优智科技) y publicado con licencia Apache 2.0. Su proposito es el analisis de documentos: convierte imagenes de paginas, PDF escaneados y fotografias de movil en Markdown limpio, tablas HTML y formulas LaTeX, con soporte para orden de lectura y coordenadas a nivel de bloque.

El modelo se construye sobre la arquitectura `Qwen3_5ForConditionalGeneration` y se sirve con vLLM en un unico checkpoint BF16 de 1,7 GB (el repositorio completo ocupa 3,4 GB). Su rasgo diferencial es una arquitectura adaptativa de "1.5 etapas": las paginas rutinarias se resuelven en una sola pasada de pagina completa (entre 10 y 20 veces menos llamadas al VLM que los pipelines estrictos de dos etapas), mientras que las tablas complejas, las tablas rotadas, las fotos inclinadas o borrosas y las formulas dificiles activan verificacion y reparacion visual dirigidas.

Es relevante ahora porque el autor declara el primer puesto en el leaderboard oficial de OmniDocBench v1.6 con un 97,52 % global, por delante de PaddleOCR-VL-1.8 (97,43 %), con un modelo de menos de mil millones de parametros y licencia permisiva, lo que reduce drasticamente el coste de despliegue en pipelines de RAG empresarial y digitalizacion masiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje `Qwen3_5ForConditionalGeneration` (transformer multimodal, pipeline image-text-to-text) |
| Parametros totales | 852.985.920 (0,85 B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 32.768 tokens (`--max-model-len 32768` en la configuracion de vLLM del autor) |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16; no se documentan variantes GGUF o AWQ) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo es un VLM de tipo image-text-to-text construido sobre `Qwen3_5ForConditionalGeneration`, con 0,85 B de parametros en BF16. La innovacion principal es la arquitectura de analisis adaptativa denominada "1.5-Stage": un camino rapido de una sola pasada resuelve las paginas rutinarias y, solo cuando el contenido lo exige (tablas densas, tablas rotadas, fotos de camara con inclinacion o desenfoque, formulas complejas), se disparan pasos adicionales de verificacion visual y reparacion. Existe ademas un modo opcional `--pipeline-mode pure_1pass` para forzar una unica pasada. La salida incluye Markdown limpio, tablas en HTML, formulas en LaTeX y coordenadas de las cuatro esquinas a nivel de bloque junto con el orden de lectura.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. El autor menciona evaluaciones reproducibles con datasets y scripts oficiales sin modificar, y recomienda ejecutar los scripts publicos de reproduccion en `docs/evaluation.md` del repositorio de GitHub.

## Capacidades

- Reconocimiento optico de caracteres (OCR) y analisis de documentos sobre imagenes, PDF escaneados y fotografias de movil.
- Conversion de PDF a Markdown, con tablas en HTML y formulas en LaTeX.
- Extraccion de estructura de tablas: TEDS y estructura de tabla evaluadas en OmniDocBench y DP-Bench.
- Orden de lectura en documentos de varias columnas y trazabilidad con coordenadas de las cuatro esquinas a nivel de bloque.
- Extraccion de datos de graficos y diagramas (evaluada en FinChart-120 con 94,69 %).
- Manejo de degradaciones fisicas: escaneos, iluminacion desigual, fotos de pantalla, curvatura de pagina, inclinacion, desenfoque y sellos rojos.
- Texto manuscrito y multiescritura (evaluado en CC-OCR Doc).
- Modo de abstencion en paginas limpias ("clean-page abstention protection") para evitar extracciones espurias.
- Capacidad conversacional segun los tags del Hub.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion masiva de archivo y PDF historicos: el modelo procesa PDF de varias paginas, texto diminuto y escaneos antiguos (83,30 % macro en olmOCR-Bench, 1.403 PDF), y su camino rapido de una pasada reduce el coste por pagina entre 10 y 20 veces frente a pipelines de dos etapas.
- RAG empresarial de alta吞吐: con 32.768 tokens de contexto, 0,85 B de parametros y servicio en vLLM con `--max-num-seqs 64` y prefix caching, se puede indexar un gran volumen de contratos e informes en Markdown estructurado sin depender de GPUs de gama alta.
- Captura de documentos con movil: las fotos de camara con inclinacion, curvatura, iluminacion desigual o desenfoque estan cubiertas por Real5-OmniDocBench (95,57 %, +0,90 pp sobre PaddleOCR-VL-1.8), lo que lo hace adecuado para aplicaciones de campo o inspeccion.
- Procesamiento de documentos financieros borrosos o con sellos rojos: alcanza 98,78 % NumF1 en FinBlur-40 (+8,42 pp sobre MinerU2.5-Pro), util para estados de cuenta, justificantes y expedientes sellados.
- Extraccion de datos de graficos y diagramas a tablas: 94,69 % en FinChart-120, aplicable a informes anuales y presentaciones de resultados.
- Analisis de articulos academicos y examenes: OmniDocBench v1.6 cubre papers, libros de texto, periodicos, examenes y apuntes con formulas y orden de lectura (Formula CDM 98,81 %, RO 0,1074).
- Auditoria con trazabilidad: las coordenadas de las cuatro esquinas a nivel de bloque permiten resaltar en la imagen original la region de la que procede cada fragmento de Markdown, util en revision de contratos y cumplimiento normativo.

## Benchmarks y rendimiento

Resultados autoevaluados por el autor con datasets y scripts oficiales sin modificar (segun la model card, fecha de referencia 8 de diciembre de 2026):

| Benchmark | Metrica | Uzhi-OCR-Luma-3.1 | Referencia comparada | Diferencia |
|---|---|---|---|---|
| OmniDocBench v1.6 (1.651 paginas) | Global | 97,52 % (97,5213 %) | PaddleOCR-VL-1.8: 97,43 % | +0,09 pp |
| OmniDocBench v1.6 | Text Edit | 0,0231 | no disponible | no disponible |
| OmniDocBench v1.6 | Formula CDM | 98,81 % | no disponible | no disponible |
| OmniDocBench v1.6 | Table TEDS | 96,07 % | no disponible | no disponible |
| OmniDocBench v1.6 | Table Struct | 98,15 % | no disponible | no disponible |
| OmniDocBench v1.6 | Reading Order (RO) | 0,1074 | no disponible | no disponible |
| Real5-OmniDocBench (6.775 imagenes) | Global | 95,57 % | PaddleOCR-VL-1.8: 94,67 %; MinerU2.5-Pro: 90,32 % | +0,90 pp; +5,25 pp |
| DP-Bench (200 paginas) | Text NID | 97,84 % | Upstage Document Parse Enhanced: 96,62 % | +1,22 pp |
| DP-Bench | Table TEDS | 97,81 % | no disponible | no disponible |
| DP-Bench | Table Struct TEDS-S | 98,47 % | no disponible | no disponible |
| olmOCR-Bench (1.403 PDF) | Macro / Micro | 83,30 % / 87,10 % | olmOCR-2-7B: 82,40 % | +0,90 pp |
| CC-OCR Doc (800 imagenes) | Global (10 subconjuntos) | 73,68 % (80,90 % en 9 subconjuntos OCR) | MinerU2.5-Pro: 67,35 % | +6,33 pp |
| FinBlur-40 | NumF1 | 98,78 % | MinerU2.5-Pro: 90,36 % | +8,42 pp |
| FinChart-120 | no especificada | 94,69 % | no disponible | no disponible |

El autor indica que el resultado de OmniDocBench v1.6 esta verificado y listado como numero 1 en el leaderboard oficial (Issue #289 del repositorio de OmniDocBench). El resto de cifras son autoevaluaciones del autor, no verificaciones independientes.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 1,7 GB en BF16 solo para los pesos; con cache KV para 32.768 tokens y lotes concurrentes, el consumo real dependera del `--max-num-seqs` configurado (el autor usa 64).
- GPU recomendadas: el modelo cabe con holgura en cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4070, RTX 4090); tambien es adecuado para A10, L4, L40S, A100 y H100 en despliegues de alta concurrencia.
- Si cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 8 GB de VRAM o mas, incluidos portatiles con GPU dedicada.
- Opciones de despliegue: vLLM (contenedor fijado `vllm/vllm-openai:v0.17.1`, `--dtype bfloat16`, `--attention-backend FLASH_ATTN`, `--enable-prefix-caching`, `--trust-remote-code`), libreria transformers. No se documentan GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no se publican cifras concretas. El autor afirma que el camino rapido de una pasada reduce entre 10 y 20 veces el numero de llamadas al VLM frente a pipelines de dos etapas, y que la evaluacion en Real5-OmniDocBench se completo con 0 timeouts en arranque en frio.
- Nota de reproducibilidad: el autor recomienda `VLLM_BATCH_INVARIANT=1` para atencion determinista e invariante por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-OCR-Luma-3.1 | 0,85 B | 1.5-Stage, un solo modelo | 32.768 tokens | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Uzhi-OCR-Prism-3.2 | 1,2 B | 2-Stage, especialista en tablas complejas y SMILES quimicos | no disponible | no disponible en la informacion | Hugging Face, GitHub |
| PaddleOCR-VL-1.8 | no disponible | no disponible | no disponible | no disponible | no disponible |
| MinerU2.5-Pro | no disponible | no disponible | no disponible | no disponible | no disponible |
| olmOCR-2-7B | 7 B | OCR de PDF | no disponible | no disponible | no disponible |

Segun la guia del propio autor, Luma-3.1 se orienta a velocidad, resistencia a degradaciones, finanzas, graficos y extraccion de valores, mientras que Prism-3.2 (1,2 B, unas 2,8 GB en BF16) apunta a precision maxima en tablas densas y PDF nativos, con coordenadas a nivel de celda y 14 clases semanticas de celda. Frente a olmOCR-2-7B, Luma-3.1 obtiene +0,90 pp en olmOCR-Bench con un octavo de los parametros; frente a PaddleOCR-VL-1.8, +0,09 pp en OmniDocBench v1.6 y +0,90 pp en Real5-OmniDocBench. Los datos de parametros, contexto y licencia de los modelos de terceros no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otras lenguas no esta documentado.
- Sesgos: no se publica informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Alucinacion: no hay datos especificos; el modelo incluye un mecanismo de abstencion en paginas limpias, pero no se cuantifica su tasa de falsos positivos o negativos.
- Evaluacion: la mayoria de las cifras son autoevaluaciones del autor; solo el resultado de OmniDocBench v1.6 figura como verificado en el leaderboard oficial. Conviene reproducir las evaluaciones con documentos propios.
- Licencia: Apache 2.0 permite uso comercial, pero el despliegue con vLLM requiere `--trust-remote-code`, lo que implica ejecutar codigo remoto del repositorio; conviene auditar el codigo antes de llevarlo a produccion.
- Dependencia de version: el autor fija el contenedor `vllm/vllm-openai:v0.17.1` y la variable `VLLM_BATCH_INVARIANT=1`; otras versiones de vLLM pueden alterar los resultados.
- Formato de salida: no se documenta salida JSON estructurada ni coordenadas a nivel de celda (esa capacidad corresponde a Prism-3.2), lo que limita la trazabilidad fina en tablas.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni soporte para Ollama o llama.cpp, lo que restringe el despliegue en entornos sin vLLM o transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
- GitHub del proyecto: https://github.com/Uzhi-AI/uzhi-ocr-luma
- Documentacion de evaluacion: https://github.com/Uzhi-AI/uzhi-ocr-luma/blob/main/docs/evaluation.md
- ModelScope: https://modelscope.cn/models/Uzhi-AI/Uzhi-OCR-Luma-3.1
- Modelo hermano Uzhi-OCR-Prism-3.2: https://github.com/Uzhi-AI/uzhi-ocr-prism
- Hugging Face de Prism-3.2: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Prism-3.2
- Leaderboard de OmniDocBench: https://github.com/opendatalab/OmniDocBench#leaderboard
- Issue #289 de OmniDocBench (verificacion del resultado): https://github.com/opendatalab/OmniDocBench/issues/289
- Organizacion KingdomAI: https://github.com/Uzhi-AI
