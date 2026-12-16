# prithivMLmods/Stockmark-OCR-GGUF

## Resumen

Stockmark-OCR-GGUF es la versión cuantizada en formato GGUF de Stockmark-OCR, un modelo de lenguaje y visión (VLM) de OCR estructurado extremo a extremo desarrollado por Stockmark Inc. y publicado en cuantizaciones por prithivMLmods. El modelo base, de 0,8 mil millones de parámetros, se inicializó a partir de Qwen/Qwen3.5-0.8B-Base y está especializado en el análisis de documentos japoneses complejos: maquetación vertical, tate-chū-yoko, warichū, furigana, dobles páginas y escritura manuscrita.

El modelo recibe una única imagen de página junto con el prompt fijo `STMK OCR` y devuelve un array JSON estructurado de bloques documentales con etiquetas de clase (`title`, `text`, `table`, `figure`, `formula`, `caption`, `page_header`, `page_footer`, `page_number`), cajas delimitadoras normalizadas en el rango [0, 1000], orden de lectura, tablas HTML mínimas y fórmulas en LaTeX. Su relevancia actual radica en que combina un tamaño muy reducido (apto para GPU de consumo) con resultados de vanguardia en benchmarks de OCR japonés, superando a modelos generalistas y especializados mucho más grandes.

La distribución GGUF incluye variantes con Multi-Token Prediction (MTP) que integran decodificación especulativa directamente en los pesos, acelerando la inferencia local sin necesidad de un modelo borrador separado. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (inicializado desde Qwen/Qwen3.5-0.8B-Base) con cabezas MTP para decodificacion especulativa |
| Parametros totales | 0,8B (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q4_K_XL, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q5_K_XL, Q6_K, Q6_K_XL |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 13,9 GB con multiples variantes) |

## Arquitectura y entrenamiento

Stockmark-OCR es un modelo de visión-lenguaje de 0,8B parámetros inicializado desde Qwen/Qwen3.5-0.8B-Base y entrenado en tres etapas. La primera etapa consistió en ajuste supervisado (SFT) sobre 600.000 páginas sintéticas generadas mediante renderizado HTML/CSS como anotación, cubriendo maquetación vertical, tate-chū-yoko, warichū, furigana, dobles páginas y escritura manuscrita. La segunda etapa aplicó Direct Preference Optimization (DPO) on-policy con puntuaciones calculadas frente a capas de texto reales de PDF nativos digitales. La tercera etapa empleó DAPO online con recompensas verificables de maquetación y transcripción.

La versión GGUF añade Multi-Token Prediction (MTP), un formato que integra cabezas adicionales de predicción de tokens futuros en la arquitectura principal, permitiendo decodificación especulativa en una sola pasada hacia delante. Las cuantizaciones se han calibrado mediante importance matrix (imatrix), lo que mejora la retención de calidad en cuantizaciones de 4 y 5 bits.

## Capacidades

- OCR estructurado extremo a extremo: entrada de imagen de página y salida de JSON con bloques documentales clasificados y cajas delimitadoras normalizadas [0, 1000].
- Clasificación de bloques: `title`, `text`, `table`, `figure`, `formula`, `caption`, `page_header`, `page_footer`, `page_number`.
- Extracción de tablas en HTML mínimo y fórmulas en LaTeX.
- Determinación del orden de lectura.
- Soporte de escritura manuscrita (evaluado en JaWildText).
- Manejo de maquetación japonesa compleja: vertical, tate-chū-yoko, warichū, furigana y dobles páginas.
- Decodificación especulativa nativa mediante MTP sin modelo borrador externo.
- Compatibilidad con text-generation-inference, llama-cpp, llama-cli y vLLM (con el cliente `stockmark_ocr_client.py` incluido).
- Prompt fijo `STMK OCR` para invocación.
- Capacidad conversacional según los tags del repo.

## Casos de uso

