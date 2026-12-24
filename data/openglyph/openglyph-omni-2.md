# OpenGlyph/OpenGlyph-Omni-2

## Resumen

OpenGlyph-Omni-2 es la segunda generación del sistema OCR multimodal de OpenGlyph, diseñado específicamente para el reconocimiento de chino antiguo, glifos raros y documentos de paleografía. Se construye sobre un único backbone congelado Qwen3.5-0.8B que integra cinco capacidades en un solo modelo: lectura de página completa (Reader V2), deletreo de glifos raros mediante secuencias de descripción ideográfica (Speller V2), detección de caracteres de escrituras antiguas, denoising a resolución nativa y localización por carácter.

La relevancia del modelo radica en su cobertura de 78.060 formas GlyphWiki y 80.992 caracteres de las extensiones CJK, resolviendo el colapso de salida en caracteres raros que afecta a los sistemas OCR convencionales. En pruebas ciegas, reduce el CER en manuscritos antiguos del 5,58 % al 4,36 % y en artículos académicos del 1,36 % al 0,94 %. Se distribuye en formato safetensors con implementación pura en PyTorch, compatible con CUDA, ROCm, Apple MPS y CPU, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone Qwen3.5-0.8B congelado y cabezales adaptadores (incluye capas GatedDeltaNet de atención lineal) |
| Parámetros totales | Backbone Qwen3.5-0.8B (~0,8B) más cabezales adaptadores (Speller V2: 57 MB; Module 1v2: 0,79M; Module 2v3: 1,69M); el total exacto no está disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los ejemplos usan bfloat16 y float32) |
| Idiomas soportados | Chino (zh), con foco en chino antiguo, caracteres raros y CJK extendido |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño de repositorio: 3,2 GB) |

## Arquitectura y entrenamiento

OpenGlyph-Omni-2 utiliza un único backbone congelado Qwen3.5-0.8B con carga única y cinco módulos especializados que comparten la misma representación visual: Reader V2 (lectura de página completa), Speller V2 (deletreo de glifos a 384 px con los 17 operadores de Unicode 15.1, 15.274 átomos de vocabulario y cabeza CompactIdsHead), Opener V2 (gating de coordinación entre módulos), Module 1v2 (localización de caracteres invariante a escala) y Module 2v3 (detección de escrituras antiguas). El backbone Qwen3.5 incluye capas GatedDeltaNet de atención lineal, acelerables mediante `flash-linear-attention` y `causal-conv1d` en CUDA y ROCm.

El entrenamiento de Reader V2 emplea un esquema de dos fases (LP-FT): una fase A con LoRA de fidelidad y una fase B con SGD puro y cuatro salvaguardas para evitar el colapso en las 159.052 líneas de salida de caracteres raros y GlyphWiki. La validación de gating en Opener V2 se realizó mediante atribución sobre 27 páginas y validación LOSO. Las técnicas de descodificación especulativa o RLHF/DPO no aparecen documentadas en la información disponible.

## capacidades

- Lectura OCR de página completa de documentos en chino antiguo, artículos académicos y páginas mixtas, con modos de ejecución fast, balanced, thorough y off.
- Deletreo de glifos raros mediante secuencias de descripción ideográfica (IDS), con soporte de los 17 operadores de Unicode 15.1, incluidas formas nuevas (⿼, ⿽, ⿾, ⿿, ㇯) y los dialectos babel e yibai.
- Detección de caracteres de escrituras antiguas (oracle, rubbing) con Module 2v3, de forma independiente y en un único paso visual.
- Denoising a resolución nativa de imágenes de caligrafía y frotados.
- Localización por carácter con cajas delimitadoras (boxIoU) invariante a escala.
- Salida mixta estructurada con texto Unicode, referencias a formas GlyphWiki (`<gw:NAME>`) y secuencias IDS (`<ids>...</ids>`), analizable mediante la función `atoms()`.
- Interfaces programáticas: `read_page`, `spell_glyph`, `detect_characters`, `denoise_page` y CLI con tareas `spell`, `detect` y `denoise`.
- No se documentan capacidades de tool calling, agentes ni modo razonamiento.

## Casos de uso

- Digitalización de fondos paleográficos: `read_page` con modo `thorough` permite transcribir páginas completas de manuscritos antiguos con CER del 4,36 % en el conjunto de prueba MTHv2-test-10, procesando 2.958 caracteres por lote de 10 páginas sin segmentación previa de líneas.
- Reconstrucción de glifos raros en ediciones críticas: `spell_glyph` con modo `babel` y beam=5 genera secuencias IDS para caracteres ausentes del repertorio estándar, con un 81,58 % de coincidencia exacta en el conjunto han2ids Clean.
- Catalogación de inscripciones en hueso y frotados: `detect_characters` localiza caracteres en frotados con umbral configurable (por ejemplo 0,35) en un único paso visual, con rendimiento superior al modelo YOLO26m de 21,8M en 7 de 10 dominios de prueba.
- Limpieza de imágenes para publicación: `denoise_page` en modo nativo elimina ruido de fondo de frotados y caligrafía, manteniendo el texto limpio para revisión humana.
- OCR de artículos académicos escaneados: modo `thorough` sobre papers6 alcanza un CER del 0,94 %, adecuado para indexación de corpus de investigación sin segmentación de líneas.
- Procesado en equipos sin GPU dedicada: la compatibilidad con Apple MPS y CPU permite ejecutar el flujo completo en un Mac o servidor sin acelerador, con el backbone compartido en una sola carga.
- Integración en pipelines de humanidades digitales: la API de `atoms()` facilita separar texto, formas GlyphWiki e IDS para poblar bases de datos relacionales o estándares de anotación TEI.

