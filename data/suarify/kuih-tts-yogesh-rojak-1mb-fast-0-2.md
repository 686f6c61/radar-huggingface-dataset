# Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.2

## Resumen

Kuih TTS, Yogesh 1 MB Fast 0.2 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify. Reproduce una voz masculina malasia de tipo "rojak" (mezcla de ingles local, malayo y mandarin, incluyendo frases que combinan los tres idiomas en una misma linea) con una unica fichero ONNX de 992 KB y una frecuencia de muestreo de 24 kHz mono. Emplea el vocabulario Kokoro v1.1 para los identificadores de entrada.

El modelo deriva de la variante Yogesh 1 MB v0.2 del propio autor: mantiene exactamente los mismos pesos y voz, pero reduce la carga aritmetica (una formula cerrada en lugar de 96 ondas sinusoidales y una transformada de Fourier en dos pasos), lo que aproximadamente duplica la velocidad de sintesis en un solo hilo de CPU sin reentrenamiento. En la medicion publicada alcanza 35x tiempo real en un Ryzen 7 7730U, frente a 15x de la version anterior.

Su relevancia radica en combinar un tamano minimo (menos de 1 MB) con soporte para mezcla de idiomas (ingles, malayo, mandarin) y licencia Apache-2.0, lo que lo hace apto para despliegue en entornos con recursos muy limitados, en el navegador o en dispositivos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS en dos partes: modulo de sonido de 0,57 M pesos y modulo de texto de 0,52 M pesos) |
| Parametros totales | Aproximadamente 1,09 M pesos (0,57 M + 0,52 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada `input_ids` int64 [1,T] del vocabulario Kokoro v1.1) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto), desempaquetados una vez al cargar el fichero |
| Idiomas soportados | Ingles (ingles local malasio), malayo, mandarin; admite mezclas entre ellos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico de 992 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos modulos pequenos: una parte de sonido con 0,57 M de pesos y una parte de texto con 0,52 M de pesos. La parte de sonido se entreno sobre audio generado por el modelo Yogesh de 9 MB, que leyo unas 12.400 lineas con velocidad y tono variados, produciendo audio con duracion y tono exactamente conocidos. El entrenamiento de la parte de sonido combino primero perdidas espectrales y despues una etapa adversarial. Posteriormente, la parte de texto se entreno para reproducir la misma temporizacion, tono y caracteristicas que el modelo de 9 MB.

Los pesos se empaquetan a 8 bits en la parte de sonido y mayoritariamente a 4 bits en la parte de texto, y se desempaquetan una sola vez al cargar el fichero. La variante Fast utiliza los mismos pesos que la version 1 MB v0.2 y realiza el mismo calculo acustico con menos aritmetica: sustituye 96 ondas sinusoidales por una formula cerrada y emplea una transformada de Fourier en dos pasos. No hay reentrenamiento en esta variante.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles local malasio, malayo y mandarin, con soporte para frases que mezclan los tres idiomas en una misma linea.
- Control de velocidad mediante la entrada `speed` (1 = normal, valores mayores = mas rapido).
- Control de tono mediante `pitch` en semitonos (por defecto 0) y de movimiento de tono mediante `range` (1 = normal, 0,5 = mas plano, 1,5 = mas vivo).
- Salida de audio a 24 kHz mono.
- Ejecucion en CPU con un solo hilo, con 35x tiempo real medido en un Ryzen 7 7730U.
- Inferencia en navegador (no medida segun el autor).
- Integracion mediante `onnxruntime` con un script `synth.py` de ejemplo.

## Casos de uso

- Atencion al cliente automatizada en Malasia y Singapur: el modelo genera respuestas habladas que mezclan malayo, ingles local y mandarin de forma natural, adecuado para negocios que atienden a clientes multilingues sin cambiar de voz.
- Anuncios y avisos en comercio local: sintesis de mensajes breves (recordatorios de recogida, horarios, promociones) en un entorno de CPU de bajo coste, por su tamano de 992 KB y velocidad de 35x tiempo real.
- Locucion de notificaciones en aplicaciones moviles o web: el modelo cabe en dispositivos con recursos muy limitados y permite generar audio al vuelo sin depender de servicios en la nube.
- Prototipado de asistentes de voz: permite iterar rapidamente en demos de asistentes con mezcla de idiomas sin GPU ni infraestructura pesada.
- Sistemas de megafonia o kioscos en entornos publicos: generacion de avisos en malayo, ingles y mandarin en una misma locucion, por ejemplo en estaciones de transporte o centros comerciales.
- Aplicaciones de aprendizaje de idiomas: produccion de ejemplos de habla coloquial malasia con mezclas de idiomas para practicar comprension auditiva.
- Investigacion en TTS de bajos recursos: referencia reproducible (pesos empaquetados, licencia Apache-2.0) para estudiar modelos de menos de 1 MB entrenados mediante destilacion desde un modelo mayor.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 90 lineas no usadas en entrenamiento (20 de ingles local, 20 de malayo, 20 de mandarin, 15 de ingles + malayo, 15 de mandarin + ingles):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,31 | 3,31 | 3,33 | 2,60 |
| Error de caracteres por reconocimiento de voz, media | 6,9% | 7,2% | 6,9% | 9,1% |
| Solo lineas en mandarin, error de caracteres | 16,5% | 17,5% | 12,9% | 15,6% |
| Solo lineas mandarin + ingles, error de caracteres | 7,3% | 7,3% | 12,1% | 16,3% |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 35x tiempo real | 15x | 12x | 16x |

