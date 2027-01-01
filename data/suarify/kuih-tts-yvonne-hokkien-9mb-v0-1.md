# Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1

## Resumen

kuih-tts-yvonne-hokkien-9mb-v0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX cuantizado a int8 con un tamaño de 9 MB, publicado por Suarify. Genera audio mono a 24 kHz con una única voz femenina denominada Yvonne y está especializado exclusivamente en hokkien (minnan), aceptando entrada en hanzi tradicional o simplificado. No habla inglés, malayo ni mandarín.

El modelo se distribuye bajo licencia Apache-2.0 y está pensado para despliegues ligeros donde el tamaño y la latencia importan más que la versatilidad lingüística. Su pipeline convierte hanzi a sílabas hokkien con tonos mediante un frontend G2P propio (`frontend/hokkien_layer.py`) basado en el diccionario Minnan del Ministerio de Educación de Taiwán y en reglas adicionales para variantes de Singapur y Malasia.

Es relevante ahora porque demuestra que es posible destilar un TTS de una lengua minoritaria a un artefacto de 9 MB ejecutable con `onnxruntime`, un caso poco común en el ecosistema open source y útil para aplicaciones embebidas o de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS en ONNX; el autor menciona una etapa de texto y una etapa de sonido fine-tuneadas, sin detallar la arquitectura interna) |
| Parametros totales | no disponible (repo de 0.0 GB; artefacto int8 de 9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | hokkien (minnan) únicamente; entrada en hanzi tradicional o simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Sí detalla el proceso de construcción en tres fases: primero, un modelo profesor (MERaLiON-OmniVoice-Hokkien-TTS) clonó la voz de referencia de Yvonne sobre 2.000 líneas de hokkien del corpus Paradee Hokkien; después, MERaLiON-3-3B-ASR transcribió cada clip y se conservaron 1.410 con tasa de error de caracteres (CER) igual o inferior a 0,35 (mediana 0,20); finalmente, las etapas de texto y de sonido del modelo estudiante se fine-tunearon sobre esos clips.

El frontend lingüístico convierte hanzi en sílabas hokkien con tonos usando el diccionario Minnan del MoE de Taiwán (vía `hokkien_g2p.py` de Paradee) más palabras de Singapur y Malasia (巴剎 pa-sat, 咖啡 ko-pi, etc.). Las reglas incluyen: la -h final es oclusiva glotal, las vocales nasales usan tilde, desplazamientos vocálicos de Singapur (ing→eng, ir→u, er→e) y palatalización de ts/s/j ante i. Los tonos 1/2/3/5 reutilizan marcas de tono mandarín del modelo y los tonos 4, 7 y 8 usan tres marcas nuevas (₄, ₇, ₈, ids 26-28).

Las entradas del modelo son `input_ids` (int64 [1,T], ids del vocabulario Kokoro v1.1), `speed` (float32 [1]), `pitch` (float32 [1], semitonos) y `range` (float32 [1], movimiento de tono). La salida es audio mono a 24 kHz con el volumen incrementado un 25 % internamente.

## Capacidades

- Síntesis de voz en hokkien a partir de texto en hanzi tradicional o simplificado.
- Control de velocidad (`speed`), tono (`pitch` en semitonos) y rango de entonación (`range`).
- Voz única femenina (Yvonne).
- Conversión G2P con tonos para hokkien, incluyendo vocabulario específico de Singapur y Malasia.
- Inferencia ligera mediante `onnxruntime`.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto.
- No soporta visión, audio de entrada ni otros modos multimodales.
- No habla inglés, malayo ni mandarín.

## Casos de uso

- Anuncios y avisos en espacios públicos: frases completas en hokkien para megafonía o cartelería sonora en barrios con población hablante, aprovechando las 9 MB del artefacto y la inferencia ONNX en dispositivos de bajo coste.
- Aplicaciones móviles o embebidas offline: integración de un TTS de hokkien en apps sin conexión (por ejemplo, guías o traductores) gracias al peso reducido y a la dependencia únicamente de `onnxruntime`, `soundfile` y `numpy`.
- Locuciones de muestra para aprendizaje de lengua: generación de frases de ejemplo en hokkien para materiales didácticos, con ajuste de velocidad y tono para facilitar la comprensión.
- Accesibilidad para personas mayores hablantes de hokkien: lectura en voz alta de mensajes en hanzi dentro de aplicaciones de asistencia, con una voz familiar y frases completas (donde el modelo rinde mejor).
- Doblaje de contenido corto: narración de piezas breves en hokkien en proyectos de preservación lingüística o comunitarios, aceptando que las frases cortas tienen mayor tasa de error y conviene agrupar texto en oraciones completas.
- Prototipado de pipelines de TTS multilingües: uso del frontend G2P y del modelo como base para investigar síntesis en lenguas minoritarias, con la posibilidad de sustituir o ampliar el léxico de Singapur/Malasia.

## Benchmarks y rendimiento

Evaluación con 125 líneas de hokkien no vistas en entrenamiento, puntuadas por MERaLiON-3-3B-ASR con tasa de error de caracteres (menor es mejor), medida antes del incremento de volumen:

| Metrica | Valor |
|---|---|
| Mediana de CER (125 líneas) | 0,38 |
| Líneas con CER ≤ 0,35 | 60 / 125 |
| Mediana de CER en 25 líneas cortas | 0,67 |
| Mediana de CER en las otras 100 líneas | 0,33 |

Se trata de una puntuación de transcripción automática, no de una prueba de escucha humana. Los resultados por línea están en `samples/bench_qc.json`. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras oficiales; con artefacto int8 de 9 MB, la huella de memoria es mínima y cabe en CPU.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecutarse con `onnxruntime`, por lo que funciona en CPU y en cualquier GPU compatible con ONNX Runtime.
- Cabe en cualquier GPU de consumo y en dispositivos embebidos; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (librería `onnxruntime`), con dependencias `soundfile` y `numpy`; el frontend requiere `opencc-python-reimplemented` para la conversión de hanzi.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yvonne-hokkien-9mb-v0.1 | no disponible (9 MB int8) | no disponible | CER mediana 0,38 en 125 líneas | Apache-2.0 | ONNX, Hugging Face |
| MERaLiON-OmniVoice-Hokkien-TTS | no disponible | no disponible | no disponible | MERaLiON Public Licence v3 | Hugging Face |
| paradee-hokkien-tts (frontend G2P, Apache-2.0; no es un TTS comparable completo en la información disponible) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No hay datos suficientes en la información proporcionada para una comparativa cuantitativa con modelos comparables de síntesis en hokkien.

## Limitaciones y advertencias

- El modelo solo habla hokkien; las entradas en mandarín, inglés o malayo no se sintetizan correctamente.
- Las frases cortas son el punto débil: la mediana de CER en 25 líneas cortas es 0,67 frente a 0,33 en las 100 restantes.
- La evaluación se basa en transcripción automática (MERaLiON-3-3B-ASR) y no en pruebas de escucha humana.
- Sesgos conocidos: no se documentan en la información disponible; al tratarse de una voz única (Yvonne) y de un corpus concreto, es previsible una cobertura desigual de variantes dialectales.
- Riesgo de alucinación o errores de pronunciación en términos fuera del léxico del frontend (diccionario Minnan del MoE de Taiwán más palabras de Singapur y Malasia).
- Restricciones de licencia: el modelo se publica bajo Apache-2.0, pero el audio del profesor procede de MERaLiON-OmniVoice-Hokkien-TTS, sujeto a la MERaLiON Public Licence v3, y el léxico del frontend proviene de `g0v/moedict-data-twblg` (CC BY-SA 4.0), por lo que conviene revisar las obligaciones derivadas en uso comercial.
- El autor no ofrece garantías de ningún tipo sobre el modelo ni sus salidas.
- En producción, el volumen se incrementa un 25 % dentro del modelo; hay que ajustarlo en el postprocesado si se requiere un nivel concreto.
- No se documentan capacidades de control prosódico más allá de `speed`, `pitch` y `range`.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1/resolve/main/samples/01.wav (y análogas para 02 a 10)
- Resultados de calidad por línea: `samples/bench_qc.json` (en el repositorio del modelo)
- Frontend G2P: `frontend/hokkien_layer.py` y `frontend/vendor/paradee_hokkien/hokkien_g2p.py` (en el repositorio del modelo)
- Licencia MERaLiON Public Licence v3: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS/resolve/main/MERaLiON-Public-Licence-v3.pdf
- Modelo profesor MERaLiON-OmniVoice-Hokkien-TTS: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Repositorio del G2P de Paradee: https://huggingface.co/sivasub987/paradee-hokkien-tts
- Diccionario Minnan (g0v/moedict-data-twblg): https://github.com/g0v/moedict-data-twblg
