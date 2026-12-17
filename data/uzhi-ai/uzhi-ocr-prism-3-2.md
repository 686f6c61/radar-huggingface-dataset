# Uzhi-AI/Uzhi-OCR-Prism-3.2

## Resumen

Uzhi-OCR-Prism-3.2 es un modelo de vision-lenguaje (VLM) de 1.415 millones de parametros (1,2B segun el autor) especializado en parsing de documentos, desarrollado por Uzhi-AI (KingdomAI / 优智科技) y publicado bajo licencia Apache 2.0. Convierte PDFs, escaneos, estados financieros, articulos academicos, formulas quimicas y fotografias en Markdown y JSON estructurados y trazables, con coordenadas de bloque y de celda para atribucion de fuentes en pipelines de RAG y agentes.

Se construye sobre la arquitectura open source de Qwen vision-lenguaje (`Qwen2.5-VL` como codificador visual y un decodificador de lenguaje de 28 capas tipo Qwen3), con un diseno unificado en dos etapas: analisis de layout de pagina completa, reconstruccion del orden de lectura y reconocimiento de alta resolucion por region, todo en un unico checkpoint de unos 2,8 GB sin detector de layout externo. Es relevante porque ofrece una alternativa ligera y de licencia permisiva para digitalizacion documental de alta precision, con soporte nativo de tablas fusionadas, LaTeX, SMILES quimicos y despliegue tanto en GPU NVIDIA CUDA como en aceleradores Huawei Ascend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2_5_VLForConditionalGeneration (ViT de 32 capas + LLM de 28 capas, embeddings atados) |
| Parametros totales | 1.415.072.768 (1,2B segun el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (valor de `--max-model-len` recomendado por el autor) |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | zh, en, ja, ko, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 701 tensores, SHA-256 `8f8d497ee492779db12536c70225defdf8779c118ba6dda31f7b4698133d19d9`) |

## Arquitectura y entrenamiento

La arquitectura es un VLM transformer con codificador visual ViT de 32 capas y decodificador de lenguaje de 28 capas, implementado como `Qwen2_5_VLForConditionalGeneration` con embeddings atados. El checkpoint contiene 701 tensores y 1.415.072.768 parametros en `bfloat16`, con un tamano de repositorio de 2,8 GB. El diseno del autor se presenta como "unified two-stage parsing": un mismo juego de pesos realiza analisis de layout, reconstruccion del orden de lectura y reconocimiento por region a alta resolucion, sin necesidad de un detector de layout externo.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documentan mecanismos de produccion como un guard de consistencia multilingue de escritura, recuperacion de bucles de repeticion, procesamiento en streaming de PDF y aislamiento de fallos por pagina, asi como la exportacion a los ecosistemas vLLM y Transformers sin conversion para GPUs NVIDIA CUDA y aceleradores Huawei Ascend.

## Capacidades

- Generacion de texto estructurado (Markdown y JSON) a partir de imagenes de documentos y PDFs.
- Analisis de layout de pagina completa y reconstruccion del orden de lectura.
- Reconocimiento de tablas complejas con celdas fusionadas, salida HTML con 14 tipos de datos de celda estructurados y fusion de tablas entre paginas.
- Reconocimiento de formulas matematicas en LaTeX.
- Reconocimiento nativo de formulas quimicas en formato SMILES.
- Trazabilidad a nivel de bloque y de celda con coordenadas de delimitacion (bounding boxes) para atribucion de fuentes.
- Soporte multilingue (zh, en, ja, ko y otros) con guard de consistencia de escritura.
- Procesamiento en streaming de PDF y aislamiento de fallos por pagina.
- Compatibilidad con vLLM y Transformers; endpoints compatibles con Text Generation Inference.
- Soporte de tool calling / function calling y de razonamiento multi-paso en agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de PDFs para RAG: el modelo convierte documentos completos en Markdown y JSON con coordenadas de bloque, lo que permite construir indices vectoriales con citacion exacta de la fuente en cada fragmento recuperado.
- Extraccion de estados financieros: con 93,02% de NumF1 en FinBlur-40 y 91,71% en FinChart-60 (plugin de graficos), es adecuado para procesar informes financieros escaneados o borrosos y extraer cifras tabuladas con trazabilidad por celda.
- Reconocimiento de tablas complejas en informes tecnicos: su salida HTML con 14 tipos de celda y fusion entre paginas lo hace util para reconstruir tablas con celdas combinadas de documentos multi-pagina.
- Conversion de articulos academicos a LaTeX y Markdown: el 98,29% de CDM en formulas de OmniDocBench v1.6_full lo posiciona para extraer ecuaciones matematicas de papers y preservar su notacion.
- Procesamiento de literatura quimica: el reconocimiento nativo de SMILES permite extraer estructuras moleculares de imagenes de patentes y articulos para bases de datos quimicas.
- Pipelines de agentes documentales: la salida JSON estructurada y trazable, junto con el procesamiento en streaming y el aislamiento de fallos por pagina, facilita integrarlo en flujos agenticos que deben citar la pagina y celda de origen.
- Despliegue en infraestructura no NVIDIA: al ejecutarse sin conversion en aceleradores Huawei Ascend, es una opcion para entornos con restricciones de suministro de GPU CUDA.
- Digitalizacion multilingue de documentos asiaticos y europeos: el soporte de zh, en, ja y ko con guard de consistencia de escritura cubre corpus mixtos sin segmentacion previa por idioma.

