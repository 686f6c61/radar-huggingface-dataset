# Uddipan242/web2rss-ondevice-multi

## Resumen

`web2rss-ondevice-multi` es un modelo compacto de token-classification para extraccion estructurada de HTML, desarrollado por Uddipan242 y distribuido en formato ONNX Runtime. Su proposito es convertir paginas web en feeds RSS 2.0 y JSON Feed 1.1 sin generar texto libre: clasifica el tipo de pagina (`FEED_LISTING` o `ARTICLE_PAGE`), detecta items repetidos, etiqueta nodos DOM en campos estructurados (`TITLE`, `LINK`, `SUMMARY`, `DATE`, `AUTHOR`, `IMAGE`, `CATEGORY`, `NEXT_PAGE`) y determina la estrategia de paginacion (`NONE`, `URL_NEXT_PAGE`, `LOAD_MORE_BUTTON`, `INFINITE_SCROLL`). El ensamblado del XML se hace de forma verbatim desde el DOM, por lo que el autor lo presenta como un extractor "zero-hallucination": no inventa URLs ni enlaces.

El modelo parte de `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large` (MiniLMv2 de 6 capas y 384 dimensiones, destilado de XLM-R Large) y anade una cabeza de etiquetado de tokens sobre un vocabulario multilingue compacto de aproximadamente 48k entradas, podado sin perdida. El repositorio ocupa 0,3 GB e incluye variantes cuantizadas de 19,34 MB (int8) y 27,66 MB (q4), pensadas para inferencia en dispositivo (movil, CPU) con latencias p50 de 76,52 ms y 85,84 ms respectivamente. La relevancia actual reside en que resuelve un problema tipico de scraping y agregacion de contenidos con un modelo muy pequeno, multilingue (15 idiomas declarados) y con licencia Apache 2.0, sin depender de LLMs generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLMv2-L6-H384, destilado de XLM-R Large) con cabeza de token-classification |
| Parametros totales | no disponible (el modelo base tiene 6 capas y dimension oculta 384; el conteo exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (19,34 MB) y 4-bit/q4 (27,66 MB) en ONNX Runtime |
| Idiomas soportados | multilingue: en, hi, bn, ta, es, fr, de, pt, ar, ru, ja, ko, zh, id, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/web2rss-ondevice-multi-int8.onnx`, `onnx/web2rss-ondevice-multi-q4.onnx`) mas `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de 6 capas y 384 dimensiones de ocultacion, derivado de `mMiniLMv2-L6-H384-distilled-from-XLMR-Large`, sobre el que se aplica una cabeza de clasificacion de tokens para etiquetar nodos DOM. El tokenizador es un Unigram multilingue compacto de aproximadamente 1,8 MB con vocabulario podado a unas 48k entradas, que el autor reporta con 0 % de tokens `<unk>` en mas de 20 idiomas. El pipeline declarado es `token-classification` y la libreria es ONNX.

El entrenamiento se realizo sobre 2.778 paginas alineadas, combinando sitios multilingues reales alineados con sus feeds RSS/Atom nativos (83 dominios en mas de 15 idiomas, con particion estricta por dominio para que los dominios de test sean no vistos), layouts con CSS ofuscado, negativos duros de subfilas de metadatos y casos de paginacion por URL, boton "Load More" e scroll infinito. No se mencionan datos sobre numero total de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO; al ser un modelo discriminativo de etiquetado, no aplica el ajuste por preferencias.

## Capacidades

- Clasificacion del tipo de pagina: distingue `FEED_LISTING` de `ARTICLE_PAGE`.
- Deteccion de items repetidos en listados y filtrado de ruido: navbars, footers, sidebars, anuncios y widgets promocionales.
- Etiquetado de nodos DOM hijos en campos RSS y de paginacion: `TITLE`, `LINK`, `SUMMARY`, `DATE`, `AUTHOR`, `IMAGE`, `CATEGORY` y `NEXT_PAGE`.
- Clasificacion de la estrategia de paginacion: `NONE`, `URL_NEXT_PAGE`, `LOAD_MORE_BUTTON` e `INFINITE_SCROLL`, devolviendo la URL siguiente, el selector del boton o la accion de scroll.
- Ensamblado de RSS 2.0 XML y JSON Feed 1.1 de forma verbatim desde el texto y los atributos de URL del DOM (sin enlaces inventados).
- Extraccion de cuerpo limpio de articulo en paginas de tipo `ARTICLE_PAGE`, eliminando chrome de pagina y boilerplate.
- Soporte multilingue en 15 idiomas declarados (en, hi, bn, ta, es, fr, de, pt, ar, ru, ja, ko, zh, id, tr).
- No es un modelo generativo: no hay tool calling, ni modo de razonamiento, ni capacidades de vision o audio.

## Casos de uso

- Agregador de noticias en el dispositivo: dado el HTML de un listado, el modelo detecta items y campos RSS y ensambla un feed RSS 2.0 valido localmente, sin enviar el HTML a un servicio externo; su tamano de 19,34 MB (int8) y 76,52 ms p50 en CPU lo hacen viable en movil.
- Lector de articulos offline: en paginas `ARTICLE_PAGE`, extrae el cuerpo principal limpio para modo lectura, eliminando menus, sidebars y anuncios, con un F1 de 77,71 % en extraccion de cuerpo.
- Monitorizacion de paginas sin feed nativo: convierte paginas con paginacion por URL, boton "Load More" o scroll infinito en feeds sindicables, usando la deteccion de `NEXT_PAGE` (F1 91,56 %) y la clasificacion de estrategia de paginacion (97,22 % de exactitud).
- Integracion en pipelines de scraping multilingues: al soportar 15 idiomas con un unico modelo y tokenizador, permite procesar sitios en espanol, hindi, bengali, arabe, japones, etc. sin modelos por idioma.
- Extraccion de metadatos estructurados para catalogos o archivos: los campos `AUTHOR`, `DATE`, `CATEGORY` e `IMAGE` permiten poblar bases de datos de contenidos a partir de listados no estructurados.
- Aplicaciones de privacidad y cumplimiento: al ejecutarse on-device en ONNX Runtime, el HTML se procesa localmente, lo que encaja en escenarios donde no se puede enviar contenido web a terceros.
- Prototipado rapido de feeds para newsletters o bots: el runtime Python incluido en el repo (`runtime/python/web2rss_runtime.py`) permite obtener `rss_xml` y `article_text` en pocas lineas.

## Benchmarks y rendimiento

Evaluacion sobre dominios no vistos (particion estricta por dominio, segun el autor):

| Metrica | Resultado |
|---|---|
| Page Type Accuracy (`FEED_LISTING` vs `ARTICLE_PAGE`) | 94,02 % |
| Pagination Mode Accuracy (`NONE / URL_NEXT_PAGE / LOAD_MORE_BUTTON / INFINITE_SCROLL`) | 97,22 % |
| Feed Item Detection F1 (overall unseen) | 86,24 % |
| Real Unseen Live Websites Item F1 | 53,39 % |
| RSS Field Role F1 (`TITLE/LINK/SUMMARY/DATE/AUTHOR/IMAGE/CATEGORY/NEXT_PAGE`) | 85,90 % |
| Pagination (`NEXT_PAGE`) Detection F1 | 91,56 % |
| Article Clean Body Extraction F1 | 77,71 % |

Rendimiento de inferencia en CPU (p50):

| Variante | Tamano | Latencia p50 CPU |
|---|---|---|
| `web2rss-ondevice-multi-int8.onnx` | 19,34 MB | 76,52 ms |
| `web2rss-ondevice-multi-q4.onnx` | 27,66 MB | 85,84 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta disenado para CPU y ejecucion on-device, con pesos de 19,34 MB (int8) y 27,66 MB (q4).
- GPU recomendadas: no se especifican; el runtime declarado es ONNX Runtime, por lo que puede ejecutarse en CPU, GPU o aceleradores compatibles con ONNX Runtime.
- Cabe en cualquier GPU de consumo e incluso en moviles: el peso en disco es inferior a 30 MB en ambas variantes.
- Opciones de despliegue: ONNX Runtime (via el runtime Python incluido en `runtime/python/web2rss_runtime.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 76,52 ms p50 en CPU para int8 y 85,84 ms p50 para q4; el throughput no se publica.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo base `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large` es un encoder multilingue de 6 capas y 384 dimensiones, pero no se dispone de metricas comparativas de tareas de extraccion DOM-to-RSS para otros modelos.

## Limitaciones y advertencias

- El F1 en sitios web reales no vistos es de 53,39 % en deteccion de items, notablemente inferior al 86,24 % del conjunto no visto general; en produccion sobre dominios nuevos el rendimiento puede degradarse.
- La evaluacion se realizo sobre 83 dominios y 2.778 paginas; la cobertura de layouts, frameworks y patrones de paginacion es limitada y puede no generalizar a sitios muy dinamicos o renderizados con JavaScript.
- El modelo opera sobre HTML ya obtenido; no ejecuta JavaScript ni resuelve contenido cargado dinamicamente, salvo la deteccion de estrategia de paginacion.
- No es un modelo generativo: no puede resumir, parafrasear ni razonar sobre el contenido; solo etiqueta nodos y ensambla campos.
- Riesgo de alucinacion bajo por diseno (el ensamblado es verbatim desde el DOM), pero persisten errores de etiquetado que pueden producir campos mal asignados o enlaces incorrectos.
- Longitud de contexto no disponible: paginas HTML muy largas pueden requerir truncado o segmentacion, con impacto en la deteccion de items.
- Licencia Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- El repositorio tiene 76 descargas y 0 likes en el momento de la consulta; es un modelo reciente con validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Uddipan242/web2rss-ondevice-multi
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
