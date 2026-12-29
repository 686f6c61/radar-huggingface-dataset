# Suarify/kuih-tts-yiklun-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yiklun v0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado a voces malasias y a la mezcla de idiomas típica de Malasia: Singlish, Manglish, malayo, mandarín y frases mixtas. El archivo de pesos ONNX ocupa 986.248 bytes (aproximadamente 1 MB) y genera audio mono a 24 kHz. El modelo se publica bajo licencia Apache-2.0, lo que permite uso comercial y no comercial, y no requiere token de Hugging Face ni acceso privado para su descarga.

La propuesta del modelo es un compromiso extremo entre tamaño y capacidad: es una variante compacta de una familia de 2 MB que conserva el codificador de texto y el predictor de tiempos de la versión mayor, sustituyendo el decodificador por uno residual de 144 canales entrenado con características de un profesor alineado. El autor lo describe explícitamente como una release experimental compacta, y advierte de que las validaciones realizadas (salida finita y no silenciosa en 60 entradas) no establecen inteligibilidad ni naturalidad.

Es relevante ahora porque demuestra que se puede empaquetar un TTS multilingüe con soporte de code-switching en menos de 1 MB de pesos, algo útil para dispositivos con restricciones severas de almacenamiento o memoria y para casos donde el frontend de pronunciación y el runtime añaden más peso que el propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (codificador de texto, predictor de tiempos y decodificador residual de 144 canales; familia Kuih TTS) |
| Parametros totales | No disponible (pesos ONNX de 986.248 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; procesa texto de entrada para síntesis) |
| Tipos de cuantizacion | No disponible (se distribuye directamente en ONNX) |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh); variantes Singlish y Manglish |
| Licencia | Apache-2.0 (con excepciones para fuentes upstream declaradas, p. ej. Wiktionary CC BY-SA 4.0 o fuentes cantonenses CC BY 4.0) |
| Formato de pesos | ONNX (`kuih-tts-1mb-yiklun-v0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Kuih TTS y la versión de 1 MB conserva el codificador de texto y el predictor de tiempos de la familia de 2 MB. La innovación principal es el decodificador: un decodificador residual de 144 canales que aprende a partir de características de un profesor alineado, lo que permite comprimir la salida a aproximadamente 1 MB sin reentrenar el frontend completo. El pipeline incorpora calibración de salida, una corrección de sonorización sensible a la energía y limitación de picos local.

No se han publicado en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre técnicas como decodificación especulativa o atención lineal. El frontend de pronunciación y las dependencias de Python (incluido `en_core_web_sm` de spaCy) añaden espacio adicional más allá del archivo ONNX.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, malayo y mandarín, con soporte de Singlish y Manglish.
- Manejo de frases mixtas con cambio de idioma dentro de una misma oración (code-switching), por ejemplo mezclando inglés, malayo y mandarín.
- Control de velocidad (`--speed`), tono en semitonos (`--pitch`) y rango de movimiento de tono (`--range`).
- Generación de audio mono a 24 kHz.
- Ejecución local mediante ONNX, sin necesidad de token ni acceso privado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz para usuarios malasios: el modelo gestiona frases mezcladas en inglés, malayo y mandarín, adecuado para interfaces donde el usuario alterna idiomas en una misma oración.
- Sistemas embebidos y dispositivos con almacenamiento limitado: con pesos de menos de 1 MB, es viable integrarlo en hardware con poca memoria, aunque el runtime y el frontend de pronunciación ocupen más espacio que el propio modelo.
- Lectura de texto en aplicaciones móviles offline: permite convertir avisos o mensajes en audio sin depender de servicios en la nube, usando el runtime ONNX local.
- Prototipado de voces regionales: útil para experimentar con Singlish y Manglish en demos y pruebas de concepto antes de pasar a modelos mayores de la familia de 2 MB.
- Accesibilidad en contenido multilingüe: lectura en voz alta de textos que combinan inglés y malayo para usuarios con discapacidad visual, con control de velocidad y tono.
- Evaluación comparativa de compresión de modelos TTS: sirve como referencia para estudiar el impacto de reducir pesos de 2 MB a 1 MB en inteligibilidad y naturalidad, dado que el autor publica una comparación A/B entre ambas versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las 60 entradas de validación produjeron salida finita y no silenciosa por debajo del nivel máximo, pero señala explícitamente que estas comprobaciones no establecen inteligibilidad ni naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos ONNX ocupan 986.248 bytes, por lo que el consumo dominante proviene del runtime, del frontend de pronunciación y de las dependencias de Python.
- GPU recomendadas: no disponible; el modelo está en formato ONNX y puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño de los pesos es plausible en hardware de consumo, pero no hay datos publicados de latencia ni throughput.
- Opciones de despliegue: ejecución local con ONNX Runtime mediante el script `synth.py` del repositorio; requiere instalar `requirements.txt` y `en_core_web_sm` de spaCy.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kuih TTS 1MB · Yiklun v0.1 | 986.248 bytes (ONNX) | en, ms, zh (Singlish, Manglish) | Apache-2.0 | Hugging Face, público | Variante compacta experimental |
| Kuih TTS 2MB (familia) | ~2 MB | en, ms, zh | Apache-2.0 (según repositorio) | Hugging Face, público | Versión mayor de la que deriva la de 1 MB; comparación A/B publicada por el autor |
| Otras alternativas TTS multilingües | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El autor describe la release como experimental; las validaciones no garantizan inteligibilidad ni naturalidad.
- Riesgo de degradación en consonantes finales, tonos del mandarín y cambios de idioma, según advierte la propia model card.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero la síntesis puede producir artefactos o pronunciaciones incorrectas.
- Restricciones de licencia: Apache-2.0 para pesos y código, salvo donde se declara una licencia upstream (por ejemplo, Wiktionary CC BY-SA 4.0, léxicos de hokkien o fuentes cantonenses CC BY 4.0); los términos completos están en `LICENSE` y `NOTICE` del repositorio GitHub.
- Sin garantía: el modelo y sus salidas se proporcionan "AS IS", sin garantía de ningún tipo, y Suarify no asume responsabilidad por su uso.
- El tamaño del repositorio figura como 0.0 GB y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra de audio de 1 MB: `samples/Yiklun_1M.wav` (en el repositorio de Hugging Face)
- Comparación A/B 2 MB vs 1 MB: `samples/Yiklun_AB.wav` (en el repositorio de Hugging Face)
- Validación y SHA-256: `validation.json` (en el repositorio de Hugging Face)
