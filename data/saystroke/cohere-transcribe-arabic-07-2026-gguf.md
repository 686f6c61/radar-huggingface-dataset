# Saystroke/cohere-transcribe-arabic-07-2026-gguf

## Resumen

Saystroke/cohere-transcribe-arabic-07-2026-gguf es una distribución en formato GGUF, generada por el usuario Saystroke, del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-arabic-07-2026 de Cohere. El modelo resuelve la tarea de transcripción de audio a texto para inglés y árabe, y esta versión empaqueta los pesos en un único archivo GGUF de 2,41 GB con cuantización Q8_0, pensado para inferencia local mediante el runtime transcribe.cpp.

El interés inmediato de esta ficha es doble: por un lado, ofrece una transcripción en árabe con un 11,06 % de tasa de error de palabras (WER) en el conjunto de test de FLEURS según las mediciones del upstream; por otro lado, su empaquetado GGUF de un solo archivo facilita el despliegue offline en aplicaciones de escritorio como la app Saystroke, sin necesidad de servir el modelo en la nube.

Con 2,0B parámetros (2.049.026.832 según los metadatos del Hub), se sitúa en la gama de modelos ASR de tamaño medio y encaja en GPU de consumo y en portátiles con suficiente RAM. No obstante, se trata de una conversión redistribuida sin cambios, no verificada de forma independiente por Saystroke, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base orientado a reconocimiento automático del habla, transcribe.cpp) |
| Parametros totales | 2,0B (2.049.026.832 según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (en ASR se refiere a la duración máxima de audio, no reportada) |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | en, ar |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `cohere-transcribe-arabic-07-2026-Q8_0.gguf`, 2,41 GB) |

Datos adicionales del repositorio: tamaño total del repo 2,4 GB; SHA-256 del archivo `910de5c9c57f9fd8a280e1701f9cd96f63768878c1ca9e4ecf23638a5e0fef16`; pipeline `automatic-speech-recognition`.

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-arabic-07-2026, orientado a transcripción de audio a texto en inglés y árabe. No se dispone en la información proporcionada de detalles sobre la arquitectura interna (si es un encoder Transformer con decoder autoregresivo, un modelo tipo Conformer o una variante híbrida), ni del número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF/DPO. Tampoco se indican innovaciones técnicas específicas como decodificación especulativa o atención lineal.

Esta versión concreta es una conversión a GGUF (Q8_0) producida por handy-computer y redistribuida sin cambios por Saystroke, con el runtime transcribe.cpp como motor de inferencia. La model card no reporta el proceso de cuantización más allá de la designación Q8_0, ni si hubo calibración o qué operadores se fusionaron.

## Capacidades

- Reconocimiento automático del habla (ASR) para audio en inglés y árabe, con transcripción después de la grabación.
- Funciona en modo offline: la inferencia se ejecuta localmente en el equipo del usuario a través de transcribe.cpp.
- Empaquetado en un único archivo GGUF para consumo directo desde aplicaciones de escritorio y CLI.
- Integración con la app Saystroke mediante búsqueda por nombre ("Cohere Transcribe Arabic"), descarga y uso.
- No se reporta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio-generativo, chat ni salida con etiquetas think.
- No se reporta capacidad de traducción explícita; la transcripción se realiza en el idioma del audio.

## Casos de uso

- Transcripción de grabaciones en árabe en aplicaciones de escritorio: el usuario graba una nota de voz o una reunión y, al detener la grabación, obtiene el texto transcrito localmente con el archivo Q8_0 de 2,41 GB, sin subir el audio a servicios externos.
- Procesamiento de audio sensible en sectores regulados: al ejecutarse en local vía transcribe.cpp, permite transcribir entrevistas, llamadas o consultas médicas en árabe sin exponer el contenido fuera del equipo.
- Subtitulado y archivado de contenido en árabe para medios y educación: el WER del 11,06 % en FLEURS-ar sirve como referencia de calidad de partida; para publicar subtítulos conviene revisión humana, al ser un modelo de transcripción con errores de palabra no despreciables.
- Prototipado de asistentes de voz en inglés y árabe: la combinación de un único GGUF y un runtime específico permite integrar ASR en un pipeline de voz (VAD + ASR + LLM + TTS) sin servidores de inferencia.
- Investigación en ASR multilingüe: sirve como checkpoint cuantizado de referencia para comparar el impacto de Q8_0 frente a los pesos originales del modelo base en FLEURS-ar.
- Despliegue en portátiles sin GPU dedicada: con un archivo de 2,41 GB, el modelo puede cargarse en memoria RAM de un equipo de consumo; útil para demos offline y entornos con conectividad intermitente.
- Automatización de actas y dictados en árabe: transcripción batch de grabaciones cortas mediante transcribe.cpp para generar borradores de texto que luego se posprocesan.

