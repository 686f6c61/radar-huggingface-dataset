# zazeen123/openthai-asr-edge-web

## Resumen

OpenThai2.1 ASR Edge Web es una derivación del modelo de reconocimiento automático del habla (ASR) en tailandés `iapp/OpenThai2.1-ASR-Edge-20261205`, publicado por el usuario `zazeen123` en Hugging Face. No se trata de un lanzamiento oficial de iApp, sino de una build orientada a navegador que exporta la cabeza CTC a ONNX, la cuantiza a int8 (con opción int4) y añade un modelo de lenguaje de n-gramas para la búsqueda por haz (prefix beam search) en la decodificación CTC. El modelo base tiene aproximadamente 33 millones de parámetros y una arquitectura FastConformer con cabezas TDT y CTC.

La relevancia de esta variante radica en que permite ejecutar ASR en tailandés íntegramente en el navegador mediante `onnxruntime-web` y WASM multihilo, con un tamaño total de página de unos 29,3 MB (incluido el runtime) y una velocidad de aproximadamente 52x tiempo real en 4 hilos. El proyecto incluye post-procesado de números y acrónimos en tailandés, tanto en Python como en JavaScript.

La licencia es la OpenThai Community License 1.1, heredada del modelo base, y el idioma soportado es únicamente tailandés (`th`). El repositorio ocupa unos 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) con cabezas TDT y CTC; exportado a ONNX |
| Parametros totales | ~33 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el modelo base usa tabla de posición relativa recortada a ±1.280 frames (~102 s) en la versión int8, y a ±1.280 frames en int4; los chunks de audio son ≤30 s |
| Tipos de cuantizacion | int8 (conv weights int8 per channel, por defecto) e int4 (MatMulNBits, bloque 128, asimétrico; conv int8) |
| Idiomas soportados | tailandés (`th`) |
| Licencia | OpenThai Community License 1.1 (`openthai-community-license-1.1`) |
| Formato de pesos | ONNX (int8 e int4); LM en `lm.bin` (trie de 3-gramas, uint16 log-probabilities) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de 33 millones de parámetros con dos cabezas de decodificación: TDT (Token-and-Duration Transducer) y CTC. Esta derivación se centra en la cabeza CTC, que se exporta a ONNX y se cuantiza a int8 (pesos de convolución int8 por canal) o int4 (MatMulNBits con bloque 128 asimétrico). La tabla de posición relativa se recorta de 9.999 a 2.559 posiciones (±1.280 frames, equivalentes a unos 102 s), lo cual no supone pérdida porque los fragmentos de audio se procesan en chunks de 30 s como máximo.

Sobre la cabeza CTC se añade un modelo de lenguaje de n-gramas (3-gramas sobre 2.048 piezas BPE) para la búsqueda por haz con prefijo (prefix beam search). El LM se construye a partir de Wikipedia en tailandés (CC BY-SA 3.0 / GFDL), posts de sentimiento de Wisesight (CC0) y unas 36.000 frases de conversación cotidiana y comandos de asistente de voz generadas por un LLM local. También se incorpora el lado tailandés de OPUS-100 (959.000 líneas de subtítulos). Las líneas de Wikipedia solapadas con FLEURS se eliminaron. El LM contiene únicamente estadísticas de n-gramas, sin texto continuo. Los ajustes del LM elegidos en dev son alpha 0,4, beta 2,0, beam 8 y prune -5.

## Capacidades

