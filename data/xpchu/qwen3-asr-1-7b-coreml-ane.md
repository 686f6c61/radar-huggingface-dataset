# xpchu/Qwen3-ASR-1.7B-CoreML-ANE

## Resumen

Qwen3-ASR-1.7B-CoreML-ANE es una conversión a Core ML del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La conversión la firma el usuario xpchu y su objetivo es ejecutar tanto el codificador de audio como el decodificador de texto íntegramente en el Neural Engine (ANE) de los chips Apple, liberando la GPU y consumiendo aproximadamente un tercio de la energía que requeriría la inferencia por GPU.

El modelo parte de Qwen3-ASR-1.7B, un transformer de 1.700 millones de parámetros especializado en transcripción multilingüe, y lo empaqueta en formato Core ML compilado (`.mlmodelc`) con pesos cuantizados a int8 y cómputo en float16. El resultado ocupa 2,7 GB y está pensado para aplicaciones de subtitulado en directo en macOS e iOS sobre Apple silicon.

Su relevancia radica en que demuestra que un ASR de 1,7B puede ejecutarse de forma totalmente local en dispositivos de consumo Apple, con una velocidad de 9× tiempo real en chino sobre un M4 Pro y una tasa de error por palabra del 3,91 % en inglés, muy cercana a la variante MLX 5-bit ejecutada en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (codificador de audio + decodificador de texto de 28 capas) |
| Parametros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (prompt + audio + transcripcion, aprox. 30 s de audio) |
| Tipos de cuantizacion | int8 lineal simetrica por canal de salida; computo en float16 |
| Idiomas soportados | multilingue, chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML `.mlmodelc` compilado (encoder + decoder en 4 partes + `embeddings.bin` float16) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema del modelo base Qwen3-ASR-1.7B: un codificador de audio que procesa ventanas de 8 segundos (espectrograma log-mel de 128 bins a 16 kHz, estilo Whisper) y produce embeddings de audio de dimensión 2048, y un decodificador de texto de 28 capas con atención causal, tamaño oculto 2048 y RoPE con theta 1.000.000. El vocabulario tiene 151.936 tokens y la tabla de embeddings se distribuye como fichero binario aparte en float16.

La conversión se realizó con PyTorch 2.7 y coremltools 9 a partir de los safetensors originales. Las innovaciones técnicas de esta versión son de ingeniería de despliegue: el codificador se traza por ventana de 8 segundos con atención limitada a esa ventana; el decodificador se divide en cuatro partes para que cada una quepa en el Neural Engine; la caché KV se implementa como estado Core ML actualizado mediante una máscara `write_mask` para que la actualización también se ejecute en el ANE; y los pesos se cuantizan a int8. Para el tamaño 1,7B, la proyección down del MLP se reescala internamente para evitar desbordamientos en float16. No se dispone de información sobre el dataset de entrenamiento ni sobre fases de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe, con foco en chino e inglés.
- Transcripción con detección automática de idioma o forzado del idioma mediante tokens de prompt (`language English`, `language Chinese`, etc.).
- Procesamiento de audio en ventanas de 8 segundos con solapamiento de contexto concatenado.
- Decodificación greedy token a token hasta la etiqueta de fin de turno.
- Ejecución totalmente local en el Neural Engine, sin uso de GPU.
- Integración en aplicaciones de subtitulado en directo (caso de uso original: LiveTrans).
- No dispone de tool calling, capacidades de agente, visión ni audio generativo; es un modelo especializado exclusivamente en transcripción.

## Casos de uso

- Subtitulado en directo en macOS e iOS: el modelo procesa ventanas de 8 segundos y genera transcripciones a 9× tiempo real en chino sobre M4 Pro, lo que permite subtítulos casi instantáneos en aplicaciones como LiveTrans sin conexión a red.
- Transcripción de reuniones y notas de voz en local: con 512 tokens de contexto (unos 30 segundos por segmento), se trocea el audio en bloques y se concatenan las transcripciones, manteniendo la privacidad al no enviar audio a servidores.
- Accesibilidad para personas con discapacidad auditiva: la ejecución en el ANE con bajo consumo energético permite llevar la transcripción en un iPhone durante sesiones prolongadas sin agotar la batería.
- Traducción asistida por subtítulos: combinado con un módulo de traducción posterior, el texto transcrito sirve como entrada para pipelines de traducción en la app LiveTrans.
- Procesamiento por lotes de archivos de audio en Mac: la carga en caché del sistema (unos 2 s tras la primera compilación de 45 s) permite arrancar sesiones de transcripción masiva con latencia de inicio reducida.
- Investigación en ASR on-device: sirve como referencia reproducible para medir el impacto de la cuantización int8 y la ejecución en ANE frente a GPU (MLX 5-bit), con diferencias de WER documentadas.

