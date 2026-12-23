# zodisus/lyric-align-coreml

## Resumen

Lyric-align-coreml es un paquete de modelos Core ML desarrollado por el usuario zodisus que implementa un pipeline de alineamiento forzado (forced alignment) de letras de canciones sobre audio cantado. No transcribe audio desconocido: recibe la letra como entrada y devuelve marcas temporales por palabra y por sílaba, además de agrupar las voces principales en casos de dueto. Deriva del checkpoint de alineamiento de CohereLabs/cohere-transcribe-2.0-nano, afinado para canto, podado a 19 bloques de encoder y cuantizado.

El bundle está orientado a dispositivos Apple (iOS 18 y macOS 15 o superior) e incluye 13 paquetes Core ML, el tokenizador, tablas de calibración, un clasificador de cantantes y código host de referencia en Python. El export principal ocupa 196,3 MB y usa precisión mixta (pesos de 2 a 6 bits en las redes grandes e int8 en el clasificador de cantantes y modelos neuronales pequeños). Su relevancia radica en que permite ejecutar alineamiento de letras en local, sin depender de servicios en la nube, con un error medio absoluto de frontera de 62,16 ms por palabra en el conjunto de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo transformer (derivada de Cohere Transcribe 2 Nano, podada a 19 bloques de encoder) con módulos auxiliares Wav2Vec2 y refinadores de timing |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos por clip en modo clip; canción completa en modo TTML |
| Tipos de cuantizacion | Precisión mixta con pesos de 2 a 6 bits en redes grandes; int8 en clasificador de cantantes y modelos pequeños |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (derivado de Cohere); cc-by-4.0 (modelo WeSpeaker de cantantes) |
| Formato de pesos | Core ML packages (13 paquetes) + tokenizador, tablas de calibración y código host Python |

## Arquitectura y entrenamiento

El pipeline combina varios componentes. La red principal, LyricAlign, recibe log-mels con padding a la derecha de forma [1, 3000, 128] y una máscara de validez [1, 3000], y emite token_scores y backing_scores de forma [1, 375, 14965], boundary_scores [1, 3000, 2] y backing_activity [1, 375, 4]. Las proyecciones de tokens comparten pesos. Wav2Vec2Timing procesa audio mono a 16 kHz y devuelve características de habla y puntuaciones CTC; JointTiming y VocalLevel usan esas características junto con las tablas conjuntas. Los módulos HeldNoteRefinerV2, LocalTiming, LocalTimingYT, LocalTimingV2, ContextTiming y RemixTiming aplican correcciones de timing, y TrackRefiner y PassageRefiner gestionan letras solapadas.

