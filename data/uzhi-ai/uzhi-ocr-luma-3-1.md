# Uzhi-AI/Uzhi-OCR-Luma-3.1

## Resumen

Uzhi-OCR-Luma-3.1 es un modelo de visión-lenguaje ultracompacto (0,85 mil millones de parámetros en BF16, aproximadamente 1,7 GB) especializado en el parseo de documentos. Lo desarrolla KingdomAI (优智科技) bajo licencia Apache 2.0 y se distribuye a través de Hugging Face y ModelScope. Su propósito es convertir imágenes de documentos y PDF en Markdown limpio, con tablas en HTML, fórmulas en LaTeX y coordenadas de bloque, cubriendo el caso de uso de digitalización documental y RAG empresarial.

El modelo se construye sobre la arquitectura Qwen3_5ForConditionalGeneration y se presenta como un parser de documentos de "1,5 etapas": las páginas rutinarias se resuelven en una sola pasada de página completa, mientras que las tablas complejas, las tablas rotadas, las fotos de cámara con inclinación o desenfoque y las fórmulas difíciles activan de forma automática una verificación y reparación visual selectiva. Según el autor, esto reduce entre 10 y 20 veces el número de llamadas al VLM respecto a los pipelines estrictamente de dos etapas, manteniendo la precisión en los casos difíciles.

