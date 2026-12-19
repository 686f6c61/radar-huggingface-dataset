# strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q5

## Resumen

Mel-Band-RoFormer-CrispASR-GGUF-Q5 es una version cuantizada en formato GGUF (Q5_K) del modelo Mel-Band-RoFormer para separacion de voz cantada e instrumental, empaquetada por el usuario strangelab para su uso con CrispASR en macOS sobre Apple Silicon. El modelo base es la variante de vocales de Mel-Band-RoFormer, una arquitectura RoFormer (transformer con atencion rotatoria) especializada en separacion de fuentes musicales.

El modelo resuelve el problema de aislar la pista vocal y la pista instrumental (backing track) de una mezcla musical, lo que permite generar pistas de karaoke o extraer voces para post-procesado. Su relevancia practica radica en el ahorro de espacio: el archivo Q5_K ocupa 161,6 MB frente a los 457,0 MB del F16 original (un 64,6 % menos), manteniendo una diferencia mediana de solo 0,090 dB en SI-SDR para voces y 0,091 dB para instrumental respecto al F16 en el conjunto de prueba declarado por el autor.

Con 228.208.215 parametros y licencia MIT, es una opcion ligera para ejecucion local en Mac con backend Metal, aunque el autor advierte de que esta cuantizacion falla en modo CPU (`--no-gpu`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band-RoFormer (transformer con atencion rotatoria, separacion de fuentes en dominio tiempo-frecuencia) |
| Parametros totales | 228.208.215 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Q5_K (este repo); el autor referencia tambien Q4_K, Q6_K, Q8_0 y F16 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del archivo | 161.597.536 bytes (161,6 MB) |
| Tamano del repo | 0,2 GB |
| Pipeline | audio-to-audio |
| Modelo base | cstr/mel-band-roformer-vocals-GGUF |
| Backend probado | CrispASR 0.8.61, Metal (Apple Silicon) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mel-Band-RoFormer, un transformer con atencion rotatoria (RoFormer) que opera sobre bandas mel del espectrograma para separar fuentes musicales. La variante base (`cstr/mel-band-roformer-vocals-GGUF`) esta orientada a la separacion de voces frente al acompanamiento instrumental, produciendo dos salidas: voz y pista de fondo. El modelo tiene 228.208.215 parametros, un tamano moderado que permite inferencia local en hardware de consumo.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens o ejemplos, ni sobre si se aplicaron tecnicas de refinamiento como RLHF o DPO (no aplicables directamente a un modelo de separacion de audio). La contribucion de este repositorio concreto es la cuantizacion a Q5_K mediante el formato GGUF y su integracion con CrispASR para Apple Silicon. El autor documento un protocolo de seleccion de cuantizacion sobre seis extractos de las canciones 02, 08 y 10, y una validacion posterior sobre las canciones 01 y 06 sin reajustar la eleccion.

## Capacidades

- Separacion de voz cantada y pista instrumental (backing track) a partir de una mezcla musical estereo.
- Generacion de pistas de karaoke eliminando la voz principal.
- Extraccion de la pista vocal aislada para post-procesado (mezcla, remasterizacion, analisis).
- Procesamiento de audio a 44,1 kHz en estereo; en el ejemplo del autor, las salidas conservan 882.000 frames estereo para un extracto de 20 segundos.
- Inferencia local en Apple Silicon mediante el backend Metal de CrispASR.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes: es exclusivamente un modelo de audio-to-audio.
- No dispone de modo thinking ni capacidades de vision o audio generativo.

## Casos de uso

- Generacion de pistas de karaoke: el modelo separa la voz del acompanamiento y produce `song_vocals.wav` y `song_other.wav`, permitiendo usar la segunda como base instrumental para cantar encima. El ahorro de 295,4 MB frente a F16 facilita distribuirlo en aplicaciones de escritorio.
- Aplicaciones de escritorio en macOS: al ejecutarse con CrispASR sobre Metal en Apple Silicon, puede integrarse en herramientas nativas de edicion de audio sin depender de servidores externos ni GPUs dedicadas.
- Preprocesado para transcripcion o analisis vocal: aislar la voz antes de pasar el audio a un sistema de reconocimiento de letras o de analisis de pitch reduce la interferencia del acompanamiento.
- Remezclas y produccion musical amateur: extraer la pista vocal para reutilizarla en nuevas mezclas o para practicar sobre versiones instrumentales.
- Procesamiento por lotes en local: con 161,6 MB de descarga y ejecucion en GPU integrada, es viable procesar catalogos pequenos de canciones en un portatil Apple sin infraestructura cloud.
- Educacion musical y practica de canto: generar versiones sin voz de canciones concretas para ensayos, con la ventaja de que el modelo funciona sin conexion y con licencia MIT.
- Investigacion en separacion de fuentes: servir como punto de partida cuantizado para experimentos de comparacion de cuantizaciones (Q4_K, Q5_K, Q6_K, Q8_0, F16) en entornos con recursos limitados.

## Benchmarks y rendimiento

Datos declarados por el autor sobre AlbumDB: cuatro extractos de 12 segundos de dos canciones reservadas de un mismo album, ejecutados con CrispASR 0.8.61 en Metal, promedio mono y sin prueba de escucha. Las metricas son SI-SDR mediano en dB contra referencias aisladas (mayor es mejor); la "brecha" es la diferencia absoluta mediana respecto a F16 en clips emparejados (menor es mejor).

| Salida | F16 | Q4_K | Q5_K | Brecha Q4_K | Brecha Q5_K |
|---|---:|---:|---:|---:|---:|
| Voces | 9,899 | 9,511 | 9,791 | 0,429 | 0,090 |
| Pista de fondo | 17,553 | 17,843 | 17,480 | 0,360 | 0,091 |

Metricas adicionales declaradas:

| Metrica | Valor |
|---|---:|
| Descarga Q5_K (bytes) | 161.597.536 |
| Descarga F16 (bytes) | 457.014.016 |
| Reduccion de tamano frente a F16 (%) | 64,6 |
| Canciones reservadas | 2 |
| Extractos de 12 s | 4 |
| Peor cambio emparejado Q4_K en voces (dB) | -0,5588 |
| Peor cambio emparejado Q5_K en voces (dB) | -0,1503 |
| Peor cambio emparejado Q4_K en instrumental (dB) | -0,4274 |
| Peor cambio emparejado Q5_K en instrumental (dB) | -0,1185 |

El autor indica que Q4_K puntuo mas alto en un pasaje vocal silencioso y que la prueba no establece cual suena mejor. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo pesa 161,6 MB, por lo que la huella de pesos es reducida y el consumo dominante sera el de los buffers de audio y el grafo de computo.
- GPU recomendadas: Apple Silicon con backend Metal (entorno probado por el autor con CrispASR 0.8.61). No se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: si, en Macs con Apple Silicon; el autor indica que esta cuantizacion Q5_K falla con `--no-gpu`, por lo que no es adecuada para ejecucion solo en CPU.
- Opciones de despliegue: CrispASR 0.8.61 para macOS arm64 (requiere tambien FFmpeg en el PATH). El autor menciona que el modelo `stems.cpp` usa otro formato distinto. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo del autor procesa un extracto de 20 segundos con `-t 4` (cuatro hilos), pero no se reportan tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de descarga | Contexto | SI-SDR voces (mediano, dB) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Mel-Band-RoFormer-CrispASR-GGUF-Q5 (este) | 228.208.215 | 161,6 MB | no aplica | 9,791 | MIT | Hugging Face |
| Mel-Band-RoFormer-CrispASR-GGUF-Q4 (strangelab) | no disponible | 133,5 MB | no aplica | 9,511 | MIT | Hugging Face |
| Mel-Band-RoFormer vocales F16 (cstr) | no disponible | 457,0 MB | no aplica | 9,899 | no disponible | Hugging Face |
| Mel-Band-RoFormer Kim stems.cpp GGUF Q8_0 (strangelab) | no disponible | no disponible | no aplica | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye otros separadores de fuentes (por ejemplo, Demucs o Spleeter) con datos verificables. Q5_K ofrece un equilibrio entre tamano y fidelidad respecto a F16: reduce la descarga un 64,6 % con una brecha mediana de 0,090 dB en voces, mientras que Q4_K ahorra 28,1 MB adicionales a costa de una brecha mayor (0,429 dB).

## Limitaciones y advertencias

- Esta cuantizacion Q5_K falla con `--no-gpu`; para uso en CPU el autor recomienda el F16 original (`cstr/mel-band-roformer-vocals-GGUF`).
- La seleccion de la cuantizacion se hizo manualmente con `-m`; sin ese argumento, CrispASR descarga el archivo F16 completo en lugar de este Q5_K.
- La evaluacion se basa en solo cuatro extractos de 12 segundos de dos canciones, sin prueba de escucha subjetiva; el propio autor senala que la prueba no determina cual suena mejor.
- Q4_K obtuvo una puntuacion mayor en un pasaje vocal silencioso, lo que sugiere que la superioridad de Q5_K no es uniforme en todos los fragmentos.
- El modelo esta orientado a separacion de voz e instrumental en estereo a 44,1 kHz; no se documenta comportamiento con otros formatos, tasas de muestreo o audio mono.
- No se dispone de informacion sobre sesgos, riesgo de artefactos o alucinaciones en el sentido habitual de modelos generativos, ni sobre el dataset de entrenamiento original.
- La licencia MIT permite uso comercial, pero el modelo base (`cstr/mel-band-roformer-vocals-GGUF`) tiene una licencia no especificada en la informacion disponible, por lo que conviene verificarla antes de un despliegue comercial.
- El soporte se limita a macOS arm64 con CrispASR y Metal; no hay evidencia de funcionamiento en Linux, Windows u otras GPUs.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q5
- Modelo base: https://huggingface.co/cstr/mel-band-roformer-vocals-GGUF
- Variante Q4_K: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4
- Variante stems.cpp Q8_0: https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0
- Release de CrispASR 0.8.61 para macOS arm64: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.61
- Protocolo de comparacion y seleccion AlbumDB: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q5#song-test
- Audio de ejemplo (Karissa Hobbs, Let's Go Fishin', CC BY 3.0): https://freemusicarchive.org/music/Karissa_Hobbs/Age_of_Flowers/09_Lets_Go_Fishin
- Licencia CC BY 3.0 del audio de ejemplo: https://creativecommons.org/licenses/by/3.0/
- Archivo de audio de prueba en librosa: https://librosa.org/data/audio/Karissa_Hobbs_-_Lets_Go_Fishin.hq.ogg