## Benchmarks y rendimiento

Resultados de autoevaluacion interna del autor con datasets y scripts oficiales sin modificar:

| Benchmark | Metrica | Resultado |
|---|---|---|
| OmniDocBench v1.6_full (1.651 paginas) | Overall | 97,79% |
| OmniDocBench v1.6_full | Text Edit | 0,0276 |
| OmniDocBench v1.6_full | Formula CDM | 98,29% |
| OmniDocBench v1.6_full | Table TEDS | 97,85% |
| OmniDocBench v1.6_full | Table Struct TEDS-S | 98,77% |
| OmniDocBench v1.6_full | Reading Order | 0,1177 |
| DP-Bench (200 paginas) | Text NID | 97,27% |
| DP-Bench | Table TEDS | 96,83% |
| DP-Bench | Table Struct TEDS-S | 97,44% |
| CC-OCR Doc (800 imagenes, 10 subconjuntos) | Media global | 69,01% |
| olmOCR-Bench (1.403 PDFs) | Macro | 80,75% |
| Real5-OmniDocBench (243 paginas) | - | 89,97% |
| Wild-1.350 | - | 91,38% |
| FinBlur-40 | NumF1 | 93,02% |
| FinChart-60 (plugin de graficos) | - | 91,71% |

Comparativa con el modelo hermano de la misma familia, segun datos del autor:

| Modelo | Parametros | Arquitectura | OmniDocBench | Real5-OmniDocBench | DP-Bench |
|---|---|---|---|---|---|
| Uzhi-OCR-Prism-3.2 | 1,2B | Unified Two-Stage | 97,79% | 89,97% | 97,27% |
| Uzhi-OCR-Luma-3.1 | 0,85B | 1.5-Stage | 97,52% (puesto 1 oficial) | 95,57% | 98,04% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos de 1,415B en `bfloat16` (unos 2,8 GB de checkpoint) la inferencia requiere aproximadamente 3-4 GB de VRAM mas el overhead del codificador visual y del KV cache para 16.384 tokens de contexto.
- GPU recomendadas: NVIDIA con CUDA (el autor no especifica modelos concretos) y aceleradores Huawei Ascend y domesticos sin conversion de pesos.
- GPU de consumo: por el tamano del checkpoint (2,8 GB), es plausible en GPUs de consumo con 8 GB o mas de VRAM, aunque el autor no publica requisitos oficiales ni resultados en tarjetas concretas.
- Opciones de despliegue: vLLM (recomendado por el autor para produccion, con `--dtype bfloat16 --max-model-len 16384`), Transformers, y endpoints compatibles con Text Generation Inference. El CLI `uzhi-ocr` se conecta a un servidor vLLM via API OpenAI-compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OmniDocBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-OCR-Prism-3.2 | 1,2B | 16.384 tokens | 97,79% | Apache 2.0 | Hugging Face, ModelScope |
| Uzhi-OCR-Luma-3.1 | 0,85B | no disponible | 97,52% | no disponible en esta ficha | Hugging Face |
| Uzhi-OCR-Zero | no disponible | no disponible | no disponible | no disponible | Proximamente |

No se dispone en la informacion proporcionada de datos comparativos frente a otros modelos OCR/VLM de terceros (por ejemplo, de familias como Qwen2.5-VL o modelos especializados de parsing documental).

## Limitaciones y advertencias

- Los benchmarks presentados son autoevaluaciones internas del autor; no se indica una evaluacion independiente de terceros.
- El modelo esta orientado a documentos y no se documentan capacidades de razonamiento general, codigo o conversacion abierta.
- El contexto maximo recomendado es de 16.384 tokens; documentos muy largos deben procesarse por paginas o en streaming.
- El soporte de idiomas se limita a zh, en, ja, ko y multilingue generico; no se detalla cobertura para otras lenguas.
- La model card no detalla sesgos conocidos ni tasas de alucinacion; el riesgo de alucinacion en OCR existe especialmente en imagenes de baja calidad, aunque el autor cita mecanismos de recuperacion de bucles y aislamiento de fallos por pagina.
- La licencia Apache 2.0 permite uso comercial, pero se remite a `LICENSE` y `NOTICE` para condiciones adicionales.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue en entornos de baja memoria requiere cuantizacion manual no validada por el autor.
- El modelo depende del codigo personalizado `custom_code` de la arquitectura Qwen2.5-VL; las versiones de Transformers y vLLM deben ser compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Prism-3.2
- ModelScope: https://modelscope.cn/models/Uzhi-AI/Uzhi-OCR-Prism-3.2
- GitHub del modelo: https://github.com/Uzhi-AI/uzhi-ocr-prism
- Documentacion de evaluacion: https://github.com/Uzhi-AI/uzhi-ocr-prism/blob/main/docs/evaluation.md
- Organizacion GitHub: https://github.com/Uzhi-AI
- Modelo hermano Uzhi-OCR-Luma-3.1: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
- GitHub de Luma: https://github.com/Uzhi-AI/uzhi-ocr-luma
- Issue de reproduccion oficial de OmniDocBench: https://github.com/opendatalab/OmniDocBench/issues/288
