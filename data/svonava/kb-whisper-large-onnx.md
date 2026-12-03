# svonava/kb-whisper-large-onnx

## Resumen

svonava/kb-whisper-large-onnx es una conversión a ONNX del modelo KBLab/kb-whisper-large, un sistema de reconocimiento automático del habla (ASR) especializado en sueco desarrollado por KBLab, el laboratorio de la Biblioteca Nacional de Suecia. El modelo original parte de la arquitectura Whisper large-v3 de OpenAI (1.550 millones de parámetros, encoder-decoder transformer) y se ha afinado sobre un corpus masivo de habla sueca. Esta versión ONNX empaqueta los pesos en formatos cuantizados listos para su ejecución en el navegador mediante Transformers.js y ONNX Runtime Web, tanto con WebGPU como con WebAssembly.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de gran tamaño íntegramente en el cliente, sin enviar audio a un servidor. El repositorio incluye variantes cuantizadas a q4f16 (para WebGPU) y uint8/q4 (para CPU/WASM), con los pesos externos fragmentados en archivos de menos de 256 MB para facilitar la descarga y el almacenamiento en caché del navegador. Se conservan las capas de alineación de atención cruzada en los índices [7, 10, 12, 13, 16, 17, 19, 21, 24, 25], lo que habilita marcas de tiempo a nivel de palabra.

