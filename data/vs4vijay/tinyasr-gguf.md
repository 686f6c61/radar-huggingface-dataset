# vs4vijay/TinyASR-GGUF

## Resumen
TinyASR-GGUF es una colección de versiones cuantizadas en formato GGUF de los 38 paquetes de reconocimiento de voz del modelo base TelegramMessenger/TinyASR, publicada por el usuario vs4vijay. El modelo cubre 75 idiomas mediante 38 paquetes independientes, cada uno en cuantización `q4_0` con un tamaño de 39 a 55 MB, y produce transcripciones con puntuación añadida. Es una conversión no oficial, sin afiliación ni respaldo de Telegram, de los autores de TinyASR ni de audio.cpp.

El modelo emplea una arquitectura de transductor (transducer) con dos variantes de codificador: Zipformer2 (usada por 12 paquetes, incluidos inglés, español, francés, alemán, ruso, árabe, hindi y chino) y Zapformer (usada por los otros 26 paquetes, incluidos japonés, coreano, vietnamita, neerlandés y bengalí). El total de parámetros de pesos según los metadatos del Hub es de 64.706.466.

Su relevancia actual radica en que ofrece ASR multilingüe de muy baja huella (menos de 60 MB por idioma en `q4_0`) ejecutable en CPU mediante audio.cpp, si bien el requisito de usar audio.cpp (y un parche adicional para los 26 paquetes Zapformer) limita su portabilidad frente a ecosistemas como llama.cpp o whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor (transducer) con codificadores Zipformer2 (12 paquetes) y Zapformer (26 paquetes) |
| Parametros totales | 64.706.466 (metadatos del Hub, modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_0 (39-55 MB por paquete) |
| Idiomas soportados | 75 idiomas (af, am, ar, as, az, ba, be, bg, bn, bs, ckb, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
TinyASR se basa en una arquitectura de transductor que combina dos familias de codificadores según el paquete: Zipformer2 para 12 de los 38 paquetes y Zapformer para los 26 restantes. El repositorio GGUF documenta que audio.cpp soporta de forma nativa Zipformer2 (los 12 paquetes mencionados), mientras que los paquetes Zapformer requieren un parche incluido en el propio repositorio que añade soporte y modifica la segmentación y decodificación de las grabaciones.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens, composición del dataset de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se describe el mecanismo exacto de puntuación añadida que producen las transcripciones, más allá de mencionar que cada `q4_0` "transcribe recordings with punctuation".

## Capacidades
- Reconocimiento automático de voz (ASR) en 75 idiomas mediante 38 paquetes distintos.
- Transcripción con puntuación incluida en la salida.
- Soporte de dos codificadores distintos (Zipformer2 y Zapformer) según el paquete de idioma seleccionado.
- Ejecución en CPU con formato GGUF mediante la librería audio.cpp.
- Capacidad de manejar grabaciones que comienzan en mitad del habla: el parche del repositorio "helps with recordings that start in the middle of speech" (en los 12 paquetes nativos, el parche es opcional para este caso).
- Multilingüismo amplio que incluye inglés, español, francés, alemán, ruso, árabe, hindi, chino, japonés, coreano, vietnamita, neerlandés, bengalí, tamil, entre otros hasta 75 idiomas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio aparte del propio ASR.

## Casos de uso
- Transcripción de audio en aplicaciones móviles o embebidas: con paquetes de 39-55 MB en `q4_0`, el modelo puede integrarse en apps que necesitan ASR offline sin depender de la nube, siempre que se use audio.cpp como runtime.
- Subtitulado de vídeos en múltiples idiomas: dispone de 75 idiomas, lo que permite generar subtítulos para contenido internacional seleccionando el paquete correspondiente y concatenando las transcripciones con puntuación ya incluida.
- Procesamiento por lotes de grabaciones en servidores con CPU: el bajo tamaño de cada paquete y la cuantización `q4_0` facilitan ejecutar transcripción masiva en máquinas sin GPU.
- Sistemas de notas de voz y actas de reuniones: la inclusión de puntuación en la salida reduce el postprocesado necesario para generar texto legible directamente desde audio grabado.
- Aplicaciones de asistencia a la accesibilidad para personas sordas o con problemas auditivos: el modelo puede transcribir conversaciones en tiempo real en CPU con paquetes reducidos, lo que resulta adecuado para dispositivos de bajo consumo.
- Investigación comparativa en ASR multilingüe: al ofrecer 38 paquetes con dos codificadores distintos (Zipformer2 y Zapformer), permite evaluar y comparar el comportamiento de ambas arquitecturas en condiciones controladas dentro de un mismo formato GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card incluye muestras de audio comparadas con transcripciones de referencia, pero el propio autor indica explícitamente que son "hand-picked samples, not a benchmark" y remite a una sección de "test results" no incluida en la información disponible. En las muestras mostradas se observan errores de transcripción: en español, "fotosíntesis" se transcribe como "fostosíntesis"; en coreano, "그늘" (sombra) aparece como "그날"; en bengalí, la transcripción difiere de la referencia en varios términos.

## Requisitos de hardware
- Tamaño por paquete en `q4_0`: 39 a 55 MB, según el idioma.
- El repositorio completo ocupa 2,5 GB (los 38 paquetes).
- Ejecución en CPU documentada: la model card indica que los resultados de salida se obtuvieron "with default settings on the CPU".
- VRAM estimada: no disponible de forma explícita; por el tamaño de los paquetes, el consumo en memoria sería muy reducido si se ejecuta en GPU, pero no se documenta.
- Compatibilidad GPU y GPUs recomendadas: no disponible.
- Despliegue: requiere la librería audio.cpp (https://github.com/0xShug0/audio.cpp). No es compatible con llama.cpp ni con whisper.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Runtime | Tamaño |
|---|---|---|---|---|---|
| TinyASR-GGUF (este) | 64.706.466 (base) | 75 | apache-2.0 | audio.cpp (parche necesario para 26 paquetes) | 39-55 MB por paquete en q4_0 |
| TelegramMessenger/TinyASR (base) | 64.706.466 | 75 | no disponible en la información | no disponible | no disponible |
| Whisper (OpenAI) | no disponible | 99 | no disponible | whisper.cpp / transformers | no disponible |
| Alternatives adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los datos de Whisper se incluyen solo como referencia de categoría; no están presentes en la información proporcionada y no deben considerarse confirmados. No hay más modelos comparables documentados en la búsqueda.

## Limitaciones y advertencias
- Conversión no oficial: "This is an unofficial conversion. It is not affiliated with or endorsed by Telegram, the TinyASR authors or audio.cpp".
- Dependencia estricta de audio.cpp: estos archivos no funcionan en llama.cpp ni en whisper.cpp.
- Los 26 paquetes con codificador Zapformer (japonés, coreano, vietnamita, neerlandés, bengalí, entre otros) requieren un parche específico incluido en el repositorio; sin el parche no funcionan correctamente.
- Los 12 paquetes con Zipformer2 funcionan en audio.cpp sin parche, pero el parche mejora el manejo de grabaciones que empiezan a mitad del habla.
- Output con errores demostrados en las muestras: "fostosíntesis" por "fotosíntesis" en español, "그날" por "그늘" en coreano, y divergencias en bengalí y tamil.
- Las muestras incluidas son seleccionadas a mano y no constituyen un benchmark; no hay tasas de error medidas disponibles en la información proporcionada.
- La licencia es apache-2.0 según los metadatos, pero la licencia del modelo base TelegramMessenger/TinyASR no se detalla en la información proporcionada; conviene verificarla antes de uso comercial.
- Limitaciones de contexto, sesgos conocidos y comportamiento en dominio específico: no disponible en la información.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/vs4vijay/TinyASR-GGUF
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Librería audio.cpp: https://github.com/0xShug0/audio.cpp
- Muestras de audio del repositorio: https://huggingface.co/vs4vijay/TinyASR-GGUF/resolve/main/samples/english.wav (y equivalentes para hindi, spanish, arabic, korean, japanese, vietnamese, bengali y tamil con el mismo patrón de ruta)
