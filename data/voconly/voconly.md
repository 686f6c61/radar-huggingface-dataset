# voconly/voconly

## Resumen

Voconly es un repositorio de Hugging Face que actúa como punto de distribución de modelos y recursos para Voconly, una aplicación de dictado por voz con IA para Windows y Mac. No se trata de un modelo de lenguaje o de reconocimiento de voz entrenado por el autor, sino de un espacio organizativo que aloja pesos en formato GGUF de terceros (Whisper Large V3 Turbo, SenseVoice Small, Qwen3-ASR 1.7B, Parakeet TDT 0.6B, Nemotron 3.5 ASR 0.6B, Cohere Transcribe 2B) junto con LLMs ligeros (Qwen3.5-9B, Qwen3-4B-Instruct) para el postprocesado de las transcripciones.

La aplicación propone un flujo de dos etapas: reconocimiento automático del habla (ASR) local seguido de un procesado opcional con un LLM que pule, traduce, resume o estructura el texto. El objetivo declarado es la privacidad: el audio permanece en el equipo del usuario y el ASR local funciona sin conexión a internet. El pipeline declarado en Hugging Face es `automatic-speech-recognition`.

La relevancia de este repositorio es principalmente práctica: centraliza artefactos cuantizados listos para inferencia local en una aplicación de escritorio, en lugar de ofrecer un modelo novedoso. Los idiomas declarados son inglés y chino, y no se especifica licencia en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregador; los modelos alojados incluyen arquitecturas encoder-decoder tipo Whisper, transducer TDT de Parakeet y modelos ASR basados en LLM como Qwen3-ASR) |
| Parametros totales | no disponible (varía por modelo alojado: 0.6B, 1.7B, 2B, 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (los identificadores de los modelos indican cuantizaciones como Q4_K_M para los LLM; el nivel de cuantización de los ASR no se detalla) |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio `voconly/voconly` no documenta un proceso de entrenamiento propio: no se indican tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO. Se trata de un catálogo de modelos de terceros redistribuidos en GGUF para su uso dentro de la aplicación Voconly. Entre los artefactos listados figuran modelos ASR con arquitecturas diversas (Whisper Large V3 Turbo, SenseVoice Small, Parakeet TDT 0.6B con decodificador transducer, Nemotron 3.5 ASR 0.6B orientado a streaming y Cohere Transcribe 2B) y LLMs instructivos cuantizados (Qwen3.5-9B Q4_K_M y Qwen3-4B-Instruct-2507 Q4_K_M).

La innovación técnica atribuible al proyecto es de integración, no de modelado: separa el pipeline en `Speech → ASR → Text → LLM → Final Output`, permitiendo al usuario seleccionar distintos modelos según hardware, idioma, precisión, velocidad y requisitos de privacidad. No se documentan técnicas como decodificación especulativa, atención lineal ni detalles de entrenamiento propios.

## Capacidades

- Reconocimiento automático del habla local con múltiples motores ASR seleccionables.
- Transcripción en tiempo real con visualización de palabras mientras se habla.
- Procesado de texto posterior con LLM: pulido, reescritura, traducción, resumen y estructuración.
- Funcionamiento sin conexión a internet cuando se usa ASR local.
- Activación mediante atajos de teclado globales desde cualquier aplicación (editores, navegadores, clientes de correo, chats, terminales, IDE).
- Soporte multilingüe limitado a inglés y chino según los metadatos del repositorio.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Dictado en editores e IDE: el usuario pulsa un atajo, habla y el ASR local transcribe directamente en el cursor, sin enviar audio a la nube; adecuado para describir requisitos o redactar comentarios de código.
- Redacción de correos y mensajes: la transcripción pasa por un LLM local (por ejemplo Qwen3-4B-Instruct Q4_K_M) que la reescribe con tono profesional antes de insertarla en el cliente de correo.
- Actas de reuniones: transcripción de la intervención y estructuración posterior en puntos y tareas mediante el modelo de 9B, manteniendo el audio en el equipo.
- Notas de aprendizaje y diario personal: captura rápida de ideas por voz con resumen automático, útil por la naturaleza sensible del contenido.
- Descripción de incidencias técnicas: dictado de issues y explicaciones técnicas en terminales o herramientas de gestión, con el ASR en modo streaming (Parakeet TDT o Nemotron) para baja latencia.
- Traducción en el flujo de escritura: transcripción en inglés o chino y traducción posterior con el LLM integrado, sin salir de la aplicación activa.
- Uso en entornos con restricciones de red: al funcionar el ASR de forma offline, encaja en equipos aislados o con políticas que prohíben subir audio a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del modelo elegido. Los ASR de 0.6B en GGUF son aptos para equipos modestos; los LLM Q4_K_M de 4B y 9B requieren aproximadamente 3-6 GB y 6-8 GB de memoria respectivamente, aunque estas cifras no se confirman en la información proporcionada.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, los modelos de 0.6B-2B pueden ejecutarse en GPU de consumo tipo RTX 3060/4060; los LLM de 9B en Q4_K_M encajan en GPU de 8-12 GB.
- Cabe en GPU de consumo: previsiblemente sí para los modelos ASR pequeños y el LLM de 4B; el de 9B requiere al menos 8 GB de VRAM en Q4_K_M (estimación no confirmada por el autor).
- Opciones de despliegue: la aplicación Voconly para Windows y Mac; los pesos GGUF son compatibles con runtimes habituales de GGUF (llama.cpp y derivados), aunque la documentación no detalla integraciones concretas como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Voconly (repositorio agregador) | no disponible (0.6B-9B según artefacto) | no disponible | en, zh | no disponible | GGUF | Hugging Face |
| Whisper Large V3 Turbo (original OpenAI) | 809M | 30 s de audio por ventana | multilingüe | MIT (según el modelo original) | safetensors, GGUF en terceros | Hugging Face |
| SenseVoice Small (original FunAudioLLM) | no disponible en esta ficha | no disponible | multilingüe (incluye zh, en) | no disponible en esta ficha | varios | Hugging Face |
| Parakeet TDT 0.6B (original NVIDIA) | 0.6B | no disponible | en (variantes multilingües) | no disponible en esta ficha | varios | Hugging Face |

La comparación es aproximada: Voconly no es un modelo único, sino una colección de pesos de estos y otros modelos. Los datos de las alternativas originales no proceden de la información proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El repositorio no contiene un modelo propio ni una model card técnica del mismo: la información disponible describe la aplicación, no los pesos.
- Idiomas limitados a inglés y chino según los metadatos; no se declara soporte de castellano.
- Licencia no especificada: no puede asumirse uso comercial sin verificar la licencia de cada modelo subyacente, que puede diferir de la del repositorio.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente con acentos, ruido de fondo o vocabulario técnico; la etapa LLM puede además introducir reescrituras no fieles al audio original.
- Sin datos publicados de benchmarks, latencia ni consumo de recursos: la evaluación de calidad debe hacerse de forma empírica.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Dependencia de la aplicación Voconly para el flujo completo; el uso de los pesos GGUF por separado requiere verificar compatibilidad con el runtime elegido.
- No se documentan sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/voconly/voconly
- Organización en Hugging Face: https://huggingface.co/voconly
- Sitio web: https://www.voconly.com
- Repositorio GitHub: https://github.com/xinkyle/Voconly
- Whisper Large V3 Turbo GGUF: https://huggingface.co/voconly/whisper-large-v3-turbo-gguf
- SenseVoice Small: https://huggingface.co/voconly/sensevoice-small
- Qwen3-ASR 1.7B GGUF: https://huggingface.co/voconly/Qwen3-ASR-1.7B-gguf
- Parakeet TDT 0.6B GGUF: https://huggingface.co/voconly/parakeet-tdt-0.6b-v3-gguf
- Parakeet Unified EN 0.6B GGUF: https://huggingface.co/voconly/parakeet-unified-en-0.6b-gguf
- Nemotron 3.5 ASR 0.6B GGUF: https://huggingface.co/voconly/nemotron-3.5-asr-streaming-0.6b-gguf
- Cohere Transcribe 2B GGUF: https://huggingface.co/voconly/cohere-transcribe-03-2026-gguf
- Qwen3.5-9B Q4_K_M GGUF: https://huggingface.co/voconly/Qwen3.5-9B-Q4_K_M-GGUF
- Qwen3-4B-Instruct Q4_K_M GGUF: https://huggingface.co/voconly/Qwen3-4B-Instruct-2507-Q4_K_M-GGUF