El modelo cubre exclusivamente el idioma sueco y se distribuye bajo licencia Apache 2.0, la misma que el modelo original. Con 51 descargas y 2,5 GB de tamaño de repositorio, es una pieza de infraestructura más que un modelo de propósito general: su valor está en habilitar transcripción de audio sueco de alta calidad en aplicaciones web sin backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.550 millones (heredados de whisper-large-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | q4f16 (WebGPU), uint8 (encoder WASM), q4 (decoder WASM) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con archivos .onnx_data fragmentados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un transformer encoder-decoder con 1.550 millones de parámetros que procesa espectrogramas mel de 30 segundos y genera tokens de texto de forma autorregresiva. El modelo original de OpenAI se entrenó con 5 millones de horas de audio débilmente supervisado y 680.000 horas de audio etiquetado; posteriormente KBLab afinó kb-whisper-large sobre un corpus masivo de habla sueca, descrito en el artículo "Swedish Whispers; Leveraging a Massive Speech Corpus for Swedish Speech Recognition" (Interspeech 2025). No se dispone en la información proporcionada del número exacto de horas de audio sueco ni del detalle de la composición del dataset de afinamiento.

La conversión ONNX no altera la arquitectura, sino que exporta el grafo y aplica cuantización. Se generan dos rutas de ejecución: WebGPU con encoder y decoder en q4f16, y WASM/CPU con encoder en uint8 y decoder en q4. La decisión de preservar las capas de atención cruzada [7, 10, 12, 13, 16, 17, 19, 21, 24, 25] es una innovación práctica relevante: permite obtener marcas de tiempo a nivel de palabra (return_timestamps: "word") sin necesidad de un modelo de alineación separado. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Reconocimiento automático del habla en sueco, con transcripción de audio a texto.
- Marcas de tiempo a nivel de palabra gracias a las capas de alineación de atención cruzada preservadas.
- Ejecución en el navegador mediante Transformers.js, con soporte para WebGPU y WebAssembly.
- Inferencia en cliente sin envío de audio a servidores externos.
- Selección de tarea de transcripción (task: "transcribe") y de idioma (language: "sv").
- Cuantización configurable por componente (encoder_model y decoder_model_merged) para equilibrar precisión y rendimiento.
- No se mencionan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en sueco directamente en el navegador: una aplicación web puede cargar los pesos ONNX y transcribir audio en tiempo de ejecución del cliente, sin backend ni costes de servidor, usando WebGPU para acelerar la inferencia.
- Subtitulado de vídeo con marcas de tiempo por palabra: gracias a las capas de alineación preservadas, se pueden generar subtítulos sincronizados a nivel de palabra para contenido audiovisual sueco, integrándolos en reproductores web.
- Herramientas de accesibilidad para personas con discapacidad auditiva: transcripción en vivo de conversaciones o contenido multimedia sueco en una página web, con el audio procesándose localmente y sin exposición de datos sensibles.
- Aplicaciones de dictado y notas de voz: un editor web puede convertir dictado en sueco a texto en el propio dispositivo, útil en entornos con conectividad limitada o requisitos de privacidad estrictos.
- Análisis de archivos de audio periodísticos o de archivo: la Biblioteca Nacional de Suecia y medios suecos pueden transcribir entrevistas y grabaciones históricas en lotes, aprovechando la calidad del modelo afinado sobre habla sueca.
- Investigación en lingüística computacional: generación de corpus transcritos con alineación temporal por palabra para estudios de fonética, prosodia o análisis del discurso en sueco.
- Prototipado rápido de aplicaciones de voz: al ejecutarse con Transformers.js, un desarrollador puede integrar ASR sueco en una demo web en pocas líneas de JavaScript sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (word error rate), comparativas con otros modelos ni datos de latencia o throughput. El artículo de Interspeech 2025 referenciado podría contener dichos datos, pero no se ha proporcionado su contenido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los pesos cuantizados ocupan aproximadamente: decoder q4 (~798 MB sumando los cuatro fragmentos .onnx_data), decoder q4f16 (~615 MB), encoder q4f16 (~352 MB) y encoder uint8 (~614 MB).
- GPU recomendadas: no especificadas en la información disponible. Para la ruta WebGPU se requiere un navegador con soporte de WebGPU (Chrome, Edge recientes); para la ruta WASM basta con un navegador moderno con WebAssembly.
- Cabe en GPU de consumo: sí, en principio, dado que los pesos cuantizados son del orden de cientos de MB; no obstante, no se proporcionan requisitos mínimos de VRAM ni modelos concretos de GPU.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web (WebGPU o WASM). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| svonava/kb-whisper-large-onnx | 1.550 M | no disponible (30 s por segmento) | sueco | Apache 2.0 | ONNX | Hugging Face |
| KBLab/kb-whisper-large | 1.550 M | no disponible (30 s por segmento) | sueco | Apache 2.0 | safetensors (PyTorch) | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | no disponible (30 s por segmento) | multilingüe (99 idiomas) | Apache 2.0 | safetensors, GGUF | Hugging Face, API |

La comparación principal es con el modelo original KBLab/kb-whisper-large, del que esta versión es una conversión cuantizada para navegador; la diferencia está en el formato y en el entorno de ejecución, no en la arquitectura. Frente a whisper-large-v3, el modelo sueco está especializado en un único idioma, lo que típicamente mejora la precisión en sueco a costa de no cubrir otros idiomas. No se dispone de datos de WER para cuantificar dicha mejora.

## Limitaciones y advertencias

- El modelo solo soporta sueco; no debe emplearse para transcribir otros idiomas.
- La cuantización q4f16, uint8 y q4 introduce pérdida de precisión respecto a los pesos originales en fp16/fp32; no se documenta la degradación de WER resultante.
- Riesgo de alucinación inherente a Whisper: en segmentos con silencio, ruido o audio ininteligible puede generar texto plausible pero incorrecto.
- Sesgos conocidos: al estar afinado sobre un corpus de la Biblioteca Nacional de Suecia, puede presentar sesgos hacia determinados registros, acentos o variedades del sueco; no se detallan en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige mantener la atribución a KBLab y OpenAI según los términos de la licencia.
- Para producción en navegador, la fragmentación de pesos en archivos de menos de 256 MB implica múltiples peticiones HTTP; conviene configurar caché adecuadamente.
- El soporte de WebGPU depende del navegador y del sistema operativo del usuario; la ruta WASM es más lenta y puede no ser apta para transcripción en tiempo real.
- No se documentan requisitos mínimos de memoria ni comportamiento en dispositivos móviles de gama baja.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/svonava/kb-whisper-large-onnx
- Modelo original: https://huggingface.co/KBLab/kb-whisper-large
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Artículo de referencia (Interspeech 2025): "Swedish Whispers; Leveraging a Massive Speech Corpus for Swedish Speech Recognition", DOI 10.21437/Interspeech.2025-2646