- Reconocimiento automático del habla en tailandés, con decodificación CTC greedy, TDT greedy y CTC + LM (3-gramas).
- Post-procesado de números hablados a dígitos y nombres de letras tailandesas a acrónimos, implementado en Python (`thai_post.py`) y en JavaScript (`Intl.Segmenter`).
- Ejecución en navegador mediante `onnxruntime-web` y WASM multihilo (requiere cabeceras COOP/COEP).
- Modo de evaluación por lotes (`bench.html` con `BENCH_DIR`).
- Glosario configurable (`glossary.json`) para términos específicos, aunque las grafías iniciales no están verificadas sobre audio.
- No soporta streaming (indicado explícitamente en la model card).
- No dispone de tool calling, agentes ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de audio en tailandés directamente en el navegador: el modelo se ejecuta con `onnxruntime-web` y WASM, sin enviar audio a un servidor, lo que es adecuado para aplicaciones de privacidad o entornos con conectividad limitada.
- Subtitulado de contenido en tailandés en tiempo casi real: con una velocidad de 52x tiempo real en 4 hilos y chunks de hasta 30 s, puede procesar grabaciones de forma rápida en el cliente.
- Asistentes de voz locales en tailandés: el LM conversacional (entrenado con comandos de asistente de voz generados por LLM) mejora la perplejidad en texto conversacional, lo que resulta útil para transcripción de comandos cotidianos.
- Evaluación y benchmarking de ASR en tailandés: el repositorio incluye scripts (`evallm.py`, `beam.py`, `ctc_dump.py`) y `bench.html` para medir CER sobre FLEURS Thai y comparar configuraciones CTC, TDT y CTC+LM.
- Aplicaciones web de accesibilidad para hablantes de tailandés: transcripción de voz a texto en el navegador con un tamaño de descarga reducido (27,7 MB con LM en int4, 59 MB en int8).
- Procesado por lotes de grabaciones en servidor local: `node web/server.mjs` con `BENCH_DIR` permite ejecutar evaluaciones por lotes sobre directorios de audio.
- Integración en pipelines de investigación sobre ASR de bajo recurso: el código de construcción del LM (`build_lm.py`, `build_mix.py`, `export_lm.py`) permite adaptar el modelo de lenguaje a dominios específicos añadiendo texto propio.

## Benchmarks y rendimiento

Resultados de CER (%) tras post-procesado de números y acrónimos, sin glosario, medidos sobre FLEURS Thai (test: 1.021 clips; dev: 439 clips):

| Configuracion | Test todos | Test sin digitos | Test clips limpios | Tamano modelo | Velocidad (WASM, 4 hilos) |
|---|---|---|---|---|---|
| CTC greedy | 8,05 | 7,21 | 7,19 | 50 MB | 44x tiempo real |
| TDT greedy | 7,29 | 6,42 | 6,42 | 68 MB | 48x |
| CTC + 3-gram LM (1,1 M n-gramas) | 7,12 | 6,23 | 6,25 | 50 + 7,4 MB | 52x |
| CTC + 4-gram LM (8 M n-gramas, solo Python) | 6,85 | 5,95 | no disponible | demasiado grande | no disponible |
| Qwen3-ASR-1.7B (GPU) | 6,90 | 5,95 | 6,06 | GB | ~1,3 s por clip |

Comparativa int8 frente a int4 (CTC graph, dev y web test):

| Grafo CTC | Tamano | Dev (greedy+LM, todos / sin digitos) | Web test todos / sin digitos / limpios | Velocidad web |
|---|---|---|---|---|
| int8 (por defecto) | 50 MB | 6,40 / 5,40 | 7,14 / 6,26 / 6,26 | 52x |
| int4 b128 asim + conv int8 | 18,5 MB | 6,54 / 5,44 | 7,27 / 6,44 / 6,40 | 40x |

El int4 cuesta aproximadamente 0,13 de CER y un 25 % de velocidad respecto a int8, y está pensado únicamente para reducir el tamaño de descarga (27,7 MB con LM frente a 59 MB).

Perplejidad del LM conversacional (evaluada en texto, no en CER):

