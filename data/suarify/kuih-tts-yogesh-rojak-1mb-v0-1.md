# Suarify/kuih-tts-yogesh-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yogesh v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, diseñado para generar voz malasia capaz de pronunciar frases en singlish, manglish, malayo, mandarín y mezclas de idiomas dentro de una misma oración. El modelo se distribuye en formato ONNX y su peso principal ocupa tan solo 986.248 bytes (aproximadamente 1 MB), lo que lo convierte en una propuesta extremadamente compacta para síntesis de voz en entornos con recursos limitados.

El problema que resuelve es el de la síntesis de voz multilingüe con alternancia de código (*code-switching*) en un entorno malasio y singapurense, un caso frecuentemente mal cubierto por los modelos TTS multilingües generalistas. La versión de 1 MB conserva el codificador de texto y el predictor de duración de la familia de 2 MB, y añade un decodificador residual de 144 canales entrenado a partir de características de profesor alineadas, junto con calibración de salida, corrección de sonoridad sensible a la energía y limitación de picos local.

Se trata de una publicación experimental (v0.1) orientada a pruebas de concepto y despliegues muy restringidos en memoria, no a producción de alta fidelidad. El autor advierte explícitamente de que las validaciones realizadas solo comprueban que las salidas son finitas, no silenciosas y no superan el fondo de escala, sin establecer inteligibilidad ni naturalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS con codificador de texto, predictor de duración y decodificador residual de 144 canales) |
| Parametros totales | No disponible (peso ONNX de 986.248 bytes; el número de parámetros no se indica) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye un único peso ONNX de 986.248 bytes) |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh); además singlish y manglish con mezcla de frases |
| Licencia | Apache-2.0 (con excepciones de licencias upstream para determinados léxicos: CC BY-SA 4.0 para Wiktionary y léxicos hokkien, CC BY 4.0 para fuentes cantonés) |
| Formato de pesos | ONNX |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Librería | onnx |
| Tarea (pipeline) | text-to-speech |

## Arquitectura y entrenamiento

La información disponible describe un modelo TTS compuesto por un codificador de texto y un predictor de duración heredados de la familia de modelos de 2 MB, más un decodificador residual de 144 canales que aprende a partir de características de profesor alineadas. El pipeline incluye además calibración de salida, una corrección de sonoridad sensible a la energía y limitación de picos local. No se especifica si la arquitectura base es un transformer, un modelo acústico neuronal o una combinación híbrida, ni se detallan el número de capas, la dimensión de los embeddings ni el vocabulario.

Tampoco se indica el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO, que en TTS normalmente no aplican. El autor menciona un frontend de pronunciación y dependencias de Python adicionales (incluido el modelo de spaCy `en_core_web_sm`) que no forman parte del peso de 986.248 bytes. La validación realizada cubre 60 entradas, todas con salida finita, no silenciosa y por debajo del fondo de escala, pero el propio autor subraya que estas comprobaciones no establecen inteligibilidad ni naturalidad. Se trata, por tanto, de una release experimental y compacta.

## Capacidades

- Generación de voz a partir de texto en inglés, malayo y mandarín, con soporte declarado para singlish y manglish.
- Pronunciación de frases mixtas con alternancia de código dentro de una misma oración (por ejemplo, mezclando inglés, malayo y mandarín).
- Control de velocidad de lectura mediante el parámetro `--speed` (valores superiores a 1 acortan la lectura).
- Control de tono en semitonos mediante el parámetro `--pitch`.
- Control del rango de movimiento de tono mediante el parámetro `--range`.
- Síntesis a 24 kHz mono en formato WAV.
- Ejecución local mediante ONNX, sin necesidad de token de Hugging Face, inicio de sesión ni acceso privado.
- Inclusión de corrección de sonoridad sensible a la energía y limitación de picos local para evitar saturación.
- No se documentan capacidades de clonación de voz, emoción explícita, tool calling ni razonamiento multi-paso, por lo que no están disponibles.

## Casos de uso

