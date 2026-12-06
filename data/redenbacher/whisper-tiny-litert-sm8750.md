# redenbacher/whisper-tiny-litert-sm8750

## Resumen

Whisper Tiny para la NPU del Snapdragon 8 Elite es una compilación ahead-of-time del modelo de reconocimiento automático del habla Whisper Tiny de OpenAI, empaquetada en formato LiteRT (TFLite) para ejecutarse íntegramente en la unidad de procesamiento neuronal (NPU) del SoC Qualcomm SM8750. Lo publica el usuario redenbacher a partir del artefacto `whisper_tiny_30s_f32.tflite` del repositorio litert-community/whisper-tiny, sin modificar los pesos ni las firmas de entrada y salida del modelo original.

El interés de esta ficha no reside en el modelo lingüístico en sí, sino en el proceso de compilación: se ha utilizado el plugin compilador de Qualcomm incluido en LiteRT 2.4.1 junto con QAIRT 2.52, aplicando un parche al plugin para corregir un error en la disposición de las convoluciones temporales que producía transcripciones incorrectas en el dispositivo. El resultado es un artefacto de aproximadamente 0,1 GB que ejecuta todas las operaciones en la NPU mediante el runtime QNN 2.52.

Se trata de un modelo de nicho orientado al despliegue en dispositivos móviles con hardware Qualcomm, no de un modelo de propósito general. Su relevancia está en demostrar que es posible llevar ASR de baja latencia a la NPU de un teléfono de gama alta: en un Galaxy Z Fold7, un clip de 74 segundos en inglés se transcribió en 6,1 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny de OpenAI), compilado para NPU Qualcomm |
| Parametros totales | no disponible (Whisper Tiny: aproximadamente 39 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (arquitectura Whisper) |
| Tipos de cuantizacion | pesos en float32 (artefacto `f32`); no se documentan otras variantes |
| Idiomas soportados | no disponible en la informacion proporcionada (Whisper original: multilingue) |
| Licencia | Apache 2.0 (compilacion); pesos originales bajo MIT |
| Formato de pesos | LiteRT / TFLite compilado (`.tflite` con plugin Qualcomm), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Tiny de OpenAI: un transformer encoder-decoder con atención estándar que procesa espectrogramas Mel de audio en ventanas de 30 segundos y genera tokens de texto. Este repositorio no entrena ni afina el modelo; parte del artefacto `whisper_tiny_30s_f32.tflite` de litert-community (revisión `9d0bc311c487b282cd37dc846a0a75624e0bcd74`) y lo recompila para el SoC SM8750.

La innovación técnica está en la compilación: se emplea LiteRT 2.4.1 con su plugin compilador de Qualcomm y QAIRT 2.52, invocando `apply_plugin_main` con `--soc_manufacturer=Qualcomm --soc_model=SM8750`. El plugin fue parcheado porque el compilador de Qualcomm (versiones 2.44 y 2.52) generaba convoluciones temporales incorrectas: las convoluciones escritas como kernels Kx1 sobre una entrada `[N,T,1,C]` se ejecutaban usando solo el valor central del kernel, lo que producía texto erróneo en el teléfono. El parche reconstruye esas operaciones como 1xK sobre `[N,1,T,C]` entre dos reshapes. Los pesos no se modifican. La inferencia se realiza con `CompiledModel` de LiteRT sobre la NPU mediante el runtime QNN 2.52.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio en inglés, con ventanas de 30 segundos por segmento.
- Transcripción de audio a texto ejecutada íntegramente en la NPU del Snapdragon 8 Elite, sin uso de CPU ni GPU para las operaciones del modelo.
- Firmas de entrada y salida (`encode` y `decode`) idénticas al artefacto LiteRT original, lo que facilita la integración con pipelines existentes.
- Capacidad multilingüe: no confirmada en la información proporcionada para este artefacto concreto; el Whisper original es multilingüe, pero la model card solo documenta una prueba con audio en inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en tiempo casi real en aplicaciones móviles: con 6,1 s para un clip de 74 s en un Galaxy Z Fold7, el modelo es adecuado para dictado y subtitulado diferido en apps Android que aprovechen la NPU.
- Procesamiento de audio sin conexión: al ejecutarse en la NPU local, permite transcribir notas de voz y reuniones sin enviar datos a la nube, útil por privacidad y consumo de red.
- Subtitulado de vídeos cortos en el dispositivo: la ventana de 30 s por segmento encaja con clips de redes sociales y grabaciones de voz de mensajería.
- Integración en asistentes de voz embebidos: la baja latencia en NPU permite encadenar transcripción y respuesta en un mismo dispositivo sin round-trip a servidores.
- Accesibilidad: generación de subtítulos automáticos para personas con discapacidad auditiva en aplicaciones Android sobre hardware Snapdragon 8 Elite.
- Evaluación de pipelines LiteRT/QNN: sirve como referencia para desarrolladores que quieran compilar otros modelos LiteRT para la NPU SM8750 y validar el flujo con QAIRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es una medición de latencia en dispositivo:

| Medicion | Valor |
|---|---|
| Dispositivo | Samsung Galaxy Z Fold7 (Snapdragon 8 Elite) |
| Duracion del audio | 74 s (ingles) |
| Tiempo de transcripcion | 6,1 s |
| Factor de tiempo real aproximado | aproximadamente 12x |

## Requisitos de hardware

- Hardware objetivo: NPU del Qualcomm Snapdragon 8 Elite (SM8750) exclusivamente; el artefacto está compilado para ese SoC concreto.
- Runtime necesario: LiteRT con `CompiledModel` y Qualcomm QNN 2.52.
- VRAM: no aplica; el modelo se ejecuta en la NPU del SoC móvil, no en GPU de escritorio.
- GPU recomendadas: no aplica para este artefacto; no está pensado para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no; el binario compilado no es portable a otras plataformas sin recompilación.
- Opciones de despliegue: LiteRT con el plugin Qualcomm y QNN 2.52 en Android; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,1 s para 74 s de audio en Galaxy Z Fold7 (aproximadamente 12x tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redenbacher/whisper-tiny-litert-sm8750 | aproximadamente 39 M (Whisper Tiny) | 30 s por segmento | LiteRT compilado para NPU SM8750 | Apache 2.0 (MIT en pesos) | Hugging Face, 0 descargas |
| litert-community/whisper-tiny | aproximadamente 39 M | 30 s por segmento | LiteRT / TFLite (`whisper_tiny_30s_f32.tflite`) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | aproximadamente 39 M | 30 s por segmento | PyTorch / safetensors | MIT | Hugging Face, ampliamente utilizado |

La diferencia frente a los dos anteriores es exclusivamente el backend de ejecución: este artefacto está compilado para la NPU SM8750 con un plugin parcheado, mientras que los otros son portables o requieren conversión adicional.

## Limitaciones y advertencias

- Dependencia total de hardware: solo funciona en el Snapdragon 8 Elite (SM8750); no es portable a otros SoC, GPU o CPU sin recompilación.
- Precisión de transcripción no evaluada: la model card no publica métricas WER ni comparaciones con el modelo original, solo una prueba cualitativa en inglés.
- Idiomas: aunque Whisper es multilingüe, no se confirma que este artefacto conserve todas las lenguas; la única prueba documentada es en inglés.
- Riesgo de alucinación: inherente a los modelos Whisper, especialmente en segmentos con silencio o ruido; no se documentan mitigaciones específicas.
- Sesgos: no se documentan análisis de sesgos para este artefacto; hereda los del modelo Whisper Tiny original.
- Licencia: Apache 2.0 para la compilación y MIT para los pesos, lo que permite uso comercial, pero conviene verificar las condiciones del plugin Qualcomm y del runtime QNN.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día; no hay evidencia de uso en producción ni mantenimiento continuado.
- El parche al plugin compilador no está publicado como parche independiente en la información disponible, lo que dificulta reproducir la compilación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redenbacher/whisper-tiny-litert-sm8750
- Artefacto LiteRT de origen: https://huggingface.co/litert-community/whisper-tiny
- Repositorio original de Whisper: https://github.com/openai/whisper
- Licencia MIT de Whisper: https://github.com/openai/whisper/blob/main/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
