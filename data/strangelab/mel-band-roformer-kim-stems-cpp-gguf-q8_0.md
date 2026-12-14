# strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0

## Resumen

Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0 es una cuantizacion Q8_0 en formato GGUF del modelo de separacion de fuentes musicales Mel-Band RoFormer Kim, publicada por el usuario strangelab para su uso con el motor de inferencia stems.cpp. El modelo resuelve un problema concreto de audio: separar una mezcla estereo en dos pistas, voz (vocals) e instrumental, tanto en canciones como en grabaciones de voz sobre musica de fondo. Su relevancia practica radica en que comprime el modelo a un unico fichero de 246,0 MB (un 46,2 % menos que el F16 nativo de 457 MB) con una perdida de calidad practicamente nula.

Se trata de una arquitectura Mel-Band RoFormer (transformer con atencion rotatoria aplicada a bandas mel) de aproximadamente 228,2 millones de parametros, orientada a Apple Silicon y ejecutable mediante Metal en stems.cpp. El modelo base es `thepatch/mel-band-roformer-kim-GGUF` y esta variante se distribuye bajo licencia MIT. No es un modelo de lenguaje: no genera texto ni codigo, sino que transforma audio en audio (pipeline `audio-to-audio`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con rotary positional embeddings sobre bandas mel) |
| Parametros totales | 228.202.788 (aproximadamente 0,2 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Q8_0 (esta variante); el modelo base ofrece F32, F16 y Q8_0 |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del fichero | 245.975.232 bytes (246,0 MB) |
| Tamano del repo | 0,2 GB |
| Pipeline | audio-to-audio |
| Entrada de audio | WAV estereo a 44,1 kHz |
| Salida | dos pistas: vocals.wav e instrumental.wav |

## Arquitectura y entrenamiento

Mel-Band RoFormer es una variante de la familia RoFormer disenada para separacion de fuentes musicales. En lugar de operar sobre un espectrograma de bandas lineales, descompone la senal en bandas mel y aplica mecanismos de atencion con embeddings posicionales rotatorios (RoPE) de forma independiente por banda, lo que permite modelar dependencias temporales largas dentro de cada rango de frecuencias. El modelo Kim es una de las variantes conocidas de esta familia, con aproximadamente 228 millones de parametros.

La informacion disponible no detalla el numero de tokens o horas de audio empleados en el entrenamiento, la composicion del dataset ni si se aplico algun tipo de ajuste fino posterior. Lo que si consta es el proceso de cuantizacion: el autor ha convertido los pesos del modelo base `thepatch/mel-band-roformer-kim-GGUF` a Q8_0, reduciendo el peso a 246,0 MB frente a los 457,0 MB del F16 y los 912,9 MB del F32. La cuantizacion Q8_0 mantiene una diferencia maxima de 0,0263 dB en SI-SDR de voz y 0,024 dB en instrumental respecto al F16, lo que indica una degradacion despreciable.

## Capacidades

- Separacion de voz e instrumental en canciones estereo, util para karaoke, remezclas o extraccion offline de pistas vocales.
- Separacion de voz hablada respecto a musica de fondo en grabaciones tipo podcast o locucion.
- Procesamiento offline en Apple Silicon mediante stems.cpp con backend Metal.
- Ejecucion tambien en CPU (probado con `--device cpu --threads 4`), aunque el autor indica que otras plataformas no han sido verificadas.
- Salida en dos ficheros WAV independientes (`vocals.wav` e `instrumental.wav`).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes: es exclusivamente un modelo de audio a audio.
- No es multilingue en sentido linguistico; su ambito es el audio musical y de voz.

## Casos de uso

- Karaoke y pistas de acompanamiento: el modelo separa la voz de la mezcla original para generar una pista instrumental limpia a partir de un WAV estereo a 44,1 kHz, sin necesidad de conexion a internet ni servicios en la nube.
- Extraccion de voces para produccion musical: permite aislar la pista vocal de una grabacion para remezclarla, aplicar efectos o reutilizarla en un nuevo arreglo, con la advertencia de que parte de la voz puede permanecer en el instrumental.
- Limpieza de podcast y locucion: separa la voz hablada de la musica de fondo en grabaciones de podcast, algo especialmente util cuando no se dispone de las pistas originales por separado.
- Archivo y preservacion de audio: procesar lotes de grabaciones historicas o de dominio publico para obtener pistas separadas y facilitar su reutilizacion bajo licencias como CC BY.
- Flujos de trabajo locales en Mac: al ser un unico fichero GGUF de 246 MB ejecutable con stems.cpp y Metal, encaja en pipelines de escritorio sin GPU dedicada ni servidores externos.
- Prototipado de aplicaciones de audio: integracion en herramientas de escritorio o scripts que necesiten separacion de fuentes con requisitos de privacidad, ya que todo el procesamiento ocurre en local.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia para medir el impacto de Q8_0 frente a F16 y F32 en tareas de separacion, gracias a las metricas SI-SDR publicadas por el autor.

## Benchmarks y rendimiento

Los datos declarados por el autor (no verificados) corresponden al conjunto PodcastMix real with reference, 9 fragmentos de 20 s, ejecutados con stems.cpp sobre Apple M4 con Metal. Mayor SI-SDR es mejor.

| Metrica | F32 | F16 | Q8_0 |
|---|---|---|---|
| Tamano de descarga (bytes) | 912.856.512 | 456.987.072 | 245.975.232 |
| Reduccion de peso vs F16 (%) | no aplica | no aplica | 46,2 |
| Tiempo mediano de separacion por 20 s (s) | 21,77 | 20,45 | 20,84 |
| SI-SDR mediano de voz, 6 clips de seleccion (dB) | 17,263 | 17,262 | 17,250 |
| SI-SDR mediano de voz, 3 clips de confirmacion (dB) | 19,733 | 19,733 | 19,735 |
| SI-SDR mediano de instrumental, 6 clips de seleccion (dB) | 8,841 | 8,840 | 8,839 |
| SI-SDR mediano de instrumental, 3 clips de confirmacion (dB) | 13,497 | 13,497 | 13,501 |

Cambio absoluto maximo de Q8_0 frente a F16 en los nueve clips: 0,0263 dB en voz y 0,024 dB en instrumental. El tiempo de separacion de Q8_0 (20,84 s) es practicamente identico al de F16 (20,45 s) y ligeramente inferior al de F32 (21,77 s).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 246,0 MB, por lo que cabe holgadamente en cualquier GPU consumer moderna y en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple M4 con Metal (configuracion probada por el autor); no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo; se ha verificado en Apple M4 y en CPU con 4 hilos.
- Opciones de despliegue: stems.cpp (compilado con `-DSTEMS_METAL=ON` para Metal), con soporte de `--device gpu` y `--device cpu`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 20,84 s de mediana para separar 20 s de audio en Apple M4 con Metal en Q8_0; 20,45 s en F16 y 21,77 s en F32. En CPU solo se verifico que seis segundos de audio cargaban y producian pistas con la longitud esperada, sin datos de tiempo.
- Otras plataformas: no verificadas segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0 (este) | 228,2 M | GGUF Q8_0 | 246,0 MB | MIT | Optimizado para stems.cpp en Apple Silicon |
| mel-band-roformer-kim-GGUF (base, F16) | 228,2 M | GGUF F16 | 457,0 MB | MIT | Mismo modelo sin cuantizar; salida mas cercana a F32 |
| Mel-Band-RoFormer-CrispASR-GGUF-Q4 | no disponible | GGUF Q4 | no disponible | MIT | Edicion para CrispASR con layout distinto; falla al cargar en stems.cpp |
| Gary (integracion JUCE) | no disponible | F16 propio | no disponible | no disponible | Descarga su propio fichero F16 en lugar de usar este GGUF |

## Limitaciones y advertencias

- El canto puede acabar en la pista de voz junto con el habla, y partes de la voz pueden permanecer en la pista instrumental; no es una separacion perfecta.
- La cuantizacion Q8_0 introduce diferencias minimas pero medibles frente a F16 (hasta 0,0263 dB en SI-SDR); si se necesita maxima fidelidad, el autor recomienda mantener F16.
- Solo se ha probado en Apple Silicon con Metal y, de forma limitada, en CPU; otras plataformas no estan verificadas.
- El modelo CrispASR con layout distinto falla al cargarse en stems.cpp; no son intercambiables.
- Requiere audio de entrada WAV estereo a 44,1 kHz; no se documenta soporte para otras frecuencias de muestreo o configuraciones mono.
- No es un modelo de lenguaje: no genera texto, codigo ni conversacion, y no tiene capacidades de tool calling ni de agentes.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- La licencia MIT permite uso comercial, pero el modelo base y los datasets de entrenamiento no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0
- Modelo base: https://huggingface.co/thepatch/mel-band-roformer-kim-GGUF
- Edicion CrispASR: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4
- Repositorio stems.cpp: https://github.com/betweentwomidnights/stems.cpp
- Version concreta de stems.cpp probada: https://github.com/betweentwomidnights/stems.cpp/tree/6b0d3db0382e2647d02d9a79e9b1b461d838766d
- Integracion Gary (JUCE): https://github.com/betweentwomidnights/gary4juce/blob/f464c0413be02cb8e7a152c84f46524f4de9416a/Source/Stems/StemsRuntime.cpp
- Audio de ejemplo (Karissa Hobbs, CC BY 3.0): https://freemusicarchive.org/music/Karissa_Hobbs/Age_of_Flowers/09_Lets_Go_Fishin
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Dataset PodcastMix: https://zenodo.org/records/ (referencia parcial en la model card, URL completa no disponible)
