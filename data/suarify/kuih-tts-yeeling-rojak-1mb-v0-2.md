# Suarify/kuih-tts-yeeling-rojak-1mb-v0.2

## Resumen

kuih-tts-yeeling-rojak-1mb-v0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo de muy baja huella que genera voz femenina a 24 kHz en mono a partir de un único fichero ONNX de 985 KB, y está diseñado para ejecutarse íntegramente en CPU sin GPU.

Su característica diferencial es el enfoque "rojak" (mezcla malaya): está entrenado para alternar y mezclar inglés local malasio, malayo y mandarín dentro de una misma frase, algo habitual en el habla cotidiana de Malasia. Internamente consta de dos componentes pequeños: una parte de sonido con 0,57 millones de pesos y una parte de texto con 0,52 millones de pesos.

Es relevante ahora porque demuestra que un TTS multilingüe con mezcla de idiomas cabe en menos de 1 MB y corre a 31 veces tiempo real en un solo hilo de CPU, lo que abre la puerta a despliegues en dispositivos embebidos, navegadores y entornos donde no hay GPU disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS de dos etapas (parte de sonido + parte de texto), exportado a ONNX; no se especifica el tipo exacto de red |
| Parametros totales | Aproximadamente 1,09 millones (0,57 M de sonido + 0,52 M de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar el fichero |
| Idiomas soportados | Inglés (local malasio), malayo y mandarín (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero único de 985 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos bloques entrenados de forma secuencial. La parte de sonido (0,57 M de pesos) partió del modelo Yamini 1 MB y se adaptó a la voz de Yeeling usando unas 600 líneas leídas por el modelo de 9 MB (kuih-tts-yeeling-rojak-9mb-v0.3). Después, la parte de texto (0,52 M de pesos) aprendió el ritmo, la entonación y las características del modelo de 9 MB a partir de 1.700 líneas.

Los pesos se almacenan empaquetados a 8 bits en la parte de sonido y mayoritariamente a 4 bits en la parte de texto, y se desempaquetan una sola vez al cargar el fichero. La entrada es `input_ids` (int64, forma [1,T]) con los identificadores del vocabulario Kokoro v1.1 generados por el frontend incluido, junto con tres controles escalares: `speed` (1 normal, >1 más rápido), `pitch` (en semitonos, 0 por defecto) y `range` (movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivo). La salida es audio a 24 kHz en mono.

## Capacidades

- Síntesis de voz femenina en inglés local malasio, malayo y mandarín.
- Generación de habla con mezcla de idiomas dentro de una misma frase ("rojak"), incluyendo ejemplos como inglés + malayo y mandarín + inglés.
- Control de velocidad de habla mediante el parámetro `speed`.
- Control de tono en semitonos mediante `pitch` y de expresividad mediante `range`.
- Ejecución en CPU sin GPU, con un único fichero ONNX.
- Frontend de texto incluido (`frontend/`) para tokenización multilingüe con `misaki`, `jieba` y `pypinyin`.
- No soporta tool calling, agentes, razonamiento ni otras capacidades de LLM; es exclusivamente un modelo de síntesis de voz.

## Casos de uso

- Atención al cliente en Malasia: generar respuestas habladas en malayo, inglés local o mandarín, e incluso frases que mezclen idiomas, para llamadas automatizadas o asistentes de voz de bajo coste.
- Anuncios y avisos en comercios: emitir mensajes en un altavoz conectado a una placa como Raspberry Pi, ya que el modelo corre a 31 veces tiempo real en un hilo de CPU a 24 kHz.
- Integración en aplicaciones web: al ser un ONNX de menos de 1 MB, puede cargarse en el navegador con `onnxruntime-web` para leer texto en voz alta sin servidor.
- Audiolibros o lectura de contenidos mixtos malayo-mandarín-inglés: aprovecha la capacidad "rojak" para leer textos que alternan idiomas sin cambiar de voz.
- Sistemas embebidos y electrodomésticos: el tamaño inferior a 1 MB permite incluirlo en firmware con limitaciones severas de almacenamiento.
- Pruebas de accesibilidad: convertir notificaciones o mensajes en audio para usuarios con discapacidad visual en entornos de bajo recurso.
- Prototipado de voces regionales: junto con el modelo de 9 MB y la variante rápida, sirve para comparar calidad frente a velocidad antes de desplegar en producción.

## Benchmarks y rendimiento

Evaluación del autor sobre 90 líneas no usadas en entrenamiento (20 en inglés local, 20 en malayo, 20 en mandarín, 15 de inglés + malayo y 15 de mandarín + inglés):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.3 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,48 | 1,48 | 1,51 | 1,37 |
| Error de carácter ASR, media | 9,7 % | 9,0 % | 8,9 % | 12,6 % |
| Error de carácter, solo mandarín | 18,6 % | 15,0 % | 12,4 % | 23,2 % |
| Error de carácter, solo inglés local | 9,5 % | 9,2 % | 8,4 % | 11,5 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 64× tiempo real | 31× | 21× | no ejecutado |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |

El autor advierte que UTMOS mide calidad de sonido, no acento ni tonos, y que las puntuaciones dependen de las líneas de prueba, por lo que solo son comparables dentro de esta tabla. La velocidad en navegador no ha sido medida.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el modelo está pensado para CPU y ocupa 985 KB en disco. No se indican requisitos de memoria RAM más allá de la carga del runtime de ONNX.
- GPU recomendadas: ninguna en particular; no requiere GPU.
- Cabe en cualquier CPU moderna e incluso en dispositivos de bajo recurso; el autor midió 31× tiempo real en un único hilo de un Ryzen 7 7730U.
- Opciones de despliegue: `onnxruntime` (Python), con dependencias `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`; también puede usarse en navegador mediante `onnxruntime-web` (velocidad no medida).
- Latencia y throughput: 31× tiempo real en un hilo de CPU; la variante 1 MB Fast 0.2 alcanza 64× tiempo real con el mismo hardware.
- Flujo de uso documentado: `pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin` y `python synth.py "Eh boss, the parcel already reach or not ah?" out.wav`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tamano | Idiomas | Calidad (UTMOS22) | Error ASR medio | Velocidad CPU | Licencia |
|---|---|---|---|---|---|---|---|
| kuih-tts-yeeling-rojak-1mb-v0.2 | ~1,09 M | 985 KB | en (local), ms, zh | 1,48 | 9,0 % | 31× tiempo real | Apache-2.0 |
| kuih-tts-yeeling-rojak-1mb-fast-0.2 | No disponible | 992 KB | en (local), ms, zh | 1,48 | 9,7 % | 64× tiempo real | Apache-2.0 |
| kuih-tts-yeeling-rojak-9mb-v0.3 | No disponible | 9,3 MB | en (local), ms, zh | 1,51 | 8,9 % | 21× tiempo real | Apache-2.0 |
| kuih-tts-yeeling-rojak-1mb-v0.1 | No disponible | 986 KB | en (local), ms, zh | 1,37 | 12,6 % | no ejecutado | Apache-2.0 |

Comparativa restringida a la familia Kuih TTS del mismo autor; no se han proporcionado datos de modelos externos comparables en la misma categoría.

## Limitaciones y advertencias

- El autor indica que las líneas en mandarín e inglés local son algo menos claras que en el modelo de 9 MB.
- La métrica UTMOS es baja incluso en el modelo de 9 MB, lo que sugiere naturalidad de sonido limitada.
- No soporta tamil.
- Algunas palabras de jerga pueden pronunciarse de forma incorrecta.
- Los benchmarks son del propio autor, sobre 90 líneas de prueba propias, y no son comparables con puntuaciones publicadas de otros modelos.
- La velocidad en navegador no está medida.
- Riesgo de sesgos y de alucinación en la pronunciación no está documentado, pero la calidad depende del texto de entrada y del frontend.
- Licencia Apache-2.0 permite uso comercial y no comercial, salvo donde una licencia upstream esté declarada en el frontmatter de la model card; los términos completos y créditos están en el repositorio de GitHub (ficheros `LICENSE` y `NOTICE`).
- El modelo fue publicado el 2026-12-30 sin descargas ni likes registrados, por lo que no hay validación comunitaria todavía.
- Depende de la versión fija `misaki==0.9.4` para el frontend de tokenización; usar otra versión puede romper la compatibilidad de los `input_ids`.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Variante rápida: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.2
- Modelo de 9 MB: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.3
- Modelo base de la voz (Yamini): https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2/resolve/main/samples/01.wav (01 a 10)
