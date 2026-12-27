# singgihnn/pocket-tts-coreml

## Resumen
`singgihnn/pocket-tts-coreml` es una conversión a Core ML del modelo de síntesis de voz Pocket TTS de Kyutai, orientada a la inferencia en dispositivo bajo iOS 18 o superior. El autor, singgihnn, lo publica como soporte de la aplicación Listen al-Gaib (lectura de libros en voz alta en el teléfono) y para que cualquiera pueda verificar los ficheros; no está afiliado ni respaldado por Kyutai.

El modelo original se divide en tres submodelos convertidos: el flow language model y su flow head, que operan en float16 con una única llamada por paso y el KV cache como estado de Core ML, y el decodificador Mimi, expuesto como modelo en streaming de cuatro frames por llamada. Las tres piezas se cuantizan a 8 bits (simétrica, una escala por bloque de 32), con una pérdida medida frente a la conversión sin cuantizar de coseno 0,9996 en el estado oculto del language model y 33 dB en el audio del decodificador.

La relevancia práctica es que empaqueta un TTS multilingüe (inglés, francés, alemán, español, portugués, italiano y neerlandés) en unos 131 MB base más 99 MB por idioma, con salida a 24 kHz y captura de voz mediante un encoder ONNX independiente. El repositorio agrupa 1,0 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS de Kyutai (flow language model + flow head + decodificador Mimi) convertido a Core ML con estado |
| Parametros totales | No disponible (el repo no publica el recuento agregado; el tamaño de pesos por idioma es de 99 MB) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (el modelo opera paso a paso con KV cache como estado; no se declara ventana) |
| Tipos de cuantizacion | 8 bits simétrica, una escala por bloque de 32 en flow_lm_step, flow_head y mimi_decoder; tablas y vectores en float16 y float32 |
| Idiomas soportados | Inglés, francés, alemán, español, portugués, italiano y neerlandés |
| Licencia | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | Modelos Core ML compilados (`.mlmodelc`), tablas en `.f16`/`.f32`, tokenizador JSON y encoder ONNX (`mimi_encoder.onnx`) |

## Arquitectura y entrenamiento
El modelo base es Pocket TTS de Kyutai. La conversión de singgihnn reorganiza el pipeline en cuatro componentes ejecutables en iOS: `flow_lm_step.mlmodelc` (flow language model), `flow_head.mlmodelc`, `mimi_decoder.mlmodelc` (streaming, cuatro frames por llamada) y `mimi_encoder.onnx`. Los tres primeros se compilan con `xcrun coremlcompiler`, se ejecutan en float16 por paso y llevan el KV cache y los buffers del decodificador como estado de Core ML. Además, se extraen fuera del grafo `text_table.f16` (4001 x 1024), `bos_emb.f32` (32) y `bos_before_voice.f32` (1024).

Las voces se construyen resampleando a 24 kHz una grabación y codificándola con `mimi_encoder.onnx`; el fichero resultante contiene `bos_before_voice` seguido de los latentes del encoder. La voz incluida, `voices/alba.f16` (126 x 1024 en float16), procede de `alba-mackenna/casual.wav` de `kyutai/tts-voices`, interpretada por Alba MacKenna. El encoder y el decodificador son idénticos en todos los idiomas, por lo que solo se incluye una copia; cada carpeta de idioma añade un `voice_map.f32` (1024 x 32 y 32 x 1024 en float32) que transforma una voz creada para inglés en la proyección de altavoz del idioma destino.

No se documentan en la información disponible datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO; todo ello corresponde al modelo original de Kyutai y no se detalla en esta model card.

## Capacidades
- Síntesis de voz (text-to-speech) en siete idiomas: en, fr, de, es, pt, it, nl.
- Salida de audio a 24 kHz generada por el decodificador Mimi en modo streaming.
- Condicionamiento de voz a partir de una grabación codificada con `mimi_encoder.onnx` (archivo `.f16` de latentes).
- Transferencia de voz entre idiomas mediante `voice_map.f32`: una voz en inglés puede adaptarse a los demás idiomas.
- Efecto "bos_before_voice" modelado explícitamente: la voz se inyecta tras el token de inicio.
- Sustituciones de texto específicas por idioma mediante `lang.json`.
- Ejecución local en dispositivo (CPU, GPU o Neural Engine de Apple) sin red, al ser modelos Core ML.
- No se documentan tool calling, function calling, agentes, visión, audio de entrada como ASR ni modo de razonamiento.

