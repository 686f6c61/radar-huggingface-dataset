# simanlaci/pocket-tts-speaker-voices

## Resumen

`simanlaci/pocket-tts-speaker-voices` es un repositorio de ficheros de *voice prompt* (indicaciones de voz) para el modelo de síntesis de voz Pocket TTS de Kyutai, no un modelo de lenguaje ni un sistema TTS completo. Cada fichero `<speaker>.safetensors` contiene un único tensor `audio_prompt` de forma `[1, T, 1024]` en precisión F32: son los latentes Mimi de una grabación corta proyectados al espacio del modelo de flujo de Pocket TTS, exactamente en el mismo formato que emplean los ficheros de prompt propios de Pocket TTS.

El repositorio está publicado por el usuario `simanlaci` bajo licencia CC BY-NC 4.0 y etiquetado con el pipeline `text-to-speech`. En el momento de la consulta registra 0 descargas y 0 likes, con un tamaño de repositorio de 0.0 GB, lo que indica que es un espacio de trabajo personal de reciente creación (diciembre de 2026) más que un recurso consolidado.

Su relevancia es acotada pero concreta: permite reutilizar voces ya preparadas en formato compatible con Pocket TTS sin tener que generar los latentes Mimi desde cero, algo útil para prototipar o para clonar/transferir un timbre concreto en pipelines de TTS. Al ser un artefacto derivado de un dataset con licencia no comercial, arrastra restricciones de uso comercial que conviene revisar antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: ficheros de voice prompt (tensores de latentes Mimi proyectados al espacio del modelo de flujo de Pocket TTS) |
| Parametros totales | No disponible (no aplica; el tensor tiene forma `[1, T, 1024]` en F32, con `T` variable según la longitud de la grabación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un fichero de prompt de voz) |
| Tipos de cuantizacion | No disponible; los tensores se distribuyen en F32 |
| Idiomas soportados | No disponible en el repositorio; el único fichero documentado proviene de Expresso, dataset en inglés |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | Safetensors (`.safetensors`), con un tensor `audio_prompt` `[1, T, 1024]` F32 |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino artefactos de condicionamiento para Pocket TTS. Según la model card, cada fichero `<speaker>.safetensors` almacena un tensor `audio_prompt` con forma `[1, T, 1024]` en F32 que corresponde a los latentes Mimi de una grabación corta, proyectados al espacio de entrada del modelo de flujo de Pocket TTS. Es el mismo esquema que usan los ficheros de prompt nativos de Pocket TTS, por lo que estos ficheros son intercambiables con ellos.

El único fichero documentado es `philip.safetensors`, construido a partir de `expresso/ex04-ex03_default_002_channel2_239s.wav` del repositorio `kyutai/tts-voices`, es decir, el hablante `ex03` del dataset Expresso en una conversación relajada. El autor aplica un posprocesado concreto: acorta a 0.25 s todas las pausas superiores a 0.3 s, de modo que el prompt resultante conserva el ritmo conversacional del clip original sin silencios largos. No se documenta ningún entrenamiento adicional, ajuste fino ni proceso de destilación sobre Pocket TTS.

## Capacidades

- Proporciona una voz de referencia (prompt de audio) para Pocket TTS, el modelo TTS de Kyutai, en el formato nativo de sus ficheros de prompt.
- Permite condicionar la síntesis de Pocket TTS con el timbre y el estilo del hablante `ex03` de Expresso, con ritmo conversacional por el recorte de pausas aplicado.
- Los tensores se almacenan en F32 y en safetensors, formato directamente cargable por la librería `pocket-tts`.
- No incluye capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión: es un artefacto de audio.
- No se documenta soporte multilingüe; la única fuente es un dataset en inglés.
- No se documentan modos especiales (thinking, streaming, clonación zero-shot adicional) más allá del propio uso como prompt de voz.

## Casos de uso

