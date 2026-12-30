# TilLabs/pocket-tts-kz

## Resumen

Pocket TTS KZ es un modelo de síntesis de voz (text-to-speech) en kazajo desarrollado por TilLabs, obtenido por ajuste fino del modelo base `kyutai/pocket-tts` (Kyutai Labs). Su objetivo es generar habla kazaja expresiva, con dos voces y seis emociones controlables mediante etiquetas en el texto, ejecutándose en CPU por encima de tiempo real. La versión recomendada en int8 ocupa 179 MB y alcanza 4,26× tiempo real en 4 núcleos de una CPU de servidor de 2014, con una latencia hasta el primer audio de unos 70 ms.

La propuesta resulta relevante porque cubre un idioma de bajos recursos (kazajo) con una receta abierta: el repositorio incluye la base de ajuste fino, configuraciones, scripts de evaluación y variantes de 6 y 24 capas. El modelo declara un 2,57 % de WER y un 0,41 % de CER en 700 frases no vistas, medidos con ASR GigaAM en int8 sobre CPU, frente al 2,80 % obtenido por grabaciones humanas evaluadas con el mismo protocolo. Todo ello bajo licencia CC-BY-4.0.

El proyecto está orientado a despliegues ligeros: síntesis de audiolibros, avisos automáticos, accesibilidad o interfaces de voz en dispositivos sin GPU. La arquitectura se apoya en el códec de audio Mimi (20 M de parámetros adicionales) y en variantes destiladas de 6 capas (89 M de parámetros) frente a las de 24 capas (316 M).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo TTS de tipo neural-generativo con códec de audio Mimi (no se detalla la arquitectura interna en la información disponible) |
| Parámetros totales | 89 M (versión de 6 capas); 316 M (versiones de 24 capas) + 20 M del códec Mimi |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (recomendada para CPU) y fp32 |
| Idiomas soportados | Kazajo (kk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`model_int8.safetensors`, `model.safetensors`; directorios `emotional_24l/` y `base_24l/`) |
| Frecuencia de salida | 24 kHz, mono |
| Voces y emociones | 2 voces (`female`, `male`); 6 emociones (`neutral`, `happy`, `sad`, `angry`, `fear`, `surprise`); base 24l con 5 hablantes sin emociones |
| Librería | pocket-tts |
| Tamaño del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del modelo base `kyutai/pocket-tts` de Kyutai Labs sobre kazajo. Según la model card, existe una versión de 6 capas con 89 M de parámetros (destilada) y versiones de 24 capas con 316 M de parámetros (no destiladas, empleadas como docente de destilación). A ambas se suma un códec de audio Mimi de 20 M de parámetros. La versión int8 incluye las dos voces y omite el codificador del códec, que solo es necesario para codificar nuevas voces.

El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF/DPO. La model card menciona destilación como técnica de compresión y una receta abierta que incluye base de ajuste fino, configuraciones y scripts de evaluación. Las emociones se controlan mediante etiquetas entre corchetes en el texto de entrada (`[happy]`, `[sad]`, etc.), activas hasta la siguiente etiqueta; el texto sin etiquetar se sintetiza en tono neutro.

## Capacidades

- Síntesis de voz en kazajo con salida a 24 kHz mono.
- Control de emoción mediante etiquetas en el texto: neutral, happy, sad, angry, fear y surprise, con cambio de emoción dentro de una misma frase.
- Dos voces predefinidas (`female`, `male`); la base 24l admite 5 hablantes sin emociones.
- Generación en streaming: la API `stream()` devuelve audio a medida que se produce.
- Ejecución en CPU con cuantización int8, con 4,26× tiempo real y unos 70 ms hasta el primer audio.
- Inferencia en fp32 para mayor precisión, y variantes de 24 capas para GPU.
- Receta abierta para ajuste fino en datos propios (directorio `base_24l` y documentación `FINETUNE.md`).
- No se declaran capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y lectura de prensa en kazajo: el modelo sintetiza texto largo en CPU a más de 4× tiempo real, con cambios de emoción entre párrafos para narrativa.
- Avisos y locuciones automatizadas: integración en scripts de sistema mediante la API de Python, con streaming para emitir el primer audio en unos 70 ms.
- Interfaces de voz en dispositivos sin GPU: el modelo int8 de 179 MB cabe en entornos embebidos o servidores modestos, lo que permite soporte TTS localizado sin dependencias de la nube.
- Accesibilidad y lectura de pantalla: conversión de contenido kazajo a audio de 24 kHz con dos voces seleccionables según la preferencia del usuario.
- Prototipado de asistentes conversacionales: la API de streaming y el cambio de emoción permiten respuestas habladas más naturales en demostraciones de atención al cliente.
- Investigación en TTS de bajos recursos: la receta abierta (base de ajuste fino, configuraciones y scripts de evaluación) sirve como punto de partida para adaptar el modelo a otros idiomas.
- Generación de contenido educativo o publicitario con emoción controlada: por ejemplo, lecciones con énfasis en sorpresa o entusiasmo, o anuncios con tono neutro y luego alegre.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 700 frases kazajas no vistas por 2 voces, medidos con ASR GigaAM en int8 sobre CPU:

| Métrica | Valor |
|---|---|
| WER (%) | 2,57 |
| CER (%) | 0,41 |

La model card indica además que las grabaciones humanas, evaluadas con el mismo protocolo, obtienen un 2,80 % de WER. La puntuación propia del autor (ponderación igual de precisión de palabras, calidad de sonido automática y velocidad en CPU) ordena: Pocket TTS KZ int8 (89), Kokoro Kazakh (81), Pocket TTS KZ fp32 (78), Tynda con guidance (62) y Tynda (53). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para la versión int8, que corre en CPU; para las variantes de 24 capas (1,34 GB cada una) no se especifica VRAM mínima, aunque se destinan a GPU.
- GPU recomendadas: no disponibles en la información proporcionada; la documentación orienta las variantes de 24 capas a GPU sin indicar modelos concretos.
- CPU: la versión int8 está pensada para CPU, con 4,26× tiempo real en 4 núcleos de una CPU de servidor de 2014 y unos 70 ms hasta el primer audio.
- Opciones de despliegue: librería `pocket-tts` instalada desde el repositorio de GitHub de Kyutai Labs; el modelo se descarga con `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,26× tiempo real (int8, 4 núcleos); latencia hasta el primer audio de unos 70 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS KZ (int8) | 89 M (6 capas) + 20 M Mimi | No disponible | WER 2,57 %; 4,26× tiempo real en CPU; puntuación propia 89 | CC-BY-4.0 | Hugging Face, TilLabs/pocket-tts-kz |
| Pocket TTS KZ (fp32) | 89 M (6 capas) + 20 M Mimi | No disponible | Puntuación propia 78 | CC-BY-4.0 | Mismo repositorio |
| Kokoro Kazakh | No disponible | No disponible | Puntuación propia 81 | No disponible | No disponible en la información |
| Tynda (con guidance / sin) | No disponible | No disponible | Puntuación propia 62 / 53 | No disponible | No disponible en la información |

La comparativa se limita a las puntuaciones propias del autor recogidas en la model card; no hay datos de parámetros, contexto ni licencia de Kokoro Kazakh ni de Tynda en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta kazajo (kk); no se declaran otros idiomas.
- Los números de WER y CER son declarados por el autor y figuran como no verificados; además, se miden con un ASR (GigaAM) y no con evaluación humana.
- La puntuación comparativa (89 frente a 81, 78, 62 y 53) es propia del autor y depende de la ponderación elegida; la model card advierte de que otros pesos cambian el orden.
- Las etiquetas de emoción persisten hasta la siguiente etiqueta, lo que exige un formateo cuidadoso del texto de entrada.
- Es necesario escribir números como palabras y nombres extranjeros en cirílico para una pronunciación correcta.
- La versión int8 omite el codificador del códec Mimi, por lo que no permite codificar nuevas voces; para ello hay que usar las variantes de 24 capas o el modelo base.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar las condiciones de atribución antes de producción.
- No se documentan sesgos conocidos, límites de longitud de contexto ni riesgos de alucinación específicos en la información disponible.
- El repositorio es reciente (creado el 25 de diciembre de 2026) y tiene un uso muy reducido (2 descargas, 1 like), por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TilLabs/pocket-tts-kz
- Pesos int8: https://huggingface.co/TilLabs/pocket-tts-kz/resolve/main/model_int8.safetensors?download=true
- Pesos fp32: https://huggingface.co/TilLabs/pocket-tts-kz/resolve/main/model.safetensors?download=true
- Directorio `emotional_24l/`: https://huggingface.co/TilLabs/pocket-tts-kz/tree/main/emotional_24l
- Directorio `base_24l/`: https://huggingface.co/TilLabs/pocket-tts-kz/tree/main/base_24l
- Repositorio de la librería pocket-tts (Kyutai Labs): https://github.com/kyutai-labs/pocket-tts
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Referencia arXiv citada en las etiquetas: arxiv:2404.01033