- Pruebas de concepto de voz malasia en aplicaciones móviles: el peso ONNX de 986.248 bytes permite integrar síntesis de voz en apps con presupuesto de almacenamiento muy ajustado, aceptando la pérdida de naturalidad propia de la versión de 1 MB.
- Prototipado de asistentes conversacionales con alternancia de código: el modelo puede leer frases del tipo "Already close meh? Can wait lah." o mezclas de inglés, malayo y mandarín, lo que sirve para validar experiencias multilingües en mercados de Malasia y Singapur antes de pasar a un modelo de mayor tamaño.
- Generación de avisos y locuciones cortas en kioscos o sistemas embebidos: la huella reducida facilita el despliegue en dispositivos con poca memoria, siempre que el frontend de pronunciación y las dependencias de Python puedan ejecutarse en el entorno.
- Evaluación comparativa de calidad frente a la versión de 2 MB: el repositorio incluye muestras de audio A/B (2 MB frente a 1 MB) que permiten medir de forma subjetiva la degradación en consonantes finales, tonos del mandarín y cambios de idioma.
- Investigación en TTS de bajo coste: el enfoque de decodificador residual de 144 canales entrenado con características de profesor alineadas puede servir como referencia reproducible para estudiar compresión de modelos de voz.
- Demostraciones y entornos de formación: al no requerir autenticación en Hugging Face y publicarse bajo Apache-2.0, es adecuado para talleres y tutoriales sobre despliegue local de TTS con ONNX.
- Experimentación con control prosódico: los parámetros de velocidad, tono en semitonos y rango permiten explorar ajustes de prosodia en frases cortas con fines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente documenta que las 60 entradas de validación produjeron salida finita, no silenciosa y por debajo del fondo de escala, y remite a ficheros `validation.json` y comprobaciones SHA-256. No hay métricas objetivas de inteligibilidad (por ejemplo, MOS o WER de ASR) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El peso ONNX ocupa 986.248 bytes, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer o incluso en CPU; el consumo real dependerá del frontend de pronunciación y de las dependencias de Python (spaCy `en_core_web_sm` y otras).
- GPU recomendadas: no se especifican. Por el tamaño del peso, cualquier GPU consumer (por ejemplo, gama RTX) o ejecución en CPU resulta viable; no se detallan modelos concretos como A100 o H100.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamaño sub-megabyte del peso, aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: ejecución local con ONNX Runtime desde el repositorio del proyecto mediante `python synth.py`, instalando antes `requirements.txt` y `python -m spacy download en_core_web_sm`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Solo se indica que valores de `--speed` superiores a 1 acortan la lectura, sin cifras de latencia ni de tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones numéricas de modelos comparables en la información proporcionada, por lo que no es posible construir una comparativa rigurosa con cifras.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Kuih TTS 1MB · Yogesh v0.1 | No disponible (peso ONNX de 986.248 bytes) | No disponible | en, ms, zh; singlish y manglish | Apache-2.0 (con excepciones upstream) | Sin benchmarks publicados |
| Alternativas de la misma categoría (TTS malasio o multilingüe) | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación interna documentada por el autor es frente a la versión de 2 MB de la misma familia, para la que se incluyen muestras de audio A/B pero no métricas objetivas.

## Limitaciones y advertencias

- Modelo experimental (v0.1): el autor advierte de que las validaciones realizadas no establecen inteligibilidad ni naturalidad; pueden aparecer problemas en consonantes finales, tonos del mandarín y cambios de idioma.
- Riesgo de artefactos de síntesis: al ser una versión comprimida a 1 MB frente a la de 2 MB, es previsible una degradación de la calidad acústica, aunque no se cuantifica.
- Sesgos: no se documentan sesgos conocidos, pero la voz está entrenada específicamente con acento malasio, lo que limita su idoneidad para otras variantes del inglés o del malayo.
- Cobertura de idiomas: el soporte declarado se limita a en, ms y zh, con énfasis en singlish y manglish; otros idiomas no están cubiertos.
- Restricciones de licencia: los pesos y el código de ejecución se publican bajo Apache-2.0 (uso comercial y no comercial permitido), pero existen excepciones por licencias upstream de determinados léxicos (CC BY-SA 4.0 de Wiktionary y léxicos hokkien; CC BY 4.0 de fuentes cantonés), cuyos términos completos están en `LICENSE` y `NOTICE` del repositorio de GitHub. Es necesario revisarlos antes de un uso comercial.
- Dependencias externas: el despliegue requiere instalar `requirements.txt` y el modelo de spaCy `en_core_web_sm`, que añaden espacio y dependencias más allá del peso ONNX.
- Ausencia de benchmarks: no hay métricas objetivas publicadas, por lo que cualquier decisión de producción debería basarse en una evaluación propia de calidad.
- Documentación y adopción mínimas: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repositorio aparece como 0.0 GB, lo que sugiere una publicación muy reciente (creada el 22 de diciembre de 2026) y sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.1
- Repositorio GitHub (código, LICENSE y NOTICE): https://github.com/suarify/kuih-tts
- Muestra de audio de 1 MB: `samples/Yogesh_1M.wav` (dentro del repositorio del modelo)
- Comparativa A/B 2 MB frente a 1 MB: `samples/Yogesh_AB.wav` (dentro del repositorio del modelo)
- Validación y hashes SHA-256: `validation.json` (dentro del repositorio del modelo)
- Pesos ONNX: `kuih-tts-1mb-yogesh-v0.1.onnx` (986.248 bytes, dentro del repositorio del modelo)
