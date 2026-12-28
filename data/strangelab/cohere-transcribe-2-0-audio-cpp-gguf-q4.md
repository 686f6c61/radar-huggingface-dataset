# strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4

## Resumen

Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4 es una cuantización Q4_K del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario strangelab con el formato GGUF y preparada para ejecutarse en el motor audio.cpp. El modelo base, desarrollado por Cohere Labs, está pensado para transcripción de voz multilingüe en 14 idiomas y esta versión cuantizada reduce su tamaño a aproximadamente 1,2 GB, lo que facilita la inferencia local en equipos consumer y en hardware Apple Silicon.

El principal atractivo de esta variante es la relación entre calidad y eficiencia: en la submuestra de evaluación de 108 clips (MLS y VoxPopuli, en francés, inglés, alemán y español) declara un WER del 6,85 % frente al 6,95 % del modelo de 2B en Q8_0, con un tiempo mediano de 1,15 s por clip en un Apple M4 con Metal. Además, incluye utilidades específicas para integración en Home Assistant, transcripción de reuniones, alineación forzada con marcas de tiempo a nivel de palabra y manejo de idiomas como el vietnamita o el japonés.

Su relevancia actual radica en que permite desplegar un ASR multilingüe de calidad competitiva en local, sin depender de servicios en la nube, con licencia Apache 2.0 y con un consumo de memoria y almacenamiento muy contenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de transcripción de audio de CohereLabs; la model card no detalla la arquitectura interna) |
| Parámetros totales | 2B en el modelo base (estimado según la comparación con "2B Q8_0" en los benchmarks); parámetros exactos de esta cuantización no disponibles |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K (este repositorio); el autor compara con Q8_0 del modelo de 2B y con una variante Nano Q8 |
| Idiomas soportados | 14: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con audio.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base CohereLabs/cohere-transcribe-2.0. Se sabe que es un modelo de reconocimiento automático del habla de aproximadamente 2B parámetros, con soporte para 14 idiomas y funcionalidades de transcripción y alineación forzada con timestamps a nivel de palabra. La model card de esta cuantización se centra en las mediciones de calidad y latencia tras la cuantización, no en los detalles de entrenamiento (datos, número de tokens, fases de ajuste por refuerzo, etc.), por lo que esos datos deben consultarse en la ficha del modelo base.

Esta variante se obtiene aplicando cuantización Q4_K sobre el modelo de 2B Q8_0, reduciendo el tamaño del archivo un 47,4 % (de aproximadamente 2,37 GB a 1.245.481.824 bytes). El autor reporta que la degradación es mínima: 102 de 108 clips coinciden en palabras normalizadas con el modelo Q8_0, con solo 1 clip con más ediciones y 3 con menos. También documenta un modo de reintento con cinco haces (beams) y fragmentos de 15 segundos que mejora la transcripción de audio japonés con repeticiones, una técnica práctica para mitigar bucles en ASR.

## Capacidades

- Transcripción automática de voz multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Alineación forzada con texto aportado y marcas de tiempo a nivel de palabra (evaluada en 67 clips de reuniones en inglés, con 735 de 1.072 fronteras dentro de 50 ms y 47 con error superior a 200 ms o ausentes).
- Transcripción de reuniones con mezcla mono de dos micrófonos (probada en 24 clips de 24 segundos, con 1.433 palabras coincidentes de 1.753 de referencia en Q4_K frente a 1.434 en Q8_0).
- Modos de inferencia ajustables: número de haces y tamaño de fragmento (documentado el modo "cinco haces y fragmentos de 15 segundos" para audio con repeticiones).
- Integración con el ecosistema audio.cpp y orientación declarada a Home Assistant y Apple Silicon.
- Ejecución en CPU y GPU (Metal en Apple Silicon), con soporte de CLI.
- Capacidades en japonés en revisión: el autor documenta y advierte sobre repeticiones excesivas con la configuración por defecto y propone el modo de reintento como mitigación.

## Casos de uso

