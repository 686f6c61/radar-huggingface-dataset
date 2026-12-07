# xpchu/Qwen3-ASR-0.6B-CoreML-ANE

## Resumen

Qwen3-ASR-0.6B-CoreML-ANE es una conversion a Core ML del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y portado por el usuario xpchu. El objetivo del port es ejecutar tanto el codificador de audio como el decodificador de texto integramente en la Apple Neural Engine (ANE), liberando la GPU y consumiendo aproximadamente un tercio de la energia que requeriria la inferencia en GPU. Esta pensado para LiveTrans, una aplicacion de subtitulado y traduccion en vivo para macOS, iOS, Windows y Android.

El modelo base es un transformer de 0,6 mil millones de parametros especializado en transcripcion multilingue (chino e ingles declarados), con una ventana de contexto de 512 tokens que cubre unos 30 segundos de audio junto con su transcripcion. La conversion mantiene la licencia Apache-2.0 del original y emplea pesos cuantizados a int8 con computo en float16.

Su relevancia radica en que demuestra que un modelo ASR de tamano medio puede desplegarse en dispositivos Apple consumer con latencia muy baja (13x tiempo real en chino sobre un M4 Pro) sin depender de la nube ni de la GPU, lo que habilita subtitulado en vivo y privacidad por diseno en aplicaciones de escritorio y moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ASR); encoder de audio + decodificador de texto de 28 capas, exportado a Core ML |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (prompt + audio + transcripcion), ~30 s de audio |
| Tipos de cuantizacion | Pesos int8 (simetrica lineal, por canal de salida); computo float16 |
| Idiomas soportados | Multilingue; chino (zh) e ingles (en) declarados explicitamente |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML `.mlmodelc` compilado (stateful decoder), mas `embeddings.bin` en float16 y tokenizer JSON |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno encoder-decoder del Qwen3-ASR original: un codificador de audio que procesa ventanas de 8 segundos (espectrograma log-mel de 128 bins a 16 kHz, estilo Whisper, con salto de 10 ms) y produce embeddings de audio de dimension 1024, y un decodificador de texto de 28 capas con atencion causal y RoPE (theta = 1.000.000) que genera la transcripcion token a token. En la conversion, el codificador se traza por ventana de 8 segundos con atencion limitada a esa ventana, y el decodificador se divide en dos partes que comparten una unica cache KV implementada como estado de Core ML, actualizada mediante una mascara `write_mask` para que la actualizacion tambien se ejecute en la ANE.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original uso RLHF o DPO; esos detalles corresponden a la model card del modelo base Qwen3-ASR-0.6B, no incluida aqui. La innovacion tecnica destacable del port es la fragmentacion del decodificador en partes que caben en la Neural Engine, la gestion de la cache KV como estado nativo de Core ML y la cuantizacion int8 por canal, ademas de un reescalado interno de la proyeccion down del MLP en la variante de 1,7B para evitar desbordamientos en float16.

## Capacidades

- Reconocimiento automatico del habla (ASR) en chino e ingles, con soporte multilingue declarado.
- Transcripcion con deteccion o forzado de idioma mediante tokens de control (`language English`, `language Chinese`, etc.) y token `<asr_text>`.
- Procesamiento de audio por ventanas de 8 segundos, con concatenacion de embeddings para audio mas largo.
- Generacion autoregresiva codiciosa (greedy) hasta el token de fin `<|im_end|>`.
- Ejecucion integra en Apple Neural Engine (encoder y decoder), sin uso de GPU.
- Integracion en aplicaciones de subtitulado en vivo y traduccion (proyecto LiveTrans).
- No se documentan capacidades de tool calling, agentes, vision ni audio bidireccional en la informacion disponible.

## Casos de uso

- Subtitulado en vivo en macOS e iOS: el modelo transcribe ventanas de 8 segundos con latencia de 0,5 s para 6,5 s de audio en chino (13x tiempo real en M4 Pro), lo que permite generar subtitulos casi en tiempo real dentro de una app nativa.
- Traduccion asistida en tiempo real: combinado con un modulo de traduccion en la app LiveTrans, la transcripcion se produce en el dispositivo y se traduce despues, manteniendo el audio fuera de la nube.
- Actas y notas de reunion en local: al ejecutarse en la ANE sin GPU, se puede transcribir audio grabado por segmentos de hasta 30 segundos en portatiles Apple sin agotar la bateria.
- Accesibilidad para personas sordas o con discapacidad auditiva: subtitulos en directo en dispositivos consumer con privacidad por diseno, al no requerir envio de audio a servidores.
- Transcripcion de contenido multimedia offline: procesamiento por lotes de ficheros de audio o video divididos en fragmentos de 8 segundos, aprovechando el bajo consumo energetico del port.
- Prototipado de ASR en el borde (edge): servir como referencia de implementacion Core ML (Swift, `NeuralDecoder.swift`) para equipos que quieran portar otros modelos ASR a la ANE.
- Aplicaciones de dictado en iPhone o iPad: integracion en apps de iOS 18+ con inferencia local y sin coste de API.

