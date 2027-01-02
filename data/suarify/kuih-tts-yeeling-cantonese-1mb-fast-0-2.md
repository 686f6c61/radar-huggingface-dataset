# Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.2

## Resumen

kuih-tts-yeeling-cantonese-1mb-fast-0.2 es un modelo de sintesis de voz (text-to-speech) en cantonés desarrollado por Suarify, publicado en formato ONNX con un unico archivo de 992 KB y salida de audio mono a 24 kHz. Convierte texto en caracteres chinos (tradicionales o simplificados) en voz femenina cantonesa, con control de velocidad, tono y rango de entonacion.

Se trata de una variante "fast" del modelo kuih-tts-yeeling-cantonese-1mb-v0.2: comparte peso y voz, pero ejecuta aproximadamente el doble de rapido en un solo hilo de CPU (71x tiempo real frente a 31x), gracias a simplificaciones aritmeticas en la parte de sintesis de sonido. Por su tamano inferior al megabyte y su dependencia minima (solo onnxruntime), es relevante para despliegues en entornos con recursos muy limitados, como aplicaciones de escritorio, dispositivos embebidos o servidores sin GPU.

El modelo esta especializado exclusivamente en cantonés (codigo de idioma `yue`) y no soporta otros idiomas ni tareas distintas de la sintesis de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuronal dividido en parte de texto y parte de sonido; vocabulario Kokoro v1.1) |
| Parametros totales | ~1,09 M (0,57 M en la parte de sonido + 0,52 M en la parte de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Cantonés (`yue`) unicamente |
| Licencia | CC-BY-4.0 (codigo de ejecucion Apache-2.0) |
| Formato de pesos | ONNX (un unico archivo de 992 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos subredes: una parte de texto (0,52 M de parametros) y una parte de sonido (0,57 M de parametros). La parte de texto fue entrenada para aprender la temporizacion, el tono y las caracteristicas del modelo de 9 MB (kuih-tts-yeeling-cantonese-9mb-v0.1) a partir de 6.000 lineas. La parte de sonido partio de Yeeling 1 MB (kuih-tts-yeeling-rojak-1mb-v0.2) y se adapto a esta voz con unas 600 lineas leidas por el modelo de 9 MB.

La variante "fast" reduce la carga aritmetica en la sintesis de sonido: sustituye el calculo de 64 ondas sinusoidales por una formula cerrada y emplea una transformada de Fourier en dos pasos. Los pesos estan empaquetados a 8 bits (sonido) y mayoritariamente a 4 bits (texto), y se desempaquetan una sola vez al cargar el archivo. La entrada del modelo es una secuencia de identificadores del vocabulario Kokoro v1.1 generada por el frontend incluido (con ToJyutping para jyutping y OpenCC para conversion de escritura), y acepta parametros de velocidad, tono (en semitonos) y rango de entonacion.

## Capacidades

- Sintesis de voz (text-to-speech) en cantonés a partir de texto en caracteres chinos tradicionales o simplificados.
- Voz femenina unica, salida mono a 24 kHz.
- Control de velocidad (`speed`), tono en semitonos (`pitch`) y rango de entonacion (`range`).
- Conversion de texto chino a jyutping mediante ToJyutping y conversion entre escritura tradicional y simplificada con OpenCC (en el frontend).
- Ejecucion en CPU con onnxruntime, sin necesidad de GPU.
- No soporta tool calling, agentes, vision, audio de entrada ni otros idiomas distintos del cantonés.

## Casos de uso

- Sintesis de voz en aplicaciones de escritorio o moviles para usuarios de cantonés: el modelo ocupa 992 KB y se ejecuta con onnxruntime en CPU, por lo que puede integrarse en aplicaciones con requisitos de espacio y computo minimos.
- Lectura de notificaciones y mensajes en cantonés en dispositivos embebidos: su tamano inferior a 1 MB y la ejecucion a 71x tiempo real en un hilo de CPU permiten generar audio en tiempo real en hardware modesto.
- Generacion de audio para contenido educativo de aprendizaje de cantonés: el control de velocidad y de tono permite adaptar la locucion a distintos niveles y practicar la pronunciacion.
- Sistemas de atencion telefonica o IVR en cantonés: la baja latencia por velocidad de sintesis (71x tiempo real) facilita respuestas habladas casi instantaneas en entornos sin GPU.
- Automatizacion de locuciones para videos o podcast en cantonés: el archivo de muestra del modelo incluye frases cotidianas que ilustran el uso para narracion de guiones breves.
- Prototipado de interfaces conversacionales en cantonés: al necesitar solo una dependencia ligera (onnxruntime) y no requerir GPU, reduce el coste de experimentacion en entornos de desarrollo.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 125 lineas de cantonés no utilizadas en entrenamiento:

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,83 | 1,82 | 1,74 |
| Similitud de voz con el modelo de 9 MB (1 = igual) | 0,95 | 0,95 | 1 |
| Lineas entendidas por SenseVoice (error de caracter del 35% o inferior) | 113 de 125 | no ejecutado | 107 de 125 |
| Error de caracter medio en las mismas lineas | 16% | no ejecutado | 20% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 71x tiempo real | 31x | 22x |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB |

La prueba de habla se ejecuto sobre la variante Fast; el archivo estandar contiene los mismos pesos. UTMOS mide calidad del sonido, no acento ni tonos, y los valores solo son comparables dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse con onnxruntime en CPU; no requiere GPU.
- VRAM estimada: no aplica (ejecucion en CPU); el archivo de pesos ocupa 992 KB.
- GPU recomendadas: no disponible; no se menciona soporte ni necesidad de GPU.
- Cabe en GPU de consumo: no aplica, el modelo no depende de GPU.
- Opciones de despliegue: onnxruntime (libreria oficial del modelo); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 71x tiempo real en un hilo de CPU (Ryzen 7 7730U); la velocidad en navegador no ha sido medida.
- Dependencias de ejecucion: `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yeeling-cantonese-1mb-fast-0.2 | ~1,09 M | no aplica (TTS) | 71x tiempo real en 1 hilo CPU; UTMOS 1,83; error de caracter 16% | CC-BY-4.0 | Hugging Face, ONNX |
| kuih-tts-yeeling-cantonese-1mb-v0.2 | ~1,09 M | no aplica (TTS) | 31x tiempo real en 1 hilo CPU; UTMOS 1,82 | CC-BY-4.0 | Hugging Face |
| kuih-tts-yeeling-cantonese-9mb-v0.1 | no disponible | no aplica (TTS) | 22x tiempo real en 1 hilo CPU; UTMOS 1,74; error de caracter 20% | no disponible | Hugging Face |
| kuih-tts-yeeling-rojak-1mb-v0.2 | ~0,57 M (parte de sonido, segun el texto) | no aplica (TTS) | no disponible | no disponible | Hugging Face |

Las alternativas comparables encontradas pertenecen a la misma familia kuih-tts de Suarify; no se han identificado otros modelos de TTS en cantonés de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Solo habla cantonés; no soporta otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden resultar poco claras.
- Las metricas de calidad proceden de evaluacion automatica (UTMOS22 y SenseVoice), no de pruebas de escucha humana.
- UTMOS es bajo para esta voz tambien en el modelo de 9 MB (1,74), lo que sugiere una calidad de sonido limitada en toda la familia.
- La licencia CC-BY-4.0 obliga a mantener la atribucion de las fuentes al usar o compartir el modelo; los terminos completos y creditos estan en el repositorio de GitHub `suarify/kuih-tts` (archivos `LICENSE` y `NOTICE`).
- El modelo y sus salidas se proporcionan "tal cual", sin garantia de ningun tipo ni responsabilidad por parte de Suarify.
- La velocidad en navegador no ha sido medida, por lo que el rendimiento en ese entorno es desconocido.
- No se han documentado sesgos especificos del modelo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.2
- Modelo base 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-v0.2
- Modelo Yeeling 1 MB (rojak): https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Modelo de 9 MB: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Corpus de texto de entrenamiento: https://huggingface.co/leeduckgo/cantonese-life-scenarios-corpus
- Audio profesor OmniVoice: https://github.com/k2-fsa/OmniVoice
- Check de voz SenseVoiceSmall (FunAudioLLM): no disponible en los enlaces proporcionados.
