# Suarify/kuih-tts-yazir-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yazir v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, orientado a voces de Malasia capaces de manejar Singlish, Manglish, malayo, mandarín y frases mezcladas entre idiomas. El modelo se distribuye en formato ONNX con un peso de 986.248 bytes (aproximadamente 1 MB), lo que lo convierte en una propuesta extremadamente compacta para despliegue en entornos con recursos muy limitados.

La arquitectura combina el codificador de texto y el predictor de duración de la familia de 2 MB con un decodificador residual de 144 canales entrenado sobre características de profesor alineadas. Incluye calibración de salida, corrección de sonoridad consciente de la energía y limitación local de picos. Genera audio mono a 24 kHz.

Es relevante ahora porque explora el límite inferior de tamaño para TTS multilingüe con mezcla de idiomas (code-switching), un caso frecuente en el sudeste asiático y poco cubierto por modelos occidentales. El autor lo califica explícitamente como una release experimental compacta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de texto + predictor de duración (herencia de la familia 2 MB) + decodificador residual de 144 canales sobre ONNX |
| Parámetros totales | No disponible (peso ONNX de 986.248 bytes) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (distribución en ONNX) |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh); además Singlish y Manglish según etiquetas |
| Licencia | Apache-2.0 (con excepciones por licencias upstream: CC BY-SA 4.0 en léxicos Wiktionary/Hokkien, CC BY 4.0 en fuentes cantonés) |
| Formato de pesos | ONNX |
| Frecuencia de salida | 24 kHz, mono |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de texto y el predictor de duración de la familia Kuih TTS de 2 MB, y sustituye el decodificador por uno residual de 144 canales entrenado a partir de características de profesor alineadas. Sobre esa salida se aplican tres etapas de postprocesado: calibración de salida, una corrección de sonoridad sensible a la energía y limitación local de picos.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF/DPO ni innovaciones adicionales como decodificación especulativa. El autor indica que la validación consistió en 60 entradas que produjeron salida finita, no silenciosa y por debajo de la escala completa, y advierte que esas comprobaciones no establecen inteligibilidad ni naturalidad.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, malayo y mandarín.
- Manejo de Singlish y Manglish, incluyendo frases mixtas de varias lenguas en una misma oración.
- Control de velocidad de lectura (valores superiores a 1 acortan la lectura).
- Control de tono en semitonos y de rango de movimiento de tono.
- Generación de audio mono a 24 kHz.
- Ejecución local mediante ONNX y un frontend de pronunciación con dependencias de Python.
- No dispone de tool calling, agentes, visión, audio de entrada ni modo thinking.

## Casos de uso

- Atención al cliente en Malasia: el modelo puede sintetizar respuestas en malayo, inglés y mandarín, incluyendo frases mixtas habituales en la región, integrándose en un pipeline de IVR o chatbot con recursos mínimos.
- Audiolibros y contenido educativo multilingüe: permite leer textos con mezcla de inglés y malayo sin cambiar de motor de voz, ajustando velocidad y tono por segmento.
- Sistemas embebidos y dispositivos IoT: con un peso de 1 MB en ONNX, cabe en dispositivos con memoria muy limitada donde modelos de varios cientos de MB no serían viables.
- Generación de avisos y notificaciones dinámicas: anuncios de transporte, recordatorios o alertas que requieren pronunciación en malayo e inglés alternativamente.
- Prototipado de asistentes de voz en Singapur y Malasia: útil para validar productos que deben manejar Singlish y Manglish antes de invertir en un modelo mayor.
- Contenido para redes sociales y demos: producción rápida de clips de voz con control de tono y velocidad para pruebas de UX o presentaciones.
- Accesibilidad: lectura de interfaces o documentos en malayo, inglés y mandarín en dispositivos antiguos o de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta una validación interna de 60 entradas comprobando que la salida es finita, no silenciosa y no satura, sin métricas de inteligibilidad, MOS ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: muy baja; los pesos ONNX ocupan menos de 1 MB, aunque el frontend de pronunciación y las dependencias de Python añaden consumo adicional no cuantificado en la model card.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; también es viable en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada, dado el tamaño del peso.
- Opciones de despliegue: ONNX Runtime (vía `synth.py` del repositorio y `requirements.txt`); requiere `spacy` con `en_core_web_sm` para el frontend.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kuih TTS 1MB · Yazir v0.1 | ~1 MB (ONNX) | en, ms, zh (Singlish/Manglish) | ONNX | Apache-2.0 (con excepciones upstream) | Experimento compacto, region Malasia |
| Kuih TTS 2 MB (familia) | ~2 MB | en, ms, zh | ONNX | Apache-2.0 | Versión de referencia con la que se compara el 1 MB (preview A/B en el repo) |
| Otros TTS multilingües open source | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información facilitada |

La única comparativa documentada es con la variante de 2 MB de la misma familia, mediante un archivo de audio A/B incluido en el repositorio.

## Limitaciones y advertencias

- El modelo se presenta como experimental compacto; el autor advierte de posibles cambios en consonantes finales, tonos del mandarín y transiciones de idioma.
- La validación publicada (60 entradas) no evalúa inteligibilidad ni naturalidad; no hay métricas subjetivas (MOS) ni benchmarks.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o audio degradado, no cuantificado.
- Limitación idiomática: solo se cubren en, ms, zh; Singlish y Manglish se abordan como variantes dialectales, sin garantía de cobertura exhaustiva.
- Licencia Apache-2.0 con excepciones: ciertos requisitos upstream (CC BY-SA 4.0 en léxicos Wiktionary/Hokkien, CC BY 4.0 en fuentes cantonés) deben respetarse; consultar `LICENSE` y `NOTICE` en el repositorio de GitHub.
- Sin garantía: el modelo se distribuye AS IS y Suarify no asume responsabilidad por ningún uso.
- Requiere dependencias de Python y un modelo de spaCy (`en_core_web_sm`), de modo que el despliegue real ocupa más que el peso ONNX.
- No es apto para tool calling, agentes ni pipelines multimodales; su alcance se limita a TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Samples de audio: `samples/Yazir_1M.wav` y `samples/Yazir_AB.wav` (en el repositorio del modelo)
- Validación y SHA-256: `validation.json` (en el repositorio del modelo)
