# thasaladev/rangsiman-tts

## Resumen

Rangsiman TTS es un modelo de sintesis de voz (text-to-speech) para tailandes desarrollado por thasaladev, obtenido mediante fine-tuning de hexgrad/Kokoro-82M. Su caracteristica principal es el despliegue ligero: el modelo se distribuye como un unico fichero ONNX de 82,9 MB con pesos cuantizados a int8 y ejecucion en float, pensado para funcionar tanto en local como en el navegador mediante onnxruntime-web. La version actual es 3.0-preview.

El modelo resuelve la sintesis de voz en tailandes con un tamano reducido y bajo coste computacional: 0,48 s por frase en CPU (Apple M4 Pro) con un factor de tiempo real de 0,13, y un factor de tiempo real de aproximadamente 0,4 en Chromium con WebAssembly y 4 hilos. Incluye 4 voces sinteticas (2 femeninas, 2 masculinas) sin clonacion de voz, salida a 24 kHz mono y gestion de textos largos mediante division por puntuacion.

Es relevante porque sustituye la version 2.0 (basada en Supertonic-3) por una arquitectura derivada de Kokoro-82M con aproximadamente la mitad de errores de caracter, reduce el tamano del fichero y simplifica la licencia a Apache-2.0, lo que elimina las restricciones de uso de OpenRAIL-M y facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Kokoro-82M (modelo TTS neuronal con entrada de tokens y estilo de voz); detalles internos no disponibles |
| Parametros totales | No disponible (modelo base Kokoro-82M; el repo ocupa 0,5 GB, fichero ONNX de 82,9 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Maximo 512 tokens de entrada (`input_ids` [1, T]), con 0 en ambos extremos |
| Tipos de cuantizacion | Pesos int8 almacenados y computo en float; soporte de `session.disable_quant_qdq=1` para descomprimir pesos en carga |
| Idiomas soportados | Tailandes (modelo entrenado y evaluado solo en tailandes); los tags de Hugging Face listan th, en, ko, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`); runtime Python incluido (`rangsiman_tts.py`, `rangsiman_g2p.py`, `thai_frontend.py`) |

## Arquitectura y entrenamiento

El modelo parte de hexgrad/Kokoro-82M, fine-tuneado para tailandes. La interfaz ONNX expone `input_ids` [1, T] int64 (maximo 512 tokens, con 0 en los extremos), `style` [1, 256] float32 (un vector de estilo por voz, almacenado en `voices.json`) y `speed` [1] float32, igual a `pace` multiplicado por la velocidad del usuario. Las salidas son `waveform` [S] y `durations` [T] en tramas de 25 ms. Los textos tailandeses no pueden introducirse directamente: deben pasar por el front end incluido (`thai_frontend.py`, `rangsiman_g2p.py`), que convierte consonantes tailandesas, consonantes finales y vocales con tono a ids de token definidos en `tokens.json`. El sample rate y el parametro `pace` se configuran en `config.json`.

El entrenamiento utiliza 45,75 horas de voz sintetica tailandesa (15.591 clips) generadas con MOSS-TTS v1.5 (Apache-2.0); la model card se interrumpe en ese punto y no detalla la composicion completa del dataset, el numero total de tokens de entrenamiento ni si se aplicaron RLHF o DPO. La evaluacion se realizo con transcripciones de Whisper-medium sobre 69 frases tailandesas, cada voz leyendo cada frase, con el runtime Python del repositorio a velocidad por defecto.

## Capacidades

- Sintesis de voz en tailandes a 24 kHz mono con 4 voces sinteticas: kanya y mint (femeninas), kawin y korn (masculinas).
- Control de velocidad entre 0,5 y 2 (1,0 por defecto, la velocidad con mejor puntuacion); la velocidad real es `pace` por la velocidad del usuario.
- Division automatica de textos largos por puntuacion y espacios, con pausas breves entre fragmentos.
- Ejecucion en CPU con ONNX Runtime, incluido modo `low_memory=True` (unos 470 MB de RAM frente a 690 MB, algo mas lento) y limite de hilos con `threads=N`.
- Despliegue en navegador mediante onnxruntime-web y WebAssembly.
- No soporta clonacion de voz.
- No es un modelo de texto: no realiza generacion de lenguaje, razonamiento, codigo ni tool calling.

## Casos de uso

- Lectura de contenidos en tailandes en aplicaciones web: el modelo puede ejecutarse en el cliente con onnxruntime-web y WebAssembly (factor de tiempo real de aproximadamente 0,4 en Chromium con 4 hilos), lo que permite convertir texto a voz sin enviar datos a un servidor.
- Asistentes de voz y agentes conversacionales en tailandes: con 4 voces y control de velocidad, se pueden asignar voces distintas por personaje o canal y ajustar el ritmo segun el contexto.
- Anuncios y avisos de comercio electronico: frases como precios y condiciones de envio se sintetizan con un fichero ONNX de 82,9 MB y una licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.
- Audiolibros y boletines informativos: la division de textos largos por puntuacion con pausas breves permite procesar parrafos extensos sin gestion manual de fragmentos.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o extensiones que conviertan texto tailandes en voz a baja latencia en CPU (0,48 s por frase en Apple M4 Pro).
- Sistemas embebidos con memoria limitada: con `low_memory=True` el consumo es de unos 470 MB de RAM, adecuado para mini-PC o entornos sin GPU.
- Generacion masiva de audio de prueba: al ser deterministico con solo un pequeno ruido aleatorio anadido, permite producir datasets de audio tailandes sintetico para evaluacion o entrenamiento.

## Benchmarks y rendimiento

Tasa de error de caracter (CER, menor es mejor) de transcripciones de Whisper-medium sobre 69 frases tailandesas, por voz:

| Voz | Genero | CER |
|---|---|---|
| korn กร | Masculina | 0,056 |
| mint มินต์ | Femenina | 0,062 |
| kanya กัญญา | Femenina | 0,063 |
| kawin กวิน | Masculina | 0,065 |
| Media | | 0,062 |

Comparacion con otros modelos en las mismas frases y con la misma medida:

| Modelo | CER | Tamano |
|---|---|---|
| MakHamTTS (media de 2 voces) | 0,052 | 326 MB (fp32) |
| MakHam Paradee | 0,058 | 8,5 MB (int8) |
| Rangsiman TTS 3.0-preview | 0,062 | 82,9 MB |
| Rangsiman TTS 2.0-preview (media de 10 voces) | 0,119 | 102,5 MB |

Rendimiento medido en CPU Apple M4 Pro: 0,48 s por frase con los hilos por defecto de ONNX Runtime y 0,66 s con 4 hilos (20 frases). En Chromium con WebAssembly y 4 hilos, el factor de tiempo real es aproximadamente 0,4; con un hilo es aproximadamente 1,2, mas lento que tiempo real.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el modelo esta disenado para ejecucion en CPU con ONNX Runtime.
- Memoria RAM: 690 MB por defecto, aproximadamente 470 MB con `low_memory=True`.
- GPU recomendadas: no disponibles; la model card no documenta ejecucion en GPU ni requisitos de VRAM.
- Cabe en cualquier equipo de escritorio y en portatiles con CPU moderna; validado en Apple M4 Pro.
- Despliegue: ONNX Runtime en Python (runtime incluido en el repositorio) y onnxruntime-web en navegador mediante WebAssembly.
- Latencia: 0,48 s por frase en Apple M4 Pro (factor de tiempo real 0,13); en navegador, factor de tiempo real de aproximadamente 0,4 con 4 hilos y aproximadamente 1,2 con un hilo.

## Comparativa con modelos similares

| Modelo | CER (69 frases) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rangsiman TTS 3.0-preview | 0,062 (media de 4 voces) | 82,9 MB (int8) | Apache-2.0 | ONNX, Python y navegador |
| MakHamTTS | 0,052 (media de 2 voces) | 326 MB (fp32) | No disponible | No disponible |
| MakHam Paradee | 0,058 | 8,5 MB (int8) | No disponible | No disponible |
| Rangsiman TTS 2.0-preview | 0,119 (media de 10 voces) | 102,5 MB | No disponible | Revision `v2.0-preview` |

El modelo base, hexgrad/Kokoro-82M, esta en la misma familia pero no esta entrenado para tailandes; no se dispone de datos comparativos con el en estas frases.

## Limitaciones y advertencias

- Version preview: las puntuaciones provienen de un transcriptor automatico; aparte de escuchas informales del autor, hablantes nativos no han valorado esta version.
- Sesgo de evaluacion: el checkpoint de entrenamiento y la velocidad por defecto se eligieron sobre las mismas 69 frases de evaluacion, por lo que la puntuacion es ligeramente optimista. Una de las 69 frases aparece tambien en dos clips de entrenamiento (sin ella, la media sigue siendo 0,062).
- Ruido de evaluacion: Whisper-medium comete errores ortograficos en tailandes incluso con grabaciones de personas reales (escribio correctamente "สถานการณ์" en 0 de 12 clips de Common Voice), por lo que una voz perfecta no obtendria CER 0.
- No determinismo: el modelo anade un pequeno ruido aleatorio; dos ejecuciones difieren ligeramente (una ejecucion anterior del mismo fichero puntuo 0,060).
- Idioma: pese a que los tags listan th, en, ko y vi, la model card indica que la version 3 es solo tailandes; los textos deben pasar por el front end incluido y no se aceptan letras tailandesas directamente como entrada.
- Sin clonacion de voz: solo 4 voces sinteticas prefijadas.
- Cambios incompatibles respecto a v2.0: las diez voces anteriores desaparecen y `synthesize()` cambia de firma; el codigo de v2.0 requiere modificaciones o fijar `revision="v2.0-preview"`.
- Rendimiento en navegador con un solo hilo: factor de tiempo real de aproximadamente 1,2, mas lento que tiempo real.
- Licencia: Apache-2.0, sin restricciones de uso comercial conocidas. La model card no detalla la licencia de los datos sinteticos empleados aparte de indicar que se generaron con MOSS-TTS v1.5 (Apache-2.0), y el detalle de la fuente del dataset queda incompleto en la documentacion publicada.

## Enlaces

- Hugging Face: https://huggingface.co/thasaladev/rangsiman-tts
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- MakHamTTS: https://huggingface.co/pythainlp/MakHamTTS
- Revision anterior: https://huggingface.co/thasaladev/rangsiman-tts/tree/v2.0-preview
- Muestras de audio: https://huggingface.co/thasaladev/rangsiman-tts/tree/main/samples
- No se han encontrado paper, blog ni repositorio adicionales en la informacion disponible.