El modelo parte de CohereLabs/cohere-transcribe-2.0-nano, se afina para canto, se poda a 19 bloques de encoder y se cuantiza. El clasificador de cantantes (Singer) consume un filterbank Kaldi centrado de [1, T, 80] con entre 16 y 6000 frames y devuelve un embedding de voz de 256 elementos, que se normaliza antes de aplicar el clasificador a nivel de canción. Las tablas de delay y sesgo conjunto almacenan filas int8 con signo que deben multiplicarse por su z_scale antes de la inferencia. Los detalles de composición del dataset de entrenamiento, número de tokens y uso de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Alineamiento forzado de letras sobre audio cantado: devuelve marcas temporales por palabra y por sílaba dividida.
- Agrupación de voces en duetos: modo forzado (duet) y modo automático (auto) que detecta si hay dos cantantes.
- Detección de actividad de voz de fondo (backing_activity) y puntuaciones de respaldo.
- Procesamiento de canciones completas en modo TTML con párrafos ya temporizados.
- Procesamiento de clips de hasta 30 segundos en modo clip (texto plano o inline).
- Clasificación de cantantes mediante embeddings de voz de 256 dimensiones.
- Generación de archivos TTML etiquetados con las marcas temporales resultantes.
- No realiza transcripción de audio desconocido: requiere la letra como entrada.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Karaoke sincronizado en aplicaciones móviles: el pipeline toma la letra y el audio de una canción y genera marcas temporales por palabra y sílaba que alimentan la animación de resaltado en iOS o macOS, aprovechando la ejecución local en Core ML sin conexión.
- Generación de subtítulos TTML para plataformas de vídeo musical: el modo TTML acepta una canción completa con párrafos ya temporizados y produce un archivo etiquetado con las fronteras refinadas por los módulos de corrección de timing.
- Separación de voces en duetos para mezcla o análisis: el clasificador Singer agrupa hasta dos voces principales y el modo duet asigna cada línea al cantante correspondiente, útil en herramientas de edición de directos.
- Investigación en procesamiento de música: el paquete expone las puntuaciones intermedias (token_scores, boundary_scores, backing_activity) y permite reproducir benchmarks con el comando --eval sobre un dataset held-out.
- Análisis de interpretación vocal: la detección de backing_activity y las puntuaciones de respaldo permiten estudiar coros y coristas en grabaciones, separando la voz principal del respaldo.
- Herramientas de accesibilidad para contenido musical: la alineación precisa por sílaba (error medio de 38,36 ms en sílabas divididas) facilita la sincronización de letras para personas con discapacidad auditiva en vídeos musicales.
- Integración en pipelines de edición de audio en macOS: el runner Python de referencia sirve como secuencia de llamada para aplicaciones nativas que implementen el resto del pipeline host (extracción de características, decodificación de letras, clustering y edición XML).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error medio absoluto de frontera por palabra (conjunto de desarrollo de 7 canciones, 2.271 palabras) | 62,16 ms (export de 196,3 MB) frente a 58,08 ms del export anterior de 184,81 MB |
| Error medio absoluto de frontera por sílaba dividida (250 sílabas) | 38,36 ms frente a 33,46 ms del export anterior |
| Unidades sin emparejar | 2 de 2.523 en ambos exports |
| Inferencia solo en CPU de la red principal | 129,85 ms (palabras) y 458,30 ms (sílabas) |
| Agrupación correcta de líneas en 12 canciones de dueto etiquetadas (modo duet forzado) | 775 de 814 líneas agrupadas correctamente |
| Detección automática de duetos | 11 de 12 detectados |
| Rendimiento en iPhone | no medido |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete exportado ocupa 196,3 MB en disco, más memoria en tiempo de ejecución y cachés de modelos compilados.
- GPU recomendadas: no disponible; el runner usa Core ML con todas las unidades de cómputo activadas para LyricAlign y ejecución solo en CPU para los modelos auxiliares.
- Compatibilidad Apple: iOS 18 y macOS 15 o superior. Forzar la red principal solo en CPU empeoró sustancialmente los tiempos en pruebas sobre macOS (129,85 ms y 458,30 ms).
- Opciones de despliegue: Core ML packages integrados en Xcode (añadir los paquetes como modelos Core ML y mantener params y processor como recursos); runner Python de referencia en macOS con coremltools, transformers, NumPy, SciPy, PyTorch, TorchAudio, Numba, cmudict, wordfreq y soundfile, más FFmpeg.
- Latencia y throughput: los únicos datos disponibles son los tiempos de inferencia solo en CPU citados (129,85 ms y 458,30 ms); no se proporcionan cifras de throughput ni latencia en GPU o Neural Engine.
- No se requieren checkpoints PyTorch ni ONNX para la inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Los únicos puntos de referencia son el export anterior del mismo proyecto (184,81 MB, con errores de 63,91 ms en palabras y 39,48 ms en sílabas divididas) y el modelo base CohereLabs/cohere-transcribe-2.0-nano, del que este paquete deriva tras afinado para canto, poda a 19 bloques de encoder y cuantización.

## Limitaciones y advertencias

- El modelo no transcribe audio desconocido: requiere la letra como entrada y falla si el audio no coincide con el texto proporcionado.
- Los modos clip aceptan como máximo 30 segundos; las canciones completas deben procesarse en modo TTML con párrafos ya temporizados.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- El test de detección automática de duetos no mide falsos positivos en canciones en solitario.
- El rendimiento en iPhone aún no se ha medido; el autor recomienda probar en el hardware objetivo antes de publicar.
- La selección de hardware de cómputo puede alterar los resultados de timing; forzar CPU en la red principal empeora los tiempos.
- El paquete incluye el modelo WeSpeaker VoxCeleb ResNet34-LM convertido y cuantizado bajo CC BY 4.0; es necesario revisar las licencias upstream antes de redistribuir.
- La aplicación nativa necesita implementar el resto del pipeline host (extracción de características, decodificación de letras, clustering y edición XML); el helper Swift solo envuelve la red principal.
- Las tablas de delay y sesgo conjunto almacenan filas int8 con signo que deben multiplicarse por su z_scale antes de la inferencia; omitir este paso produce resultados incorrectos.
- El repositorio tiene 57 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zodisus/lyric-align-coreml
- Export anterior de 184,81 MB: https://huggingface.co/zodisus/lyric-align-coreml/tree/76a8b235b6432c16ba67fd5df1c6e11165cab46a
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo WeSpeaker VoxCeleb ResNet34-LM: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