| LM | Perplejidad en lineas OPUS retenidas | Perplejidad en texto FLEURS dev | Test todos / sin digitos / limpios (web) |
|---|---|---|---|
| Solo Wikipedia | 1330 | 93,1 | 7,12 / 6,23 / 6,25 |
| + conversacion (incluido) | 182 | 84,4 | 7,14 / 6,26 / 6,26 |
| Conversacion peso 3 | 134 | 84,6 | 7,25 / 6,37 (Python) — no incluido |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el navegador (ejecución en CPU vía WASM); en servidor, el modelo int8 ocupa 50 MB y el int4 18,5 MB, más el LM de 9,2 MB, por lo que cabe en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se requieren; el diseño es para CPU con WASM multihilo. En el benchmark comparativo, Qwen3-ASR-1.7B se ejecutó en GPU con ~1,3 s por clip, pero este modelo no necesita GPU.
- Cabe en GPU consumer: sí, con enorme margen (menos de 100 MB de pesos).
- Opciones de despliegue: `onnxruntime-web` en navegador (WASM multihilo con cabeceras COOP/COEP), servidor local con `node web/server.mjs` (puerto 8113 por defecto), y scripts Python para evaluación y construcción del LM. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 52x tiempo real en WASM con 4 hilos (int8 + LM), 40x con int4, 44x con CTC greedy int8, 48x con TDT greedy. En el benchmark de velocidad con los primeros 40 clips de FLEURS test (561,8 s de audio) se midió CTC sin LM, pero el valor concreto de esa medición no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | CER FLEURS Thai (test todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1 ASR Edge Web (CTC+LM int8) | ~33 M | chunks ≤30 s; posición relativa ±1.280 frames | 7,12 | OpenThai Community License 1.1 | Hugging Face, ejecución en navegador |
| OpenThai2.1-ASR-Edge-20261205 (base, TDT greedy) | ~33 M | no disponible | 7,29 | OpenThai Community License 1.1 | Hugging Face (iApp) |
| Qwen3-ASR-1.7B (GPU) | 1,7 B | no disponible | 6,90 | no disponible | no disponible |

El modelo base de iApp es la referencia directa; esta derivación mejora el CER de 7,29 a 7,12 con CTC+LM y reduce el tamaño para navegador. Qwen3-ASR-1.7B obtiene un CER ligeramente mejor (6,90) pero requiere GPU y un tamaño de gigabytes, frente a los 50 MB del int8.

## Limitaciones y advertencias

- Solo soporta tailandés; no hay capacidades multilingües.
- No soporta streaming; el procesado es por chunks de hasta 30 s.
- Las mediciones se realizaron únicamente sobre FLEURS Thai (habla leída tipo Wikipedia); la mejora del LM conversacional se midió como perplejidad de texto, no como CER sobre conversaciones reales, porque no había audio conversacional con referencia disponible sin conexión (GigaSpeech 2 Thai está restringido).
- El LM está sesgado hacia Wikipedia y FLEURS; la ganancia en conversación real será menor. Se recomienda añadir texto de dominio antes de confiar en él.
- Nueve clips de test contienen la frase leída varias veces, por lo que todos los modelos "fallan" en ellos; la columna "clean clips" los excluye.
- El glosario (`glossary.json`) contiene grafías adivinadas, no verificadas sobre audio.
- El modelo no es un lanzamiento oficial de iApp; es una derivación de terceros.
- La licencia OpenThai Community License 1.1 puede imponer restricciones para uso comercial; no se detallan los términos en la información disponible.
- El int4 cuesta ~0,13 de CER y ~25 % de velocidad respecto a int8; solo debe usarse por tamaño de descarga.
- El bloque 32 simétrico estaba a 0,07 del int8 en dev pero ocupaba 40 MB, por lo que no se incluyó.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos, pero al ser un modelo ASR de 33 M de parámetros y entrenado con datos limitados, la precisión en dominios fuera de Wikipedia y conversación cotidiana es incierta.

## Enlaces

- Hugging Face: https://huggingface.co/zazeen123/openthai-asr-edge-web
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205
- Licencia: `LICENSE` y `NOTICE` en el repositorio (OpenThai Community License 1.1)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