## Benchmarks y rendimiento

Los resultados proceden de benchmark locales en Apple M5 con PyTorch (backbone en bfloat16, cabezales en float32), sin fuga de datos de entrenamiento.

| Benchmark | V1 (fast) | Omni-2 (modo) | Variación frente a V1 |
|---|---|---|---|
| MTHv2-test-10 (10 páginas, 2.958 caracteres) | CER 5,58 % | CER 4,36 % | CER −21,8 %; Text+IoU +54; boxIoU +10 |
| gw_test-100L (10 páginas, 1.481 caracteres, 500 GW) | CER 22,48 %; GW 274/500 (54,8 %) | CER 14,31 %; GW 332/500 (66,4 %) | CER −36,3 %; GW +11,6 pp |
| Real-6 (6 páginas, 1.618 caracteres) | CER 5,07 % | CER 3,71 % (thorough) | CER −26,8 %; Text+IoU +24; velocidad ×2,2 |
| papers6 (6 páginas, 2.859 caracteres) | CER 1,36 % | CER 0,94 % (thorough) | CER −30,9 %; subida por debajo del 1 % |
| page-user (1 página, 691 caracteres) | CER 1,16 % en 70,9 s | CER 1,16 % en 28,4 s (thorough) | Velocidad ×2,5 |
| han2ids Clean (Speller, sin TTA) | Exact Babel 69,01 % | Exact Babel 81,58 %; Folded Either 87,96 %; Comp-F1 90,01 %; Top-5 91,99 % | +12,57 pp Exact Babel |
| Synth-4 v0.5.19 (209 glifos oracle) | 49,8 % global; 34,0 % IDS anidado | 65,6 % global; 50,9 % IDS anidado | +15,8 pp global; +16,9 pp IDS anidado |

La comparación contra el modelo YOLO26m de 21,8M muestra al sistema de detección de OpenGlyph-Omni-2 ganando en 7 de 10 dominios de prueba, con 0,000000 de regresión a nivel de bits frente a la versión 1.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,4 GB con dtype auto (bfloat16) en CUDA y MPS para el flujo predeterminado; en CPU, float32 consume más memoria, pero no se especifica la cifra exacta.
- GPU recomendadas: no se indican modelos concretos, si bien la aceleración mediante `flash-linear-attention` y `causal-conv1d` apunta a GPU NVIDIA CUDA y AMD ROCm de clase datacenter.
- Compatibilidad con GPU de consumo: cabe en GPUs que dispongan de al menos 3,4 GB efectivos en bfloat16; los benchmarks de referencia se ejecutaron en Apple M5, lo que confirma que arquitecturas de memoria unificada de clase portátil son suficientes.
- Opciones de despliegue: paquete PyTorch con CLI `python -m openglyph_omni` y API Python (`load`, `read_page`, `spell_glyph`, `detect_characters`, `denoise_page`, `atoms`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la página de 691 caracteres tarda 28,4 s en modo thorough y 70,9 s con la versión 1; el modo fast reduce en un 25,5 % el número de llamadas al Speller. No se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento OCR relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenGlyph-Omni-2 | Backbone 0,8B + cabezales (≤57 MB Speller) | No disponible | CER 4,36 % en MTHv2-test-10; Exact Babel 81,58 % | Apache 2.0 | Hugging Face |
| OpenGlyph-Omni (v1) | Backbone equivalente, Speller de 146 MB | No disponible | CER 5,58 % en MTHv2-test-10; Exact Babel 69,01 % | Apache 2.0 (presumible) | Hugging Face |
| YOLO26m (detección) | 21,8M | No aplica | Inferior en 7 de 10 dominios de detección | GPL 3.0 / Enterprise (según Ultralytics) | Ultralytics |

No hay comparativa directa disponible frente a sistemas OCR generalistas como PaddleOCR, Tesseract o Qwen-VL, ya que la model card no reporta medidas homólogas.

## Limitaciones y advertencias

- El modelo está orientado exclusivamente al idioma chino y al dominio paleográfico; su rendimiento en alfabetos latinos o en otros idiomas no está evaluado.
- Los benchmarks locales se han ejecutado en Apple M5 con bfloat16 y float32 mixtos, por lo que las cifras en CUDA pueden variar y no se documentan resultados en esa plataforma.
- La cobertura de glifos GlyphWiki es del 66,4 % en la prueba ciega gw_test-100L, de modo que un tercio de los glifos raros no se reconocen correctamente.
- En Synth-4, el deletreo de glifos con IDS profundamente anidados alcanza el 50,9 %, lo que supone un techo inferior a uno de cada dos aciertos en formas altamente compuestas.
- La dependencia de un backbone congelado de 0,8B limita la longitud de contexto real; la model card no publica el tamaño máximo de contexto.
- No se han documentado sesgos lingüísticos ni cardiologías de alucinación específicas, pero al tratarse de generación de texto sobre imágenes cabe esperar alucinaciones en glifos mal segmentados.
- La licencia Apache 2.0 permite uso comercial, aunque esta se aplica al repositorio publicado y no a los conjuntos de datos de entrenamiento subyacentes, cuya condición no se detalla.
- El tamaño del repositorio es de 3,2 GB; en entornos con cuota de descarga o VRAM inferior a 4 GB habrá que recurrir a cuantización, que no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenGlyph/OpenGlyph-Omni-2
- Modelo base: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-0
- Generación anterior: https://huggingface.co/OpenGlyph/OpenGlyph-Omni