- Prototipado rápido de TTS con Pocket TTS: cargar `philip.safetensors` como `audio_prompt` y sintetizar texto en inglés sin tener que grabar ni preprocesar una voz propia, útil para validar un pipeline antes de invertir en voces definitivas.
- Evaluación comparativa de voces: usar este prompt junto a los prompts nativos de Pocket TTS para medir diferencias de naturalidad, prosodia y ritmo en un mismo texto de prueba.
- Generación de audiolibros o narraciones no comerciales: el ritmo conversacional resultante del recorte de pausas encaja en contenido hablado informal, siempre que el uso respete la cláusula no comercial de CC BY-NC 4.0.
- Pruebas de integración de la librería `pocket-tts`: verificar la carga de tensores safetensors `[1, T, 1024]` F32 y la compatibilidad con la API de prompts del modelo.
- Investigación académica sobre condicionamiento de voz: analizar cómo un prompt derivado de Expresso con pausas normalizadas afecta a la prosodia generada, con fines de estudio y sin explotación comercial.
- Demos y entornos de desarrollo internos: disponer de una voz fija y reproducible para pruebas de regresión de audio en CI, sin depender de grabaciones externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de un tensor `[1, T, 1024]` en F32, el consumo del fichero es del orden de `T × 1024 × 4` bytes (unos 4 KB por paso temporal `T`), despreciable frente a la memoria que exige Pocket TTS en sí.
- GPU recomendadas: no disponibles para este repositorio; dependen del modelo Pocket TTS que consuma el prompt, no del fichero de voz.
- GPU de consumo: el fichero de prompt cabe en cualquier GPU (incluso CPU); la viabilidad en RTX 4090 u otras consumer depende exclusivamente de Pocket TTS.
- Opciones de despliegue: carga mediante la librería `pocket-tts` (etiqueta `pocket-tts` del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un artefacto de prompt de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Recurso | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `simanlaci/pocket-tts-speaker-voices` | Voice prompt para Pocket TTS | Safetensors, tensor `audio_prompt` `[1, T, 1024]` F32 | CC BY-NC 4.0 | Público en HF, 0 descargas, 0 likes |
| Prompts nativos de `kyutai/pocket-tts` | Voice prompt para Pocket TTS | Safetensors, mismo esquema | Según Pocket TTS (no disponible en la información) | Público en HF |
| `kyutai/tts-voices` | Repositorio de voces fuente (incluye Expresso) | WAV y derivados | Según dataset de origen (Expresso: CC BY-NC 4.0) | Público en HF |
| Dataset Expresso | Corpus de voz expresiva en inglés | Audio WAV | CC BY-NC 4.0 | Público |

No se dispone de datos de rendimiento comparativo entre estas alternativas.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Cualquier producto, servicio o demo monetizada que use `philip.safetensors` queda fuera de los términos, y la restricción se hereda del dataset Expresso.
- Es un artefacto de voz, no un modelo: no genera texto, no razona y no sirve para tareas de NLP.
- Solo se documenta un hablante (`philip.safetensors`); el resto de posibles ficheros del repositorio no aparecen descritos en la model card.
- Idioma: la única fuente documentada es Expresso, en inglés; no hay evidencia de que la voz funcione bien con texto en castellano.
- El posprocesado de pausas (recorte a 0.25 s de toda pausa mayor de 0.3 s) altera el ritmo original y puede no ser adecuado para estilos formales o narraciones lentas.
- Repositorio con 0 descargas y 0 likes y tamaño de 0.0 GB: no hay validación comunitaria ni garantía de mantenimiento; conviene verificar la integridad de los ficheros antes de usarlos.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de artefactos de audio o prosodia anómala al usar prompts derivados de grabaciones con ruido o recortes agresivos.
- No se documentan requisitos de versión de la librería `pocket-tts` ni compatibilidad con versiones futuras del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/simanlaci/pocket-tts-speaker-voices
- Pocket TTS (Kyutai): https://huggingface.co/kyutai/pocket-tts
- Voces fuente de Kyutai: https://huggingface.co/kyutai/tts-voices
- Dataset Expresso: https://speechbot.github.io/expresso/
