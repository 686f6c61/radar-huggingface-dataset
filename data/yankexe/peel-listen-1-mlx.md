# yankexe/peel-listen-1-mlx

## Resumen

Peel Listen 1 MLX es una conversión no oficial del modelo de reconocimiento automático del habla (ASR) Peel Listen 1, desarrollado por BananaPeelLabs y portado a MLX por el usuario yankexe. El original ejecuta su red neuronal principal sobre CPU mediante ONNX; esta versión traslada el encoder a la GPU de Apple silicon usando MLX, manteniendo el resto del pipeline (extracción de features fbank, búsqueda beam del transductor y decodificación a texto) en numpy y Python sobre CPU.

El modelo emplea una arquitectura Zipformer-transducer con 65.032.299 parámetros totales: un encoder de 64,3 millones de parámetros ejecutado en GPU y un decoder más joiner de 0,8 millones que permanecen en 32 bits. Está especializado en inglés, se distribuye bajo licencia Apache 2.0 y se ofrece en dos variantes de pesos (8 bits y 16 bits), con un tamaño de repositorio de 0,2 GB.

Su relevancia radica en que permite transcripción local en dispositivos Apple con latencia muy baja: según los datos del autor, 30 ms de mediana por clip en un M4 Max, frente a 57 ms de la versión ONNX en CPU y 73 ms de Parakeet TDT 0.6B v2 en MLX, con un WER agregado de 4,55 sobre una muestra propia de 400 clips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer-transducer (encoder Zipformer + decoder y joiner de transductor) |
| Parametros totales | 65.032.299 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el autor advierte de que puede saltarse palabras en audio de más de 30 s y recomienda fragmentos de hasta 25 s |
| Tipos de cuantizacion | 8 bits (encoder repackado para MLX, capas pequenas en 16 bits) y 16 bits; decoder y joiner en 32 bits en ambas versiones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el original esta en ONNX |

## Arquitectura y entrenamiento

