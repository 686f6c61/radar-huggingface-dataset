# rasa/phonon-31m-en-onnx

## Resumen

Phonon 31M (English) en ONNX es una exportación a ONNX Runtime del modelo de text-to-speech `gradium/phonon-31m-en`, publicado por Rasa en el repositorio `rasa/phonon-31m-en-onnx`. No se trata de una conversión oficial de Gradium, sino de una exportación de terceros con licencia Apache-2.0 que añade dos capacidades sobre el modelo base: síntesis de voz en streaming por partes y marcas temporales de inicio y fin para cada palabra del texto sintetizado.

El modelo genera audio en inglés a 24 kHz y está pensado para ejecutarse enteramente en CPU, sin dependencias de PyTorch ni de Transformers: solo requiere ONNX Runtime, NumPy, tokenizers, safetensors y huggingface-hub. Con 31 millones de parámetros y un repositorio de 0,2 GB, la propuesta encaja en escenarios donde el coste y la portabilidad pesan más que la expresividad de modelos TTS de mayor tamaño.

Su relevancia radica en la combinación de latencia baja (el autor reporta 5 ms hasta el primer audio y 33 veces tiempo real en un Apple M5 Pro) con alineación a nivel de palabra, un requisito habitual en subtitulado, doblaje, lectura asistida y sistemas de voz conversacionales que necesitan sincronizar eventos de interfaz con el habla generada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone autorregresivo sobre latentes (`flow_lm.onnx`) con 6 capas, 8 cabezas y dimensión de cabeza 64, más decodificador de audio neural `mimi_decoder.onnx` con estado de streaming; cada latente representa 80 ms de audio y se decodifica a 1920 muestras a 24 kHz |
| Parámetros totales | 31M (denominación del modelo; el desglose por fichero no está detallado en la información disponible) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Prompt fijo de 125 posiciones de voz más los tokens de texto; los latentes se generan de uno en uno con caché KV persistente. No se documenta un límite explícito de tokens de texto, solo una regla de parada por EOS y un máximo de `ceil((t / 3 + 2) × 12.5)` frames para un texto de `t` tokens |
| Tipos de cuantización | Pesos exportados en fp32 (`flow_lm.onnx` 124 MB, `mimi_decoder.onnx` 41 MB). No se listan versiones cuantizadas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnxruntime`) más `tokenizer.json`, safetensors para la carga de voces y un `phonon.json` con la configuración del runtime |

## Arquitectura y entrenamiento

La exportación divide la inferencia en dos grafos ONNX. `flow_lm.onnx` integra el backbone, la cabeza flow y la cabeza de fin de discurso (EOS). Respeta un esquema de tokens con posiciones especiales: el id 5 marca posiciones de voz, el id 4 marca la primera posición de audio y el id 6 marca la posición de latente. La primera llamada recibe el prompt completo (125 posiciones de voz, los tokens de texto y el id 4); cada llamada posterior añade una sola posición con id 6. La llamada devuelve `next_latent` (vector de 32 dimensiones), `audio_latent`, `eos_logit`, una señal `alignment` tomada de la atención de la capa 3, cabeza 0, y el nuevo caché KV `present.{0-5}.key` / `present.{0-5}.value` con forma `[1, 8, p + n, 64]`.

`mimi_decoder.onnx` convierte latentes en audio de 24 kHz con estado persistente entre llamadas (`state.*` como entrada y `next_state.*` como salida), de modo que cada invocación decodifica solo los latentes nuevos. La decodificación en streaming es equivalente a decodificar todos los latentes de una vez dentro del redondeo de float32, con una relación señal-ruido superior a 110 dB. El fin de discurso se decide con una regla heurística: parada tras el primer frame con `eos_logit` superior a 4.0, más 3 frames para textos de cuatro palabras o menos y 1 frame para textos más largos. El ruido gaussiano multiplicado por √0.3 se inyecta en la generación; con ceros la síntesis es determinista.

La información proporcionada no detalla datos de entrenamiento del modelo base (composición del corpus, número de tokens, uso de RLHF o DPO). Las marcas temporales de palabra se obtienen sin cabeza dedicada: `phonon_timing.py` transforma las filas de atención de la capa 3, cabeza 0, que siguen el token que el modelo está pronunciando con un desfase aproximado de 3 frames respecto al audio de ese token.

## Capacidades

- Síntesis de voz en inglés a 24 kHz, en mono, en formato float32.
- Inferencia en streaming: el audio se emite por partes a medida que se generan los latentes, sin esperar a completar la frase.
- Marcas temporales de inicio y fin por palabra (`start_s`, `end_s`) emitidas como eventos junto a los fragmentos de audio.
- Ejecución exclusiva en CPU mediante ONNX Runtime, sin PyTorch ni Transformers.
- Reutilización del caché de voz: el caché KV de las 125 posiciones de voz se calcula una vez por voz y se reutiliza para todos los textos.
- Selección de voz mediante `load_voice()` (voz por defecto "Hadley") o identificadores de voz inglesa de `gradium/phonon-voices`, descargados de forma independiente.
- Generación determinista opcional pasando ruido a ceros.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Atención al cliente con respuesta vocal inmediata: el streaming permite empezar a reproducir audio 5 ms después de la llamada en el hardware de referencia, lo que reduce la percepción de espera en agentes de voz sobre CPU y evita el coste de GPU en el borde.
- Subtitulado y karaoke automático: los eventos de inicio y fin por palabra permiten resaltar el texto sincronizado con el audio sin un paso adicional de alineación forzada.
- Doblaje y locución para vídeo: la generación de audio en partes facilita la integración con pipelines de edición donde el audio debe llegar en tiempo real al mezclador.
- Lectura asistida y accesibilidad: el modelo cabe en un repositorio de 0,2 GB y corre en CPU, por lo que puede distribuirse dentro de aplicaciones de escritorio o móviles que lean contenido en inglés con resaltado de palabra.
- Sistemas de megafonía y avisos dinámicos: con 33 veces tiempo real en M5 Pro, un único núcleo puede generar avisos de texto variable a demanda sin infraestructura de GPU.
- Prototipado de interfaces conversacionales: al eliminar PyTorch y Transformers, el runtime se integra en servicios ligeros con dependencias mínimas (`onnxruntime`, `numpy`, `tokenizers`, `safetensors`, `huggingface-hub`).
- Pruebas de regresión y evaluación de TTS: el modo determinista con ruido a ceros permite comparar salidas bit a bit dentro del redondeo de float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento aportados por el autor son de inferencia en CPU: en un Apple M5 Pro, el primer audio llega 5 ms después de la llamada y la velocidad es de 33 veces tiempo real. No hay cifras de MOS, WER ni comparativas con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo documentado; el modelo está pensado para CPU. Los pesos suman unos 165 MB en fp32 (124 MB `flow_lm.onnx` + 41 MB `mimi_decoder.onnx`), más el tokenizador, la configuración y el caché KV.
- GPU recomendadas: no se documenta una ruta GPU; el autor valida el modelo en CPU.
- Cabe en hardware de consumo: sí, en CPU de consumo; el autor reporta 33 veces tiempo real en un Apple M5 Pro. No se aportan datos para otras CPU.
- Opciones de despliegue: ONNX Runtime con el runtime propio `phonon_onnx.py` y `phonon_timing.py` (o copiando ambos ficheros a otro proyecto uv y añadiendo las dependencias con `uv add`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5 ms hasta el primer audio y 33x tiempo real en Apple M5 Pro según el autor; sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rasa/phonon-31m-en-onnx` | 31M | Streaming por latentes de 80 ms, marcas de palabra | 5 ms al primer audio y 33x RT en Apple M5 Pro (CPU) | Apache-2.0 | ONNX en Hugging Face |
| `gradium/phonon-31m-en` | 31M | Modelo base; el export añade streaming y marcas de palabra | No disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base) |
| Otras alternativas TTS en inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye otros modelos comparables de la misma categoría; la única referencia directa es el modelo base `gradium/phonon-31m-en`, del que esta exportación deriva.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay soporte multilingüe documentado.
- Es una exportación de terceros (Rasa), no oficial de Gradium; la fidelidad frente al modelo base se respalda con el script de comprobación incluido en `export/`, pero no hay garantía de soporte por parte del autor original.
- Las voces no están incluidas en el repositorio: `load_voice()` descarga de `gradium/phonon-voices`, lo que introduce una dependencia de red en el primer uso y requiere revisar la licencia de las voces por separado.
- La parada de la síntesis depende de una heurística sobre `eos_logit` (umbral 4.0 más un número fijo de frames), por lo que textos muy cortos o muy largos pueden requerir ajuste.
- Las marcas temporales se derivan de la atención de una capa y cabeza concretas (capa 3, cabeza 0) y de un desfase aproximado de 3 frames; son aproximadas y no se reporta su error frente a una alineación de referencia.
- No hay datos publicados de calidad subjetiva (MOS) ni de inteligibilidad (WER), ni evaluación de sesgos o de riesgo de alucinación en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de las voces externas y de cualquier dato de entrenamiento del modelo base, no detallados aquí.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por parte de la comunidad.
- Todos los pesos se distribuyen en fp32; no se ofrecen variantes cuantizadas, lo que limita la reducción de huella si se necesita.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rasa/phonon-31m-en-onnx
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Voces: https://huggingface.co/gradium/phonon-voices
- Documentación de uv: https://docs.astral.sh/uv/
