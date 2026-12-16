# Uddipan242/web2rss-ondevice-multi

## Resumen

`web2rss-ondevice-multi` es un modelo de clasificación de tokens (token classification) en formato ONNX desarrollado por el usuario Uddipan242. Su función es convertir HTML de páginas web en feeds RSS 2.0 y JSON Feed 1.1, además de extraer el cuerpo limpio de artículos, sin generar texto nuevo: todas las URLs y cadenas se copian literalmente del DOM, de ahí la etiqueta de "zero-hallucination". El modelo parte de `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large`, un transformer pequeño de 6 capas y 384 dimensiones destilado de XLM-R Large, lo que le permite ejecutarse en dispositivo (móvil, CPU) con variantes cuantizadas de 4 bits e int8.

El modelo resuelve un problema concreto: la extracción estructurada de listados de noticias, blogs y artículos desde HTML arbitrario, incluyendo detección de paginación (enlaces "Next", "Older Posts", parámetros `?page=2` o botones "Load More"). Es relevante porque evita el coste y la latencia de un LLM generativo para una tarea de parsing determinista, y porque soporta 15 idiomas declarados (inglés, hindi, bengalí, tamil, español, francés, alemán, portugués, árabe, ruso, japonés, coreano, chino, indonesio y turco). El repositorio ocupa 0,2 GB e incluye dos variantes ONNX: q4 (41,39 MB) e int8 (33,08 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder destilado (mMiniLMv2-L6-H384, 6 capas, dimensión oculta 384) sobre XLM-R Large; cabeza de token classification |
| Parametros totales | No disponible (el modelo base mMiniLMv2-L6-H384 tiene del orden de decenas de millones; no se especifica en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (q4, 41,39 MB) e int8 (33,08 MB) |
| Idiomas soportados | Multilingüe: en, hi, bn, ta, es, fr, de, pt, ar, ru, ja, ko, zh, id, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (variantes q4 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer pequeño obtenido por destilación de XLM-R Large (mMiniLMv2, 6 capas, 384 dimensiones ocultas) al que se ha añadido una cabeza de clasificación de tokens sobre nodos del DOM. La tarea es de etiquetado secuencial: primero clasifica el tipo de página (`FEED_LISTING` frente a `ARTICLE_PAGE`), después detecta ítems repetidos de feed y finalmente asigna a cada nodo hijo una etiqueta de campo RSS o de paginación (`TITLE`, `LINK`, `SUMMARY`, `DATE`, `AUTHOR`, `IMAGE`, `CATEGORY`, `NEXT_PAGE`). La salida se ensambla en RSS 2.0 XML o JSON Feed 1.1 copiando literalmente el texto y los atributos de URL del DOM, por lo que no hay generación libre ni enlaces inventados.

El entrenamiento se realizó sobre 3.877 páginas alineadas, combinando sitios web multilingües reales emparejados con sus feeds RSS/Atom nativos (38 dominios en más de 15 idiomas, con partición estricta por dominio para que los dominios de test sean inéditos), junto con layouts con CSS ofuscado y barras de paginación multilingües. No se menciona en la información disponible el uso de RLHF, DPO ni datos sintéticos adicionales más allá de los layouts ofuscados.

## Capacidades

- Clasificación del tipo de página: distingue listados de feed (`FEED_LISTING`) de páginas de artículo (`ARTICLE_PAGE`).
- Detección de ítems repetidos de feed, filtrando navbars, footers, sidebars, anuncios y widgets promocionales.
- Etiquetado de campos RSS por nodo del DOM: `TITLE`, `LINK`, `SUMMARY`, `DATE`, `AUTHOR`, `IMAGE`, `CATEGORY` y `NEXT_PAGE`.
- Detección de paginación basada en URL (`Next`, `Older Posts`, `?page=2`, `/page/2`, etiquetas multilingües) y de botones interactivos "Load More" (`next_page_url`, `next_page_action`).
- Ensamblado de RSS 2.0 XML y JSON Feed 1.1 a partir de texto y atributos del DOM, sin generación de contenido.
- Extracción del cuerpo principal de artículos eliminando chrome de página y boilerplate.
- Soporte multilingüe en 15 idiomas declarados.
- Ejecución en dispositivo mediante ONNX Runtime, con variantes cuantizadas para móvil y CPU.
- No es un modelo generativo: no hace tool calling, ni razonamiento multi-paso, ni visión, ni audio.

## Casos de uso

- Conversión de blogs y medios a RSS en el cliente: dado el HTML de una página de listado, el modelo detecta los ítems repetidos y genera el feed RSS 2.0 o JSON Feed 1.1 en el propio dispositivo, sin pasar el contenido por un servidor ni por un LLM.
- Lector de noticias en móvil con extracción offline: la variante int8 (33,08 MB) cabe en aplicaciones Android/iOS con ONNX Runtime y permite extraer titulares, enlaces y fechas de páginas en 15 idiomas con latencia de CPU de unos 318 ms p50.
- Monitorización de sitios sin feed nativo: un pipeline periódico descarga el HTML, ejecuta el modelo y persiste el RSS generado; la paginación detectada (`NEXT_PAGE`, `next_page_url`, `next_page_action`) permite recorrer listados de varias páginas o activar botones "Load More".
- Modo lectura y limpieza de artículos: en páginas `ARTICLE_PAGE`, el modelo extrae el cuerpo principal y descarta menús, sidebars y avisos, lo que sirve para alimentar vistas de lectura o resúmenes posteriores.
- Agregadores multilingües: al cubrir en, hi, bn, ta, es, fr, de, pt, ar, ru, ja, ko, zh, id y tr, es adecuado para agregadores que indexan medios en varios idiomas con un único modelo en lugar de reglas por idioma.
- Enriquecimiento de datasets de scraping: el etiquetado por campo (`TITLE`, `LINK`, `DATE`, `AUTHOR`, `IMAGE`, `CATEGORY`) permite construir registros estructurados y auditables a partir de HTML crudo, con enlaces copiados literalmente del DOM.
- Extracción en el borde (edge) con privacidad: al ejecutarse en dispositivo y no generar texto, el HTML del usuario no necesita salir del terminal, lo que encaja en escenarios con requisitos de privacidad o conectividad intermitente.

## Benchmarks y rendimiento

Evaluación en dominios no vistos (partición estricta por dominio, 3.877 páginas de entrenamiento en 38 dominios y más de 15 idiomas):

| Metrica | Resultado |
|---|---|
| Page Type Accuracy (FEED_LISTING vs ARTICLE_PAGE) | 98,91% |
| Feed Item Detection F1 (global en no vistos) | 97,39% |
| Real Unseen Live Websites Item F1 | 65,59% |
| RSS Field Role F1 (TITLE/LINK/SUMMARY/DATE/AUTHOR/IMAGE/CATEGORY/NEXT_PAGE) | 96,05% |
| Pagination (NEXT_PAGE) Detection F1 | 99,44% |
| Article Clean Body Extraction F1 | 79,61% |

Rendimiento de inferencia en CPU (p50):

| Variante | Tamano | Latencia p50 CPU |
|---|---|---|
| `web2rss-ondevice-multi-q4.onnx` | 41,39 MB | 380,66 ms |
| `web2rss-ondevice-multi-int8.onnx` | 33,08 MB | 317,63 ms |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; los pesos ocupan 41,39 MB (q4) y 33,08 MB (int8), por lo que la huella de memoria es mínima y apta para CPU y dispositivos móviles.
- GPU recomendadas: no se especifican; el modelo está empaquetado para ONNX Runtime y las latencias publicadas son de CPU (317–381 ms p50), por lo que no requiere GPU.
- Cabe en GPU de consumo: sí, con enorme margen (cualquier GPU consumer, e incluso sin GPU).
- Opciones de despliegue: ONNX Runtime (runtime Python incluido en el repo, `runtime/python/web2rss_runtime.py`), integración en apps móviles vía ONNX Runtime Mobile. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de token classification).
- Latencia y throughput: 317,63 ms p50 en CPU para int8 y 380,66 ms p50 para q4; no se publica throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia estructural, el modelo base es `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large` (encoder multilingüe de 6 capas y 384 dimensiones, licencia Apache 2.0), pero no se dispone de datos de rendimiento de ese modelo base en esta tarea de extracción DOM-a-RSS para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El rendimiento cae notablemente en sitios web reales no vistos: el Feed Item Detection F1 global es 97,39%, pero en sitios vivos no vistos baja a 65,59%, lo que indica riesgo de falsos negativos y positivos en dominios nuevos.
- La extracción de cuerpo de artículo tiene un F1 de 79,61%, inferior al resto de tareas; conviene validar el resultado en producción.
- La longitud de contexto no está especificada, por lo que no se conoce el límite de HTML procesable por llamada; páginas muy grandes podrían requerir troceado.
- Aunque el modelo declara 15 idiomas, no se publican métricas desglosadas por idioma, por lo que el rendimiento en idiomas menos representados (por ejemplo tamil o indonesio) es incierto.
- El modelo no genera texto ni enlaces: si el HTML carece de un campo (por ejemplo `AUTHOR` o `DATE`), el campo quedará vacío en lugar de inferirse.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el aviso de cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks comparativos ni auditorías independientes; el uso en producción debería ir precedido de una evaluación propia sobre los dominios objetivo.
- La fecha de creación del repositorio es 2026-12-16, posterior a la mayoría de referencias del ecosistema; verificar la procedencia y el mantenimiento del proyecto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Uddipan242/web2rss-ondevice-multi
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
