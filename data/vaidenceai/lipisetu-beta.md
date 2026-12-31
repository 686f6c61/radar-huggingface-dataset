# VaidenceAI/LipiSetu-beta

## Resumen

LipiSetu Beta es un sistema de OCR documental desarrollado por VaidenceAI que combina dos modelos: LipiSetu-OCR, un modelo de vision-lenguaje de aproximadamente 1.300 millones de parametros construido sobre un decoder Qwen de 0,8B con tokenizador Sarvam, y LipiSetu-Layout, un detector transformer de unos 33 millones de parametros con 37 clases de region y cabezales de orden de lectura. El sistema lee imagenes de pagina (o PDF) y devuelve texto estructurado: Markdown para texto corrido, LaTeX para formulas matematicas y HTML con `colspan`/`rowspan` para tablas.

El problema que resuelve es la digitalizacion fiable de documentos en ingles y 22 idiomas indios, incluyendo escrituras de bajos recursos como Ol Chiki (santali), Meetei Mayek (manipuri) y kashmiri y sindhi en escritura perso-arabe. Cubre tanto impresos como manuscritos, escaneos antiguos y degradados, layouts multicolumna, letra pequena densa y documentos clinicos. Es relevante ahora porque el repo se publico el 27 de diciembre de 2026 en estado beta, con 39 descargas y 2 likes, y auna deteccion de layout con lectura region a region en un pipeline unico desplegable en una sola GPU.

La arquitectura de inferencia es un enrutado por pagina: si LipiSetu-Layout no detecta tablas, se lee la pagina completa en una pasada; si detecta tablas, se lee dos veces (por region y a pagina completa) y se elige entre los modos `hybrid`, `layout` o `page` segun la consistencia en el numero de tablas detectadas. Si la lectura a pagina completa resulta predominantemente en escritura india (mitad o mas de las letras), se sustituye por la del checkpoint Indic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LipiSetu-OCR: encoders de vision + decoder Qwen 0.8B + tokenizador Sarvam. LipiSetu-Layout: detector transformer con cabezales de orden de lectura y 37 clases de region |
| Parametros totales | ~1,3B por lector (1.273.967.936 segun metadatos del Hub); ~33M el modelo de layout |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 para LipiSetu-OCR; FP32 para LipiSetu-Layout (no se documentan otras cuantizaciones) |
| Idiomas soportados | Ingles y 22 idiomas indios: as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | `other`, con licencia propia `lipisetu-beta-license` |
| Formato de pesos | Safetensors (libreria transformers), repo de 5,3 GB |

## Arquitectura y entrenamiento

LipiSetu-OCR es un modelo de vision-lenguaje que empareja encoders de vision con un decoder Qwen de 0,8B y tokenizador Sarvam, en BF16, con dos checkpoints de la misma arquitectura: un lector principal y un lector Indic para paginas escritas mayoritariamente en un sistema indio. LipiSetu-Layout es un detector transformer con cabezales de orden de lectura y 37 clases de region, en FP32, que produce cajas `bbox_xyxy`, etiquetas, tipo y confianza por bloque.

El pipeline incluye normalizacion previa (orientacion EXIF, transparencia sobre fondo blanco, renderizado de PDF a 2048 px), recorte de cada region con 6 px de margen y prompts especificos por tipo (tabla a HTML, ecuacion a LaTeX, texto a Markdown), ensamblaje en orden de lectura y marcado como matematicas del LaTeX escrito fuera de delimitador. Los datos de entrenamiento (numero de tokens, composicion del dataset) y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- OCR de texto impreso y manuscrito en ingles y 22 idiomas indios, incluidos sistemas de bajos recursos.
- Salida estructurada: Markdown para texto corrido, LaTeX para formulas (`$...$`, `$$...$$`) y HTML para tablas con `colspan`, `rowspan` y `<br/>` dentro de celdas.
- Deteccion de layout con orden de lectura y 37 clases de region (cabeceras, pies, imagenes, diagramas, graficos, anuncios, etc.).
- Enrutado script-aware: si la pagina es mayoritariamente en escritura india, se sustituye la lectura a pagina completa por la del checkpoint Indic.
- Manejo de paginas dificiles: multicolumna, letra pequena densa, escaneos antiguos y degradados, documentos clinicos.
- Conversion a JSONL por pagina con `source`, `mode` (`page`, `hybrid`, `layout`, `page_fallback`), `reader` (`main` o `indic`), `text` y `blocks`.
- Entrada aceptada: imagen, TIFF multifotograma, PDF (renderizado a 2048 px) o carpeta de documentos.
- No se documentan capacidades de tool calling, agentes, razonamiento conversacional ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivos en idiomas indios: el lector Indic cubre 22 idiomas y escrituras de bajos recursos (Ol Chiki, Meetei Mayek, perso-arabe), lo que permite procesar fondos historicos sin pipelines por idioma.
- Extraccion de tablas a HTML desde informes y formularios: LipiSetu-Layout detecta las regiones tabla y el modo `hybrid`/`layout` sustituye la lectura completa por tablas HTML con `colspan`/`rowspan`, listas para alimentar bases de datos.
- Conversion de documentos cientificos a Markdown + LaTeX: las formulas se emiten en LaTeX y el texto en Markdown, lo que encaja en flujos de publicacion o en corpus de entrenamiento.
- Procesamiento de documentos clinicos: la model card menciona explicitamente manuscritos y documentos clinicos como caso soportado, con salida por bloques etiquetados y con confianza para revision humana.
- Digitalizacion de escaneos antiguos y degradados: el modo `page_fallback` y las rutas por region permiten recuperar texto de paginas de baja calidad, con `conf` por bloque para descartar fragmentos dudosos.
- Enrutado documental con metadatos de layout: el JSONL incluye `label`, `bbox_xyxy` y `conf` por bloque, lo que permite clasificar o recortar regiones (imagenes, diagramas, anuncios) descartando su texto.
- Procesamiento de PDF a escala en una sola GPU: el pipeline acepta PDF y carpetas, renderiza a 2048 px y devuelve un JSONL por pagina, adecuado para jobs por lotes con un unico modelo de ~1,3B en BF16.
- OCR de manuscritos en ingles e idiomas indios para censos o registros: los checkpoints estan diseinados para escritura manuscrita, y el lector principal/Indic se alterna automaticamente segun la escritura dominante.