## Benchmarks y rendimiento

La model card reporta una única medición de calidad, atribuida a las mediciones upstream (no reproducidas por Saystroke), correspondiente a esta cuantización Q8_0:

| Evaluacion | Word error rate |
|---|---:|
| FLEURS · ar test | 11,06 % |

Menor WER es mejor. No se han publicado en la información disponible resultados para inglés, para FLEURS-en, para otros conjuntos (Common Voice, MLS, VoxPopuli) ni comparativas con modelos similares. Tampoco hay datos de latencia, throughput ni consumo de memoria medidos para esta conversión.

## Requisitos de hardware

- Almacenamiento: 2,41 GB para el archivo GGUF `cohere-transcribe-arabic-07-2026-Q8_0.gguf`; el repositorio completo ocupa 2,4 GB.
- Memoria en inferencia: la model card indica que hay que reservar memoria adicional para el motor (transcribe.cpp) y los búferes de audio; no se da una cifra concreta de RAM/VRAM, pero con pesos Q8_0 de ~2,41 GB es razonable esperar un uso total en el rango de 3-4 GB sumando runtime y búferes (estimación, no dato publicado).
- GPU recomendadas: no disponible. El modelo está empaquetado para transcribe.cpp y la model card no menciona aceleración por GPU ni backends CUDA/Metal/Vulkan.
- GPU de consumo: no se confirma compatibilidad; en ausencia de datos, la vía segura es CPU con RAM suficiente.
- Opciones de despliegue: transcribe.cpp y la app Saystroke; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, dado que el runtime indicado es específico de transcripción.
- Latencia y throughput: no disponible; no se publican tiempos de ejecución en la model card.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos alternativos de la misma categoría (ASR de ~2B para árabe/inglés en GGUF), por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural, se puede contrastar únicamente con el modelo original del que deriva:

| Modelo | Formato | Parametros | Idiomas | Licencia |
|---|---|---|---|---|
| Saystroke/cohere-transcribe-arabic-07-2026-gguf | GGUF Q8_0, 2,41 GB | 2,0B | en, ar | apache-2.0 |
| CohereLabs/cohere-transcribe-arabic-07-2026 | pesos originales (no especificado) | 2,0B | en, ar | apache-2.0 |
| handy-computer/cohere-transcribe-arabic-07-2026-gguf | GGUF (conversión fuente) | 2,0B | en, ar | apache-2.0 |

## Limitaciones y advertencias

- Es una redistribución sin cambios de la conversión de handy-computer; Saystroke no ha reproducido de forma independiente las puntuaciones de calidad.
- No hay datos de rendimiento en inglés ni verificación con conjuntos distintos de FLEURS-ar.
- El WER del 11,06 % en FLEURS-ar implica errores de palabra relevantes para usos donde la transcripción exacta sea crítica (actas legales, subtítulos sin revisión).
- Solo se soportan dos idiomas (inglés y árabe); no hay variantes dialectales reportadas ni capacidad de cambio de idioma explícita.
- Riesgo de alucinación propio de los modelos ASR con audio ruidoso o fuera de dominio: no se han publicado análisis de fallos ni de comportamiento con silencios o ruido.
- Licencia apache-2.0 para el modelo, independiente de la licencia MIT de la aplicación Saystroke; conviene revisar el archivo LICENSE y el NOTICE del repositorio.
- 0 descargas y 0 likes en el momento de la consulta: el repositorio es recién creado (2027-01-01) y no tiene comunidad ni reportes de uso que respalden su estabilidad.
- El runtime transcribe.cpp es específico para transcripción, lo que limita la portabilidad frente a formatos GGUF estándar como llama.cpp.
- No se reportan restricciones de uso comercial adicionales más allá de la licencia apache-2.0, pero la atribución debe conservarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/cohere-transcribe-arabic-07-2026-gguf
- Archivo GGUF: https://huggingface.co/Saystroke/cohere-transcribe-arabic-07-2026-gguf/resolve/main/cohere-transcribe-arabic-07-2026-Q8_0.gguf?download=true
- Licencia del repositorio: https://huggingface.co/Saystroke/cohere-transcribe-arabic-07-2026-gguf/blob/main/LICENSE
- Créditos y avisos: https://huggingface.co/Saystroke/cohere-transcribe-arabic-07-2026-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Conversión GGUF original de handy-computer: https://huggingface.co/handy-computer/cohere-transcribe-arabic-07-2026-gguf/blob/715cbe09ca9b60fc1e497db1e4478fa9fcf4ac21/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
