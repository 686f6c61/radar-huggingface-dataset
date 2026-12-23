# zazeen123/openthai-asr-edge-web

## Resumen

`zazeen123/openthai-asr-edge-web` es una conversión para navegador del modelo de reconocimiento automático del habla en tailandés `iapp/OpenThai2.1-ASR-Edge-20261205`, un FastConformer de 33 millones de parámetros con cabezas TDT y CTC. No es una publicación oficial de iApp: se trata de un derivado de la comunidad que exporta la cabeza CTC a ONNX, la cuantiza a int8 (o int4 en una variante opcional) y la acompaña de un modelo de lenguaje de n-gramas sobre tokens BPE para decodificación con búsqueda de haz (prefix beam search).

El objetivo es ejecutar ASR en tailandés íntegramente en el navegador mediante `onnxruntime-web` y WASM multihilo, con un tamaño de descarga muy reducido (29,4 MB para el modelo CTC int8 más 9,2 MB del LM, o 18,5 MB si se usa la variante int4) y una velocidad de entre 40 y 52 veces el tiempo real en un navegador de escritorio con cuatro hilos. Incluye post-procesado de números y acrónimos en tailandés, tanto en Python como en JavaScript.

Su relevancia radica en que demuestra que un ASR de calidad razonable para un idioma de bajos recursos como el tailandés puede desplegarse sin servidor ni GPU, con latencia local y sin enviar audio a terceros, a costa de una precisión inferior a la de modelos grandes como Qwen3-ASR-1.7B (7,12 % de CER frente a 6,90 % en FLEURS tailandés, con un coste de tamaño tres órdenes de magnitud menor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (Conformer con atención relativa) con cabezas TDT y CTC; exportación ONNX de la cabeza CTC |
| Parametros totales | 33 M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la tabla de posición relativa se recorta a ±1.280 frames (aproximadamente 102 s de audio); los fragmentos de entrada son de hasta 30 s |
| Tipos de cuantizacion | int8 (pesos de convolución per-channel, por defecto) e int4 (MatMulNBits, bloque 128, asimétrico, más convoluciones int8) |
| Idiomas soportados | Tailandés (th) |
| Licencia | OpenThai Community License 1.1 (`license_name: openthai-community-license-1.1`) |
| Formato de pesos | ONNX (int8 e int4), más `lm.bin` (trie de 3-gramas con probabilidades logarítmicas en uint16), vocabulario, filtros mel y runtime WASM |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de 33 M de parámetros entrenado por iApp con cabezas TDT (Token-and-Duration Transducer) y CTC. Esta ficha corresponde a la exportación de la cabeza CTC a ONNX y su cuantización: los pesos de convolución se cuantizan a int8 por canal y la tabla de posición relativa se recorta de 9.999 a 2.559 posiciones (±1.280 frames). La variante int4 reduce los pesos de las multiplicaciones de matrices a 4 bits con bloques de 128 y cuantización asimétrica, lo que baja el grafo CTC de 50 MB a 18,5 MB.

Sobre la cabeza CTC se añade un modelo de lenguaje de n-gramas (3-gramas, 1,1 M de n-gramas en la versión inicial) para la búsqueda de haz de prefijos CTC, con parámetros ajustados en el conjunto de desarrollo: alpha 0,4, beta 2,0, haz de 8 y poda de -5. El corpus del LM combina Wikipedia en tailandés (CC BY-SA 3.0 / GFDL), publicaciones de Wisesight (CC0), OPUS-100 en-th (959.000 líneas de subtítulos) y unas 36.000 frases de conversación cotidiana generadas por un LLM local. El LM almacena solo estadísticas de n-gramas sobre 2.048 tokens BPE, sin texto en claro. No hubo entrenamiento adicional del modelo acústico: los pesos son los de iApp, únicamente cuantizados. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla en tailandés, en modalidad offline (no streaming).
- Decodificación CTC greedy, TDT greedy y CTC con LM de 3-gramas mediante búsqueda de haz de prefijos.
- Post-procesado en tailandés: conversión de números hablados a dígitos y de nombres de letras a acrónimos, tanto en Python (`thai_post.py`, con `pythainlp`) como en JavaScript con `Intl.Segmenter`.
- Ejecución en navegador con `onnxruntime-web` y WASM multihilo (requiere cabeceras COOP/COEP).
- Modo de evaluación por lotes mediante `bench.html` y el directorio `/bench/` del servidor incluido.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio además del ASR.

## Casos de uso

- Subtitulado y transcripción local en aplicaciones web: el modelo se ejecuta en el navegador del usuario con WASM y no requiere enviar audio a un servidor, lo que resulta adecuado para aplicaciones de privacidad estricta o entornos sin conectividad.
- Asistentes de voz en tailandés para dispositivos de gama baja: con 29,4 MB de descarga y 40-52 veces el tiempo real, puede procesar comandos cortos en tiempo casi real incluso en equipos sin GPU.
- Transcripción de reuniones y notas de voz en tailandés: los fragmentos de hasta 30 s encajan con el recorte de posición relativa de ±1.280 frames y permiten procesar audios largos por segmentos.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: la conversión de números hablados a dígitos y de nombres de letras a acrónimos facilita la legibilidad de la transcripción en contextos como direcciones, teléfonos o siglas.
- Indexación y búsqueda de contenido en audio en tailandés: el LM de n-gramas mejora la coherencia léxica del texto generado, lo que reduce errores en términos frecuentes antes de indexar.
- Prototipado e investigación en ASR de bajos recursos: el repositorio incluye scripts de evaluación (`ctc_dump.py`, `beam.py`, `evallm.py`) y de construcción de LM (`build_lm.py`, `build_mix.py`) que permiten reproducir y ajustar el pipeline sobre FLEURS tailandés.
- Integración en formularios o aplicaciones web de dictado: la variante int4 (18,5 MB) reduce la descarga a costa de unos 0,13 puntos de CER y un 25 % de velocidad, adecuada para conexiones lentas.

## Benchmarks y rendimiento

Resultados en FLEURS tailandés (conjunto de test: 1.021 clips; dev: 439 clips), CER en porcentaje tras post-procesado de números y acrónimos, sin glosario:

| Configuracion | Test completo | Test sin digitos | Clips limpios | Tamano | Velocidad (WASM, 4 hilos) |
|---|---|---|---|---|---|
| CTC greedy | 8,05 | 7,21 | 7,19 | 50 MB | 44x tiempo real |
| TDT greedy | 7,29 | 6,42 | 6,42 | 68 MB | 48x |
| CTC + LM 3-gramas (1,1 M n-gramas) | 7,12 | 6,23 | 6,25 | 50 + 7,4 MB | 52x |
| CTC + LM 4-gramas (8 M n-gramas, solo Python) | 6,85 | 5,95 | no disponible | demasiado grande | no disponible |
| Qwen3-ASR-1.7B (GPU) | 6,90 | 5,95 | 6,06 | GB | aproximadamente 1,3 s por clip |

Comparativa de cuantización de la cabeza CTC (dev greedy+LM y test en navegador):

| Grafo CTC | Tamano | Dev (todo / sin digitos) | Test web (todo / sin digitos / limpios) | Velocidad web |
|---|---|---|---|---|
| int8 (por defecto) | 50 MB | 6,40 / 5,40 | 7,14 / 6,26 / 6,26 | 52x |
| int4 b128 asimetrico + conv int8 | 18,5 MB | 6,54 / 5,44 | 7,27 / 6,44 / 6,40 | 40x |

Impacto del corpus conversacional en el LM (perplejidad de texto, no CER):

| LM | Perplejidad en OPUS retenido | Perplejidad en texto FLEURS dev | Test web (todo / sin digitos / limpios) |
|---|---|---|---|
| Solo Wikipedia | 1330 | 93,1 | 7,12 / 6,23 / 6,25 |
| + conversacion (publicado) | 182 | 84,4 | 7,14 / 6,26 / 6,26 |
| Conversacion con peso 3 | 134 | 84,6 | 7,25 / 6,37 (Python), no publicado |

## Requisitos de hardware

- Inferencia en navegador con WASM: no requiere GPU; la velocidad medida es de 40-52 veces el tiempo real con cuatro hilos (el int4 baja aproximadamente un 25 % por falta de kernels 4-bit rápidos en WASM).
- Tamaño de descarga: 29,4 MB para CTC int8 + LM de 9,2 MB (26,8 MB con brotli; la página completa con el runtime WASM ocupa 29,3 MB). La variante int4 reduce el total a 27,7 MB frente a 59 MB.
- Requisito de servidor: cabeceras COOP/COEP para habilitar WASM multihilo (`node web/server.mjs [puerto]` sirve en http://127.0.0.1:8113).
- GPU: no se especifican GPU recomendadas para la ejecución en navegador; el modelo no está pensado para despliegue en GPU.
- Opciones de despliegue: `onnxruntime-web` en navegador; el repositorio incluye servidor Node mínimo (`server.mjs`) y modo de evaluación por lotes (`bench.html`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52x tiempo real con CTC + LM int8 en WASM con cuatro hilos; 40x con int4; 44x y 48x para CTC y TDT greedy respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER FLEURS th (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CTC + LM 3-gramas, int8) | 33 M (base) | fragmentos de hasta 30 s; ±1.280 frames | 7,12 | OpenThai Community License 1.1 | Hugging Face (derivado comunitario) |
| Modelo base `iapp/OpenThai2.1-ASR-Edge-20261205` | 33 M | no disponible | no disponible en esta ficha | OpenThai Community License 1.1 | Hugging Face (oficial) |
| Qwen3-ASR-1.7B (GPU) | 1,7 B | no disponible | 6,90 | no disponible | no disponible en esta ficha |

## Limitaciones y advertencias

- No es una publicación oficial de iApp; es un derivado comunitario cuyos pesos son de iApp, únicamente cuantizados. La licencia OpenThai Community License 1.1 debe revisarse antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Las mediciones se han realizado solo en FLEURS tailandés (habla leída, similar a Wikipedia); la mejora del LM conversacional se mide en perplejidad de texto, no en tasa de error sobre conversaciones reales, porque no había audio conversacional con referencia disponible offline (GigaSpeech 2 en tailandés está restringido).
- El modelo no es de streaming: procesa fragmentos completos de hasta 30 s.
- El glosario (`glossary.json`) es una lista inicial con grafías estimadas, no verificadas sobre audio.
- El LM contiene estadísticas de n-gramas generadas en parte por un LLM local; los términos de uso de esas salidas dependen de la licencia de dicho modelo.
- La variante int4 cuesta aproximadamente 0,13 puntos de CER y un 25 % de velocidad; está pensada solo para reducir el tamaño de descarga.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al ser un modelo de 33 M de parámetros entrenado principalmente para habla leída, es previsible un rendimiento inferior en acentos, ruido y habla espontánea.
- El modelo solo soporta tailandés; no hay capacidades multilingües.
- La ejecución en navegador requiere cabeceras COOP/COEP para el modo multihilo; sin ellas el rendimiento será menor.

## Enlaces

- Hugging Face: https://huggingface.co/zazeen123/openthai-asr-edge-web
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/zazeen123/openthai-asr-edge-web/blob/main/LICENSE
- Repositorio de código y scripts: incluido en el propio repositorio de Hugging Face (`thai_post.py`, `web/`, `lm/`)