- Transcripción local de reuniones: el modelo acepta mezclas mono de dos micrófonos y proporciona marcas de tiempo por palabra, lo que permite generar actas con atribución temporal sin enviar audio a la nube. Los datos de HCRC Map Task muestran 1.433 palabras coincidentes de 1.753 sobre 24 clips de 24 s.
- Subtitulado y sincronización: la alineación forzada con texto aportado y timestamps dentro de 50 ms en el 68,5 % de las fronteras (735 de 1.072) permite generar subtítulos sincronizados a partir de transcripciones existentes.
- Asistentes de voz domésticos (Home Assistant): la etiqueta explícita "home-assistant" y el tamaño de 1,2 GB permiten ejecutar el modelo en hardware local (Raspberry Pi 5, mini-PC o Mac) para comandos de voz, con latencia mediana de 1,15 s por clip en M4 Metal.
- Aplicaciones en Apple Silicon: al estar preparado para audio.cpp con Metal, encaja en portátiles Mac para transcripción offline de entrevistas, notas de voz y podcasts con privacidad de datos.
- Transcripción de grabaciones en vietnamita o japonés: el autor evalúa FLEURS vietnamita (WER de 3,25 % en una muestra de 1.444 palabras y 2,88 % en otra de 1.424) y propone un flujo de reintento para japonés cuando aparecen repeticiones.
- Pipelines de análisis de audio masivo en servidor: el bajo uso de memoria y el soporte de CPU permiten procesar grandes volúmenes de audio en lotes sin GPUs dedicadas, reduciendo el coste operativo frente a APIs externas.
- Integración en aplicaciones móviles o embebidas: el tamaño Q4 de ~1,2 GB y la licencia Apache 2.0 facilitan su empaquetado en productos con restricciones de espacio y de licencia comercial.

## Benchmarks y rendimiento

| Conjunto de evaluación | Modelo | Métrica | Resultado |
|---|---|---|---|
| MLS + VoxPopuli (108 clips, 3.008 palabras de referencia; FR, EN, DE, ES; audio.cpp 0.9.8, M4 Metal) | Q4_K (este) | WER (%) | 6,85 |
| MLS + VoxPopuli (misma muestra) | 2B Q8_0 | WER (%) | 6,95 |
| MLS + VoxPopuli (misma muestra) | Q4_K (este) | Tiempo mediano por clip (s) | 1,15 |
| MLS + VoxPopuli (misma muestra) | 2B Q8_0 | Tiempo mediano por clip (s) | 1,163 |
| MLS + VoxPopuli (misma muestra) | Q4_K vs Q8_0 | Clips con palabras normalizadas idénticas | 102 de 108 |
| FLEURS vi_vn, test, muestra 1 (1.444 palabras) | Q4_K (este) | WER (%) | 3,25 |
| FLEURS vi_vn, test, muestra 2 (1.424 palabras) | Q4_K (este) | WER (%) | 2,88 |
| HCRC Map Task, mezcla mono de dos micrófonos (24 clips de 24 s, 1.753 palabras) | Q4_K (este) | Palabras coincidentes | 1.433 |
| HCRC Map Task (misma muestra) | 2B Q8_0 | Palabras coincidentes | 1.434 |
| HCRC Map Task (misma muestra) | Nano Q8 | Palabras coincidentes | 1.406 |
| Reuniones en inglés (67 clips, 536 palabras, 1.072 fronteras) | Q4_K (este) | Fronteras dentro de 50 ms | 735 de 1.072 |
| Reuniones en inglés (misma muestra) | Q4_K (este) | Fronteras con error > 200 ms o ausentes | 47 de 1.072 |
| Juego japonés (119 s) | Q4_K por defecto | Ocurrencias de dos expresiones | 449 |
| Juego japonés (119 s) | Q4_K con reintento (5 haces, fragmentos de 15 s) | Ocurrencias de dos expresiones | 25 |
| Juego japonés (709 s) | Q4_K por defecto | Racha más larga de "ハ" | 511 |
| Juego japonés (709 s) | Q4_K con reintento | Racha más larga de "ハ" | 0 |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo GGUF Q4_K ocupa 1.245.481.824 bytes (~1,2 GB), por lo que la inferencia cabe en torno a 1,5-2 GB de memoria operativa, dependiendo del tamaño de los fragmentos de audio y del modo de decodificación (con cinco haces el consumo aumenta ligeramente).
- GPU recomendadas: Apple M4 (el autor reporta tiempos medianos de 1,15 s por clip en M4 Metal); para GPUs NVIDIA/AMD no se publican mediciones, aunque el modelo usa audio.cpp y debería funcionar con backend compatible.
- Cabe en GPU consumer: sí, por tamaño cabe en cualquier GPU con 4 GB o más de VRAM, así como en CPUs modernas (el autor ejecuta la alineación forzada en CPU nativa sobre Apple M4).
- Opciones de despliegue: audio.cpp (0.9.8 probado por el autor), con CLI de línea de comandos; integración específica en Home Assistant. No se documenta soporte oficial en vLLM, llama.cpp ni Ollama, dado que el formato y el runtime están orientados a audio.cpp.
- Latencia y throughput estimados: latencia mediana de 1,15 s por clip en M4 Metal con el conjunto de prueba (clips de MLS/VoxPopuli, duración exacta no especificada); no se ofrece throughput en tiempo real (xRT) ni mediciones en otras plataformas.