Verificacion adicional sobre 28 lineas no vistas, error de caracteres medio: mandarin + malayo (14 lineas) 14,6% para Fast 0.2 y 13,4% para el modelo de 9 MB; tres idiomas en una misma linea (14 lineas) 16,6% para Fast 0.2 y 12,5% para el modelo de 9 MB. El UTMOS22 del modelo de 9 MB se midio sin su filtro de tono opcional. Las puntuaciones dependen de las lineas de prueba, por lo que el autor indica comparar solo dentro de la tabla.

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero de pesos ocupa 992 KB en ONNX y puede ejecutarse en CPU con `onnxruntime`.
- GPU recomendadas: no aplica; el autor mide en CPU. No se publican requisitos de GPU.
- Cabe en cualquier hardware consumer e incluso en dispositivos embebidos y navegador (la velocidad en navegador no se ha medido).
- Opciones de despliegue: `onnxruntime` en Python con `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin` (dependencias declaradas en la model card); ejecucion en navegador mediante ONNX.
- Latencia y throughput: 35x tiempo real en un hilo de CPU sobre un Ryzen 7 7730U, medido con otros programas en ejecucion (el autor espera valores superiores en un equipo en reposo).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Calidad (UTMOS22 / error de caracteres) | Velocidad | Licencia |
|---|---|---|---|---|---|
| Kuih TTS Yogesh 1 MB Fast 0.2 | ~1,09 M pesos / 992 KB | Ingles local, malayo, mandarin (mezclas) | 3,31 / 6,9% | 35x tiempo real (1 hilo CPU) | Apache-2.0 |
| Kuih TTS Yogesh 1 MB v0.2 | ~1,09 M pesos / 985 KB | Ingles local, malayo, mandarin (mezclas) | 3,31 / 7,2% | 15x tiempo real (1 hilo CPU) | Apache-2.0 |
| Kuih TTS Yogesh 9 MB v0.1 | No disponible / 9,3 MB | Ingles local, malayo, mandarin (mezclas) | 3,33 / 6,9% | 12x tiempo real (1 hilo CPU) | Apache-2.0 |
| Kuih TTS Yogesh 1 MB v0.1 | No disponible / 986 KB | Ingles local, malayo, mandarin (mezclas) | 2,60 / 9,1% | 16x tiempo real (1 hilo CPU) | Apache-2.0 |

No se dispone en la informacion proporcionada de comparativas con modelos TTS de otros desarrolladores.

## Limitaciones y advertencias

- Las lineas exclusivamente en mandarin presentan mas errores de reconocimiento que el modelo de 9 MB (16,5% frente a 12,9%).
- Una palabra suelta en malayo dentro de una frase en mandarin puede resultar poco clara.
- No soporta tamil.
- Algunas expresiones coloquiales (slang) pueden pronunciarse de forma incorrecta.
- El UTMOS mide calidad de sonido, no acento; las puntuaciones dependen de las lineas de prueba y solo son comparables dentro de la tabla publicada.
- La velocidad en navegador no se ha medido.
- Posible riesgo de alucinacion o pronuncacion incorrecta no evaluado en la informacion disponible; el uso en produccion debe validarse con pruebas propias.
- Licencia Apache-2.0, con excepcion de licencias upstream declaradas en el frontmatter; los terminos completos y creditos estan en el repositorio GitHub del autor. El modelo se proporciona "AS IS", sin garantia de ningun tipo ni cobertura de responsabilidad por parte de Suarify.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.2
- Modelo base de la misma voz (Yogesh 1 MB v0.2): https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.2/resolve/main/samples/01.wav (y 02.wav a 10.wav en el mismo directorio)
