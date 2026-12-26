# Skywalker0410/SkydiveDuo

## Resumen

Skydive Duo es un modelo de voz a voz en modalidad full-duplex (escucha mientras habla) publicado por el usuario Skywalker0410 el 22 de diciembre de 2026. Se construye sobre el modelo de lenguaje congelado Qwen/Qwen3.8-27B, al que se acopla una torre de voz (speech tower) mediante un mecanismo de puente latente diferenciable denominado CrossLink. Su reclamo principal es que el usuario pueda interrumpir o corregir una respuesta a mitad de ruta y el modelo ajuste el rumbo sin perder el hilo conversacional.

El planteamiento tecnico es inusual: en lugar de reentrenar el LM, mantiene sus pesos congelados y aprende unicamente proyecciones de bajo rango que inyectan y extraen estados ocultos entre corrientes. Segun la model card, en los experimentos con modelos de 27B y 313B se actualiza menos del 1 % de los parametros y los logits de texto del LM permanecen inalterados cuando la ruta de voz esta desactivada.

El release incluye tres checkpoints de voz: Skydive Duo (interaccion full-duplex), Audio MoT (reconocimiento y sintesis) y EditX (renderizado de planes de texto y continuacion de voz). El autor indica que ha cancelado la publicacion del modelo de 15B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM congelado (Qwen/Qwen3.8-27B) acoplado a torre de voz mediante puentes latentes diferenciables CrossLink de bajo rango; cuatro corrientes para full-duplex (S1, L1, L2, S2) |
| Parametros totales | No disponible (repo de 26,5 GB; modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se indica formato safetensors) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | CC0 1.0 Universal (contribuciones originales; componentes de terceros bajo sus licencias originales) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

CrossLink proyecta los estados ocultos a traves de un cuello de botella de bajo rango y los suma a la corriente receptora en cada capa acoplada. Los gradientes pueden atravesar el LM congelado para entrenar el puente. En el modelo full-duplex se reutilizan un unico LM congelado y una unica torre de voz en cuatro corrientes: S1 escucha audio entrante, L1 razona sobre el, L2 planifica la respuesta y decide cuando hablar, y S2 genera codigos de voz. Cada corriente mantiene su propio historial; ante una interrupcion del usuario, una compuerta silencia S2 mientras las cuatro historias siguen avanzando.

No se proporcionan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La card cita experimentos adicionales en vision, generacion de video y control de robots, aunque los checkpoints publicados en el repositorio son los tres de voz.

## Capacidades

- Speech-to-speech full-duplex: escucha audio mientras genera voz, con interrupciones y correcciones a mitad de respuesta.
- Reconocimiento automatico de voz (checkpoint Audio MoT).
- Sintesis de voz (text-to-speech) mediante torre de voz y codec DuoCodec.
- Audio-to-audio como pipeline principal del repositorio.
- Razonamiento transmitido a traves del puente sin transcripcion intermedia: la card relata que, con la corriente de escucha sin emitir texto, el modelo respondio "43" en voz alta a la pregunta "What is 17 plus 26?".
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, function calling ni uso agente en la informacion disponible.

## Casos de uso

- Interaccion de voz full-duplex en tiempo real: el modelo puede gestionar turnos con interrupciones del usuario, algo util en asistentes conversacionales donde el usuario corrige sobre la marcha.
- Transcripcion y sintesis en una unica tuberia: el checkpoint Audio MoT combina ASR y TTS, simplificando el despliegue de un asistente de voz en un idioma (ingles o chino).
- Pruebas de investigacion sobre acoplamiento multimodales sin reentrenar el LM: CrossLink permite experimentar con un LM congelado y actualizar menos del 1 % de los parametros, lo que reduce coste computacional frente a un fine-tuning completo.
- Prototipos de asistencia de voz con correccion en curso: el modelo puede pausar su voz, procesar una rectificacion y continuar sin perder el historial de las cuatro corrientes.
- Edicion y continuacion de planes de texto con EditX: renderizado de planes textuales y continuacion de audio a partir de estos.
- Evaluacion academica de arquitecturas de puente latente: el diseño de bajo rango inyectado por capa permite ablaciones sobre el numero de capas acopladas y el rango del puente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 26,5 GB en safetensors; la VRAM necesaria para inferencia no esta documentada.
- No se indican GPUs recomendadas ni si cabe en GPUs de consumo.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencias o throughput estimados.
- La etiqueta `inference: false` en la model card sugiere que el autor no garantiza inferencia directa mediante el pipeline automatico de Hugging Face.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion modelos equivalentes de voice-to-voice full-duplex con acoplamiento latente diferenciable para comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Solo se soportan ingles y chino; no hay soporte documentado para castellano ni otros idiomas.
- El modelo base Qwen/Qwen3.8-27B conserva sus sesgos y riesgos de alucinacion originales; el puente latente no los mitiga documentalmente.
- La licencia CC0 1.0 cubre las contribuciones originales del autor, pero "los componentes de terceros y los parametros heredados permanecen sujetos a sus terminos de licencia originales", lo que exige revisar la licencia de Qwen3.8-27B antes de uso comercial.
- La publicacion del modelo de 15B fue cancelada y sus archivos retirados del release, lo que evidencia inestabilidad en la disponibilidad del artefacto.
- No hay datos de cuantizacion, contexto maximo, latencia ni resultados de benchmark publicados, por lo que el despliegue en produccion requiere evaluacion propia.
- El uso de `inference: false` implica que no hay pipeline automatico habilitado en Hugging Face; habria que recurrir al codigo del repositorio para ejecutar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Skywalker0410/SkydiveDuo
- ModelScope: https://www.modelscope.ai/models/Skywalker0410/SkydiveDuo
- Pagina del proyecto: https://skywalker-yqz.github.io/SkydiveDuo/
- Repositorio GitHub: https://github.com/Skywalker-yqz/SkydiveDuo
- Repositorio DuoCodec: https://github.com/Skywalker-yqz/DuoCodec
- Paper (arXiv): https://arxiv.org/abs/2612.27098
- PDF del paper: https://arxiv.org/pdf/2612.27098
- Muestras de voz: https://skywalker-yqz.github.io/SkydiveDuo/#listen
- Licencia: https://huggingface.co/Skywalker0410/SkydiveDuo/blob/main/LICENSE
