# Saystroke/moonshine-tiny-ko-gguf

## Resumen

Moonshine Tiny Korean es un modelo de reconocimiento automático del habla (ASR) en coreano, derivado de Moonshine AI y publicado por Saystroke en formato GGUF Q8_0 para su uso con el runtime transcribe.cpp. El modelo cuenta con 27.092.736 parámetros y está optimizado para la transcripción de audio grabado, con un tamaño en disco de aproximadamente 35,5 MB.

La ficha corresponde a una redistribución no modificada de la conversión GGUF realizada por Handy a partir del modelo original UsefulSensors/moonshine-tiny-ko. Su relevancia radica en que permite ejecutar transcripción de voz en coreano de forma local en equipos con recursos muy limitados, integrándose en la aplicación Saystroke, aunque su licencia comunitaria restringe el uso comercial sin registro previo.

No se dispone de información sobre la arquitectura interna, el proceso de entrenamiento ni las capacidades adicionales del modelo más allá de la transcripción de voz en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla) |
| Parametros totales | 27.092.736 (27M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única versión publicada) |
| Idiomas soportados | coreano (ko) |
| Licencia | moonshine-community-license (uso no comercial; requiere registro para uso comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura del modelo en la documentación disponible. Se trata de un modelo de reconocimiento automático del habla con 27 millones de parámetros, cuantizado a Q8_0 en formato GGUF. El modelo base es UsefulSensors/moonshine-tiny-ko, y esta versión es una redistribución sin cambios de la conversión GGUF de Handy.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas como RLHF o DPO, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Tampoco se indica si el entrenamiento fue supervisado con transcripciones o si empleó técnicas de aumento de datos.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano, diseñado para transcripción después de la grabación.
- Funcionamiento local mediante el runtime transcribe.cpp, sin necesidad de conexión a servicios externos.
- Integración en la aplicación Saystroke mediante un flujo de descarga y uso del modelo.
- Procesamiento con requisitos de memoria muy reducidos, al tratarse de un modelo de 27M de parámetros en Q8_0 (~35,5 MB en disco).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada adicional ni otras capacidades multilingües.

## Casos de uso

- Transcripción local de notas de voz en coreano: el modelo permite convertir grabaciones de voz en texto directamente en el equipo del usuario mediante transcribe.cpp, sin depender de servicios en la nube, con un consumo de memoria mínimo gracias a sus 27M de parámetros.
- Subtitulado de audio en coreano para vídeos: se puede integrar en un pipeline de postproducción que transcriba pistas de audio en coreano y genere subtítulos, aprovechando la inferencia local y la portabilidad del formato GGUF.
- Aplicaciones de accesibilidad para grabaciones en coreano: el tamaño reducido del modelo permite incrustarlo en aplicaciones de escritorio o portátiles con pocos recursos para ofrecer transcripción en tiempo diferido a personas con discapacidad auditiva.
- Archivo y búsqueda de reuniones en coreano: transcribir grabaciones de reuniones para generar índices de búsqueda textual, ejecutando el modelo en el propio equipo para mantener la confidencialidad de los datos.
- Prototipado de ASR para desarrolladores: servir como punto de partida ligero para experimentar con transcripción en coreano en entornos con recursos limitados, gracias a su cuantización Q8_0 y a la compatibilidad con transcribe.cpp.
- Integración en aplicaciones de notas de voz para dispositivos de escritorio: usar el modelo dentro de un flujo de "transcripción tras la grabación" en aplicaciones de productividad que necesiten procesamiento offline en coreano sin infraestructura adicional.

## Benchmarks y rendimiento

| Evaluación | Métrica | Resultado |
|---|---|---:|
| FLEURS · ko | Character error rate (CER) | 9,0% |

El dato procede de las mediciones del upstream para esta cuantización, y Saystroke indica que no ha reproducido estas puntuaciones de forma independiente. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El archivo Q8_0 ocupa aproximadamente 35,5 MB en disco; el consumo de memoria debe incluir el motor de inferencia y los búferes de audio.
- Cabe en cualquier GPU de consumo y en muchas CPU, dado el reducido tamaño del modelo (27M de parámetros); no se especifican modelos de GPU concretos.
- Despliegue mediante transcribe.cpp; no se mencionan otros runtimes (vLLM, llama.cpp, Ollama, TGI) en la documentación disponible.
- La latencia y el throughput no están disponibles.
- La inferencia se ejecuta localmente en el equipo del usuario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/moonshine-tiny-ko-gguf | 27M | no disponible | CER 9,0% en FLEURS ko | moonshine-community-license (no comercial) | GGUF Q8_0 en Hugging Face |
| UsefulSensors/moonshine-tiny-ko | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| handy-computer/moonshine-tiny-ko-gguf | no disponible | no disponible | CER 9,0% en FLEURS ko (upstream) | no disponible | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El uso comercial está restringido por la moonshine-community-license; requiere registro y verificación de elegibilidad antes de su uso comercial.
- La licencia del modelo es independiente de la licencia MIT de la aplicación Saystroke.
- El modelo está especializado únicamente en coreano (ko); no se indica soporte para otros idiomas.
- No se dispone de información sobre sesgos conocidos ni sobre el riesgo de alucinación en transcripciones.
- La puntuación de CER (9,0% en FLEURS ko) procede de mediciones upstream y no ha sido reproducida de forma independiente por Saystroke.
- No hay información sobre la longitud máxima de audio soportada ni sobre el contexto del modelo.
- Esta ficha corresponde a una redistribución no modificada de la conversión GGUF de Handy; la integridad se puede verificar con la huella SHA-256 del archivo moonshine-tiny-ko-Q8_0.gguf.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saystroke/moonshine-tiny-ko-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-tiny-ko-gguf/resolve/main/moonshine-tiny-ko-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moonshine-tiny-ko-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-tiny-ko-gguf/blob/main/NOTICE
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo base (UsefulSensors): https://huggingface.co/UsefulSensors/moonshine-tiny-ko
- Conversión GGUF original (Handy): https://huggingface.co/handy-computer/moonshine-tiny-ko-gguf/blob/d090db2d9467b0c4cb91b9112b2da2d337a23ecc/README.md