## Benchmarks y rendimiento

La model card incluye resultados parciales en olmOCR-Bench. Solo se han publicado las columnas y valores que aparecen en la informacion disponible; el resto de las categorias y la columna "Overall" estan truncadas. No se facilitan resultados de los modelos de comparacion.

| Modelo | ArXiv | Old Scans Math | Tables | Old Scans | Headers & Footers | Multi Column | Long Tiny Text | Base | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LipiSetu Beta | 88,6 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2,6 GB para pesos en BF16 del lector de ~1,3B, mas el modelo de layout en FP32 (~130 MB de pesos); con overhead de activaciones y renderizado a 2048 px, se estima un margen total de 4-6 GB, no confirmado por el autor.
- GPU recomendadas: una GPU NVIDIA, segun la model card ("runs on a single GPU"); no se especifican modelos concretos. Por tamano, cabria en RTX 4090, RTX 3090, A100, H100, L40S y similares.
- Compatibilidad consumer: si cabe en GPUs consumer con 8 GB o mas de VRAM (estimacion basada en el tamano de pesos); el autor solo confirma "una GPU NVIDIA" sin detallar modelo.
- Despliegue: mediante los scripts del repositorio (`lipisetu_pipeline.py`, `ocr.py`) con `transformers==5.24.1`, PyTorch 2.14, Python 3.13, Pillow, NumPy y pypdfium2. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos concretos en la informacion disponible: el benchmark olmOCR-Bench aparece como tabla comparativa en la model card, pero los modelos rivales y sus valores no estan presentes en el material facilitado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LipiSetu Beta | ~1,3B (lector) + ~33M (layout) | no disponible | lipisetu-beta-license | Repo privado con token |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado beta: tanto LipiSetu-OCR como LipiSetu-Layout se marcan como "Beta" en la model card.
- Repositorio privado: el quickstart indica que hay que autenticarse con `hf auth login` y un token con acceso; el modelo no es descargable libremente.
- Licencia: `other` con licencia propia `lipisetu-beta-license`; las condiciones de uso comercial no estan detalladas en la informacion proporcionada.
- Contexto y composicion de entrenamiento no documentados: no hay datos sobre longitud de contexto, tokens de entrenamiento, sesgos ni alineacion.
- Longitud de contexto no publicada: limita el uso en lecturas muy extensas a pagina completa.
- Salida sensible al layout: el modo elegido (`page`, `hybrid`, `layout`, `page_fallback`) depende de la consistencia entre lecturas y del numero de tablas detectadas, lo que puede introducir variabilidad entre paginas similares.
- OCR con confianza por bloque (`conf`): las regiones con baja confianza requieren revision humana en dominios criticos como el clinico.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo esta orientado a OCR y parsing de documentos.
- Sesgos por idioma y escritura: los idiomas cubiertos son ingles y 22 idiomas indios; otros idiomas no estan soportados segun la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VaidenceAI/LipiSetu-beta
- Licencia: archivo `LICENSE` dentro del repositorio del modelo
- Scripts de inferencia: `lipisetu_pipeline.py`, `lipisetu_layout.py`, `lipisetu_ocr.py` y `ocr.py` en el repositorio del modelo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada
