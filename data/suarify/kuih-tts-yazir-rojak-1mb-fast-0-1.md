# Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1

## Resumen
Kuih TTS Yazir Rojak 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, publicado en Hugging Face como un grafo ONNX de 987.449 bytes (aproximadamente 1 MB) con salida de audio mono a 24 kHz. Está orientado a la generación de voz para inglés, malayo y mandarín, con especial énfasis en variantes mixtas de Singapur y Malasia: Singlish (inglés con influencias locales) y Manglish (malayo-inglés).

El modelo deriva de Suarify/kuih-tts-yazir-rojak-1mb-v0.1. La versión Fast 0.1 conserva los pesos del locutor, pero sustituye el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El número de versión Fast es independiente de la versión de entrenamiento. El objetivo es ofrecer una inferencia muy compacta en términos de almacenamiento (menos de 1 MB para el grafo de voz), pensada para entornos con recursos limitados, aunque el runtime y los recursos de pronunciación requieren almacenamiento adicional.

Por su tamaño y formato ONNX, el modelo se presenta como una alternativa ligera para prototipado de voz multilingüe en contextos de Singapur y Malasia. El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, y no se dispone de licencia declarada.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX; la descripción menciona banco armónico sustituido por suma en forma cerrada, normalización de solapamiento y limitador) |
| Parámetros totales | No disponible (tamaño del archivo ONNX: 987.449 bytes) |
| Parámetros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo text-to-speech) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh); variantes mixtas Singlish y Manglish |
| Licencia | No disponible |
| Formato de pesos | ONNX (`kuih-tts-yazir-rojak-1mb-fast-0.1.onnx`); salida de audio mono a 24 kHz |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna completa ni el proceso de entrenamiento. Se describe un grafo ONNX derivado de Suarify/kuih-tts-yazir-rojak-1mb-v0.1 que mantiene los pesos del locutor y aplica tres simplificaciones: reemplazo del banco armónico explícito por una suma en forma cerrada, precomputación de la normalización de solapamiento y simplificación de la interpolación del limitador. Estas modificaciones son de tipo de eficiencia de inferencia/grafo y no se presentan como cambios de entrenamiento.

No se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras técnicas de ajuste. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal. La validación publicada indica 60 comprobaciones de síntesis con salida finita, no silenciosa y por debajo de escala completa, y que las longitudes de las demos coincidieron con la fuente compacta; el autor advierte explicitamente que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptual ni velocidad específica por dispositivo.

## Capacidades
- Síntesis de voz (text-to-speech) a 24 kHz, mono.
- Soporte de texto en inglés, malayo y mandarín.
- Soporte de texto mixto Singlish y Manglish.
- Ajustes de prosodia: tono (pitch en semitonos), rango (range, escala el movimiento del tono) y velocidad (speed, acorta la lectura).
- Ejecución local mediante ONNX con un script de síntesis (`synth.py`).
- No se indican capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso
- Avisos y mensajes breves en Singlish o Manglish: el modelo permite generar frases de atención al público con mezcla de inglés y malayo, ajustando velocidad y tono para un tono conversacional en anuncios o megafonía.
- Prototipado de interfaces de voz en Singapur y Malasia: al ser un grafo ONNX de menos de 1 MB, se puede integrar en aplicaciones ligeras que requieran pronunciación localizada de inglés, malayo y mandarín sin depender de servicios en la nube.
- Generación de avisos multiidioma en equipos de transporte o comercio: el modelo puede producir prompts de audio en inglés, malayo y mandarín a partir de un mismo texto normalizado, con control de speed y pitch para adaptarse a distintos contextos.
- Evaluación rápida de prosodia en investigación: los parámetros pitch, range y speed permiten experimentar con variaciones de tono y cadencia para estudiar la percepción de voz sintética en variantes locales.
- Pruebas de integración en pipelines locales de audio: el modelo se ejecuta en local con dependencias Python y un modelo de spaCy, lo que permite validar la generación de WAV en un flujo reproducible.
- Uso en entornos con almacenamiento muy restringido: para aplicaciones embebidas o contenedores pequeños donde el peso del grafo de voz debe ser mínimo, aunque hay que contar con los recursos de runtime y pronunciación.
- Comparación de calidad entre versiones (compact source frente a Fast): el repositorio incluye `comparison.wav` con cuatro pares, lo que permite evaluar diferencias perceptuales antes de desplegar en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una validación interna de 60 comprobaciones de síntesis (salida finita, no silenciosa y por debajo de escala completa) y la coincidencia de longitudes con la fuente compacta, sin métricas objetivas de calidad, pronunciación o velocidad.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El grafo ONNX ocupa 987.449 bytes, pero no se especifica el consumo de memoria del runtime.
- GPU recomendadas: no disponible por parte del autor; al ser un modelo de menos de 1 MB, es razonable esperar ejecución en CPU, aunque no hay datos confirmados de latencia ni throughput.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: inferencia local con ONNX Runtime y el script `synth.py`; el repositorio requiere instalar `requirements.txt` y el modelo de spaCy `en_core_web_sm` para el procesamiento de texto.
- Latencia y throughput: no disponibles. El autor advierte que las 60 comprobaciones no establecen velocidad específica por dispositivo.

## Comparativa con modelos similares
| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yazir Rojak 1MB Fast 0.1 | ONNX de 987.449 bytes | No aplica (TTS) | en, ms, zh (más Singlish, Manglish) | No disponible | Hugging Face, 0 descargas, 0 likes |
| Suarify/kuih-tts-yazir-rojak-1mb-v0.1 | Modelo base declarado por el autor; no se especifica tamaño en la información disponible | No aplica (TTS) | No disponible en la información proporcionada | No disponible | Hugging Face (enlace en la model card) |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de otros autores en la información proporcionada, por lo que no es posible realizar una comparativa cuantitativa adicional.

## Limitaciones y advertencias
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; hay que contactar con el autor antes de desplegarlo en producción.
- Validación insuficiente: el autor indica que las 60 comprobaciones de síntesis no establecen precisión de pronunciación, equivalencia perceptual ni velocidad por dispositivo.
- Riesgo de errores de pronunciación en texto mixto Singlish/Manglish no verificado; las comprobaciones internas no cubren esta dimensión.
- Idiomas limitados a inglés, malayo y mandarín; no se indica soporte de otros idiomas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.
- El modelo no es autosuficiente en un único archivo: el runtime y los recursos de pronunciación requieren almacenamiento adicional y dependencias (incluido spaCy `en_core_web_sm`).
- Versión experimental: la versión Fast 0.1 se presenta como separada de la versión de entrenamiento y con simplificaciones de grafo; no hay evidencia publicada de equivalencia con el modelo base más allá de los cuatro pares de comparación de audio.
- Sesgos lingüísticos y culturales no evaluados en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.1/tree/d6cafbcc7c89b63be2c52f13b7c69ce20daa4008
- Grafo ONNX: `kuih-tts-yazir-rojak-1mb-fast-0.1.onnx` (dentro del repositorio)
- Audio de comparación: `samples/comparison.wav` (dentro del repositorio)
- Audio de vista previa: `samples/preview.wav` (dentro del repositorio)
- Validación: `validation.json` (dentro del repositorio)
- Script de síntesis: `synth.py` (dentro del repositorio)
