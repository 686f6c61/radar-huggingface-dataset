# suatkocar/Pathumma-stt-th-fastconformer-rnnt-large-GGUF

## Resumen

Pathumma STT FastConformer RNNT Large (TH) es un modelo de reconocimiento automático del habla (ASR) para tailandés desarrollado por NECTEC (Wayupuk Sommuang, Siwakorn Kaewwichai, Sakson Bunta y Pattara Tipaksorn). Esta ficha concreta es una conversión a GGUF realizada por el usuario `suatkocar` para el runtime `transcribe.cpp`, pensada para ejecutar dictado en local en un Mac sin conexión a internet; la aplicación Talkzz la utiliza para transcripción de voz.

El modelo original parte de `stt_en_fastconformer_transducer_large` de NVIDIA (CC BY 4.0) y fue entrenado posteriormente para tailandés. La conversión no añade entrenamiento: únicamente reescribe los parámetros del checkpoint `.nemo` en formato GGUF y cuantiza las matrices grandes a 8 bits (Q8_0), reduciendo el repositorio a 0,1 GB con un único archivo de 137 MB.

Su relevancia radica en que permite desplegar ASR tailandés en hardware de consumo sin dependencias de nube, con un formato estándar (GGUF) compatible con runtimes de inferencia locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador RNNT (transducer) |
| Parametros totales | 115.422.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; la ventana depende del audio de entrada) |
| Tipos de cuantizacion | Q8_0 (8 bits en las matrices grandes) |
| Idiomas soportados | tailandés (`th`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (`pathumma-thai-fastconformer-Q8_0.gguf`, 137 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, un encoder basado en atención con downsampling agresivo, combinado con un decodificador RNNT (Recurrent Neural Network Transducer) para transcripción secuencia a secuencia. Esta combinación es habitual en ASR por su capacidad de alineamiento monotónico y su eficiencia en inferencia en streaming o por lotes.

El modelo base de NVIDIA `stt_en_fastconformer_transducer_large` fue adaptado y entrenado para tailandés por NECTEC, pero esta versión GGUF no añade entrenamiento adicional: solo convierte los pesos del checkpoint original (commit `c9074ec1`) y redondea las matrices grandes a 8 bits. No se dispone de información sobre el número de tokens de audio, la composición del dataset, ni si hubo técnicas de ajuste adicionales como RLHF o DPO.

## Capacidades

- Transcripción automática de voz a texto en tailandés.
- Inferencia local sin conexión, a través de `transcribe.cpp`.
- Formato GGUF optimizado para ejecución en CPU y Apple Silicon (Mac).
- Entrada de audio en WAV, 16 kHz, mono.
- No se documentan capacidades de diarización, detección de idioma, puntuación automática ni timestamps a nivel de palabra.
- No se documentan tool calling, agentes ni modos multimodales.

## Casos de uso

- Dictado en escritorio en Mac: integración en aplicaciones de escritura por voz usando el binario `transcribe-cli` de `transcribe.cpp` y el modelo GGUF, sin conexión a internet.
- Transcripción de reuniones en tailandés: procesado local de grabaciones WAV de 16 kHz mono con una latencia dependiente del hardware; adecuado cuando no se puede enviar audio a la nube por privacidad.
- Subtitulado offline: generación de transcripciones para vídeo grabado en tailandés antes de aplicar subtítulos, aprovechando la velocidad del decoder RNNT.
- Atención al cliente en tailandés con despliegue en borde: transcripción inicial de llamadas grabadas en un dispositivo local antes de enviar solo texto al backend de gestión.
- Investigación en ASR tailandés: uso como línea base cuantizada para evaluar calidad frente al checkpoint `.nemo` original con un consumo de memoria muy reducido.
- Aplicaciones móviles o portátiles con recursos limitados: al ocupar 137 MB en disco y 8 bits por parámetro, puede ejecutarse en dispositivos con poca memoria, lo que facilita la integración en apps de toma de notas.
- Archivado histórico de audio en tailandés: transcripción por lotes de grabaciones antiguas conservadas en WAV mono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser Q8_0, los pesos ocupan aproximadamente 0,1 GB; con overhead del runtime, se recomienda al menos 0,5–1 GB de memoria libre.
- GPU recomendadas: no hay recomendaciones oficiales; el modelo está pensado para ejecución en CPU y Apple Silicon mediante `transcribe.cpp`, aunque puede ejecutarse en cualquier GPU compatible con el runtime.
- Cabe en consumer GPU: sí, con margen amplio, incluido en portátiles sin GPU discreta.
- Opciones de despliegue: `transcribe.cpp` (versión 0.6.0) para Mac, con `transcribe-cli`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no es un LLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma STT FastConformer RNNT Large (GGUF, esta ficha) | FastConformer + RNNT | 115,4 M | no disponible | CC BY 4.0 | GGUF para `transcribe.cpp` |
| Pathumma STT FastConformer RNNT Large (original) | FastConformer + RNNT | 115,4 M | no disponible | CC BY 4.0 | `.nemo` |
| `stt_en_fastconformer_transducer_large` (NVIDIA) | FastConformer + RNNT | no disponible | no disponible | CC BY 4.0 | disponibilidad del modelo base de NVIDIA |

El único comparable directo del mismo tamaño y tarea es el checkpoint `.nemo` original de NECTEC; esta versión GGUF añade portabilidad y cuantización Q8_0 a coste de una posible pérdida leve de precisión no medida.

## Limitaciones y advertencias

- Solo soporta tailandés; el resultado con otros idiomas no está garantizado.
- Al no haber sido evaluado en los benchmarks publicados en esta ficha, el impacto de la cuantización Q8_0 frente al `.nemo` original es desconocido.
- Requiere el runtime `transcribe.cpp` 0.6.0; no hay compatibilidad documentada con otros runtimes de GGUF como `llama.cpp`.
- Los atributos de autoría (NECTEC, autores originales y NVIDIA) deben conservarse en la redistribución según CC BY 4.0; el uso comercial está permitido siempre que se cite correctamente.
- Riesgo de alucinación y errores de transcripción en audio con ruido, múltiples hablantes o acentos no cubiertos por el entrenamiento original del modelo.
- No se dispone de información sobre sesgos ni sobre el conjunto de validación del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/suatkocar/Pathumma-stt-th-fastconformer-rnnt-large-GGUF
- Modelo base original: https://huggingface.co/nectec/Pathumma-stt-th-fastconformer-rnnt-large
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Scripts de conversión: https://github.com/suatkocar/Talkzz-models/tree/main/make
- Issues de la conversión: https://github.com/suatkocar/Talkzz-models/issues
- Aplicación Talkzz: https://talkzz.app