El modelo sigue el esquema Zipformer-transducer: un encoder Zipformer de 64,3 millones de parámetros (la red principal, ejecutada en GPU vía MLX) y un decoder más joiner de 0,8 millones de parámetros (red de predicción y combinación, en numpy sobre CPU) que alimenta una búsqueda beam para seleccionar las piezas de palabra más probables. El pipeline completo parte de audio mono a 16 kHz, extrae features fbank de 80 bandas con numpy en CPU, pasa por el encoder en MLX, ejecuta el beam del transductor y finalmente une las piezas de palabra mediante un vocabulario de 500 tokens (`tokens.txt`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Según el autor, esta conversión no reentrena el modelo: los pesos originales en ONNX se transforman a formato MLX y el código circundante se reescribe. El modelo original Peel Listen 1 de BananaPeelLabs está a su vez basado en SpeedASR-v1-65M.

## Capacidades

- Reconocimiento automático del habla en inglés (speech-to-text) sobre audio finalizado, no en streaming.
- Ejecución on-device en Apple silicon, con el encoder en GPU mediante MLX.
- Manejo de audio con ruido: el ejemplo incluido transcribe una pregunta en ruido con resultado correcto.
- Decodificación beam del transductor para seleccionar hipótesis probables.
- Conversión opcional de números escritos en palabras ("fifty three") a dígitos mediante la función `to_digits()` del código original.
- Vocabulario de 500 piezas de palabra compartido entre ambas versiones de pesos.
- No incluye soporte de tool calling, agentes, visión ni otras modalidades.
- No incluye transcripción en tiempo real ni la opción `words=` del original para detectar nombres proporcionados por el usuario.

## Casos de uso

- Transcripción local de notas de voz en aplicaciones macOS o iOS: el modelo procesa audio a 16 kHz mono con una mediana de 30 ms por clip en M4 Max, lo que permite integrarlo en flujos de dictado sin enviar audio a la nube.
- Procesamiento de reuniones y llamadas grabadas: dividiendo el audio en fragmentos de hasta 25 s en momentos de silencio, se pueden transcribir grabaciones largas con un WER de 8,29 en el conjunto AMI según los datos del autor.
- Análisis de earnings calls y grabaciones financieras: el modelo reporta un WER de 8,52 en Earnings-22, adecuado para pipelines de extracción de información sobre transcripciones de llamadas de resultados.
- Transcripción de audiolibros y contenido narrado: el WER de 1,96 en LibriSpeech lo hace apto para índices de búsqueda o subtitulado de contenido limpio.
- Pipelines de voz en aplicaciones de escritorio Apple: al requerir solo `mlx`, `numpy` y `soundfile`, se puede empaquetar con baja dependencia en herramientas de productividad.
- Preprocesado de datos para entrenamiento de modelos de lenguaje: transcripción masiva offline de corpus de audio inglés con dos variantes de pesos según el equilibrio precisión/rendimiento deseado.
- Evaluación comparativa de backends ASR en Apple silicon: la disponibilidad de versiones MLX y ONNX del mismo modelo permite medir latencia y WER en el mismo hardware.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre 400 clips públicos (47 minutos) en un M4 Max con otras aplicaciones abiertas. El WER se calcula con las reglas de texto de Whisper y una muestra propia, por lo que el autor advierte de que no son comparables con puntuaciones de leaderboards. En las filas MLX y Parakeet, los números hablados se convirtieron a dígitos antes de puntuar.

| Modelo | LibriSpeech | AMI | Earnings-22 | Todos | Mediana por clip |
|---|---|---|---|---|---|
| Peel, MLX 8 bits | 1,96 | 8,29 | 8,52 | 4,55 | 30 ms |
| Peel, MLX 16 bits | 1,96 | 8,38 | 8,52 | 4,57 | 29 ms |
| Peel, ONNX original 71 MB (CPU, 3 hilos) | 1,84 | 7,90 | 8,68 | 4,47 | 57 ms |
| Parakeet TDT 0.6B v2 (MLX) | 1,28 | 9,63 | 9,18 | 4,51 | 73 ms |

## Requisitos de hardware

- Hardware objetivo: GPU de Apple silicon mediante MLX; la extracción de features y la búsqueda beam corren en CPU con numpy.
- Tamaño de pesos: `model-8bit.safetensors` ocupa 73 MB (encoder de 8 bits repackado, con capas pequenas en 16 bits) y `model.safetensors` ocupa 132 MB (los mismos valores expandidos a 16 bits). El decoder y el joiner (0,8 M de parámetros) permanecen en 32 bits en ambas versiones.
- Repositorio completo: 0,2 GB, incluyendo scripts, vocabulario y configuración.
- Cabe holgadamente en cualquier Mac con Apple silicon; los benchmarks se midieron en un M4 Max con otras aplicaciones abiertas.
- No se proporcionan estimaciones de VRAM para GPU NVIDIA ni requisitos para CUDA; la versión MLX está pensada para el backend de Apple.
- Dependencias de despliegue: `mlx`, `numpy` y `soundfile`; el ejemplo `scripts/transcribe.py` se ejecuta con `uv`. No es compatible con `parakeet-mlx` ni `mlx-whisper` porque no incluyen la arquitectura Zipformer, por lo que es necesario copiar `zipformer_mlx.py` y `peel_frontend.py`.
- Latencia: mediana de 30 ms por clip (8 bits) y 29 ms (16 bits) en M4 Max. La primera llamada es más lenta porque MLX compila el código de GPU; el autor recomienda calentar con un clip corto.
- Opciones alternativas: la versión original ONNX de Peel Listen 1 puede ejecutarse en CPU con 3 hilos (57 ms de mediana por clip).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER agregado (muestra del autor) | Latencia mediana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Peel Listen 1 MLX (8 bits) | 65,03 M (64,3 M encoder + 0,8 M decoder/joiner) | Fragmentos de hasta 25 s recomendados; falla en audio > 30 s | 4,55 | 30 ms (M4 Max) | Apache 2.0 | Hugging Face, requiere copiar scripts |
| Peel Listen 1 ONNX original | 65,03 M | Igual que el original; recomendacion de fragmentos de hasta 25 s | 4,47 | 57 ms (CPU, 3 hilos) | Apache 2.0 | Hugging Face (BananaPeelLabs) |
| Parakeet TDT 0.6B v2 (MLX) | 0,6 B | no disponible | 4,51 | 73 ms (M4 Max) | no disponible en la informacion | MLX, compatible con `parakeet-mlx` |

Nota: las cifras de WER proceden de una muestra propia del autor con reglas de texto de Whisper y no son directamente comparables con leaderboards.

## Limitaciones y advertencias

- Solo admite inglés; no se declaran otros idiomas.
- No transcribe en tiempo real: únicamente audio finalizado.
- En audio de más de 30 s el modelo puede saltarse palabras; hay que fragmentar en piezas de hasta 25 s, idealmente en momentos de silencio.
- No incorpora la opción `words=` del original para detectar nombres proporcionados por el usuario.
- Los números se emiten como palabras ("fifty three"); es necesario aplicar `to_digits()` si se quieren dígitos.
- Es una conversión no oficial: los pesos se transformaron de ONNX a MLX y el código se reescribió, sin entrenamiento adicional; la precisión puede diferir del original (de hecho, el WER agregado empeora ligeramente de 4,47 a 4,55).
- Requiere audio de entrada en mono a 16 kHz; otros formatos deben convertirse previamente (por ejemplo, con `ffmpeg -i in.m4a -ar 16000 -ac 1 out.wav`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de uso en producción.
- No funciona con `parakeet-mlx` ni `mlx-whisper`; es obligatorio usar los scripts incluidos.
- No se han publicado datos sobre sesgos, riesgos de alucinación ni comportamiento en dominios distintos de los evaluados (audiolibros, reuniones y llamadas financieras).
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base SpeedASR-v1-65M y del original Peel Listen 1 antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yankexe/peel-listen-1-mlx
- Modelo base (Peel Listen 1): https://huggingface.co/BananaPeelLabs/peel-listen-1
- Modelo original de referencia (SpeedASR-v1-65M): https://huggingface.co/SpeedAudio261119/SpeedASR-v1-65M
- Repositorio de MLX: https://github.com/ml-explore/mlx
- Documentacion de uv: https://docs.astral.sh/uv/
- Ejemplo de transcripcion incluido en el repo: https://huggingface.co/yankexe/peel-listen-1-mlx/blob/main/scripts/transcribe.py
- Licencia: https://huggingface.co/yankexe/peel-listen-1-mlx/blob/main/LICENSE