## Casos de uso
- Lectura de libros en voz alta en iOS: la aplicación Listen al-Gaib consume los `.mlmodelc` y el decodificador Mimi en streaming para sintetizar capítulos sin conexión, lo que encaja con el diseño de cuatro frames por llamada y estado interno.
- Aplicaciones de accesibilidad en dispositivos Apple: con 131 MB base y 99 MB por idioma, el paquete cabe en un IPA o se descarga por idioma, y la inferencia se delega al Neural Engine.
- Generación de avisos y narraciones en apps móviles multilingües: el soporte de siete idiomas con `lang.json` y `tokenizer.json` permite reutilizar el mismo flujo de audio para es, fr, de, it, pt y nl cambiando de carpeta.
- Locución con voz personalizada en inglés y transferida a otros idiomas: usando `voices/alba.f16` junto con `voice_map.f32`, un mismo timbre locuta en español o alemán sin reentrenar voces nuevas.
- Investigación sobre cuantización y despliegue en Core ML: el repositorio conserva el historial con la conversión sin cuantizar en la revisión `f2cdbfd3da80e1a886654df448d7292c317cec6e`, lo que permite reproducir las mediciones de coseno 0,9996 y 33 dB.
- Evaluación de pipelines ASR/TTS en cadena: el encoder ONNX de KevinAHM permite codificar entradas de audio de referencia y comparar voces entre exportaciones.
- Prototipado de lectura asistida en escuelas o centros de idiomas: los archivos siguen licencia CC BY 4.0, lo que permite redistribución dentro de una app con atribución a Kyutai.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Se documentan, en cambio, dos métricas de fidelidad de la cuantización frente a la conversión sin cuantizar con las mismas entradas: coseno 0,9996 en el estado oculto del language model y 33 dB en el audio del decodificador.

## Requisitos de hardware
- VRAM y memoria: el paquete base ocupa unos 131 MB y cada idioma adicional 99 MB; el repositorio completo alcanza 1,0 GB. La memoria de trabajo incluye el estado del KV cache de Core ML y los buffers del decodificador, no cuantificados en la card.
- GPU recomendadas: modelos Apple con compatibilidad Core ML (iOS 18 o superior). No se publican requisitos de GPU NVIDIA ni de CUDA.
- GPU consumer: no aplica; el destino es Apple Silicon y dispositivos iPhone/iPad. No hay un equivalente GGUF o de llama.cpp en esta conversión.
- Opciones de despliegue: Core ML nativo en iOS/macOS (los ficheros `.mlmodelc`), con el encoder ejecutado mediante ONNX Runtime (`mimi_encoder.onnx`). No se ofrecen scripts de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La arquitectura indica un paso de Core ML por llamada en el language model/flow head y cuatro frames por llamada en el decodificador, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Idiomas | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `singgihnn/pocket-tts-coreml` | 7 (en, fr, de, es, pt, it, nl) | 8 bits simetrica, bloque 32 | Core ML + ONNX | CC BY 4.0 | Repo HF, iOS 18+ |
| `kyutai/pocket-tts` | 7 | No especificada | safetensors (`.safetensors`) | CC BY 4.0 | Repo HF (modelo original) |
| `kyutai/pocket-tts-without-voice-cloning` | Ingles (version `english_2026-04`) | No especificada | safetensors | CC BY 4.0 | Repo HF (fuente para voz compartida) |
| `KevinAHM/pocket-tts-onnx` | Ingles y derivados | No especificada | ONNX | CC BY 4.0 | Repo HF, encoder reutilizado |

No se han publicado comparativas de calidad auditiva ni de inteligibilidad frente a otros TTS en la información disponible.

## Limitaciones y advertencias
- No está afiliado ni respaldado por Kyutai; cualquier integración debe indicar la procedencia de los pesos.
- La voz incluida (`alba.f16`) tiene licencia CC BY 4.0 con atribución a Alba MacKenna y a `kyutai/tts-voices`; no es una voz anónima ni libre de condiciones de atribución.
- El propio aviso de Kyutai prohíbe usos ilícitos, engañosos, impersonación o clonación sin consentimiento explícito y deja exento de responsabilidad al autor original por usos no conformes.
- La conversión está limitada a iOS 18 o superior y a Core ML; no hay ficheros GGUF, ONNX completos ni scripts de inferencia para servidores Linux con GPU.
- La cuantización de 8 bits introduce una pérdida medible (coseno 0,9996 y 33 dB); no se ha medido el impacto perceptual sobre voces no incluidas.
- Los requisitos de memoria de estado del KV cache y de los buffers del decodificador no se detallan, lo que dificulta planificar despliegues en dispositivos con poca RAM.
- El modelo ID de consola indica `language: en` en la tarjeta mientras la lista de idiomas cubre siete; conviene usar la lista completa en el parser correspondiente.
- El repositorio no publica scripts de pruebas, evaluación subjetiva (MOS) ni tiempos de inferencia; el autor advierte que el contenido se publica para su propia app y verificación.

## Enlaces
- Hugging Face: https://huggingface.co/singgihnn/pocket-tts-coreml
- Modelo base Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts
- Modelo base sin clonación de voz: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Exportación ONNX de referencia: https://huggingface.co/KevinAHM/pocket-tts-onnx
- Voces de referencia: https://huggingface.co/kyutai/tts-voices
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Revisión con la conversión sin cuantizar: https://huggingface.co/singgihnn/pocket-tts-coreml/tree/f2cdbfd3da80e1a886654df448d7292c317cec6e