## Comparativa con modelos similares

| Aspecto | Cohere-Transcribe-2.0 Q4_K (audio.cpp) | Cohere-Transcribe-2.0 2B Q8_0 | Variante Nano Q8 |
|---|---|---|---|
| Tamaño de pesos | 1,2 GB | No disponible en esta ficha (el autor indica que el Q4 supone un 47,4 % menos) | No disponible |
| WER MLS+VoxPopuli (108 clips) | 6,85 % | 6,95 % | No disponible |
| Palabras coincidentes Map Task (de 1.753) | 1.433 | 1.434 | 1.406 |
| Tiempo mediano por clip | 1,15 s | 1,163 s | No disponible |
| Licencia | Apache 2.0 | Licencia del modelo base (se recomienda consultar su ficha) | No disponible |

No se dispone en la información proporcionada de comparaciones con otros modelos ASR de la misma categoría (p. ej., Whisper, Parakeet u otros), por lo que no se incluyen.

## Limitaciones y advertencias

- Riesgo de repeticiones en japonés: con la configuración por defecto, la transcripción de audio japonés con repeticiones genuinas puede producir bucles (511 repeticiones consecutivas de un carácter en una grabación de 709 s); el autor documenta un modo de reintento con cinco haces y fragmentos de 15 s que lo corrige.
- Evaluación limitada: los resultados de WER provienen de submuestras pequeñas (108 clips para MLS/VoxPopuli; dos muestras de 50 clips en FLEURS vietnamita) y no están verificados (métricas con "verified: false"); no cubren todos los idiomas soportados.
- Solapamiento desconocido con el entrenamiento: el autor indica explícitamente "Training overlap unknown" en varias evaluaciones, por lo que los números pueden ser optimistas.
- Rendimiento en audio superpuesto: en el conjunto de mezcla de dos micrófonos, solo 33 de 86 palabras cortas solapadas coinciden, una limitación relevante para reuniones con hablantes que se pisan.
- Dependencia de audio.cpp: no se documenta compatibilidad con otros runtimes estándar (llama.cpp, vLLM, TGI), lo que restringe las opciones de despliegue.
- Alucinaciones y errores en segmentos ambiguos: como todo ASR, puede generar texto plausible no presente en el audio; las palabras extra no coincidentes fueron 219 en el conjunto Map Task.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base CohereLabs/cohere-transcribe-2.0 antes de producto.
- No se publica documentación sobre sesgos por idioma, acento o género, ni sobre robustez ante ruido, por lo que debe validarse en el dominio de uso real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Sección de reintento en japonés: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#retry-japanese-speech-when-the-transcript-repeats
- Sección de marcas de tiempo en inglés: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#word-timestamps-for-an-english-transcript
- Sección de transcripción de reuniones: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4#local-meeting-transcription-with-two-microphones
