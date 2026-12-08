# SABAROsk/Drama3-Small-ASMR

## Resumen

Drama3-Small-ASMR (versión 0.3.0) es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por el usuario SABAROsk, pensado para uso privado del autor. Genera a partir de texto japonés una voz femenina susurrada de carácter íntimo, sin necesidad de audio de referencia ni de instrucciones adicionales por parte del usuario. El modelo se distribuye como un GGUF de precisión mixta acompañado de un delta LoRA y herramientas de línea de comandos.

El modelo parte de StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf, un modelo base de voz en japonés, sobre el que se aplica un ajuste fino (LoRA) orientado a susurro ASMR. La salida es un WAV mono a 44,1 kHz; el modelo no genera espacialización, distancia ni sensación de proximidad al oído, aunque incluye un paso opcional en CPU que coloca cada línea en una posición fija para escucha con auriculares.

Es relevante ahora porque demuestra el ajuste fino de un modelo TTS japonés de código abierto hacia un estilo de voz muy específico (susurro íntimo) manteniendo el despliegue en GGUF y en hardware de consumo, con mediciones de rendimiento y de tasa de fallo publicadas por el autor en una Tesla T4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS derivado de Drama-3-Japanese-speech; GGUF de precisión mixta con actualización de 116 proyecciones vía LoRA) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF mixto: IQ3_XXS (120 tensores), Q8_0 (235), F16 (394), F32 (631); 1.380 tensores en total |
| Idiomas soportados | Japonés (ja) |
| Licencia | fish-audio-community-license-1.0 |
| Formato de pesos | GGUF (`drama3-small-asmr-f16.gguf`) más delta LoRA (`d2.npz`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Drama-3-Japanese-speech-cpp-gguf en su variante japonesa pequeña. El entrenamiento se realizó mediante LoRA sobre las últimas capas del modelo de lenguaje y sobre las proyecciones del decodificador de audio: se actualizaron 116 proyecciones, que pasaron de Q8_0 (104 tensores) y F32 (12 tensores) a F16. Los pesos de los expertos seleccionados por enrutamiento se mantienen en IQ3_XXS, igual que en el modelo base. El GGUF resultante ocupa 11.095.434.592 bytes (10,33 GiB), 1,06 GiB más que el base (9,28 GiB).

El autor indica que el conjunto de entrenamiento consta de 90 textos de material didáctico y que las 12 frases originales usadas en la evaluación no presentan solapamiento con ese material. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la conversión de un TTS japonés genérico en un generador de susurro femenino íntimo sin necesidad de referencia de voz, más un post-proceso opcional de espacialización en CPU para escucha con auriculares.

## Capacidades

- Síntesis de voz en japonés a partir de texto plano, con salida WAV mono a 44,1 kHz.
- Generación de voz femenina susurrada ("whispered speech") de tono íntimo, sin audio de referencia ni prompt de estilo.
- Generación de líneas de hasta 40 caracteres en una sola pasada, según la model card.
- Modo opcional `--voice fixed` para mantener una referencia de voz y reducir la variación de timbre entre líneas.
- Paso opcional de espacialización en CPU que asigna una posición fija por línea para escucha estéreo con auriculares.
- Herramientas de línea de comandos incluidas en el paquete (`model/`, `spatial/`, `REFERENCE.md`, `CHANGELOG.md`).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Generación de contenido ASMR para distribución en podcast o vídeo: el modelo produce susurro femenino en japonés directamente desde un guion de texto, sin necesidad de grabar locución ni de disponer de una voz de referencia.
- Audiolibros y relatos cortos en japonés: con líneas de hasta 40 caracteres y el modo `--voice fixed`, se puede mantener un timbre consistente a lo largo de un capítulo y aplicar la espacialización opcional para una escucha inmersiva.
- Prototipado de experiencias de audio para auriculares: el paso `spatial/` permite asignar posiciones fijas por línea y evaluar la sensación de cercanía antes de invertir en grabación real de ASMR.
- Contenido de relajación y meditación guiada en japonés: el susurro íntimo encaja en sesiones de respiración o mindfulness, generando pistas de audio mono que luego se pueden procesar con efectos de reverberación o paneo.
- Localización de material de audio japonés: a partir de traducciones o guiones escritos se puede generar la pista de voz susurrada sin depender de actores de doblaje, útil para demos y pruebas de concepto.
- Investigación en TTS y ajuste fino: el paquete GGUF más LoRA y las métricas de RTFx y tasa de fallo publicadas sirven como referencia reproducible para estudiar el ajuste de estilo en modelos TTS pequeños sobre GPU de consumo.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y de tasa de fallo en una Tesla T4 (15.360 MiB de VRAM, driver 580.82.07) con `audio.cpp` v0.9.6 en CUDA. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Modelo | Arranque (s) | Pico al arrancar (MiB) | Pico durante petición (MiB) |
|---|---:|---:|---:|
| GGUF distribuido | 47,801 [47,546–48,057] | 9.675 | 12.167 |
| Base | 44,556 [43,051–46,060] | 8.593 | 11.013 |

| Modelo | Referencia | Texto | Duración audio (s) | Tiempo (s) | RTFx |
|---|---|---|---:|---:|---:|
| GGUF distribuido | Ninguna | Normal | 6,339 [2,090–16,254] | 9,535 [3,140–22,916] | 0,685 [0,529–0,760] |
| GGUF distribuido | Ninguna | Inicio con "…" | 5,619 [2,090–15,511] | 8,164 [3,064–20,275] | 0,707 [0,586–0,768] |
| GGUF distribuido | Firma de referencia de voz | Normal | 5,573 [2,090–14,536] | 11,841 [6,594–23,656] | 0,474 [0,250–0,614] |
| Base | Ninguna | Normal | 4,551 [1,718–16,208] | 6,822 [2,437–20,310] | 0,727 [0,600–0,844] |

Tasa de fallo confirmada (24 frases por combinación, seeds 17 y 53): el GGUF distribuido registra 4/24 con texto normal sin referencia y 2/24 con firma de referencia; el modelo base registra 1/24 y 2/24 en las mismas condiciones. El total agregado es de 14/96 fallos confirmados para el GGUF distribuido frente a 15/96 del base, sin diferencia estadística apreciable según el autor. La evaluación automática usa `faster-whisper` 1.2.1 con large-v3-turbo y un límite de generación de 350 frames.

## Requisitos de hardware

- VRAM observada en inferencia: unos 12.167 MiB de pico durante la petición con el GGUF distribuido en Tesla T4 (16 GB), y 11.013 MiB con el modelo base.
- GPU recomendadas: Tesla T4 (medición oficial), y por capacidad de VRAM, A100, H100, RTX 4090, RTX 3090 o cualquier GPU con 16 GB o más.
- En GPU de consumo: cabe en tarjetas con al menos 12–16 GB de VRAM; no hay datos publicados para GPUs de 8 GB.
- Despliegue: `audio.cpp` v0.9.6 con backend CUDA (servidor HTTP no streaming); el paquete incluye CLI propia. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: RTFx de 0,685 en la configuración sin referencia (por debajo de tiempo real, es decir, más lento que la reproducción); con firma de referencia baja a 0,474. El arranque tarda unos 48 s. No se mide TTFA por ser respuesta no streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama3-Small-ASMR | No disponible (GGUF de 10,33 GiB) | No disponible | RTFx 0,685; fallos 14/96 | fish-audio-community-license-1.0 | Hugging Face (repo del autor) |
| Drama-3-Japanese-speech-cpp-gguf (base) | No disponible (GGUF de 9,28 GiB) | No disponible | RTFx 0,727; fallos 15/96 | No disponible en la información | Hugging Face |
| Otros TTS japoneses open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos TTS alternativos en la información proporcionada, por lo que la comparativa con terceros queda como no disponible.

## Limitaciones y advertencias

- El modelo está pensado para uso privado del autor; la licencia fish-audio-community-license-1.0 impone condiciones específicas que conviene revisar antes de cualquier uso comercial.
- Solo admite japonés como idioma de entrada y salida.
- La salida es mono a 44,1 kHz sin espacialización ni sensación de proximidad al oído; el paso `spatial/` es un post-proceso opcional y su percepción varía entre oyentes.
- Riesgo de fallo en la generación: en la evaluación del autor, entre el 8 % y el 17 % de las peticiones presentaron fallo confirmado (silencio, corte, límite de frames o ruido), y la tasa de ruido de banda ancha no se pudo determinar.
- El modo `--voice fixed` se recomienda por impresión subjetiva del autor, no porque la tabla de fallos demuestre una reducción de la tasa de degradación.
- La evaluación automática con Whisper no garantiza la detección real de fallos; la sensibilidad y especificidad del método no están verificadas.
- El rendimiento es inferior al tiempo real en la T4 medida (RTFx < 1), lo que limita su uso en aplicaciones de baja latencia.
- No se documentan sesgos de voz, datos de entrenamiento completos ni comportamiento fuera del dominio ASMR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SABAROsk/Drama3-Small-ASMR
- Modelo base: https://huggingface.co/StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf
- Licencia fish-audio-community-license-1.0: incluida en el repositorio (`LICENSE`)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
