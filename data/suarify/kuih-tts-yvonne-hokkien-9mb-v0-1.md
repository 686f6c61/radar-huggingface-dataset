# Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1

## Resumen

`kuih-tts-yvonne-hokkien-9mb-v0.1` es un modelo de síntesis de voz (text-to-speech) en formato ONNX int8 de tan solo 9 MB, publicado por Suarify. Genera voz femenina (la voz de Yvonne) que habla exclusivamente hokkien (minnan), aceptando texto en hanzi tradicional o simplificado como entrada. No habla inglés, malayo ni mandarín.

El modelo se construyó mediante destilación: un profesor (MERaLiON-OmniVoice-Hokkien-TTS) clonó la voz de referencia de Yvonne sobre 2.000 líneas de hokkien del corpus Paradee Hokkien, y las etapas de texto y sonido del estudiante se afinaron sobre las 1.410 líneas que superaron un control de calidad con MERaLiON-3-3B-ASR (error de carácter ≤ 0,35). El resultado es un modelo muy ligero, pensado para entornos con recursos muy limitados.

Su relevancia radica en la combinación de tamaño extremadamente reducido (9 MB), licencia Apache-2.0 y soporte de un idioma de bajos recursos como el hokkien, con un front-end G2P específico que cubre tonos y variantes de Singapur y Malasia. El repo figura con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de síntesis de voz en ONNX; el autor menciona "etapas de texto y sonido" del estudiante) |
| Parametros totales | No disponible (el fichero pesa 9 MB en int8 ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (síntesis de voz; entrada `input_ids` int64 [1,T]) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Hokkien (minnan) exclusivamente; código `nan`. No soporta inglés, malayo ni mandarín |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |

Otros datos relevantes de la model card:

| Parametro | Valor |
|---|---|
| Entrada | Hanzi (tradicional o simplificado); `input_ids` (vocab Kokoro v1.1) generados por `frontend/hokkien_layer.py` |
| Controles de inferencia | `speed` (float32 [1], 1 = normal), `pitch` (float32 [1], semitonos, por defecto 0), `range` (float32 [1], 1 = normal, 0,5 = más plano, 1,5 = más vivo) |
| Salida | Audio mono a 24 kHz; volumen incrementado un 25 % dentro del modelo |
| Dependencias | `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented` |
| Tamaño del repo | 0,0 GB (el autor indica 9 MB para el ONNX int8) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El autor no publica los detalles arquitectónicos internos (número de capas, dimensión del modelo, tipo exacto de bloque). La model card describe un esquema de destilación en tres pasos: un modelo profesor (MERaLiON-OmniVoice-Hokkien-TTS, construido sobre OmniVoice) clona la voz de referencia de Yvonne sobre 2.000 líneas de hokkien del corpus Paradee Hokkien; a continuación, MERaLiON-3-3B-ASR transcribe cada clip y se conservan 1.410 con error de carácter de 0,35 o inferior (mediana 0,20); por último, las etapas de texto y sonido de un modelo estudiante se afinan sobre esos clips. El resultado se exporta a ONNX int8 (9 MB).

El front-end de texto (`frontend/hokkien_layer.py`) convierte hanzi en sílabas de hokkien con tonos, usando el diccionario minnan de Taiwán (vía `hokkien_g2p.py` de Paradee) más palabras de Singapur y Malasia (por ejemplo, 巴剎 pa-sat, 咖啡 ko-pi). Aplica reglas específicas: la -h final es oclusión glotal, las vocales nasales llevan tilde, hay desplazamientos vocálicos de Singapur (ing→eng, ir→u, er→e) y palatalización de ts/s/j ante i. Los tonos se sitúan tras cada sílaba: los tonos 1/2/3/5 reutilizan las marcas de tono del mandarín de Kokoro, y los tonos 4, 7 y 8 usan tres marcas nuevas (₄ ₇ ₈, ids 26-28). No se indica si hubo RLHF o DPO; no disponible.

## Capacidades

- Síntesis de voz (text-to-speech) en hokkien a partir de hanzi tradicional o simplificado.
- Voz femenina concreta (Yvonne), clonada a partir de una referencia mediante el modelo profesor.
- Control de velocidad (`speed`), tono (`pitch`, en semitonos) y rango de movimiento tonal (`range`).
- Conversión automática de hanzi a sílabas con tonos mediante el front-end G2P incluido, con cobertura del diccionario minnan de Taiwán y de vocabulario de Singapur y Malasia.
- Salida de audio a 24 kHz en mono.
- No dispone de tool calling, razonamiento, generación de código, visión, audio de entrada ni modo de pensamiento (es un modelo puramente TTS).

## Casos de uso

- Anuncios y avisos públicos en hokkien: se introduce el texto en hanzi y se obtiene un WAV para megafonía, radio comunitaria o transporte; adecuado por su tamaño de 9 MB, que permite desplegarlo en dispositivos empotrados.
- Lectura de textos comunitarios y educativos: comunidades de habla hokkien en Singapur, Malasia y Taiwán pueden generar locuciones de cuentos, noticias locales o material escolar sin depender de servicios en la nube.
- Automatización de locuciones para radio o pódcast en minnan: generación por lotes de fragmentos de audio usando la API de ONNX Runtime y el script `synth.py`.
- Asistentes de voz en dispositivos de bajo consumo: al ser un ONNX int8 de 9 MB, puede ejecutarse en hardware sin GPU y con poca RAM, apropiado para altavoces o terminales de atención al público.
- Accesibilidad y preservación lingüística: convertir textos escritos en hokkien a audio para personas con dificultades de lectura o para documentación oral del idioma.
- Integración en aplicaciones web o móviles con síntesis a demanda: el modelo se puede servir con `onnxruntime` y devolver audio a 24 kHz, aunque con las limitaciones de calidad descritas en la sección siguiente.
- Cualquier uso en el que se requiera inglés, malayo o mandarín queda fuera de su alcance; el modelo solo habla hokkien.

## Benchmarks y rendimiento

El autor publica una evaluación de calidad con 125 líneas de hokkien reservadas (no usadas en entrenamiento), puntuadas por MERaLiON-3-3B-ASR con error de carácter (menor es mejor), medida antes del incremento de volumen:

| Métrica | Resultado |
|---|---|
| Mediana de error de carácter (125 líneas) | 0,38 |
| Líneas con error ≤ 0,35 | 60 de 125 |
| Mediana en 25 líneas cortas | 0,67 |
| Mediana en las otras 100 líneas | 0,33 |

No hay comparación con otros modelos publicada. El autor advierte de que esta es una puntuación de transcripción automática, no una prueba de escucha humana. Los resultados por línea están en `samples/bench_qc.json`. No se han publicado benchmarks tipo MMLU, HumanEval o GSM8K porque no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; el fichero ONNX int8 ocupa 9 MB, por lo que puede ejecutarse en CPU.
- GPU recomendada: no necesaria; cualquier CPU moderna con `onnxruntime` es suficiente. No se publican requisitos específicos de GPU.
- Cabe en GPU de consumo y también en dispositivos empotrados o sin acelerador dedicado.
- Opciones de despliegue: `onnxruntime` en Python, integrable en pipelines propios mediante el script `synth.py`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1` | TTS ONNX int8 | 9 MB | Hokkien | Apache-2.0 | Hugging Face (autor Suarify) |
| MERaLiON-OmniVoice-Hokkien-TTS | TTS (modelo profesor) | No disponible | Hokkien | Uso confirmado por el propietario el 2026-12-23 (según el autor) | No disponible en detalle en la información |
| MERaLiON-3-3B-ASR | ASR (verificador) | 3B | No disponible | No disponible | No disponible en detalle en la información |

No se dispone de datos de rendimiento ni de contexto comparativo para los modelos citados, ni de otros modelos TTS de hokkien en la información proporcionada.

## Limitaciones y advertencias

- Solo habla hokkien: no soporta inglés, malayo ni mandarín.
- Calidad desigual: las frases cortas son el punto débil (mediana de error de carácter de 0,67 en 25 líneas cortas frente a 0,33 en las otras 100); las frases completas funcionan mejor.
- La evaluación es automática (MERaLiON-3-3B-ASR), no una prueba de escucha humana; el propio autor lo advierte.
- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alucinación o errores de pronunciación: no documentado; el error de carácter mediano de 0,38 en líneas reservadas indica que una parte del audio sintetizado no se transcribe correctamente.
- Idiomas de bajos recursos: la cobertura del front-end G2P depende del diccionario minnan de Taiwán y de las reglas añadidas para Singapur y Malasia; otras variantes del hokkien pueden no estar cubiertas.
- Licencia: Apache-2.0 para el modelo, pero se deben respetar las licencias de los recursos de origen (audio del profesor con permiso confirmado por el propietario; diccionario minnan CC BY-SA 4.0; `hokkien_g2p.py` Apache-2.0). Ver `frontend/vendor/paradee_hokkien/NOTICE`.
- El volumen se incrementa un 25 % dentro del modelo; hay que tenerlo en cuenta si se integra en una cadena de audio con normalización.
- Repo con 0 descargas y 0 likes en el momento de la consulta: la validación comunitaria es inexistente.
- No se documentan packs de evaluación ni pruebas de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1/resolve/main/samples/01.wav (y `samples/02.wav` a `samples/10.wav`)
- Resultados por línea: `samples/bench_qc.json`
- Front-end G2P: `frontend/hokkien_layer.py` y `frontend/vendor/paradee_hokkien/hokkien_g2p.py`
- Aviso de licencias de terceros: `frontend/vendor/paradee_hokkien/NOTICE`
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fuente de datos lingüísticos: Taiwan MoE Dictionary of Frequently-Used Taiwan Minnan vía g0v/moedict-data-twblg (CC BY-SA 4.0)
- No se proporcionan papers, blogs ni demos adicionales.
