# siddarthan007/TinyASR-ne-en-cs-v1

## Resumen

TinyASR-ne-en-cs-v1 es un modelo de reconocimiento automático del habla (ASR) especializado en conversaciones con cambio de idioma (code-switching) entre nepalí e inglés, desarrollado por el usuario siddarthan007. Se trata de un modelo compacto de 64,4 millones de parámetros basado en la arquitectura Zapformer v10 (TZF7) del runtime tinyasr, cuantizado a INT4 con entrenamiento consciente de cuantización (QAT) y distribuido en formato ONNX y `.tzf`.

El modelo resuelve un problema concreto y poco cubierto: la transcripción de habla mixta nepalí-inglés, habitual en contextos urbanos y profesionales de Nepal, donde los sistemas ASR convencionales entrenados en un solo idioma degradan notablemente. Incluye un vocabulario de 2.080 tokens que abarca tanto escritura devanagari como latina, con etiqueta de idioma `lang.0=ne` y marcas de fin de enunciado (।, ., ?, !).

Su relevancia radica en el tamaño reducido (el fichero comprimido ocupa 35,09 MiB) y en el uso de decodificación TDT (Token-and-Duration Transducer), lo que permite inferencia en tiempo real en hardware modesto con un runtime nativo en Rust que alcanza 21,5x tiempo real con haz de 4. Está pensado para despliegue en dispositivos con recursos limitados y para aplicaciones de transcripción en nepalí-inglés.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer v10 (TZF7), transducer TDT (Token-and-Duration Transducer) |
| Parámetros totales | 64,4 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre fragmentos de audio; no se especifica ventana) |
| Tipos de cuantización | INT4-g64 con QAT (cuantización activada en entrenamiento) |
| Idiomas soportados | nepalí (ne) e inglés (en), con code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf` (y `.tzf.gz` comprimido), runtime tinyasr; también etiquetado como ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zapformer en su versión v10 / TZF7, implementada sobre el runtime tinyasr (commit `c2e03f2`). Se trata de un transducer de tipo TDT (Token-and-Duration Transducer): en lugar de emitir solo tokens, modela conjuntamente tokens y duraciones, lo que reduce el coste computacional de la decodificación y facilita el streaming. El modelo está cuantizado a INT4 con granularidad de grupo 64 (g64) mediante QAT (Quantization-Aware Training), de modo que la cuantización se integra en el entrenamiento y no solo se aplica a posteriori.

El vocabulario de salida contiene 2.080 tokens que combinan escritura devanagari y latina para cubrir ambos idiomas y los saltos entre ellos; el modelo fija el código de idioma `lang.0=ne` y reconoce como fin de enunciado los símbolos `।`, `.`, `?` y `!`. La entrada de audio es de 16 kHz mono en coma flotante de 32 bits normalizada al rango [-1,0, 1,0]. El pipeline incluye un detector de actividad de voz (VAD) Silero (`silero_vad.onnx`, 2,22 MiB) para segmentar el audio antes de la transcripción. No se especifican en la información disponible el número de horas de entrenamiento, la composición del dataset ni el uso de RLHF o DPO; el nombre del fichero (`qat_soup`) sugiere que los pesos resultan de un promedio de checkpoints (model soup) tras el entrenamiento con QAT.

## Capacidades

- Reconocimiento automático del habla en nepalí e inglés, incluyendo transiciones y mezcla de ambos idiomas en una misma conversación.
- Transcripción en streaming (se reporta WER en modo streaming para el conjunto DOAIxILPRL-KU CS: 27,13 % frente al 26,96 % offline).
- Manejo de vocabulario mixto devanagari/latino mediante un único vocabulario de 2.080 tokens.
- Segmentación de audio mediante VAD (Silero) previo a la transcripción.
- Decodificación con haz (beam=4) en el runtime nativo.
- No hay información disponible sobre tool calling, capacidades de agente, razonamiento multi-paso ni otras modalidades (visión, audio sink). Es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de llamadas de atención al cliente en Nepal donde el agente mezcla inglés técnico con nepalí: el modelo está entrenado específicamente para ese code-switching y reduce el WER frente a modelos monolingües.
- Subtitulado en directo de reuniones y conferencias en las que se alternan términos ingleses con frases en nepalí, aprovechando el modo streaming y la baja latencia intrínseca del TDT.
- Procesado de audio de dispositivos de borde en entornos con poca conectividad: el modelo ocupa 35 MiB comprimido y puede ejecutarse en CPU o GPU de gama baja vía el runtime tinyasr (Rust) o llama.cpp si hubiera conversión disponible.
- Generación de actas y resúmenes a partir de grabaciones en nepalí-inglés en contextos de universidades, ONGs y empresas con personal bilingüe.
- Anotación de corpus para investigación lingüística sobre cambio de código nepalí-inglés, con un modelo ligero que puede paralelizarse en servidores modestos.
- Integración en aplicaciones de dictado y notas por voz para usuarios nepalíes que escriben en devanagari pero pronuncian marcas y términos en inglés.
- Prototipado de asistencia a la accesibilidad para personas sordas en Nepal, combinando la transcripción en tiempo real con subtítulos en pantalla.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren al runtime nativo en Rust con `beam=4`, 4T y 21,5x tiempo real.

| Conjunto de evaluación | WER |
|---|---|
| DOAIxILPRL-KU CS | 26,96 % (offline) / 27,13 % (streaming) |
| SamaFiroz val | 34,55 % |
| Vaani | 27,67 % |
| FLEURS | 32,32 % |
| Svarah dev | 22,05 % |
| LibriSpeech | 20,43 % |

No se proporcionan resultados comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 64,4 M de parámetros en INT4-g64, lo que equivale a aproximadamente 35-40 MiB en disco y una huella de memoria de inferencia inferior a 200-300 MiB incluyendo el grafo y el VAD.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño reducido, cualquier GPU con al menos 0,5 GB de VRAM (GTX 1650, RTX 4090, A100, H100) es sobrecapacidad. En la práctica, la ejecución en CPU resulta viable.
- CPU: el runtime nativo en Rust reporta 21,5x tiempo real con beam=4, lo que permite transcripción en streaming en CPUs modernas sin GPU.
- Cabe holgadamente en cualquier GPU de consumo, incluidos dispositivos integrados.
- Opciones de despliegue: runtime tinyasr (Rust, commit `c2e03f2`), formato `.tzf` requiere descomprimir antes de cargar. También aparece la etiqueta ONNX, por lo que es previsible ejecución con ONNX Runtime. No se han confirmado adaptaciones a vLLM, llama.cpp, Ollama o TGI (estos runtimes están orientados a LLM y no aplican directamente a este ASR).
- Latencia y throughput: 21,5x tiempo real con beam=4 en el runtime Rust nativo, lo que implica un factor de aceleración suficiente para streaming y transcripción casi en vivo.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados junto al modelo. Referencias cualitativas:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-ne-en-cs-v1 | 64,4 M | no disponible | ne, en (code-switching) | Apache 2.0 | Hugging Face (repo del autor) |
| Whisper large-v3 (referencia general) | ~1,55 B | 30 s por ventana | multilingüe (incl. ne) | MIT | OpenAI / Hugging Face |
| Modelos ASR indios (Vaani, etc.) | no disponible | no disponible | múltiples lenguas del sur de Asia | no disponible | no disponible |

El modelo se sitúa en la categoría de ASR ultracompacto y especializado, con un tamaño dos órdenes de magnitud menor que Whisper large-v3 y orientado a un par de idiomas concreto. No se han publicado comparativas cuantitativas con estos modelos.

## Limitaciones y advertencias

- El modelo está especializado en nepalí e inglés; el rendimiento en otros idiomas no está cubierto y, en el propio par, el WER en SamaFiroz val (34,55 %) y FLEURS (32,32 %) indica margen de error apreciable, especialmente en audio de dominio general.
- Riesgo de alucinación en segmentos de audio ruidosos o con silencios mal segmentados; el VAD Silero mitiga pero no elimina este problema en ASR de extremo a extremo.
- No se han publicado análisis de sesgos por género, acento o variedad dialectal del nepalí; los resultados en sus conjuntos (p. ej. Svarah) sugieren variabilidad según dominio y acento.
- El commit del runtime (`c2e03f2`) y la versión `v10 / TZF7` sugieren acoplamiento a una versión concreta de tinyasr: cargar los pesos con otra versión puede fallar o producir discrepancias.
- Debe descomprimirse el archivo `.tzf.gz` a `.tzf` antes de la carga; el SHA-256 del `.tzf` es `5c69bc5a5bf599765fd57d1c00efa78737b8c2bc1e48de0b3d0b6c1035cf14a1` y el del `.tzf.gz` es `49ba9c3066be6d09d673542710c25c847b713c5443f431288ef6cf23697cb55c`.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar la atribución y revisar las licencias de los datos de entrenamiento, no detalladas en la ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo muy reciente (creado el 31 de diciembre de 2026) sin validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/siddarthan007/TinyASR-ne-en-cs-v1
- Repositorio del runtime tinyasr: https://github.com/dkaraush/tinyasr (commit `c2e03f2`)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado en la búsqueda web papers, blogs, demos ni otros enlaces adicionales asociados a este modelo.
