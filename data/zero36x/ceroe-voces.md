# Zero36x/ceroe-voces

## Resumen

Ceroe-voces es un repositorio de modelos de síntesis de voz (text-to-speech) publicado por Zero36x que contiene una copia sin modificaciones de dos modelos de Pocket TTS de Kyutai: uno para español y otro para inglés. El repositorio lo consume la aplicación Ceroe para que el usuario pueda crear su propia voz y leer el chat de su directo de forma local. Su relevancia radica en que agrupa en un único paquete los pesos en safetensors de ambos idiomas (0,7 GB en total) junto con 21 voces pregeneradas por idioma en la carpeta `voces`, listas para clonación o para selección directa.

La arquitectura subyacente es Pocket TTS, un modelo de texto a voz de Kyutai orientado a clonación de voz y despliegue ligero, descrito en el artículo arXiv 2509.06926. Los pesos se distribuyen en formato safetensors dentro de un repositorio con licencia CC BY 4.0.

La ficha técnica a continuación documenta únicamente los datos disponibles en la información proporcionada; los parámetros no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS (arquitectura de síntesis de voz de Kyutai; detalles de arquitectura no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`es.safetensors`, `en.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es `kyutai/pocket-tts`, revisión `64d365c78d353ddeadadf12dd2a2baaeeb7ae602`, desarrollado por Kyutai y documentado en el artículo arXiv 2509.06926. Este repositorio no describe la arquitectura interna ni el proceso de entrenamiento en detalle: se limita a empaquetar dos checkpoints oficiales de idioma (`languages/spanish/model.safetensors` y `languages/english/model.safetensors`) sin cambios, verificados con sus hashes SHA-256. No se publican datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineamiento tipo RLHF o DPO, ni innovaciones técnicas concretas, más allá de la referencia al proyecto Unmute Voice Donation Project de Kyutai, cuyas grabaciones CC0 alimentan las voces incluidas.

Las voces pregeneradas (21 en español y las mismas en inglés) se prepararon con el propio modelo de esta página a partir de grabaciones donadas y publicadas bajo licencia CC0. Los nombres son asignados por Ceroe y no corresponden a los de los donantes originales.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en español e inglés.
- Clonación de voz (voice cloning) mediante los modelos y las voces incluidas en el repositorio.
- Biblioteca de 21 voces pregeneradas por idioma en `voces/es` y `voces/en`.
- Generación de audio local: el programa Ceroe descarga los modelos y produce la voz en el equipo del usuario.
- Soporte de múltiples voces y de revisión reproducible mediante hashes SHA-256 de cada checkpoint.
- No se documentan capacidades de tool calling, agentes, multimodalidad (imagen, vídeo) ni modos de razonamiento especiales.

## Casos de uso

- Lectura automática del chat en directos: la aplicación Ceroe usa estos modelos para generar en tiempo real la voz que lee los mensajes del chat, apoyándose en los checkpoints específicos de español e inglés y en la biblioteca de voces ya preparadas.
- Creación de una voz personal en el equipo del usuario: con el modelo de clonación, la aplicación permite generar una voz a partir de grabaciones locales sin enviar los datos a servidores externos.
- Generación de locuciones en español para vídeos y podcasts: el checkpoint `es.safetensors` permite producir audio natural en español sin necesidad de contratar APIs de terceros.
- Generación de locuciones en inglés: el checkpoint `en.safetensors` cubre el mismo caso en inglés, lo que simplifica proyectos bilingües.
- Pruebas de interfaz o prototipos con múltiples voces: las 21 voces en `voces/` permiten iterar rápidamente sobre distintos timbres sin entrenar ni grabar nuevas muestras.
- Evaluación de calidad de Pocket TTS: al ser una copia verificada del original de Kyutai, sirve como punto de referencia reproducible (hashes SHA-256) para comparar pipelines de despliegue y verificar la integridad de los pesos.
- Automatización de avisos de voz en aplicaciones internas: la naturaleza ligera de Pocket TTS permite integrar la síntesis en un entorno local sin depender de un servicio de pago.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas como MOS, WER ni comparaciones numéricas frente a otros modelos de TTS.

## Requisitos de hardware

- Tamaño del repositorio: 0,7 GB en total, repartido entre `es.safetensors`, `en.safetensors` y las carpetas de voces; los pesos concretos de Pocket TTS no se detallan.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponibles; el nombre "Pocket TTS" sugiere un modelo de tamaño reducido orientado a ejecución local, pero no se publica ninguna especificación al respecto.
- Compatibilidad con GPU de consumo: no confirmada explícitamente en la información disponible.
- Opciones de despliegue: la librería indicada es `pocket-tts`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks ni de parámetros de otros modelos de TTS en la información proporcionada. La única comparación posible es estructural: este repositorio es una copia verificada de los modelos oficiales de Kyutai, por lo que su rendimiento coincide con el de `kyutai/pocket-tts` en sus revisiones equivalentes.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero36x/ceroe-voces | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face (0 descargas, 1 like) |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face (origen de los pesos) |
| Otros modelos TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY 4.0: permite uso comercial con atribución; los pesos se entregan "tal cual", sin garantías.
- Prohibiciones de uso establecidas por Kyutai: no se permite imitar o clonar voces sin consentimiento explícito y legal, difundir desinformación, ni generar contenido ilegal, difamatorio, acosador o que invada la privacidad.
- Al ser una copia sin modificaciones de los modelos de Kyutai, Ceroe no está afiliada ni respaldada por Kyutai y no asume responsabilidad por usos no conformes.
- Las voces del directorio `voces` provienen de grabaciones donadas CC0 al Unmute Voice Donation Project; los nombres son de Ceroe. Los donantes pueden solicitar la retirada escribiendo a soporte@ceroe.app.
- El repositorio tiene 0 descargas y 1 like, lo que indica una adopción muy incipiente y poca validación externa; conviene verificar los hashes SHA-256 y proceder con cautela en entornos de producción.
- No se documentan sesgos conocidos, tasas de alucinación (no aplica del mismo modo a un modelo de TTS, pero sí posibles errores de pronunciación) ni límites de longitud de entrada.
- Los parámetros de arquitectura, cuantización y contexto no están publicados, lo que dificulta planificar requisitos de infraestructura.
- La librería `pocket-tts` y la aplicación Ceroe son la vía principal de uso; no se conocen exportaciones a GGUF ni a formatos alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/Zero36x/ceroe-voces
- Modelo base en Hugging Face: https://huggingface.co/kyutai/pocket-tts
- Web de Kyutai: https://kyutai.org
- Código fuente de Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- Artículo (arXiv): https://arxiv.org/abs/2509.06926
- Voces de Kyutai (Unmute Voice Donation Project): https://huggingface.co/kyutai/tts-voices
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/deed.es
- Contacto de soporte de Ceroe: soporte@ceroe.app
