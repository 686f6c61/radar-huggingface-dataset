# tarruda/qwen3-tts-gguf

## Resumen

`tarruda/qwen3-tts-gguf` es un repositorio de cuantizaciones en formato GGUF de la familia Qwen3-TTS en su variante de 12 Hz, publicadas por el usuario tarruda para el servidor multimedia de llamp.cpp. El modelo base lo desarrolla Qwen (QwenLM) y esta ficha se centra en la variante de 0,6B (602.341.376 parametros), aunque el repositorio empaqueta tambien las variantes de 1,7B y los modos CustomVoice y VoiceDesign.

El problema que resuelve es el de sintetizar voz (text-to-speech) a partir de texto, con opciones de voz de referencia, voces predefinidas o descripcion de voz. Su relevancia practica reside en que ofrece los pesos en GGUF cuantizados (Q8_0 para el talker y F16 para el decoder) listos para ejecutarse en llamp.cpp, lo que facilita el despliegue en entornos locales sin depender de infraestructura propietaria.

La arquitectura concreta no se detalla en la informacion disponible; se describe como un "talker" Q8_0 acompanado de un decoder de voz F16. La longitud de contexto y los idiomas soportados no estan indicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker + decoder de voz (12 Hz); arquitectura interna no disponible |
| Parametros totales | 602.341.376 (variante 0,6B); variantes 1,7B incluidas en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (talker), F16 (decoder) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 10,4 GB |
| Pipeline | text-to-speech |
| Descargas | 30 |
| Likes | 0 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base. La model card indica que cada modelo Qwen3-TTS de 12 Hz se convirtio en un talker cuantizado a Q8_0 y un decoder de voz correspondiente en F16 para el servidor multimedia de llamp.cpp. Se trata, por tanto, de una conversion de pesos y no de un entrenamiento nuevo; los pesos originales provienen de los modelos base de Qwen.

Los modelos base referenciados son Qwen/Qwen3-TTS-12Hz-0.6B-Base, Qwen/Qwen3-TTS-12Hz-1.7B-Base, Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice y Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, en variante de 12 Hz.
- Voz de referencia: clonacion o condicionamiento por voz de referencia (archivos `qwen3-tts-base-*`), con la advertencia de usar solo voces con permiso del hablante.
- Voces predefinidas: modo CustomVoice (`qwen3-tts-customvoice-*`).
- Diseno de voz por descripcion: modo VoiceDesign, disponible solo en la variante 1,7B (`qwen3-tts-voicedesign-*`).
- Ejecucion mediante llamp.cpp, con endpoints compatibles segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento, codigo, vision ni audio de entrada.

## Casos de uso

- Sintesis de voz en local para asistentes personales: el par talker Q8_0 + decoder F16 se ejecuta en llamp.cpp sin servicios en la nube, lo que permite integrar TTS en aplicaciones de escritorio.
- Generacion de audio para contenido educativo o narracion de articulos: el modo Base de 0,6B permite sintetizar texto largo con una voz de referencia autorizada.
- Prototipado de interfaces conversacionales: el modo CustomVoice ofrece voces predefinidas sin necesidad de disponer de muestras de voz propias.
- Diseno rapido de voces para personajes o demos: el modo VoiceDesign de 1,7B permite describir la voz deseada en lugar de aportar una muestra.
- Integracion en pipelines de medios: al ser GGUF y estar pensado para un servidor multimedia (llamp.cpp), encaja en flujos que ya sirven audio junto a otros modelos.
- Evaluacion comparativa de variantes: el repositorio incluye 0,6B y 1,7B en varios modos, lo que facilita medir calidad frente a coste computacional en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el talker de 0,6B en Q8_0 ronda los 0,6 GB y el decoder F16 anade unos cientos de MB; el repo completo ocupa 10,4 GB porque incluye todas las variantes.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: no se confirma compatibilidad con GPU consumer en la informacion disponible; por tamano de la variante 0,6B es plausible en tarjetas con pocos GB, pero no hay datos publicados.
- Opciones de despliegue: llamp.cpp (servidor multimedia), con etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| tarruda/qwen3-tts-gguf (0,6B) | 602.341.376 | no disponible | Apache 2.0 | GGUF | Hugging Face, 30 descargas |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | ~0,6B | no disponible | Apache 2.0 (segun repo) | pesos originales | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | ~1,7B | no disponible | Apache 2.0 (segun repo) | pesos originales | Hugging Face |

No se dispone de datos de rendimiento comparado ni de otros modelos TTS alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La longitud de contexto y los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue.
- La clonacion por voz de referencia debe usarse solo con permiso del hablante, segun advierte la model card.
- Riesgo de alucinacion o artefactos de audio: no se documenta, pero al ser una cuantizacion Q8_0 puede introducir diferencias frente a los pesos originales; no hay evaluacion publicada.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de los modelos base de Qwen.
- El repositorio mezcla varias variantes (0,6B, 1,7B, CustomVoice, VoiceDesign) en un solo espacio de 10,4 GB; hay que seleccionar el par talker + decoder correcto y mantener ambos archivos juntos.
- Solo 30 descargas y 0 likes: no hay evidencia comunitaria de validacion en produccion.
- No se documentan sesgos conocidos ni limitaciones de idioma en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tarruda/qwen3-tts-gguf
- Proyecto Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Modelo base 0,6B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base 1,7B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelo base CustomVoice 0,6B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Modelo base CustomVoice 1,7B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Modelo base VoiceDesign 1,7B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
