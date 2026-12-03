# sdquang75/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-GGUF

## Resumen

Este repositorio contiene una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue`, un fine-tuning en japonés del modelo `nvidia/nemotron-3.5-asr-streaming-0.6b` desarrollado originalmente por NVIDIA. DeNA adaptó el modelo base para transcripción de diálogo hablado en japonés, y el usuario `sdquang75` ha generado esta versión cuantizada en Q8_0 (812.869.344 bytes) pensada para ejecutarse con NVIDIA NeMo-Speech.cpp sin necesidad de Python ni de un toolkit CUDA.

El modelo resuelve el problema de la transcripción en streaming de audio en japonés con baja latencia, empleando una arquitectura RNNT (Recurrent Neural Network Transducer) cache-aware que permite procesar fragmentos de audio de forma incremental. Con 648.268.960 parámetros, está pensado para despliegue en CPU, Vulkan o CUDA, lo que lo hace adecuado para aplicaciones de subtitulado en vivo como LiveTranscript, la app de captioning en tiempo real que lo utiliza.

La relevancia de esta ficha radica en que es una de las pocas alternativas de ASR en japonés con licencia OpenMDW 1.1 (permisiva para uso comercial) y con soporte de streaming nativo, lo que facilita su integración en productos de transcripción en tiempo real. Al estar en GGUF, se puede ejecutar en hardware de consumo sin dependencias pesadas, algo poco habitual en modelos ASR de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) cache-aware, streaming |
| Parámetros totales | 648.268.960 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en chunks; right context recomendado de 13 frames ≈ 1,12 s) |
| Tipos de cuantización | Q8_0 (matrices grandes a 8 bits con escala por bloque de 32 pesos; convoluciones pointwise RNNT cache-aware en F16; tensores pequeños en F32) |
| Idiomas soportados | Japonés (ja) |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | GGUF (archivo `nemotron-3.5-asr-streaming-0.6b-ja-dialogue.q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es un RNNT (Recurrent Neural Network Transducer) con mecanismo cache-aware, diseñado específicamente para reconocimiento de voz en streaming. La arquitectura RNNT combina un encoder acústico, un predictor (decoder) y una red de unión (joint network), lo que permite decodificación incremental sin necesidad de segmentar el audio en utterances completas. El calificativo "cache-aware" indica que el modelo mantiene estado entre chunks de audio, lo que reduce el coste computacional y permite latencias bajas en transcripción continua.

El modelo base fue desarrollado por NVIDIA (`nvidia/nemotron-3.5-asr-streaming-0.6b`) y posteriormente fine-tuneado por DeNA para diálogo hablado en japonés, dando lugar a `dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue` (revisión `066a05795cf1286cf4ecb14a0bc9d449c1390ea9`). Esta conversión GGUF solo modifica el formato y la precisión de los pesos (a Q8_0), manteniendo intactos los pesos, el entrenamiento y la evaluación originales. No se dispone de información sobre el número de tokens de audio utilizados en el entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que esos detalles corresponden a las model cards de DeNA y NVIDIA, no incluidas en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en japonés, con soporte de streaming incremental.
- Transcripción de diálogo hablado (fine-tuning específico para conversación, no solo lectura de texto).
- Decodificación RNNT con cache-aware, que permite mantener contexto entre chunks de audio.
- Endpointing (detección de fin de turno) integrado en la CLI de NeMo-Speech.cpp.
- Ejecución en CPU, Vulkan o CUDA sin Python ni toolkit CUDA.
- Ajuste del right context para equilibrar latencia y precisión (recomendado 13 frames ≈ 1,12 s).
- No se ha documentado soporte de tool calling, agentes, visión ni audio más allá del ASR.
- Capacidad multilingüe limitada al japonés (etiqueta `ja`).

## Casos de uso