Es relevante ahora porque compite en la categoría de parsers documentales de código abierto con modelos mucho más grandes, como PaddleOCR-VL o olmOCR, y lo hace con un checkpoint que cabe en una sola GPU de consumo. El autor publica evaluaciones propias sobre OmniDocBench v1.6, Real5-OmniDocBench, DP-Bench, olmOCR-Bench, CC-OCR y conjuntos financieros, con resultados que sitúan al modelo por delante de varias alternativas en esos conjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3_5ForConditionalGeneration), parser de documentos de 1,5 etapas |
| Parametros totales | 852.985.920 (0,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (max-model-len configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); compatible con vLLM |
| Tamano del repo | 3,4 GB |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-08 |
| Fecha de actualizacion | 2026-12-11 |
| Descargas | 142 |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje construido sobre `Qwen3_5ForConditionalGeneration`, con un total de 852.985.920 parametros y pesos en BF16 de aproximadamente 1,7 GB. La innovacion central es la arquitectura de parseo de "1,5 etapas": un camino rapido de una sola pasada para paginas rutinarias y un disparador automatico de verificacion y reparacion visual dirigida para tablas complejas, tablas rotadas, fotos de camara con inclinacion, desenfoque o curvatura, y formulas dificiles. El autor indica que esto supone entre 10 y 20 veces menos llamadas al VLM que los pipelines de dos etapas, con un modo opcional `--pipeline-mode pure_1pass` para maxima velocidad.

La salida del modelo es Markdown limpio con tablas en HTML, formulas en LaTeX y coordenadas de cuatro esquinas a nivel de bloque, ademas de orden de lectura. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El despliegue recomendado usa vLLM v0.17.1 con atencion invariante por lotes (`VLLM_BATCH_INVARIANT=1`), `--attention-backend FLASH_ATTN`, cache de prefijos y `--trust-remote-code`.

## Capacidades

- Parseo de documentos a Markdown: conversion de imagenes y PDF a Markdown limpio con tablas en HTML y formulas en LaTeX.
- Estructura de tablas: extraccion de estructura de tablas complejas, tablas rotadas y tablas densas, con TEDS y estructura reportados por el autor.
- Orden de lectura: reconstruccion del orden de lectura en documentos multi-columna y periodicos.
- Coordenadas a nivel de bloque: salida de coordenadas de cuatro esquinas y orden de lectura para trazabilidad.
- Robustez ante degradaciones fisicas: fotos de movil, iluminacion desigual, fotos de pantalla, curvatura de pagina, inclinacion y desenfoque.
- Documentos financieros: extraccion de cifras en documentos financieros con sellos rojos y desenfoque, con abstención limpia en paginas sin contenido relevante.
- Graficos: extraccion de datos de graficos a formato tabular.
- Multi-script y escritura manual: cobertura de texto multilingue y manuscrito segun los conjuntos evaluados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y chino segun la model card.

## Casos de uso

- Digitalizacion masiva de PDF corporativos para RAG: el modelo convierte lotes de PDF en Markdown con tablas y formulas, y su camino rapido de una sola pasada reduce las llamadas al VLM entre 10 y 20 veces, lo que abarata el procesamiento de grandes volumenes.
- Procesamiento de facturas y estados financieros: el conjunto FinBlur-40 reporta 98,78 % de NumF1 en documentos financieros con desenfoque y sellos rojos, adecuado para pipelines de contabilidad que necesitan extraer cifras con tolerancia a degradaciones.
- Captura de documentos con movil: el conjunto Real5-OmniDocBench cubre fotos de camara, iluminacion desigual y curvatura de pagina, por lo que el modelo sirve para aplicaciones moviles de escaneo que reciben imagenes no controladas.
- Extraccion de tablas en informes y prospectos: con TEDS de tabla de 96,24 % en OmniDocBench y 97,81 % en DP-Bench, es util para convertir tablas de informes financieros y academicos en HTML estructurado.
- Conversion de articulos academicos y libros de texto: cubre formulas (CDM 98,77 %), orden de lectura y texto en papers, libros y examenes, lo que facilita la construccion de corpus academicos digitalizados.
- Digitalizacion de archivos historicos y escaneos antiguos: el conjunto olmOCR-Bench (1.403 PDF) reporta 83,30 % macro, con cobertura de texto pequeno, escaneos antiguos y matematicas de arXiv, adecuado para archivos y hemerotecas.
- Extraccion de datos de graficos para analisis: el conjunto FinChart-120 reporta 94,69 %, lo que permite convertir graficos de informes en tablas procesables por herramientas de analisis.
- Atencion al cliente con documentos adjuntos: el modelo puede transformar contratos y reclamaciones escaneadas en texto estructurado con coordenadas de bloque, lo que facilita la trazabilidad en flujos de soporte.

## Benchmarks y rendimiento

Resultados de autoevaluacion publicados por el autor (datos de la model card, no verificados de forma independiente):

| Benchmark | Metrica | Uzhi-OCR-Luma-3.1 | Referencia comparada |
|---|---|---|---|
| OmniDocBench v1.6 (1.651 paginas) | Overall | 97,56 % | PaddleOCR-VL-1.8: 97,44 % (+0,12 pp) |
| OmniDocBench v1.6 | Text | 97,68 % | no disponible |
| OmniDocBench v1.6 | Formula CDM | 98,77 % | no disponible |
| OmniDocBench v1.6 | Table TEDS | 96,24 % | no disponible |
| OmniDocBench v1.6 | Table Struct | 98,29 % | no disponible |
| OmniDocBench v1.6 | RO | 0,1078 | no disponible |
| Real5-OmniDocBench (243 paginas) | Overall | 95,57 % | PaddleOCR-VL-1.8: 94,67 % (+0,90 pp); MinerU2.5-Pro: 90,32 % (+5,25 pp) |
| DP-Bench (200 paginas) | Text NID | 97,84 % | Upstage Document Parse Enhanced: 96,62 % (+1,22 pp) |
| DP-Bench | Table TEDS | 97,81 % | no disponible |
| DP-Bench | Table Struct TEDS-S | 98,47 % | no disponible |
| olmOCR-Bench (1.403 PDF) | Macro | 83,30 % | olmOCR-2-7B: 82,40 % (+0,90 pp) |
| olmOCR-Bench | Micro | 87,10 % | no disponible |
| CC-OCR Doc (800 imagenes) | Overall (10 subconjuntos) | 73,68 % | MinerU2.5-Pro: 67,35 % (+6,33 pp) |
| CC-OCR Doc | 9 subconjuntos OCR | 80,90 % | no disponible |
| FinBlur-40 | NumF1 | 98,78 % | MinerU2.5-Pro: 90,36 % (+8,42 pp) |
| FinChart-120 | Overall | 94,69 % | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB de pesos en BF16, mas la memoria del runtime de vLLM y la cache KV; con 32.768 tokens de contexto y `--max-num-seqs 64` conviene reservar varios GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 en modo single-stream; para el despliegue con vLLM y lotes grandes se recomienda A100, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que se ajuste el tamano de lote y la longitud maxima.
- Opciones de despliegue: vLLM v0.17.1 (contenedor oficial `vllm/vllm-openai:v0.17.1`), transformers, y el CLI `uzhi-ocr-luma` del repositorio GitHub; no se documenta soporte de llama.cpp u Ollama en la informacion disponible.
- Parametros de despliegue recomendados: `--dtype bfloat16`, `--max-model-len 32768`, `--max-num-seqs 64`, `--attention-backend FLASH_ATTN`, `--enable-prefix-caching`, `--trust-remote-code`, `--limit-mm-per-prompt '{"image":1,"video":0}'` y `VLLM_BATCH_INVARIANT=1`.
- Latencia y throughput: no disponible en la informacion proporcionada; el autor afirma una reduccion de 10 a 20 veces en llamadas al VLM frente a pipelines de dos etapas, pero no publica cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-OCR-Luma-3.1 | 0,85B | 32.768 tokens | Parser de documentos de 1,5 etapas, BF16 1,7 GB | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Uzhi-OCR-Prism-3.2 | 1,2B | no disponible | Parser de dos etapas, precision en tablas complejas y PDF nativos, quimica SMILES | no disponible en la informacion proporcionada | Hugging Face, GitHub |
| PaddleOCR-VL-1.8 | no disponible | no disponible | Parser de documentos (referencia de comparacion del autor) | no disponible | no disponible |
| olmOCR-2-7B | 7B | no disponible | Parser de PDF y escaneos | no disponible | no disponible |
| MinerU2.5-Pro | no disponible | no disponible | Parser de documentos (referencia de comparacion del autor) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser un modelo entrenado principalmente con documentos en ingles y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: el autor menciona una "abstencion limpia" en paginas sin contenido relevante, pero no se detalla la tasa de falsos positivos ni el comportamiento en documentos fuera de dominio.
- Limitaciones de contexto e idioma: la ventana de contexto es de 32.768 tokens y los idiomas soportados son solo ingles y chino; no se garantiza el rendimiento en otras lenguas.
- Dependencia de vLLM: el despliegue de referencia usa vLLM v0.17.1 con `--trust-remote-code`, lo que implica ejecutar codigo remoto del repositorio y fijar una version concreta del servidor.
- Resultados autoevaluados: todos los benchmarks de la model card son autoevaluaciones del autor con scripts propios; no se han verificado de forma independiente en la informacion disponible.
- Trazabilidad limitada: ofrece coordenadas de cuatro esquinas a nivel de bloque, pero no coordenadas a nivel de celda como su modelo hermano Prism-3.2, lo que puede limitar auditorias que requieran resaltado por celda.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las dependencias del repositorio y del runtime de vLLM antes de desplegar en produccion.
- Madurez: el modelo se publico en diciembre de 2026, cuenta con 142 descargas y 0 likes en el momento de la consulta, por lo que la comunidad y el ecosistema de terceros son todavia reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
- GitHub: https://github.com/Uzhi-AI/uzhi-ocr-luma
- ModelScope: https://modelscope.cn/models/Uzhi-AI/Uzhi-OCR-Luma-3.1
- Modelo hermano Uzhi-OCR-Prism-3.2 (GitHub): https://github.com/Uzhi-AI/uzhi-ocr-prism
- Modelo hermano Uzhi-OCR-Prism-3.2 (Hugging Face): https://huggingface.co/Uzhi-AI/Uzhi-OCR-Prism-3.2
- Scripts de reproduccion de evaluaciones: https://github.com/Uzhi-AI/uzhi-ocr-luma/blob/main/docs/evaluation.md
