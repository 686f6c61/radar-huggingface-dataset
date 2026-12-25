# raj7676/ivy-dictation

## Resumen

Ivy Dictation es un modelo de reconocimiento automático del habla (ASR) orientado a dictado en tiempo real, publicado por el desarrollador raj7676 (Glow.co) y afinado a partir de Qwen/Qwen3-ASR-1.7B de Alibaba Cloud. Su rasgo diferencial es que aplica autocorrecciones del hablante en una sola pasada: si el usuario dice "el martes, perdón, el jueves", el modelo transcribe directamente "el jueves", elimina muletillas y tartamudeos y añade puntuación y mayúsculas.

El modelo tiene 1.720.574.976 parámetros y se distribuye en formato GGUF para llama.cpp en dos ficheros: el modelo de lenguaje cuantizado en Q8_0 (1,83 GB) y el codificador de audio con su proyector en F16 (0,64 GB). Está entrenado únicamente en inglés y forma parte de la aplicación de dictado offline Ivy para Windows y Android, que lo descarga en el primer arranque y funciona después sin conexión.

Su relevancia actual radica en que demuestra que un ASR de 1,7B puede resolver la limpieza y corrección del dictado sin un segundo modelo de reescritura, con latencias de 0,22 a 0,34 segundos en GPU para clips de 5 a 30 segundos, lo que lo hace viable en portátiles con GPU de gama media y en teléfonos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de audio a texto basado en Qwen3-ASR-1.7B (codificador de audio + proyector + modelo de lenguaje tipo transformer), ejecutado mediante la API multimodal (mtmd) de llama.cpp |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje (ivy-Q8_0.gguf); F16 para el codificador de audio y proyector (mmproj-ivy-f16.gguf) |
| Idiomas soportados | Ingles (unico idioma de entrenamiento) |
| Licencia | Apache 2.0 con Commons Clause (fine-tune); Apache 2.0 estandar para el modelo base Qwen3-ASR-1.7B |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Ivy Dictation hereda la arquitectura multimodal de Qwen3-ASR-1.7B: un codificador de audio que procesa audio mono a 16 kHz y un proyector que lo conecta con un modelo de lenguaje de 1,7B parámetros. El audio se inyecta en llama.cpp mediante la API mtmd con un prompt de sistema específico ("Write what the speaker means, ready to paste: apply their own corrections, keep every other word") y el modelo genera directamente el texto limpio hasta la etiqueta de fin de turno.

El ajuste se realizó con LoRA sobre muchas horas de voz real (salas ruidosas, micrófonos económicos, múltiples acentos) con transcripciones escritas por humanos, más miles de párrafos de dictado guionizados con autocorrecciones leídas por muchas voces sobre ruido de fondo real. Todos los objetivos de entrenamiento fueron escritos por humanos, sin transcripciones generadas por IA. El LoRA se fusionó en los pesos y el resultado se convirtió a GGUF.

## Capacidades

- Transcripción de voz a texto en inglés con audio mono a 16 kHz.
- Aplicación de autocorrecciones del hablante en una sola pasada ("Tuesday, sorry, I mean Thursday" produce "Thursday").
- Eliminación de muletillas, tartamudeos y repeticiones.
- Puntuación automática, mayúsculas y formato listo para pegar.
- Dictado con detección de intención del usuario sin un segundo modelo de reescritura.
- Funcionamiento completamente offline una vez descargados los ficheros.
- Compatibilidad con la API multimodal (mtmd) de llama.cpp y con el ecosistema GGUF.
- Capacidad conversacional con etiquetas de chat estilo Qwen (`<|im_start|>`, `<|im_end|>`).
- No incluye tool calling, function calling, visión ni capacidades de agente multi-paso.
- La opción Grammar/Formal de la aplicación Ivy usa un modelo independiente (og-tone-qwen3.5-4b) que no forma parte de este fine-tune.

## Casos de uso

- Dictado en escritorio: el modelo es el componente central de la aplicación Ivy para Windows; el usuario mantiene pulsada una tecla, habla y al soltarla el texto limpio aparece en el cursor, con latencias de 0,22 a 0,34 segundos en GPU para clips de 5 a 30 segundos.
- Dictado móvil offline: en Android se descargan los tres ficheros en el primer arranque y después la transcripción funciona sin conexión, útil en entornos sin cobertura o con requisitos de privacidad.
- Redacción de correos y mensajes: gracias a la puntuación automática y a la eliminación de muletillas, el texto generado puede enviarse directamente sin revisión extensa.
- Notas de reuniones y actas rápidas: la capacidad de aplicar correcciones en una sola pasada permite transcribir aclaraciones habladas ("la reunión es a las 3, no, a las 4") sin edición posterior.
- Accesibilidad: personas con movilidad reducida o dificultades para teclear pueden introducir texto en cualquier aplicación de escritorio mediante dictado continuo.
- Integración en pipelines propios con llama.cpp: al distribuirse en GGUF y exponer un prompt de sistema documentado, puede integrarse en herramientas CLI o servicios locales de transcripción sin dependencia de APIs en la nube.
- Prototipado de asistentes de voz locales: su tamaño de 1,7B y su cuantización Q8_0 permiten ejecutarlo en portátiles y equipos de sobremesa con GPU modesta para experimentar con flujos de voz a texto sin enviar audio a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí publica mediciones de velocidad en la aplicación Ivy (llama.cpp, mediana de ejecuciones) en una RTX 4060 Laptop GPU y un Intel Core i7:

| Duracion del clip | GPU (Vulkan) | Solo CPU |
|---|---|---|
| 5 s | 0,22 s | 1,95 s |
| 15 s | 0,33 s | 3,20 s |
| 30 s | 0,34 s | 4,88 s |

## Requisitos de hardware

- VRAM estimada: los dos ficheros GGUF suman aproximadamente 2,47 GB (1,83 GB del modelo Q8_0 + 0,64 GB del codificador de audio F16), más la sobrecarga de contexto y buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM utilizable mediante Vulkan; el autor ha medido el rendimiento en una RTX 4060 Laptop GPU. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas integradas o dedicadas con 4 GB o más de VRAM, y también en modo solo CPU (el autor reporta 1,95 s para un clip de 5 s en un Intel Core i7).
- Opciones de despliegue: llama.cpp con la API multimodal (mtmd) y la aplicación Ivy (Windows y Android); no se mencionan vLLM, Ollama ni TGI como opciones soportadas.
- Latencia y throughput estimados: según la tabla del autor, 0,22 s (5 s de audio), 0,33 s (15 s) y 0,34 s (30 s) en GPU Vulkan; en CPU, 1,95 s, 3,20 s y 4,88 s respectivamente.
- En Android se requieren además los tres ficheros de la carpeta `android/` (modelo de voz de 0,6B, codificador de audio y modelo de pulido de texto de 0,5B, unos 1,5 GB en total) que descarga la aplicación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Ivy Dictation (este modelo) | 1,72B | No disponible | Ingles | Apache 2.0 + Commons Clause | GGUF (llama.cpp) | No disponible en benchmarks; 0,22-0,34 s en GPU para clips de 5-30 s |
| Qwen3-ASR-1.7B (modelo base) | 1,7B | No disponible | Multilingue (segun su model card) | Apache 2.0 | Safetensors y otras conversiones | No disponible en la informacion proporcionada |
| og-tone-qwen3.5-4b (modelo opcional de reescritura de Ivy) | 4B (según la model card) | No disponible | Ingles | Apache 2.0 | GGUF Q4_K_M (2,74 GB) | No disponible; tarea distinta (reescritura de estilo) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Ivy Dictation con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; cualquier audio en otro idioma no está cubierto por el entrenamiento.
- La licencia Apache 2.0 con Commons Clause prohíbe vender un producto o servicio cuyo valor provenga principalmente de este modelo; el uso comercial directo como componente principal está restringido.
- El modelo base Qwen3-ASR-1.7B mantiene su licencia Apache 2.0 original, pero el fine-tune añade la Commons Clause.
- Los nombres y logotipos "Ivy" e "Ivy Dictation" pertenecen a Glow.co y no se conceden con la licencia; una copia modificada debe usar su propio nombre e icono.
- No se han publicado benchmarks de precisión (WER, MMLU u otros), por lo que la calidad de transcripción no está cuantificada de forma independiente.
- La longitud de contexto no está documentada; clips muy largos o conversaciones extensas pueden requerir segmentación externa.
- El funcionamiento está pensado para el prompt de sistema específico documentado; usarlo con otros prompts puede degradar el comportamiento de autocorrección.
- Riesgo de alucinación en segmentos de audio muy ruidosos o con voz superpuesta, habitual en modelos ASR sin métricas públicas de robustez.
- La opción Grammar/Formal depende de un modelo adicional de terceros (og-tone-qwen3.5-4b) con su propia licencia Apache 2.0 y aviso de atribución.
- El modelo se distribuye en cuantización Q8_0 y F16; las versiones más comprimidas (Q4, Q5) no están publicadas por el autor, lo que limita el ahorro de VRAM sin reconversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/raj7676/ivy-dictation
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Web de la aplicación Ivy: https://raj-7676.github.io/ivy-dictation/
- Repositorio en GitHub: https://github.com/raj-7676/ivy-dictation
- Releases de GitHub: https://github.com/raj-7676/ivy-dictation/releases/latest
- APK de Android: https://github.com/raj-7676/ivy-dictation/releases/download/android-v1.0.5-64bit/Ivy-Dictation-1.0.5.apk
- Microsoft Store: https://apps.microsoft.com/detail/9P420N80LXQJ
- Carpeta android del repositorio: https://huggingface.co/raj7676/ivy-dictation/tree/main/android
- Modelo de reescritura og-tone-qwen3.5-4b: https://huggingface.co/zazzn/og-tone-qwen3.5-4b
- Proyecto OGrammar: https://github.com/zazzn/ogrammar
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia (LICENSE): https://huggingface.co/raj7676/ivy-dictation/blob/main/LICENSE
- Licencia Apache 2.0 del base (Apache-2.0.txt): https://huggingface.co/raj7676/ivy-dictation/blob/main/Apache-2.0.txt
- Aviso del modelo de reescritura (ivy-rewrite-NOTICE.txt): https://huggingface.co/raj7676/ivy-dictation/blob/main/ivy-rewrite-NOTICE.txt
- Marca registrada (TRADEMARK.md): https://github.com/raj-7676/ivy-dictation/blob/main/TRADEMARK.md
