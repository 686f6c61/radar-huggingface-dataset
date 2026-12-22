# seungduk/bergamot-translation-models

## Resumen

`seungduk/bergamot-translation-models` es un espejo (mirror) sin modificaciones del motor de traduccion Bergamot y de los modelos de traduccion que Mozilla distribuye a traves de Firefox Translations. No es un modelo entrenado por el autor del repositorio: reproduce byte a byte los ficheros publicados en las colecciones de Remote Settings `translations-wasm` y `translations-models` (bucket `main`), que son los que descarga el navegador Firefox para traducir paginas localmente. El repositorio se creo el 22 de diciembre de 2026 y ocupa 3,7 GB repartidos en 347 ficheros.

El contenido tecnico es un motor en WebAssembly (`bergamot-translator.wasm`, release v0.6.0, revision `1de4a085d3a7afb625c51a60aabb5ad298e4059f`, incluido por primera vez en Firefox 141.0a1) junto con 114 direcciones de traduccion hacia o desde el ingles. Cada direccion consta de tres piezas: pesos Marian cuantizados con intgemm (`model`), una lista corta lexica (`lex`) y un vocabulario SentencePiece (`vocab`, o `srcvocab` y `trgvocab` cuando origen y destino usan vocabularios separados).

Su relevancia es practica: al estar alojado en el CDN de Hugging Face, que sirve con cabeceras CORS, cualquier aplicacion web puede descargar el motor y los modelos desde el navegador sin depender de los endpoints de Mozilla. Es util para quien quiera traducir en cliente, sin enviar texto a un servidor, o para replicar el comportamiento de Firefox Translations fuera de Firefox. No es un modelo generativo de proposito general: es un sistema de traduccion neuronal especializado, con arquitectura encoder-decoder de tipo Marian, pensado para ejecutarse en el navegador con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) compilado a WebAssembly; pesos cuantizados con intgemm |
| Parametros totales | no disponible (no se publica el desglose por direccion ni el total agregado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (los modelos Marian de Bergamot procesan por frases; no se documenta una ventana de contexto en tokens) |
| Tipos de cuantizacion | intgemm (cuantizacion entera de los pesos Marian); no se detallan niveles concretos |
| Idiomas soportados | 114 direcciones hacia o desde ingles, con 57 idiomas de destino/origen ademas del ingles (af, ar, az, be, bg, bn, bs, ca, cs, da, de, el, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, hu, id, is, it, ja, kn, ko, lt, lv, ml, mr, ms, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, ta, te, th, tl, tr, ug, uk, ur, vi, zh-Hans, zh-Hant) |
| Licencia | MPL-2.0 (modelos y motor); el binario WASM incluye componentes de terceros con licencias permisivas propias (Marian MIT, intgemm MIT, SentencePiece Apache-2.0, ruy Apache-2.0, ssplit-cpp Apache-2.0, simd_utils BSD-2-Clause, Emscripten MIT/NCSA) |
| Formato de pesos | binarios Marian cuantizados con intgemm, acompanados de ficheros `lex` y vocabularios SentencePiece; motor en `.wasm`; indice en `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura es la de Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. En Bergamot, los pesos se cuantizan con intgemm para reducir el tamano y acelerar la inferencia en CPU, y el motor completo se compila a WebAssembly mediante Emscripten, de modo que se ejecuta dentro del navegador sin GPU ni servidor. Cada direccion de traduccion es un modelo independiente, no un modelo multilingue unico: el repositorio contiene 114 pares, todos ellos con el ingles como una de las dos lenguas.

El motor corresponde a la release v0.6.0 de `mozilla/translations` (carpeta `inference/`), revision `1de4a085d3a7afb625c51a60aabb5ad298e4059f`, y se incluyo por primera vez en Firefox 141.0a1. Los modelos proceden del repositorio `mozilla/firefox-translations-models`. El repositorio no documenta el numero de tokens de entrenamiento, la composicion de los datasets ni si hubo tecnicas de ajuste como RLHF o DPO; esa informacion no esta disponible en la model card. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La caracteristica tecnica destacable es la lista corta lexica (`lex`) que acompana a cada modelo, un mecanismo de restriccion del vocabulario candidato que acelera la decodificacion y mejora la precision en traduccion.

## Capacidades

- Traduccion automatica neuronal entre ingles y 57 idiomas, en ambas direcciones (114 direcciones en total), incluyendo pares como es-en, en-es, de-en, en-de, fr-en, en-fr, ja-en, en-ja, zh-Hans-en, en-zh-Hans, ar-en, en-ar, ru-en, en-ru, hi-en, en-hi, ko-en, en-ko y variantes como zh-Hant.
- Ejecucion totalmente local en el navegador mediante WebAssembly, sin enviar el texto a un servidor.
- Segmentacion de frases y tokenizacion integradas mediante SentencePiece y ssplit-cpp.
- Restriccion lexica de candidatos mediante ficheros `lex` por direccion.
- No soporta generacion de texto abierta, razonamiento, codigo, matematicas, vision, audio, tool calling ni function calling: es exclusivamente un sistema de traduccion.
- No es un modelo de agentes ni de razonamiento multi-paso.
- El soporte multilingue se limita a los pares enumerados; no hay traduccion directa entre dos idiomas distintos del ingles (por ejemplo, es-fr requeriria pasar por ingles).

## Casos de uso

- Traduccion en cliente dentro de una aplicacion web: cargando el `.wasm` y los ficheros de la direccion deseada desde el CDN de Hugging Face (que sirve con CORS), una pagina puede traducir contenido sin backend ni coste de API, manteniendo el texto en el dispositivo del usuario.
- Privacidad y cumplimiento normativo: al no salir el texto del navegador, es adecuado para documentos internos, formularios o contenido sujeto a RGPD donde no se permite enviar datos a servicios externos de traduccion.
- Extensiones de navegador y lectores de paginas: replicar el comportamiento de Firefox Translations en Chrome, Edge u otros navegadores, traduciendo articulos o paginas completas por frases con el motor Bergamot.
- Traduccion de interfaces y contenido estatico en aplicaciones offline: el motor y los modelos pueden empaquetarse para funcionar sin conexion, util en entornos con conectividad intermitente o restringida.
- Procesamiento por lotes de documentos en el navegador o en Node.js: con el runtime WASM se pueden traducir ficheros de texto o subtitulos localmente, sin infraestructura de servidor.
- Investigacion y evaluacion de traduccion neuronal de bajo coste: el repositorio permite reproducir exactamente los modelos que usa Firefox, comparar direcciones y versiones de registro (1.0, 2.0, 2.1, 2.2, 2.3) y auditar los pesos mediante los SHA-256 del `manifest.json`.
- Integracion en pipelines de accesibilidad: traduccion de contenido dinamico en el cliente para usuarios que navegan en otro idioma, con latencia baja al ejecutarse en CPU local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como BLEU, COMET, MMLU, HumanEval o GSM8K, ni comparaciones numericas con otros sistemas de traduccion.

## Requisitos de hardware

- Inferencia en CPU dentro del navegador mediante WebAssembly; no requiere GPU.
- El repositorio completo ocupa 3.745.443.272 bytes (unos 3,7 GB) en 347 ficheros, pero una aplicacion solo necesita descargar el motor `.wasm` y los ficheros de la direccion concreta que vaya a usar, no el conjunto entero.
- El tamano por direccion no se detalla en la model card; el total agregado de 3,7 GB para 114 direcciones sugiere un orden de decenas de megabytes por direccion, aunque no se confirma.
- Cabe en cualquier equipo capaz de ejecutar un navegador moderno con soporte de WebAssembly y SIMD; no se especifican requisitos minimos de RAM.
- Opciones de despliegue: el motor se distribuye como binario WebAssembly para navegador; el repositorio no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bergamot (este repositorio) | Marian encoder-decoder cuantizado intgemm, WASM | no disponible | no disponible | MPL-2.0 | Hugging Face (espejo) y Remote Settings de Mozilla |
| Mozilla `firefox-translations-models` | Marian, origen de los mismos pesos | no disponible | no disponible | MPL-2.0 | GitHub de Mozilla |
| NLLB-200 (Meta) | Transformer multilingue unico | hasta 54.500 millones (variante 54B); variantes de 600M y 1.3B | no disponible en esta ficha | CC-BY-NC 4.0 en las variantes grandes | Hugging Face |
| Helsinki-NLP / Opus-MT | Marian por pares de idiomas | decenas de millones por modelo | no disponible en esta ficha | MIT en la mayoria de variantes | Hugging Face |

La comparativa se ofrece a titulo orientativo: la model card no incluye datos de rendimiento que permitan comparar calidad de traduccion entre estas alternativas. Bergamot se distingue por su orientacion a ejecucion en navegador (WASM, cuantizacion intgemm) y por cubrir 114 direcciones con el ingles como pivote.

## Limitaciones y advertencias

- Es un espejo no oficial: la model card indica explicitamente que no esta afiliado ni respaldado por Mozilla, y que Mozilla y Firefox son marcas de la Mozilla Foundation.
- Solo traduce entre ingles y otro idioma; no hay direcciones directas entre dos idiomas distintos del ingles, por lo que una traduccion es-fr requiere dos pasos (es-en y en-fr) con la perdida de calidad asociada.
- No es un modelo generativo: no sirve para chat, razonamiento, codigo ni tareas fuera de la traduccion.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser traduccion neuronal, son posibles errores de fidelidad, omisiones y traducciones literales en frases ambiguas o dominios especializados.
- La licencia MPL-2.0 es copyleft a nivel de fichero: permite uso comercial, pero obliga a publicar las modificaciones de los ficheros cubiertos; conviene revisar las obligaciones antes de redistribuir.
- El binario WASM incorpora componentes de terceros con licencias propias (MIT, Apache-2.0, BSD-2-Clause, NCSA) que deben respetarse en la redistribucion.
- No se documenta la longitud de contexto ni el comportamiento con documentos largos; el diseno de Bergamot procesa por frases, por lo que la coherencia entre frases no esta garantizada.
- Los datos de parametros, cuantizacion exacta y rendimiento no estan disponibles, lo que dificulta estimar costes de despliegue con precision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/seungduk/bergamot-translation-models
- Motor Bergamot (mozilla/translations, revision del binario): https://github.com/mozilla/translations/tree/1de4a085d3a7afb625c51a60aabb5ad298e4059f/inference
- Modelos de traduccion de Firefox: https://github.com/mozilla/firefox-translations-models
- CDN de adjuntos de Remote Settings de Mozilla: https://firefox-settings-attachments.cdn.mozilla.net/
