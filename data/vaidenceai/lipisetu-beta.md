# VaidenceAI/LipiSetu-beta

## Resumen

LipiSetu Beta es un sistema de OCR y comprension de documentos desarrollado por VaidenceAI, orientado a paginas impresas y manuscritas en ingles y 22 idiomas indicos. El sistema combina dos modelos: LipiSetu-OCR, un modelo vision-language de aproximadamente 1,3B de parametros (decoder Qwen de 0,8B con tokenizer Sarvam y encoders de vision), y LipiSetu-Layout, un detector de layout de unos 33M de parametros con 37 clases de region que determina regiones, clases y orden de lectura de la pagina.

El modelo resuelve un problema concreto: convertir imagenes de paginas (o paginas de PDF) en texto estructurado, con texto corrido en Markdown, matematicas en LaTeX y tablas en HTML con `colspan` y `rowspan`. Ademas, incluye un segundo checkpoint "Indic" que sustituye la lectura principal cuando la pagina esta mayoritariamente en un alfabeto indico, y gestiona casos dificiles como layouts de multiples columnas, escaneos antiguos y degradados, documentos clinicos y manuscritos.

Es relevante ahora por su cobertura linguistica poco frecuente (incluye scripts de bajos recursos como Ol Chiki para santal, Meetei Mayek para manipuri y perso-arabico para cachemiro y sindhi) y por su enfoque en un pipeline hibrido de layout mas OCR que maneja tablas de forma explicita. Su licencia es propietaria (`lipisetu-beta-license`) y el repositorio es privado, con acceso mediante token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoders + decoder Qwen 0.8B (LipiSetu-OCR) y detector transformer con heads de orden de lectura (LipiSetu-Layout) |
| Parametros totales | ~1,3B por lector (pesos completos en metadatos del Hub: 1.273.967.936); LipiSetu-Layout ~33M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (precisión publicada: BF16 para los OCR, FP32 para el layout) |
| Idiomas soportados | Ingles y 22 idiomas indicos: as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | lipisetu-beta-license (categoria `other`) |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

LipiSetu-OCR es un modelo vision-language que combina encoders de vision con un decoder basado en Qwen de 0,8B de parametros y un tokenizer Sarvam. Existen dos checkpoints con la misma arquitectura: el lector principal y el lector Indic, este ultimo usado cuando la lectura completa de la pagina tiene al menos la mitad de sus letras en un script indico. La inferencia se realiza en BF16 sobre una unica GPU. LipiSetu-Layout es un detector transformer de ~33M de parametros que trabaja en FP32, con 37 clases de region y heads de orden de lectura; los recortes de region se hacen con un margen de 6 px y cada region se lee con un prompt especifico de su tipo (tabla, ecuacion o texto).

El pipeline de pagina procesa la imagen con correccion de orientacion EXIF, compone transparencias sobre blanco y renderiza PDFs a 2048 px. Si no hay tabla en la pagina, el lector la procesa completa en una pasada; si la hay, la pagina se lee dos veces (region por region y a pagina completa) y el sistema decide entre modo `hybrid`, `layout` o `page` segun el numero de tablas detectadas. El commit de entrenamiento, la composicion del dataset, el numero de tokens y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Reconocimiento de texto impreso y manuscrito en ingles y 22 idiomas indicos.
- Salida estructurada: texto corrido en Markdown, matematicas en LaTeX con delimitadores `$...$` y `$$...$$`, y tablas en HTML con `colspan`, `rowspan` y `<br/>` dentro de celdas.
- Conciencia de layout mediante LipiSetu-Layout: deteccion de regiones, clasificacion en 37 clases y orden de lectura de la pagina.
- Manejo de paginas complejas: layouts multilécolumna, texto pequeno denso, escaneos antiguos y degradados, documentos manuscritos y clinicos.
- Enrutamiento de script: lectura con el checkpoint Indic cuando la pagina es mayoritariamente indic.
- Lectura region por region de tablas, ecuaciones y texto, con union en orden de lectura.
- Procesamiento de entradas multiples: imagen, TIFF multi-frame, PDF y carpetas de documentos.
- Salida JSON por pagina con modo (`page`, `hybrid`, `layout`, `page_fallback`), lector (`main`, `indic`) y bloques con etiqueta, tipo, caja `bbox_xyxy`, confianza y texto.
- Marca automatica de LaTeX escrito fuera de delimitador matematico.
- Tool calling, capacidades de agente y modo thinking: no disponibles.

## Casos de uso

