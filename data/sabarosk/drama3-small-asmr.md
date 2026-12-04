# SABAROsk/Drama3-Small-ASMR

## Resumen

Drama3-Small-ASMR (versión 0.3.0) es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por el usuario SABAROsk y construido sobre la tecnología de Fish Audio. Su propósito concreto es generar susurros femeninos íntimos a partir de texto japonés, sin necesidad de audio de referencia ni de instrucciones adicionales por parte del usuario. La salida es un WAV mono a 44,1 kHz sin efectos espaciales; el posicionamiento estéreo para auriculares se aplica como paso opcional posterior en CPU.

El modelo es un ajuste fino (LoRA) del checkpoint StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf, empaquetado como GGUF F16 fusionado junto con un delta LoRA y herramientas de línea de comandos. Está pensado explícitamente para uso privado del autor, no como un servicio general, y su licencia es la Fish Audio Community License 1.0. El repositorio ocupa 11,2 GB y no registra descargas ni valoraciones en el momento de la consulta.

La relevancia de esta ficha es acotada: se trata de un artefacto de nicho (ASMR susurrado en japonés), con documentación muy detallada sobre metodología de muestreo y verificación de audio, pero sin datos publicados de benchmarks objetivos ni de arquitectura interna más allá de la referencia al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de síntesis de voz de Fish Audio; ajuste LoRA sobre Drama-3-Japanese-speech-cpp-gguf) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16 (GGUF fusionado); el delta LoRA actualiza 116 proyecciones, con base Q8_0 (104) y F32 (12) que pasan a F16 en el merge; los expertos IQ3_XXS no se actualizan |
| Idiomas soportados | japonés (ja) |
| Licencia | fish-audio-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (F16), delta LoRA en NPZ (`d2.npz`), metadatos `MODEL.json` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base; se sabe que es un sistema de síntesis de voz de Fish Audio distribuido originalmente en formato GGUF mediante el runtime `audio.cpp` (versión 0.9.6 en los ejemplos de la model card) y que el ajuste se realizó mediante LoRA. El delta LoRA afecta a 116 proyecciones: en la base, 104 de ellas estaban cuantizadas en Q8_0 y 12 en F32, y todas pasan a F16 al fusionarse en el GGUF final. Los expertos cuantizados en IQ3_XXS no reciben actualización.