- Subtitulado en vivo de reuniones y videollamadas en japonés: el modelo procesa audio en streaming con chunks de ~1,12 s, lo que permite generar subtítulos con latencia baja y mantener el contexto entre fragmentos gracias al mecanismo cache-aware. Es adecuado para integrarse en apps como LiveTranscript.
- Transcripción de atención al cliente: al estar fine-tuneado para diálogo hablado, maneja conversaciones multi-turno en japonés mejor que modelos entrenados solo con lectura de texto, lo que mejora la precisión en centros de llamadas.
- Generación de actas de reuniones: la CLI `nemo-speech transcribe` con `--endpointing` permite segmentar automáticamente turnos de habla y producir transcripciones estructuradas sin post-procesado complejo.
- Accesibilidad para personas sordas o con discapacidad auditiva: el despliegue en CPU o Vulkan permite ejecutar el modelo en portátiles sin GPU dedicada, facilitando subtitulado local en tiempo real.
- Transcripción offline en dispositivos sin Python: al ser GGUF y ejecutarse con NeMo-Speech.cpp, se puede integrar en aplicaciones de escritorio o sistemas embebidos que no dispongan de entorno Python ni CUDA.
- Análisis de grabaciones de audio en japonés: el modelo puede transcribir archivos WAV completos con `--stream` o sin él, sirviendo como base para pipelines de indexación de audio, búsqueda por voz o moderación de contenido.
- Prototipado rápido de ASR en japonés: al ser un único archivo GGUF de ~813 MB, se puede descargar y probar en minutos con un solo comando, lo que acelera la evaluación frente a modelos que requieren entornos complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que en una prueba corta de lectura de texto, chunks más pequeños (160 ms, 560 ms) perdían ocasionalmente una frase completa, tanto con esta conversión GGUF como con el `.nemo` original en NeMo, por lo que se recomienda un right context de 13 (1,12 s). No se proporcionan métricas como WER, MMLU, HumanEval ni GSM8K, que por otra parte no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q8_0 ocupa 812.869.344 bytes (~813 MB); en inferencia se necesita aproximadamente 1 GB de memoria (RAM o VRAM) para los pesos, más overhead del runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA o Vulkan; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, por el tamaño reducido (~813 MB) es viable en GPUs de consumo con al menos 1-2 GB de memoria libre, aunque no se detallan modelos concretos.
- Opciones de despliegue: NVIDIA NeMo-Speech.cpp (v0.3.0 o superior), con soporte de CPU, Vulkan y CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato/runtime.
- Latencia y throughput: no disponibles. La model card solo indica que un right context de 13 (1,12 s) es el recomendado para equilibrar latencia y precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| sdquang75/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-GGUF (este) | 648.268.960 | Streaming, right context 13 ≈ 1,12 s | Japonés | OpenMDW 1.1 | GGUF Q8_0 |
| dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue (base) | No disponible | Streaming | Japonés | OpenMDW 1.1 | .nemo |
| nvidia/nemotron-3.5-asr-streaming-0.6b (base original) | No disponible | Streaming | No disponible | OpenMDW 1.1 | No disponible |

No se dispone de información sobre otros modelos ASR comparables (p. ej. Whisper, Conformer) en la documentación proporcionada, por lo que no se incluyen en la tabla para no inventar datos.

## Limitaciones y advertencias

- El modelo solo soporta japonés; no es multilingüe.
- Al ser una conversión GGUF, los pesos, el entrenamiento y la evaluación son responsabilidad de DeNA y NVIDIA; esta conversión solo cambia formato y precisión, por lo que los sesgos y limitaciones del modelo original se mantienen.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones incorrectas, especialmente con audio ruidoso, acentos marcados o vocabulario especializado; no se han publicado tasas de error en la información disponible.
- Chunks demasiado pequeños (160 ms, 560 ms) pueden perder frases completas, según la prueba corta reportada; se recomienda right context de 13.
- La licencia OpenMDW 1.1 debe revisarse en el archivo LICENSE del repositorio para confirmar las condiciones exactas de uso comercial; la model card indica que es la misma que la de los modelos base.
- No se documentan limitaciones específicas de sesgo demográfico o dialectal en la información proporcionada.
- El repositorio tiene 0 likes y 293 descargas, lo que sugiere una adopción limitada; no hay garantía de mantenimiento o soporte por parte del autor de la conversión.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/sdquang75/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-GGUF
- Modelo base fine-tuneado por DeNA: https://huggingface.co/dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue
- Modelo original de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Runtime NVIDIA NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Licencia OpenMDW 1.1: https://huggingface.co/sdquang75/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-GGUF/blob/main/LICENSE