- Digitalizacion masiva de archivos escaneados: el pipeline acepta PDFs y carpetas completas y renderiza las paginas a 2048 px, lo que permite convertir fondos con layouts multilécolumna y texto pequeno en texto estructurado con regiones y orden de lectura.
- Extraccion de tablas de informes: con LipiSetu-Layout detectando tablas y el lector generando HTML con `colspan` y `rowspan`, se pueden extraer tablas de reportes financieros o administrativos y reutilizarlas en bases de datos o hojas de calculo.
- Procesamiento de documentos en idiomas indicos: la cobertura de 22 idiomas, incluidos scripts de bajos recursos como Ol Chiki, Meetei Mayek y perso-arabico cachemiro y sindhi, permite digitar registros historicos o administrativos en regiones donde la mayoria de modelos no cubre esos alfabetos.
- Transcripcion de manuscritos y notas clinicas: el modelo esta entrenado para paginas manuscritas y clinicas, por lo que encaja en digitalizacion de formularios rellenados a mano y registros medicos.
- Conversion de paginas con formulas a LaTeX: el lector emite LaTeX delimitado y marca como matematicas el LaTeX fuera de delimitador, adecuado para digitalizar libros tecnicos o articulos scientificos escaneados.
- Alimentar pipelines RAG sobre documentos: la salida JSON por pagina con bloques, etiquetas, confianza y orden de lectura facilita trocear y citar contenido, descartando imagenes, diagramas o anuncios que se conservan con texto vacio.
- Automatizacion de ingestion documental en produccion: `lipisetu_pipeline.py` expone rutas (`--route page`, `--route layout`, `--no-indic-reader`) y salida `jsonl` por pagina, lo que permite integrarlo en colas de procesamiento batch o en un servicio de extraccion con memoria conocida (~1,3B en BF16).
- Reconstruccion de orden de lectura de paginas complejas: los bloques con `order` y `bbox_xyxy` sirven para reconstruir el texto en el orden correcto antes de indexarlo o archivarlo.

## Benchmarks y rendimiento

La model card incluye una tabla parcial de olmOCR-Bench. La informacion proporcionada solo recoge la cabecera y la fila de LipiSetu Beta con un unico valor visible:

| Modelo | ArXiv | Old Scans Math | Tables | Old Scans | Headers & Footers | Multi Column | Long Tiny Text | Base | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LipiSetu Beta | 88,6 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible el resto de cifras ni los modelos comparados de esa tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 5,3 GB de repositorio (dos lectores de ~1,3B en BF16 mas el layout en FP32); un lector a la vez en BF16 ronda los 2,6-3 GB de pesos y necesita margen adicional para el encoder de vision, los recortes de region y el estado de decodificacion.
- GPU recomendadas: cualquier GPU NVIDIA con BF16 y al menos 8-12 GB de VRAM; segun la model card corre en una unica GPU.
- GPU de consumo: cabe en tarjetas consumer con 8-12 GB o mas, como RTX 3060 12 GB, RTX 3080, RTX 4070 o RTX 4090; el modelo no puede ejecutarse en CPU en el flujo documentado (requiere NVIDIA GPU y BF16).
- Despliegue: el repositorio se usa con Python 3.13, PyTorch 2.14 y Transformers 5.24.1, mas Pillow, NumPy, pypdfium2 y huggingface_hub; se ejecuta con `lipisetu_pipeline.py` y `ocr.py`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos completos en la informacion disponible. La unica referencia de la model card es la tabla de olmOCR-Bench, de la que solo se conoce la cifra de ArXiv de LipiSetu Beta (88,6) y no las filas completas de los modelos comparados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LipiSetu Beta (OCR + Layout) | ~1,3B por lector + ~33M layout | no disponible | lipisetu-beta-license | Repositorio privado, acceso con token |
| Alternativas de la tabla olmOCR-Bench | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado beta: tanto LipiSetu-OCR como LipiSetu-Layout se marcan como beta; se esperan cambios e inestabilidad en la salida.
- Licencia restrictiva: `lipisetu-beta-license` cae en la categoria `other`; no se ha publicado en la informacion disponible si permite uso comercial, por lo que debe revisarse el archivo LICENSE antes de cualquier despliegue en produccion.
- Repositorio privado: la descarga y el Quickstart requieren autenticacion con un token que tenga acceso; no es un modelo de descarga abierta.
- Dependencia de hardware: la inferencia documentada exige una GPU NVIDIA y BF16; no hay ruta CPU ni cuantizaciones publicadas.
- Riesgo de alucinacion en OCR: al ser un modelo generativo, puede producir texto que no esta en la imagen, especialmente con escaneos degradados o manuscritos; la salida incluye confianza por bloque (`conf`) y modo `page_fallback` cuando no se encuentra region legible, que conviene usar para filtrar.
- Cobertura linguistica: el modelo cubre ingles y 22 idiomas indicos; no hay informacion sobre otros idiomas, y el resto de idiomas no esta soportado de forma declarada.
- Contexto y secuencias largas: la longitud de contexto no se ha publicado, lo que limita predecir el comportamiento en paginas extremadamente densas; la model card menciona "Long Tiny Text" como columna de benchmark, sin cifras completas.
- Eleccion automatica de lector: el lector Indic solo reemplaza la lectura principal cuando al menos la mitad de las letras son de script indico; paginas mixtas o con proporciones cercanas al umbral pueden usar el lector menos adecuado.
- Trazabilidad de entrenamiento: no se publican datos de dataset, tokens, composicion ni proceso de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos y limitaciones de origen.
- Formatos: se documenta imagen, TIFF multi-frame, PDF y carpetas; no hay informacion sobre si otros formatos o documentos cifrados o con capas de texto son soportados.

## Enlaces

- Hugging Face: https://huggingface.co/VaidenceAI/LipiSetu-beta
- Licencia: archivo `LICENSE` del repositorio (no accesible sin token en la informacion disponible)
- Paper, blog, repositorio de codigo adicional y demos: no disponibles en la informacion proporcionada
