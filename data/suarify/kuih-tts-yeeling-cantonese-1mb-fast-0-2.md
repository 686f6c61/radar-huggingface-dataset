# Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.2

## Resumen

kuih-tts-yeeling-cantonese-1mb-fast-0.2 es un modelo de síntesis de voz (text-to-speech) en cantonés desarrollado por Suarify, distribuido en formato ONNX con un único archivo de 992 KB. Genera audio mono a 24 kHz con una voz femenina a partir de caracteres chinos, tanto tradicionales como simplificados, mediante un pipeline que convierte el texto a fonética cantonés (Jyutping) y lo alimenta a un modelo compacto de dos componentes.

El modelo es una variante optimizada de kuih-tts-yeeling-cantonese-1mb-v0.2: comparte exactamente los mismos pesos y la misma voz, pero ejecuta aproximadamente el doble de rápido en un solo hilo de CPU (71x tiempo real frente a 31x). Según el autor, la ganancia se obtiene sustituyendo el cálculo de 64 ondas sinusoidales por una fórmula cerrada y empleando una transformada de Fourier en dos pasos.

Su relevancia radica en el tamaño extremadamente reducido (menos de 1 MB), la velocidad en CPU sin GPU y la licencia permisiva CC-BY-4.0, lo que lo hace apto para síntesis de voz en dispositivos con recursos muy limitados y para aplicaciones en cantonés donde el despliegue en la nube no es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta de dos partes (parte de sonido y parte de texto) en ONNX; arquitectura interna detallada no disponible |
| Parametros totales | Aproximadamente 1,09 millones (0,57M en la parte de sonido + 0,52M en la parte de texto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo TTS; no se especifica longitud máxima de texto de entrada) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (sonido) y mayoritariamente a 4 bits (texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Cantonés (yue); entrada en caracteres chinos tradicionales o simplificados |
| Licencia | CC-BY-4.0 (el código de ejecución es Apache-2.0) |
| Formato de pesos | ONNX (archivo único de 992 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos partes diferenciadas: una parte de sonido con 0,57M de pesos y una parte de texto con 0,52M de pesos. La parte de sonido partió de Yeeling 1 MB y se adaptó a esta voz con aproximadamente 600 líneas de audio generadas por el modelo de 9 MB. La parte de texto aprendió la temporización, el tono y las características del modelo de 9 MB a partir de 6.000 líneas. Los pesos se empaquetan a 8 bits (sonido) y mayoritariamente a 4 bits (texto), y se desempaquetan una sola vez al cargar el archivo.

La variante "Fast" reduce la carga aritmética del cálculo de sonido: usa una fórmula cerrada en lugar de 64 ondas sinusoidales y una transformada de Fourier en dos pasos. El texto de entrenamiento procede del corpus Multi-purpose Cantonese life-scenarios corpus (leeduckgo), con licencia CC-BY-4.0, y la conversión fonética se realiza con ToJyutping y OpenCC para la conversión de escritura. El audio maestro (teacher) procede de OmniVoice (k2-fsa/OmniVoice) y el modelo de comprobación de calidad es SenseVoiceSmall (FunAudioLLM).

## Capacidades

- Síntesis de voz en cantonés a 24 kHz en mono, con voz femenina única.
- Entrada de texto en caracteres chinos tradicionales y simplificados.
- Control de velocidad de habla mediante el parámetro `speed` (1 = normal, >1 = más rápido).
- Control de tono en semitonos mediante `pitch` (por defecto 0).
- Control del rango de movimiento tonal mediante `range` (1 = normal, 0,5 = más plano, 1,5 = más vivo).
- Ejecución en CPU sin necesidad de GPU, con rendimiento de 71x tiempo real en un hilo de CPU (Ryzen 7 7730U).
- No soporta tool calling, agentes, visión ni otras modalidades: es exclusivamente un modelo text-to-speech.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Síntesis de voz en dispositivos embebidos: con menos de 1 MB y ejecución en CPU a 71x tiempo real, el modelo puede integrarse en dispositivos con memoria y cómputo limitados (por ejemplo, altavoces inteligentes o terminales de punto de venta) para leer anuncios o respuestas en cantonés.
- Lectura de mensajes y notificaciones en cantonés: en aplicaciones de mensajería o asistentes personales se puede integrar el pipeline (OpenCC + ToJyutping + ONNX) para convertir texto chino en audio hablado en cantonés.
- Atención al cliente telefónica: para sistemas de respuesta de voz interactiva (IVR) en Hong Kong y cantones donde se requiera una voz femenina en cantonés, el modelo permite generar locuciones dinámicas en servidor de bajo coste.
- Accesibilidad y lectura de contenido en voz alta: lectura de artículos, correos o documentos en cantonés para usuarios con discapacidad visual, dado el bajo consumo de recursos que permite desplegarlo en local.
- Generación de audio para vídeos y contenidos educativos: producción de locuciones en cantonés para materiales didácticos o prototipos de contenido, con ajuste de velocidad y tono para adaptar el estilo.
- Anuncios dinámicos en transporte público o comercios: generación de avisos de voz variables (por ejemplo, números de cola o retrasos) en cantonés sin depender de grabaciones previas, gracias a la velocidad de síntesis en CPU.
- Prototipado de aplicaciones de voz para desarrolladores: el pipeline sencillo (pip install onnxruntime soundfile numpy opencc-python-reimplemented ToJyutping y un script synth.py) facilita pruebas rápidas de TTS en cantonés sin infraestructura GPU.

## Benchmarks y rendimiento

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,83 | 1,82 | 1,74 |
| Coincidencia de voz con el 9 MB (1 = igual) | 0,95 | 0,95 | 1 |
| Lineas entendidas por SenseVoice (error de caracteres <= 35%) | 113 de 125 | no ejecutado | 107 de 125 |
| Error medio de caracteres, mismas lineas | 16% | no ejecutado | 20% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 71x tiempo real | 31x | 22x |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB |

Las pruebas de calidad se realizaron sobre 125 líneas en cantonés no utilizadas en el entrenamiento. El autor advierte de que UTMOS mide calidad del sonido, no acento ni tonos, y que las puntuaciones dependen de las líneas de prueba, por lo que solo son comparables dentro de esta tabla. La velocidad en navegador no ha sido medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU; el modelo se ejecuta en CPU. El archivo ONNX ocupa 992 KB y los pesos se desempaquetan en memoria al cargar.
- GPU recomendadas: no disponibles ni necesarias; el modelo no requiere GPU y el autor solo ha medido rendimiento en CPU.
- ¿Cabe en GPU consumer? No aplica: está diseñado para ejecutarse en CPU, por lo que cabe en cualquier equipo, incluidos dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (onnxruntime) en Python, con dependencias soundfile, numpy, opencc-python-reimplemented y ToJyutping; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 71x tiempo real en un hilo de CPU con un Ryzen 7 7730U; la velocidad en navegador no ha sido medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (UTMOS22) | Velocidad (1 hilo CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 1 MB Fast 0.2 (este modelo) | ~1,09M | No aplica | 1,83 | 71x tiempo real | CC-BY-4.0 | ONNX en Hugging Face |
| 1 MB v0.2 | ~1,09M | No aplica | 1,82 | 31x tiempo real | CC-BY-4.0 | ONNX en Hugging Face |
| 9 MB v0.1 | No disponible | No aplica | 1,74 | 22x tiempo real | CC-BY-4.0 (según fuentes del autor) | ONNX en Hugging Face |

Los tres modelos pertenecen a la misma familia kuih-tts de Suarify y comparten voz. Fast 0.2 mantiene la calidad de 1 MB v0.2 (1,83 frente a 1,82 en UTMOS22) con más del doble de velocidad. No se dispone de datos de modelos comparables de otras familias (por ejemplo, otros TTS para cantonés) en la información proporcionada.

## Limitaciones y advertencias

- El modelo habla exclusivamente cantonés; no soporta otros idiomas ni variedades del chino.
- Las frases cortas y las palabras poco frecuentes pueden resultar poco claras.
- Las puntuaciones de calidad proceden de una evaluación automática (UTMOS22 y SenseVoice), no de una prueba de escucha humana.
- UTMOS es bajo para esta voz incluso en el modelo de 9 MB, lo que sugiere una calidad de sonido natural limitada.
- El modelo tiene una única voz femenina; no hay control de hablante.
- La licencia CC-BY-4.0 exige mantener la atribución de créditos del corpus de texto de entrenamiento (Multi-purpose Cantonese life-scenarios corpus) al usar o compartir el modelo; el código de ejecución es Apache-2.0.
- La velocidad en navegador no ha sido medida por el autor, por lo que el rendimiento en despliegues web queda por verificar.
- No se documenta longitud máxima de entrada de texto; textos largos podrían requerir segmentación previa.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.2
- Modelo base 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-v0.2
- Modelo Yeeling 1 MB de origen: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Modelo de 9 MB: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Repositorio GitHub del proyecto kuih-tts: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.2/resolve/main/samples/01.wav (y 02.wav a 10.wav en la misma ruta)
- Corpus de texto de entrenamiento (mencionado en la model card): leeduckgo/cantonese-life-scenarios-corpus
- Audio maestro OmniVoice (mencionado): k2-fsa/OmniVoice
- Modelo de comprobación SenseVoiceSmall (mencionado): FunAudioLLM