- Digitalización de archivos administrativos japoneses: el modelo convierte páginas escaneadas en JSON estructurado con bloques clasificados y orden de lectura, adecuado para pipelines de gestión documental que necesitan preservar la jerarquía de títulos, párrafos y tablas.
- Procesamiento de formularios y documentos financieros: la etiqueta `formula` y las tablas HTML mínimas permiten extraer datos estructurados de informes contables y documentos regulatorios japoneses sin post-procesado manual extenso.
- Extracción de tablas para análisis de datos: la salida HTML mínima puede parsearse directamente a DataFrames para alimentar pipelines analíticos o bases de datos.
- OCR de publicaciones con maquetación vertical: libros, revistas y periódicos japoneses con tipos verticales, furigana y warichū se procesan gracias al entrenamiento específico en estas convenciones tipográficas.
- Reconocimiento de manuscritos en contextos de archivo: la puntuación de 0,8849 en JaWildText lo hace adecuado para digitalizar notas y documentos manuscritos japoneses.
- Despliegue local en estaciones de trabajo o servidores modestos: las cuantizaciones de 4 bits (alrededor de 520 MB) permiten ejecutar el modelo en GPU de consumo o incluso CPU, facilitando procesamiento por lotes en entornos con recursos limitados.
- Integración en pipelines CI/CD de extracción documental: la compatibilidad con llama-cpp y vLLM permite servir el modelo como microservicio dentro de arquitecturas de procesamiento de documentos a escala.

## Benchmarks y rendimiento

| Benchmark | Resultado | Metrica |
|---|---|---|
| OmniDocBench-JASyn | 93,58 | Overall |
| OmniDocBench-JASyn | 0,0579 | Text edit distance |
| VJRODa | 0,0628 | CER |
| VJRODa | 96,27 | BLEU |
| JaWildText (handwriting OCR) | 0,8849 | Puntuacion reportada |

La model card indica que el modelo ocupa el primer puesto en OmniDocBench-JASyn y VJRODa, por delante de baselines generalistas y especializados de mayor tamaño. No se proporcionan las cifras concretas de esos baselines en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB en cuantizaciones de 4-5 bits; alrededor de 1,6 GB en BF16/F16 (segun tamanos de archivo publicados). El procesamiento de imagenes anade overhead adicional no especificado.
- GPU recomendadas: cualquier GPU de consumo con 2 GB o mas de VRAM para cuantizaciones de 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles. Tambien es viable en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 2 GB de VRAM en cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp, llama-cli, text-generation-inference, vLLM (con `stockmark_ocr_client.py` para preprocesado y parseo de PDF), Ollama (via GGUF).
- Latencia y throughput estimados: no disponible. La decodificacion especulativa MTP reduce la latencia frente a la decodificacion autoregresiva estandar, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stockmark-OCR-GGUF | 0,8B | no disponible | OCR estructurado japones | Apache 2.0 | GGUF en Hugging Face |
| Baselines generalistas de mayor tamano (sin especificar) | no disponible | no disponible | VLM generalista | no disponible | no disponible |
| Baselines especializados de mayor tamano (sin especificar) | no disponible | no disponible | OCR | no disponible | no disponible |

La model card menciona que Stockmark-OCR supera a baselines generalistas y especializados de mayor tamano en OmniDocBench-JASyn, VJRODa y JaWildText, pero no identifica los modelos concretos ni sus resultados numericos en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en japones (idioma `ja`); no se garantiza un rendimiento adecuado en otros idiomas.
- La salida sigue un formato JSON estricto con prompt fijo `STMK OCR`; usos fuera de ese esquema pueden degradar la calidad.
- Riesgo de alucinacion en documentos con baja calidad de imagen, manuscritos ambiguos o tipografias inusuales no cubiertas en el entrenamiento sintetico.
- La longitud de contexto no esta documentada, lo que limita la planificacion de paginas muy densas o de dobles paginas con mucho contenido.
- El recuento de parametros (0,8B) proviene de la model card y no ha sido verificado de forma independiente segun la metadata del repo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B-Base por si impusieran requisitos adicionales.
- Las cuantizaciones de 4 bits pueden introducir perdida de precision en formulas LaTeX y tablas complejas; para aplicaciones sensibles se recomienda Q5_K_XL, Q6_K o BF16.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Stockmark-OCR-GGUF
- Modelo base: https://huggingface.co/stockmark/Stockmark-OCR
- Paper: arXiv:2612.12515
- Modelo de inicializacion: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
