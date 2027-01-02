# Suarify/kuih-tts-yeeling-rojak-1mb-v0.2

## Resumen

Kuih TTS Yeeling 1 MB v0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, publicado en Hugging Face el 30 de diciembre de 2026. Implementa una única voz femenina en un archivo ONNX de 985 KB que se ejecuta en CPU, con salida a 24 kHz mono. Está orientado al fenómeno lingüístico malasio del «rojak»: mezclas naturales de inglés local, malayo y mandarín dentro de una misma frase, lo que lo hace adecuado para contextos multilingües de Malasia y Singapur.

El modelo combina dos subredes destiladas: una parte acústica de 0,57 M de pesos y una parte de texto de 0,52 M de pesos, entrenadas a partir de los modelos de referencia de la propia familia (Yamini 1 MB y Yeeling 9 MB). La relevancia principal radica en su tamaño extremo: menos de 1 MB en disco y capacidad de sintetizar a 31 veces el tiempo real en un solo hilo de CPU, lo que permite desplegarlo en dispositivos con recursos muy limitados sin GPU.

La versión 0.2 mejora sobre la 0.1 en inteligibilidad (error de caracteres medio del 12,6 % al 9,0 %) y mantiene la licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales declaradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera de dos etapas (parte de texto + parte acústica) exportada a ONNX; compatible con vocabulario Kokoro v1.1 |
| Parámetros totales | Aproximadamente 1,09 M (0,57 M acústicos + 0,52 M de texto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; procesa la secuencia de entrada por frase) |
| Tipos de cuantización | Pesos empaquetados a 8 bits (parte acústica) y mayoritariamente a 4 bits (parte de texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Inglés local malasio (en), malayo (ms), mandarín (zh) y mezclas rojak entre ellos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 985 KB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos componentes típico de TTS neuronal: un frontend de texto que convierte la entrada en identificadores del vocabulario Kokoro v1.1 (gestionado por scripts en `frontend/` con dependencias `misaki`, `jieba` y `pypinyin`) y un decodificador acústico que genera la onda de audio. La parte acústica (0,57 M de pesos) se inicializó desde Kuih TTS Yamini 1 MB y se adaptó a la voz Yeeling con unas 600 líneas leídas por el modelo Yeeling 9 MB. La parte de texto (0,52 M de pesos) se entrenó posteriormente para imitar la temporización, el tono y las características del modelo de 9 MB a partir de 1.700 líneas.

Los pesos se cuantizan tras el entrenamiento: 8 bits para la parte acústica y predominantemente 4 bits para la parte de texto, con desempaquetado en tiempo de carga del archivo ONNX. La model card no documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas de alineamiento como RLHF o DPO, por lo que esos datos figuran como no disponibles.

## Capacidades

- Síntesis de voz femenina en inglés local malasio, malayo y mandarín, incluyendo frases mezcladas (code-switching rojak) como «Eh boss, the parcel already reach or not ah?».
- Salida de audio a 24 kHz mono, con control de velocidad, tono (en semitonos) y rango de movimiento tonal como parámetros de entrada.
- Ejecución íntegra en CPU en un único archivo ONNX de 985 KB, sin necesidad de GPU.
- Control fino mediante entradas: `speed` (1 = normal, >1 más rápido), `pitch` (desplazamiento en semitonos, 0 por defecto) y `range` (movimiento tonal: 0,5 más plano, 1,5 más vivaz).
- Integración Python directa con ONNX Runtime, SoundFile y NumPy.
- No soporta tool calling, agentes, razonamiento multietapa ni visión: es exclusivamente un modelo TTS.

## Casos de uso

- Atención al cliente regional en Malasia: el modelo puede leer respuestas de un chatbot en malayo, inglés local o mezclas de ambos, manteniendo el registro coloquial que usan los usuarios en conversaciones reales de soporte.
- Sistemas de megafonía y avisos en comercios: mensajes como «Saya akan sampai dalam lima belas minit, tunggu sekejap ya» se generan en CPU sin infraestructura de GPU, aptos para Raspberry Pi o mini-PC.
- Lectura en voz alta en aplicaciones móviles sin conexión: el tamaño de 985 KB permite embeber el modelo en aplicaciones Android o iOS para narrar notificaciones o artículos en contextos multilingües.
- Prototipado de asistentes de voz para el mercado singapurense/malasio: el soporte de rojak reduce la fricción en diálogos informales donde el usuario alterna mandarín, inglés y malayo.
- Accesibilidad para contenidos escritos mixtos: convertir textos de guías turísticas o menús que alternan idiomas en audio comprensible, con control de velocidad para usuarios con dificultades de lectura.
- Pruebas A/B de voces en producción: el bajo coste computacional permite generar cientos de variantes de un mismo aviso con distintos parámetros de tono y velocidad para seleccionar la configuración óptima.
- Integración en avisos de transporte público: anuncios bilingües (malayo + mandarín) como «请问你们几点开门?» o mensajes de retraso generados en tiempo real en sistemas embebidos sin GPU.

## Benchmarks y rendimiento

La model card ofrece una tabla comparativa interna sobre 90 líneas no vistas en entrenamiento (20 de inglés local, 20 de malayo, 20 de mandarín, 15 de inglés+malayo y 15 de mandarín+inglés):

| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.3 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,48 | 1,48 | 1,51 | 1,37 |
| Error de caracteres medio (ASR) | 9,7 % | 9,0 % | 8,9 % | 12,6 % |
| Error de caracteres solo mandarín | 18,6 % | 15,0 % | 12,4 % | 23,2 % |
| Error de caracteres solo inglés local | 9,5 % | 9,2 % | 8,4 % | 11,5 % |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 64x tiempo real | 31x | 21x | No medido |
| Tamaño de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |

El autor advierte que UTMOS mide calidad acústica, no acento ni tonos, y que las puntuaciones dependen de las líneas de prueba, por lo que solo son comparables dentro de esta tabla. La velocidad en navegador no se ha medido. No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K y similares) en la información disponible, pues no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM para inferencia: 0 GB; el modelo se ejecuta íntegramente en CPU y memoria RAM del sistema.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU x86 o ARM moderna.
- Cabe en cualquier dispositivo consumer, incluidos Raspberry Pi y mini-PC; el archivo pesa 985 KB.
- Opciones de despliegue: ONNX Runtime (librería `onnxruntime`), integración Python con `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI por no tratarse de un LLM.
- Latencia y throughput: 31 veces el tiempo real en un único hilo de CPU (Ryzen 7 7730U), según la comparativa interna. La variante «1 MB Fast 0.2» del mismo autor alcanza 64 veces el tiempo real, aunque con peor inteligibilidad en mandarín (18,6 % de error de caracteres frente al 15,0 %).

## Comparativa con modelos similares

| Modelo | Parámetros aprox. | Tamaño | Idiomas | Error de caracteres medio | Licencia |
|---|---|---|---|---|---|
| Kuih TTS Yeeling 1 MB v0.2 | 1,09 M | 985 KB | en local, ms, zh (rojak) | 9,0 % | Apache-2.0 |
| Kuih TTS Yeeling 1 MB Fast 0.2 | No disponible | 992 KB | en local, ms, zh (rojak) | 9,7 % | Apache-2.0 |
| Kuih TTS Yeeling 9 MB v0.3 | No disponible | 9,3 MB | en local, ms, zh (rojak) | 8,9 % | Apache-2.0 |
| Kuih TTS Yeeling 1 MB v0.1 | No disponible | 986 KB | en local, ms, zh (rojak) | 12,6 % | Apache-2.0 |

No se dispone de datos en la información proporcionada sobre modelos TTS externos comparables (por ejemplo, de Kokoro, Piper o Coqui) en cuanto a parámetros, contexto o rendimiento en el mismo conjunto de prueba.

## Limitaciones y advertencias

- El modelo solo soporta inglés local malasio, malayo y mandarín; no incluye tamil, a pesar de ser uno de los idiomas oficiales de Malasia y Singapur.
- Las líneas en mandarín y en inglés local son ligeramente menos claras que las del modelo de 9 MB (15,0 % y 9,2 % de error de caracteres frente a 12,4 % y 8,4 %).
- La puntuación UTMOS (1,48 sobre 5) es baja para esta voz incluso en la versión de 9 MB, lo que indica que la naturalidad acústica no es un punto fuerte del modelo.
- Algunas expresiones coloquiales o jerga «rojak» pueden pronunciarse de forma incorrecta.
- UTMOS no evalúa acento ni tonos, por lo que la calidad percibida en mandarín podría ser inferior a la que sugiere la métrica.
- No se ha medido la velocidad de inferencia en navegador.
- La licencia Apache-2.0 permite uso comercial y no comercial, pero el autor declara excepciones si existe una licencia upstream distinta en el frontmatter; el modelo se proporciona «AS IS» sin garantías ni responsabilidad.
- El modelo no es un LLM: no realiza razonamiento, generación de texto, tool calling ni agentes, y no tiene ventana de contexto en el sentido habitual.
- La cuantización agresiva (4 bits en la parte de texto) puede degradar la fidelidad en entradas fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Variante Fast: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.2
- Modelo 9 MB v0.3: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.3
- Modelo Yamini 1 MB (base de la parte acústica): https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2/resolve/main/samples/01.wav (y 02.wav a 10.wav en la misma ruta)