El entrenamiento se orientó a un estilo muy específico: susurro femenino íntimo en japonés, con frases de hasta 40 caracteres generadas en una sola pasada. La model card documenta con inusual rigor el proceso de evaluación: comparaciones antes/después del ajuste sobre las cinco primeras frases de un conjunto de prueba, generadas en una NVIDIA T4 con un máximo de 300 frames, seed 1, y normalización de volumen mediante RMS calculado tras filtro paso alto de 150 Hz con tramas de 20 ms cada 5 ms. También se documenta la verificación por SHA-256 de que las muestras de la versión 0.2.4/0.2.5 coinciden byte a byte con la ruta de generación de la 0.3.0. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz susurrada femenina en japonés a partir de texto plano, sin audio de referencia ni prompt de estilo.
- Salida en WAV mono a 44,1 kHz.
- Generación de frases de hasta 40 caracteres en una sola pasada (política por defecto).
- Coherencia de voz entre líneas mediante anclaje de voz fijo (`--voice fixed`, opción recomendada por el autor).
- Posicionamiento espacial opcional por línea (modo `sleep`) que convierte la salida mono en estéreo para escucha con auriculares.
- Herramientas CLI incluidas para generación por lotes y postproceso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Producción de contenido ASMR en japonés: el modelo genera susurros femeninos directamente desde guion, sin necesidad de locutora ni de grabación, lo que abarata la producción de pistas largas por episodios.
- Audiolibros y ficción sonora en japonés: con el anclaje de voz fijo se mantiene una identidad vocal consistente a lo largo de capítulos, requisito habitual en narración serializada.
- Contenido para dormir y relajación: el modo `sleep` coloca cada línea en posiciones estéreo (frente, oreja derecha, oreja izquierda), adecuado para pistas binaurales de acompañamiento nocturno.
- Prototipado rápido de voces para videojuegos o novelas visuales: permite generar borradores de diálogo susurrado antes de contratar grabación final, con coste de cómputo bajo en una GPU T4.
- Investigación sobre prosodia del susurro: la documentación detallada de normalización y métricas de audio sirve como base reproducible para estudios comparativos de TTS susurrado.
- Pruebas de accesibilidad y contenido de nicho: generación de avisos o mensajes en tono íntimo para aplicaciones japonesas de meditación o mindfulness, siempre dentro de los límites de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye comparaciones cualitativas antes/después del ajuste con métricas de nivel RMS y duración por línea (por ejemplo, la línea 1 pasa de 3,16 s a 4,86 s y de −14,9 dBFS a −40,0 dBFS antes de normalizar), pero no hay evaluaciones estandarizadas tipo MOS, MCD ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el GGUF F16 y el delta LoRA suman un repositorio de 11,2 GB, por lo que la inferencia en F16 requiere previsiblemente más de 12 GB de VRAM, aunque el dato exacto no se publica.
- GPU recomendadas: la model card cita generación en NVIDIA T4 (16 GB) con máximo de 300 frames, lo que sugiere que una T4 es suficiente para el flujo documentado.
- GPU de consumo: no confirmado; por el tamaño del artefacto, tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX A4000) son las candidatas razonables, pero no hay validación publicada.
- Despliegue: runtime `audio.cpp` (versión 0.9.6 en los ejemplos) con herramientas CLI propias; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Drama3-Small-ASMR | TTS susurrado (LoRA sobre Drama-3) | ja | Fish Audio Community 1.0 | Hugging Face (repo del autor) | Enfoque ASMR íntimo, salida 44,1 kHz mono |
| Drama-3-Japanese-speech-cpp-gguf (base) | TTS japonés | ja | no disponible en esta ficha | Hugging Face (StudioYebisu-ship-it) | Modelo base sin el ajuste de susurro |
| Alternativas TTS japonés open source | TTS general | ja | variable | variable | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor indica que el modelo es para uso privado; no está pensado como servicio público ni como API multiusuario.
- No reproduce la cercanía de una grabación ASMR real: la salida es mono sin efectos espaciales, y la percepción del posicionamiento estéreo varía entre oyentes.
- Solo soporta japonés; no hay capacidades multilingües documentadas.
- No se documentan sesgos específicos, pero al ser un ajuste de nicho sobre un modelo base japonés, hereda los sesgos del corpus original, no descritos en la información disponible.
- Riesgo de alucinación acústica: no evaluado; no hay métricas de inteligibilidad ni de fidelidad al texto.
- La licencia Fish Audio Community License 1.0 impone restricciones que deben revisarse antes de cualquier uso comercial; el autor la etiqueta como "other".
- El repositorio es privado según la model card ("Hugging Face の非公開リポジトリ"), lo que limita la reproducibilidad externa.
- El autor reconoce verificaciones pendientes: el WAV de referencia generado desde el GGUF incluido no se ha recuperado, y no se han confirmado las cinco muestras posteriores al ajuste ni la reproducibilidad del guion completo.
- El delta LoRA no actualiza los expertos IQ3_XXS, por lo que la fidelidad del ajuste en esas rutas de cuantización es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SABAROsk/Drama3-Small-ASMR
- Modelo base: https://huggingface.co/StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf
- Muestras de audio: https://huggingface.co/SABAROsk/Drama3-Small-ASMR/resolve/main/samples/ (before_01.flac a before_05.flac, after_01.flac a after_05.flac, script_default.flac, script_voice_none.flac, voice_anchor.flac, spatial_front_mono.flac, spatial_front_sleep.flac, spatial_right_mono.flac, spatial_right_sleep.flac, spatial_left_mono.flac, spatial_left_sleep.flac)
- Licencia: https://huggingface.co/SABAROsk/Drama3-Small-ASMR/blob/main/LICENSE
- Fish Audio (proveedor de la tecnología base): no se proporciona enlace en la información disponible.