## Benchmarks y rendimiento

Tasa de error de palabra (WER) en el conjunto de prueba de LiveTrans, comparada con una version MLX de 5 bits en GPU:

| Idioma | Este modelo (ANE, int8) | MLX 5-bit (GPU) |
|---|---|---|
| Ingles | 4,35 % | 4,70 % |
| Chino | 0 % | 0 % |

Rendimiento medido en un Apple M4 Pro con macOS 26:

| Metrica | Valor |
|---|---|
| Transcripcion de 6,5 s de chino | 0,50 s (13x tiempo real) |
| Transcripcion de 12,4 s de ingles | 1,4 s |
| Carga inicial (compilacion para ANE) | ~20 s |
| Carga posterior (cache del sistema) | ~1 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo ASR y no de un LLM de proposito general.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 1,1 GB; el modelo se ejecuta en la Neural Engine, por lo que no consume VRAM de GPU dedicada.
- GPU recomendadas: no aplica; el diseno busca precisamente evitar la GPU. La comparativa MLX 5-bit en GPU se ofrece solo como referencia de precision.
- Compatibilidad consumer: requiere Apple silicon con macOS 15+ o iOS 18+; medido en un Apple M4 Pro. La velocidad depende del chip y la ANE de dispositivos mas antiguos es mas lenta.
- Opciones de despliegue: Core ML nativo (`.mlmodelc`) con implementacion Swift de referencia en el repositorio LiveTrans (`ios/LiveTrans/NeuralDecoder.swift` y `ios/LiveTransMac/ConvertedModels.swift`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,50 s para 6,5 s de audio en chino y 1,4 s para 12,4 s en ingles en M4 Pro; carga inicial de ~20 s por compilacion de la ANE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-CoreML-ANE (este) | 0,6 B | 512 tokens (~30 s) | 4,35 % | Apache-2.0 | Hugging Face (Core ML) |
| Qwen3-ASR-0.6B + MLX 5-bit (GPU) | 0,6 B | 512 tokens | 4,70 % | Apache-2.0 | Hugging Face |
| Qwen3-ASR-0.6B original (PyTorch) | 0,6 B | 512 tokens | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos ASR (por ejemplo Whisper) en la informacion proporcionada; cualquier comparacion adicional se marca como no disponible.

## Limitaciones y advertencias

- Contexto limitado a 512 tokens (~30 segundos de audio con transcripcion); el audio mas largo debe dividirse en fragmentos.
- Solo se declaran chino e ingles como idiomas soportados explicitamente; el resto de idiomas multilingues no esta verificado.
- Nombres propios y terminos poco frecuentes pueden transcribirse erroneamente, igual que en el modelo original.
- La velocidad depende del chip; la Neural Engine de dispositivos mas antiguos es notablemente mas lenta.
- Requiere macOS 15+ o iOS 18+ sobre Apple silicon; no es desplegable en otras plataformas sin reconversion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos del modelo base Qwen3-ASR-0.6B para uso comercial.
- Riesgo de alucinacion inherente a los modelos generativos: en segmentos de silencio o ruido puede producir texto no presente en el audio.
- No se documentan sesgos especificos, pero al ser un modelo entrenado principalmente en chino e ingles puede rendir peor en otras variedades linguisticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xpchu/Qwen3-ASR-0.6B-CoreML-ANE
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio LiveTrans (implementacion Swift y herramientas de conversion): no se proporciona URL directa en la informacion disponible; se referencia en la model card como repositorio de LiveTrans con rutas `ios/LiveTrans/NeuralDecoder.swift`, `ios/LiveTransMac/ConvertedModels.swift` e `ios/tools/convert_all.py`.
- Descarga via CLI: `hf download xpchu/Qwen3-ASR-0.6B-CoreML-ANE --local-dir qwen3-asr-0.6b`
