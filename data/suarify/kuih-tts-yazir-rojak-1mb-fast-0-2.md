# Suarify/kuih-tts-yazir-rojak-1mb-fast-0.2

## Resumen

kuih-tts-yazir-rojak-1mb-fast-0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify. Se distribuye como un único archivo ONNX de 992 KB que genera audio mono a 24 kHz con una voz masculina, orientado al denominado "rojak" malasio: mezclas naturales de inglés local, malayo y mandarín dentro de una misma frase, tal y como se habla en Malasia.

El modelo es una variante acelerada del mismo motor y los mismos pesos que kuih-tts-yazir-rojak-1mb-v0.2, con un coste computacional aproximadamente la mitad en un solo hilo de CPU: según el autor, procesa 68 veces tiempo real en un Ryzen 7 7730U, frente a 27 veces en la versión 0.2. Esta eficiencia lo hace apto para entornos con recursos muy limitados (navegador, dispositivos embebidos, servidores sin GPU).

Su relevancia radica en dos factores: un tamaño extremadamente reducido (992 KB) y una calidad de reconocimiento automático competitiva con modelos más grandes de la misma familia (error de carácter medio del 6,4 % en 90 frases de evaluación, frente al 7,5 % del modelo de 9 MB). La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de dos componentes estilo Kokoro: parte de sonido (0,57 M pesos) y parte de texto (0,52 M pesos); vocabulario Kokoro v1.1 en la entrada |
| Parametros totales | 1,09 M (0,57 M en el componente de sonido y 0,52 M en el de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (sonido) y mayoritariamente a 4 bits (texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Inglés (local malasio), malayo y mandarín, incluido código mezclado |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 992 KB); pipeline text-to-speech |

## Arquitectura y entrenamiento

El modelo sigue el diseño de Kokoro v1.1: recibe `input_ids` de tipo int64 [1,T] generados por el frontend incluido y parámetros de control `speed` (float32, 1 normal, mayor = más rápido), `pitch` (semitones arriba/abajo, 0 por defecto) y `range` (movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivo). Está dividido en un componente de sonido de 0,57 M de pesos y un componente de texto de 0,52 M.

El componente de sonido partió de kuih-tts-yogesh-rojak-1mb-v0.2 y se adaptó a la voz actual con unas 600 líneas leídas por el modelo de 9 MB (kuih-tts-yazir-rojak-9mb-v0.1), seguido de una breve fase adversarial para afinar el resultado. El componente de texto aprendió el timing, el tono y las características del modelo de 9 MB a partir de 5.000 líneas. La variante "Fast" sustituye 96 senoides por una fórmula cerrada y emplea una transformada de Fourier de dos pasos, reduciendo la aritmética del componente de sonido sin cambiar la voz ni los pesos efectivos.

## Capacidades

- Síntesis de voz masculina en un archivo ONNX de 992 KB, audio mono a 24 kHz.
- Soporte de código mezclado tipo rojak: inglés local, malayo y mandarín en la misma frase, con ejemplos como "Tolong check email dulu, I need the report by petang ni" o "你明天有空吗？我们可以meeting一下".
- Control de velocidad (`speed`), tono (`pitch` en semitonos) y rango de entonación (`range`).
- Procesamiento del texto mediante frontend propio con dependencias `misaki==0.9.4`, `jieba` y `pypinyin` (tokenización china), además de `onnxruntime`, `soundfile` y `numpy`.
- Inferencia en CPU: 68 veces tiempo real en un solo hilo de un Ryzen 7 7730U.
- Pensado para despliegue ligero y sin GPU; la velocidad en navegador no se ha medido.

## Casos de uso

- Atención al cliente en Malasia: respuestas automatizadas que mezclan inglés, malayo y mandarín en la misma conversación, porque el modelo gestiona ese code-switching de forma nativa sin reglas de segmentación por idioma.
- Anuncios y avisos en comercios minoristas: frases cortas en malayo o inglés local ("Saya akan sampai dalam lima belas minit, tunggu sekejap ya") generadas en CPU en milisegundos para sistemas de megafonía o quioscos.
- Sistemas embebidos y dispositivos sin GPU: el archivo de 992 KB cabe en memoria de microcontroladores y dispositivos IoT, y su velocidad de 68× tiempo real en un solo hilo permite integrarlo en Raspberry Pi o CPU de bajo consumo.
- Aplicaciones web ligeras: al ser ONNX, puede ejecutarse en el navegador o en Node sin servidor de inferencia, ideal para prototipos de lectura en voz alta de notificaciones.
- Accesibilidad para hablantes de mandarín y malayo en Malasia: lectura de mensajes de texto o correo a usuarios con discapacidad visual, usando el control de velocidad para ajustar la cadencia.
- Generación de voz para contenidos de nicho: podcasts, vídeos o tutoriales locales con una voz masculina que imita el habla real de la región, con ajuste de tono y rango para dar variación entre segmentos.
- Pruebas y desarrollo de pipelines TTS: el tamaño y licencia Apache-2.0 lo hacen adecuado como modelo base para experimentos de cuantización o para sustituir un TTS más pesado en pruebas de integración con `onnxruntime`.

## Benchmarks y rendimiento

Datos declarados por el autor sobre 90 frases no usadas en entrenamiento (20 inglés local, 20 malayo, 20 mandarín, 15 inglés + malayo, 15 mandarín + inglés):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2,52 | 2,52 | 2,96 | 2,15 |
| Error de carácter medio en reconocimiento | 6,4 % | 7,1 % | 7,5 % | 11,8 % |
| Error de carácter solo en mandarín | 15,0 % | 16,2 % | 14,9 % | 24,5 % |
| Error de carácter solo en inglés local | 3,4 % | 3,8 % | 5,6 % | 6,8 % |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 68× tiempo real | 27× | 20× | no medido |
| Tamaño de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |

El propio autor advierte que UTMOS mide calidad de sonido, no acento ni tonos, y que las puntuaciones dependen de las frases de prueba, por lo que solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU. Referencia medida: Ryzen 7 7730U, 1 hilo.
- Cabe en cualquier consumer GPU y en dispositivos muy modestos: el archivo pesa 992 KB.
- Opciones de despliegue: `onnxruntime` con el script `synth.py` incluido; dependencias `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`.
- Latencia y throughput: 68× tiempo real en un hilo de CPU (o sea, aproximadamente 1 segundo de audio en unos 15 ms de cómputo), según la medición del autor.
- Velocidad en navegador: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kuih-tts-yazir-rojak-1mb-fast-0.2 | 1,09 M | 992 KB | No disponible | UTMOS 2,52; CER 6,4 %; 68× tiempo real | Apache-2.0 | Hugging Face (público) |
| kuih-tts-yazir-rojak-1mb-v0.2 | 1,09 M | 985 KB | No disponible | UTMOS 2,52; CER 7,1 %; 27× tiempo real | Apache-2.0 | Hugging Face |
| kuih-tts-yazir-rojak-9mb-v0.1 | No disponible | 9,3 MB | No disponible | UTMOS 2,96; CER 7,5 %; 20× tiempo real | Apache-2.0 | Hugging Face |
| kuih-tts-yogesh-rojak-1mb-v0.2 | No disponible | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (origen del componente de sonido) |

No se dispone de otros modelos comparables de la misma categoría (TTS multilingüe malasio de menos de 1 MB) en la información proporcionada.

## Limitaciones y advertencias

- Calidad de sonido inferior al modelo de 9 MB: las palabras se entienden igual de bien, pero el timbre es menos limpio. Para máxima calidad, el autor recomienda kuih-tts-yazir-rojak-9mb-v0.1.
- No soporta tamil.
- Parte delargot (slang) puede pronunciarse incorrectamente.
- UTMOS22 mide solo calidad acústica, no acento ni tonos; las comparativas numéricas dependen del conjunto de frases de evaluación.
- La velocidad en navegador no se ha medido.
- El error de carácter en mandarín (15,0 %) es notablemente mayor que en inglés local (3,4 %); conviene revisar las frases en chino antes de producción.
- Licencia Apache-2.0 permite uso comercial y no comercial, salvo que alguna licencia upstream declare lo contrario en el frontmatter de la model card; los términos y créditos completos están en el repositorio de GitHub `suarify/kuih-tts` (`LICENSE` y `NOTICE`).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación muy reciente (creada el 30 de diciembre de 2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.2
- Versión 1 MB v0.2 (mismos pesos, sin aceleración): https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.2
- Versión 9 MB v0.1 (mayor calidad de sonido): https://huggingface.co/Suarify/kuih-tts-yazir-rojak-9mb-v0.1
- Versión Yogesh 1 MB (origen del componente de sonido): https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub con LICENSE y NOTICE: https://github.com/suarify/kuih-tts