## Benchmarks y rendimiento

Tasa de error por palabra (WER) en el conjunto de prueba de LiveTrans:

| Idioma | Este modelo (ANE, int8) | MLX 5-bit (GPU) |
|---|---|---|
| Ingles | 3,91 % | 3,74 % |
| Chino | 0 % | 0 % |

Rendimiento medido en Apple M4 Pro con macOS 26:

| Metrica | Valor |
|---|---|
| Transcripcion de 6,5 s de chino | 0,75 s (9× tiempo real) |
| Transcripcion de 12,4 s de ingles | 2,2 s |
| Carga inicial (compilacion ANE) | aprox. 45 s |
| Carga posterior (cache del sistema) | aprox. 2 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo especializado en ASR.

## Requisitos de hardware

- VRAM/espacio: 2,7 GB de pesos en disco; la inferencia usa la memoria unificada del chip Apple y el Neural Engine, no VRAM de GPU dedicada.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en el Neural Engine de Apple silicon.
- Cabe en dispositivos de consumo: sí, en cualquier Mac o dispositivo iOS con Apple silicon (M1 en adelante y equivalentes en iPhone/iPad).
- Sistema operativo: macOS 15+ o iOS 18+ sobre Apple silicon.
- Opciones de despliegue: Core ML (`.mlmodelc`) con runtime propio; el repositorio LiveTrans incluye una implementación completa en Swift (`NeuralDecoder.swift` y `ConvertedModels.swift`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9× tiempo real en chino y aproximadamente 5,6× en inglés sobre M4 Pro; el rendimiento depende del chip y los Neural Engines de dispositivos más antiguos son más lentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-CoreML-ANE | 1,7B | 512 tokens | Core ML int8 | Apache-2.0 | Neural Engine (Apple) |
| Qwen3-ASR-1.7B (original) | 1,7B | no disponible | safetensors | Apache-2.0 | GPU/CPU via frameworks PyTorch |
| Qwen3-ASR-1.7B MLX 5-bit | 1,7B | no disponible | MLX 5-bit | Apache-2.0 | GPU Apple (MLX) |

La comparativa se limita al ecosistema del propio modelo base, ya que en la información proporcionada no se detallan alternativas de otros fabricantes. Frente a la variante MLX 5-bit, este modelo pierde 0,17 puntos de WER en inglés (3,91 % frente a 3,74 %) a cambio de liberar la GPU y reducir el consumo energético a aproximadamente un tercio.

## Limitaciones y advertencias

- Contexto limitado a 512 tokens (unos 30 segundos de audio con su transcripción); el audio más largo debe trocearse en segmentos, lo que puede perder coherencia entre cortes.
- La velocidad depende del chip; los Neural Engines de dispositivos antiguos son notablemente más lentos.
- Nombres propios y términos poco frecuentes pueden transcribirse incorrectamente, igual que en el modelo original.
- La cobertura de idiomas documentada se limita a chino e inglés; el resto de idiomas multilingües del modelo base no está verificado en esta conversión.
- La primera carga tarda unos 45 segundos mientras macOS compila el modelo para el ANE; en producción conviene gestionar ese arranque en frío.
- Requiere macOS 15+ o iOS 18+ sobre Apple silicon; no es portable a otras plataformas.
- Licencia Apache-2.0, que permite uso comercial, pero conviene revisar los términos del modelo base Qwen3-ASR por si añaden condiciones adicionales.
- Riesgo de alucinación en pasajes de audio con ruido o silencios, comportamiento heredado del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/xpchu/Qwen3-ASR-1.7B-CoreML-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio LiveTrans (implementación Swift y herramientas de conversión): referenciado en la model card como repositorio de LiveTrans, con los ficheros `ios/LiveTrans/NeuralDecoder.swift`, `ios/LiveTransMac/ConvertedModels.swift` e `ios/tools/convert_all.py`
