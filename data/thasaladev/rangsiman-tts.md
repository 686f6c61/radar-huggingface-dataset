# thasaladev/rangsiman-tts

## Resumen

Rangsiman TTS es un modelo de síntesis de voz (text-to-speech) en tailandés, desarrollado por el usuario thasaladev y publicado en Hugging Face. Está afinado a partir del modelo base hexgrad/Kokoro-82M y distribuido como un único archivo ONNX de 82,9 MB con pesos cuantizados a int8 y cálculo en flotante, pensado tanto para ejecución local en CPU como para ejecución en navegador mediante onnxruntime-web.

El problema que resuelve es la conversión de texto tailandés a audio hablado con un consumo de recursos muy reducido: cuatro voces sintéticas (dos femeninas y dos masculinas, sin clonación de voz), 24 kHz mono y un tasa de error de caracteres (CER) medio de 0,062 sobre 69 frases. La versión 3.0.1-preview corrige la lectura de horas, números de teléfono, unidades, el carácter ๆ y 2.685 palabras tailandesas.

Su relevancia actual radica en la combinación de licencia Apache-2.0 sin restricciones de uso, tamaño mínimo (82,9 MB) y capacidad de funcionar en el navegador o en CPU doméstica con un factor de tiempo real de 0,13 en un Apple M4 Pro (0,48 s por frase). Es un modelo de nicho, limitado al tailandés y con solo cuatro voces predefinidas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Kokoro-82M, formato ONNX) |
| Parametros totales | no disponible (el modelo base Kokoro-82M tiene aproximadamente 82 M de parámetros; el repositorio pesa 0,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada de tokens con máximo de 512 tokens; los textos largos se trocean por puntuación) |
| Tipos de cuantizacion | int8 (pesos int8, cómputo en float32) |
| Idiomas soportados | tailandés (th). La model card indica que la versión 3.0.1 es únicamente tailandesa; los metadatos de Hugging Face listan además en, ko y vi |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`) |

## Arquitectura y entrenamiento

No se proporciona en la información disponible el detalle del backbone del modelo. Se sabe que es un fine-tuning de hexgrad/Kokoro-82M para tailandés y que la versión 3 arranca desde Kokoro-82M en lugar de Supertonic-3 (usado en la v2.0), lo que según el autor reduce aproximadamente a la mitad los errores de caracteres con un archivo más pequeño. Los pesos se almacenan como enteros de 8 bits y se calculan en punto flotante; la sesión de ONNX Runtime permite desempaquetar los pesos una sola vez al cargar con `session.disable_quant_qdq=1`.

La interfaz ONNX recibe `input_ids` con forma [1, T] int64 (un 0 en ambos extremos y máximo 512 tokens), un vector `style` de forma [1, 256] float32 por voz y `speed` de forma [1] float32. Devuelve `waveform` [S] y `durations` [T] en tramas de 25 ms. Las voces se definen con un estilo de 256 números cada una en `voices.json`, los tokens en `tokens.json` y la velocidad base (`pace`) en `config.json`. El front-end tailandés incluye un diccionario de 2.685 pronunciaciones corregidas (`th_pron.json`) que se aplica antes del diccionario de FastThaiG2P. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en tailandés a 24 kHz mono a partir de texto.
- Cuatro voces sintéticas: kanya y mint (femeninas), kawin y korn (masculinas). No permite clonación de voz.
- Normalización de lectura de horas, números de teléfono, unidades, el carácter ๆ y un diccionario de 2.685 palabras corregidas.
- Control de velocidad entre 0.5 y 2.0, con 1.0 como valor por defecto (el puntuado con mejor CER).
- Troceado automático de textos largos por puntuación y espacios, unidos con pausas breves.
- Ejecución en CPU con onnxruntime y en navegador con WebAssembly/onnxruntime-web.
- Control de hilos (`threads=4`) y modo de bajo consumo de memoria (`low_memory=True`, unos 470 MB de RAM frente a 690 MB).
- No incluye idiomas distintos del tailandés en la versión 3.0.1; no dispone de capacidad multilingüe efectiva en esta versión.

## Casos de uso

- Atención al cliente automatizada en tailandés: el modelo puede sintetizar respuestas de un chatbot en audio para interacciones telefónicas o de voz, con cuatro voces diferenciadas por género y una latencia en CPU de 0,48 s por frase, adecuada para conversaciones en tiempo real si se usa una GPU o un CPU moderno.
- Accesibilidad y lectura de contenido para personas con discapacidad visual: permite convertir artículos, correos o avisos en audio tailandés en un navegador sin servidor, gracias al formato ONNX y a la ejecución con onnxruntime-web.
- Anuncios y avisos en comercios con números y precios: la versión 3.0.1 lee correctamente horas, números de teléfono y unidades, lo que la hace apta para anuncios del tipo "1,250 บาท" o "7 de la mañana" en sistemas de megafonía.
- Locución de vídeos y contenido formativo de nicho: cuatro voces permiten narrar material didáctico o tutoriales en tailandés sin contratar locutores, con licencia Apache-2.0 que ampara el uso comercial.
- Prototipado de aplicaciones de voz en el navegador: el ejecutable de 82,9 MB cabe en una carga web razonable y el factor de tiempo real en Chromium con WASM y 4 hilos es de aproximadamente 0,4.
- Integración en dispositivos con recursos limitados: al necesitar entre 470 y 690 MB de RAM y funcionar en CPU con hilos configurables, es viable en Raspberry Pi, mini-PC o portátiles sin GPU dedicada.
- Generación de audiolibros o notas de voz en lote: el troceado automático por puntuación permite procesar textos largos en segundo plano con baja huella de memoria.

## Benchmarks y rendimiento

Medida: CER (character error rate, menor es mejor) de transcripciones con Whisper-medium sobre 69 frases tailandesas, sintetizadas con el runtime de Python del repositorio a velocidad por defecto.

| Voz | Género | CER |
|---|---|---|
| korn กร | Masculina | 0,053 |
| mint มินต์ | Femenina | 0,063 |
| kanya กัญญา | Femenina | 0,065 |
| kawin กวิน | Masculina | 0,066 |
| Media | | 0,062 |

| Modelo | CER | Tamaño |
|---|---|---|
| MakHamTTS (media de 2 voces) | 0,052 | 326 MB (fp32) |
| MakHam Paradee | 0,058 | 8,5 MB (int8) |
| Rangsiman TTS 3.0.1-preview | 0,062 | 82,9 MB |
| Rangsiman TTS 2.0-preview (media de 10 voces) | 0,119 | 102,5 MB |

El autor advierte de que la puntuación es ligeramente optimista porque el checkpoint y la velocidad por defecto se seleccionaron sobre esas mismas frases, que una de las 69 frases aparece dentro de dos clips de entrenamiento (sin ella la media sigue siendo 0,062) y que Whisper-medium comete errores ortográficos en tailandés incluso con grabaciones de personas reales. El modelo añade ruido aleatorio leve, por lo que dos ejecuciones difieren ligeramente (una ejecución anterior del mismo archivo dio 0,060).

Rendimiento: 0,48 s por frase en CPU Apple M4 Pro con los hilos por defecto y 0,66 s con 4 hilos (20 frases); factor de tiempo real 0,13. En Chromium en la misma máquina con WebAssembly y 4 hilos, factor de tiempo real aproximado de 0,4; con un hilo, aproximadamente 1,2 (más lento que tiempo real).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para CPU.
- RAM: aproximadamente 690 MB por defecto y unos 470 MB con `low_memory=True` (algo más lento).
- GPU recomendadas: no aplica ni se documentan; el modelo se distribuye en ONNX para CPU y navegador.
- Cabe en hardware de consumo: sí, en cualquier equipot con CPU moderna, incluidos portátiles; el modelo es de 82,9 MB.
- Opciones de despliegue: onnxruntime (Python) y onnxruntime-web (WebAssembly en navegador). El runtime Python se distribuye en el propio repositorio (`rangsiman_tts.py`, `rangsiman_g2p.py`, `th_fix.py`, `thai_frontend.py`), con dependencias `huggingface_hub`, `onnxruntime`, `numpy`, `pythainlp>=5.0` y `pythaitts==1.0.0`.
- Latencia y throughput: 0,48 s por frase en Apple M4 Pro con hilos por defecto; 0,66 s con 4 hilos; RTF 0,13 en CPU y ~0,4 en navegador con WASM y 4 hilos.

## Comparativa con modelos similares

| Modelo | CER (mismas 69 frases) | Tamaño | Licencia | Contexto / formato |
|---|---|---|---|---|
| Rangsiman TTS 3.0.1-preview | 0,062 | 82,9 MB | Apache-2.0 | ONNX int8, ejecución en CPU y navegador |
| MakHamTTS | 0,052 | 326 MB (fp32) | no disponible | no disponible |
| MakHam Paradee | 0,058 | 8,5 MB (int8) | no disponible | no disponible |
| Rangsiman TTS 2.0-preview | 0,119 | 102,5 MB | OpenRAIL-M (en v2.0) | ONNX |

Rangsiman TTS 3.0.1 está por detrás de MakHamTTS y MakHam Paradee en CER, pero destaca por la licencia Apache-2.0, el tamaño intermedio y la capacidad de ejecución en navegador. No se dispone de datos comparativos de otros parámetros (voces, idiomas, latencia) en la información proporcionada.

## Limitaciones y advertencias

- Es una versión preview: las puntuaciones proceden de un transcriptor automático y, salvo escuchas informales del autor, hablantes nativos no han valorado esta versión.
- Los datos de evaluación se solapan parcialmente con el conjunto de entrenamiento (una frase de 69 aparece en dos clips), lo que sesga la métrica al alza.
- El modelo introduce ruido aleatorio leve: dos ejecuciones del mismo texto difieren ligeramente.
- Solo dispone de cuatro voces sintéticas y de un único idioma, el tailandés; no incluye los otros idiomas de Supertonic-3 ni soporta clonación de voz.
- La generación añade errores de carácter residuales (CER medio de 0,062), por lo que no es adecuada para lectura de contenidos con alta exigencia fonética sin revisión.
- En navegador con un solo hilo la inferencia es más lenta que tiempo real (RTF ~1,2).
- La API cambió respecto a la v2.0: las diez voces anteriores ya no existen y `synthesize()` devuelve `(samples, sample_rate)`. El código antiguo debe volver a la revisión `v2.0-preview`.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución propias de esta licencia.
- Los metadatos de Hugging Face listan idiomas en, ko y vi, contradiciendo la model card, que declara la versión 3.0.1 como solo tailandesa.

## Enlaces

- Hugging Face: https://huggingface.co/thasaladev/rangsiman-tts
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo comparativo MakHamTTS: https://huggingface.co/pythainlp/MakHamTTS
- Banner del modelo: https://huggingface.co/thasaladev/rangsiman-tts/resolve/main/assets/banner.png
- Muestras de audio: https://huggingface.co/thasaladev/rangsiman-tts/resolve/main/samples/kanya.wav, https://huggingface.co/thasaladev/rangsiman-tts/resolve/main/samples/mint.wav, https://huggingface.co/thasaladev/rangsiman-tts/resolve/main/samples/kawin.wav, https://huggingface.co/thasaladev/rangsiman-tts/resolve/main/samples/korn.wav
