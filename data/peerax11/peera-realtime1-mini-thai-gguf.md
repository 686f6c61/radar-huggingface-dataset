# peerax11/peera-realtime1-mini-thai-gguf

## Resumen

Peera Realtime1-Mini Thai es una cuantización en GGUF del modelo multimodal de audio `fishaudio/realtime1-mini-thinker`, publicada por el usuario `peerax11`. El modelo es de tipo audio-nativo: recibe audio crudo (fichero o micrófono) mediante un codificador de audio y responde en texto, comprendiendo tanto el contenido lingüístico como rasgos paralingüísticos (hablante, emoción, risa). Está orientado a conversación en tiempo real en tailandés e inglés.

La versión cuantizada reduce el peso original de 67,4 GB a 11,85 GB (un 82,4 % menos), lo que permite ejecutarla en GPU de consumo con 12-16 GB de VRAM mediante `llama.cpp`. Se distribuye como un GGUF principal de 11,19 GiB más un proyector de audio (`mmproj`) de 671 MB.

Su relevancia radica en que habilita inferencia local de un modelo de comprensión de audio de gran tamaño (33,76 mil millones de parámetros en los metadatos del Hub) con latencias declaradas de 0,6-1,3 segundos y velocidades de 123-126 tokens/s en una RTX de 16 GB, algo poco habitual en modelos audio-texto de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el model card menciona el tipo `qwen35moe` en el runtime; no se detalla la arquitectura del modelo base) |
| Parametros totales | 33.759.621.760 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita (el ejemplo de `llama-server` usa `-c 4096`) |
| Tipos de cuantizacion | GGUF (cuantización única de 11,19 GiB; no se especifica el tipo exacto, p. ej. Q4_K_M) |
| Idiomas soportados | Tailandés (`th`), inglés (`en`) |
| Licencia | `fish-audio-community-license-1.1` (etiquetada como `other`) |
| Formato de pesos | GGUF (`peera_realtime1_mini_thai_12gb.gguf` + `mmproj-peera_realtime1_mini_thai_12gb.gguf`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `fishaudio/realtime1-mini-thinker`. El model card describe el sistema como "Audio-Native Omni AI": un codificador de audio (proyector `mmproj`) que ingiere audio crudo y lo proyecta al modelo de lenguaje, que a continuación razona y genera texto. La etiqueta de runtime `qwen35moe` en `llama.cpp` sugiere una arquitectura de mezcla de expertos (MoE) de la familia Qwen, pero el model card no lo confirma explícitamente.

Tampoco se detallan los datos de entrenamiento: número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que el modelo soporta un modo de razonamiento con etiquetas think, controlable mediante `--reasoning-budget` en `llama.cpp` (valor 0 para modo rápido en tiempo real). La cuantización fue realizada por el autor de la ficha (`peerax11`) a partir del modelo oficial de Fish Audio, sin que se documente el procedimiento de cuantización empleado.

## Capacidades

- Comprensión de audio nativa: ingiere ficheros de audio o audio de micrófono y responde en texto, sin transcripción intermedia obligatoria.
- Reconocimiento y comprensión de habla en tailandés e inglés, incluido cambio de idioma dentro de una misma grabación.
- Diarización de hablantes: el model card afirma que separa voces de múltiples hablantes en una conversación.
- Comprensión paralingüística: detección de emoción, tono y risa según los ejemplos del model card.
- Resumen y extracción de información de audio (transcripción, resumen en una frase, extracción de datos como frecuencias o nombres de tecnología).
- Razonamiento y respuesta en tailandés con lógica multi-paso (según el ejemplo de preguntas y respuestas).
- Modo de razonamiento profundo (etiquetas think) y modo rápido con presupuesto de razonamiento cero.
- API compatible con OpenAI en `llama-server`, incluyendo entrada `input_audio` en base64.
- No se documenta soporte de tool calling, function calling, visión ni audio de salida (TTS).

## Casos de uso

- Transcripción y resumen de reuniones en tailandés: el modelo puede recibir una grabación de audio y devolver transcripción más resumen, separando hablantes y capturando el tono de la conversación, gracias a su comprensión audio-nativa y a la diarización declarada.
- Atención al cliente por voz en local: con el modo rápido (`--reasoning-budget 0`) y latencias declaradas de 0,6-1,3 s, es viable integrarlo en un flujo de micrófono a texto para respuestas inmediatas sin salir del entorno local.
- Análisis de llamadas para control de calidad: extracción de emoción, risa y cambios de hablante en grabaciones para detectar incidencias en atención telefónica, aprovechando la comprensión paralingüística.
- Subtitulado y traducción de contenido audiovisual tailandés-inglés: el modelo maneja ambos idiomas y cambios de idioma dentro de una misma grabación, útil para material bilingüe.
- Asistente de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real de conversaciones presenciales mediante micrófono, con resumen de lo dicho.
- Prototipado de agentes de voz locales: combinado con un modelo TTS (el model card propone emparejarlo con `peerax11/peera-drama3-thai-gguf`), forma un bucle completo de escucha y respuesta sin servicios en la nube.
- Extracción de datos estructurados de notas de voz: el ejemplo del model card muestra extracción de nombres de tecnología y frecuencias de una grabación, aplicable a inventariado o registro de campo.

## Benchmarks y rendimiento

Los únicos datos disponibles son pruebas cualitativas del autor en `llama.cpp` CUDA sobre una GPU NVIDIA de 16 GB en modo rápido (`--reasoning-budget 0`):

| Prueba | Velocidad | Tiempo de respuesta | Resultado declarado |
|---|---:|---:|---|
| Clip en tailandés de 16 s: transcripción y resumen | 125,7 tok/s | 1,28 s | Transcripción correcta con signos tailandeses; resumen en una frase |
| Clip tailandés-inglés con cifras (`AI · Studio · 44.1 kHz`) | 125,1 tok/s | 0,60 s | Extracción completa de nombres y frecuencias |
| Diálogo de dos hablantes con emoción y risa | 123,0 tok/s | 1,32 s | Separación de hablantes correcta; detección de emoción y risa |
| Preguntas y respuestas de razonamiento en tailandés | 123,1 tok/s | 0,94 s | Respuestas coherentes sin mezcla de idiomas |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 13,2 GB con todos los niveles en GPU (`-ngl 99`), según el model card.
- GPU recomendadas: NVIDIA RTX serie 20/30/40/50 con 16 GB o más para velocidad completa; RTX de 12 GB con descarga parcial (`-ngl 32`); GPU de 8 GB o backend Vulkan para AMD/Intel con `-ngl 20`.
- RAM del sistema: 16 GB mínimo, 32 GB recomendado en configuraciones con descarga parcial o CPU.
- Modo CPU puro: posible con `-ngl 0` y 16 GB de RAM mínimo, aunque considerablemente más lento.
- Opciones de despliegue: `llama.cpp` (versión `b13361+`, con soporte de `qwen35moe` y `fish_rt_a`) mediante `llama-server`; también existe un lanzador para Windows basado en Node.js 18+ que descarga `llama-server` y los pesos automáticamente.
- Latencia y throughput: 123-126 tokens/s y 0,6-1,3 s de respuesta en RTX de 16 GB en modo rápido, según las pruebas del autor.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma categoría (audio-texto en tiempo real con soporte de tailandés) en la documentación proporcionada. La única referencia del model card es el modelo original sin cuantizar `fishaudio/realtime1-mini-thinker`, del que este GGUF deriva:

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peera Realtime1-Mini Thai (GGUF) | 33,76 mil millones (metadatos) | 11,85 GB | No disponible | fish-audio-community-license-1.1 | Hugging Face, `llama.cpp` |
| fishaudio/realtime1-mini-thinker (original) | No disponible | 67,4 GB | No disponible | No disponible | Modelo oficial de Fish Audio |

## Limitaciones y advertencias

- Licencia `fish-audio-community-license-1.1`: es una licencia comunitaria con condiciones específicas; no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el fichero LICENSE antes de desplegar en producción.
- Idiomas limitados a tailandés e inglés; no hay evidencia de rendimiento en castellano.
- La cuantización a 11,19 GiB puede degradar la precisión respecto al modelo original de 67,4 GB; no se documenta la metodología de cuantización ni evaluaciones comparativas con el modelo sin cuantizar.
- Todos los benchmarks son autoinformados por el autor, sin reproducibilidad independiente ni conjuntos de evaluación estandarizados.
- Riesgo de alucinación no evaluado; como modelo generativo de audio, puede producir transcripciones o resúmenes plausibles pero incorrectos en audio con ruido o acentos no representados.
- El model card menciona un modo de razonamiento con etiquetas think; en modo rápido se desactiva con `--reasoning-budget 0`, lo que puede reducir la calidad en tareas complejas.
- Requiere una versión reciente de `llama.cpp` (`b13361+`) con soporte específico de `qwen35moe` y `fish_rt_a`; versiones anteriores no cargarán el modelo.
- El lanzador de un clic solo está documentado para Windows x64 con Node.js 18+.
- No se documenta soporte de tool calling ni de salida de audio; para un asistente de voz completo hace falta un modelo TTS adicional.

## Enlaces

- Hugging Face: https://huggingface.co/peerax11/peera-realtime1-mini-thai-gguf
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Modelo TTS complementario: https://huggingface.co/peerax11/peera-drama3-thai-gguf
- Lanzador Windows: https://huggingface.co/peerax11/peera-realtime1-mini-thai-gguf/resolve/main/Peera-Realtime1-Mini-Launcher.zip?download=true
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
