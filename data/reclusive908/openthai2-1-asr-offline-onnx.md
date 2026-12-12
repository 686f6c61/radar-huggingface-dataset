# reclusive908/OpenThai2.1-ASR-Offline-ONNX

## Resumen

OpenThai2.1-ASR-Offline-ONNX es una exportación a ONNX del modelo de reconocimiento automático de voz iapp/OpenThai2.1-ASR-Offline-20261212, publicada por el usuario reclusive908. Se trata de una conversión orientada a ejecución en navegador mediante transformers.js, con cuantización de pesos a 4 bits (MatMulNBits, bloque de 32) sobre los componentes encoder y decoder. El objetivo es permitir la transcripción de audio en cliente, sin servidor, sobre WebGPU o WASM.

El modelo deriva de la familia Whisper, según indican las etiquetas del repositorio, y está especializado en tailandés (th) e inglés (en). La exportación mantiene las configuraciones y el tokenizador del repositorio original sin modificaciones, y conserva la model card original como SOURCE_README.md. El repositorio ocupa 0,8 GB, lo que refleja el tamaño reducido de los pesos cuantizados.

Su relevancia actual es práctica: cubre el nicho de ASR para tailandés ejecutable íntegramente en el navegador, un escenario poco atendido por los modelos multilingües generalistas. La licencia es la OpenThai Community License 1.1, que conviene revisar antes de un uso comercial. No se han publicado métricas de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (según etiquetas del repo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio propia de Whisper; valor exacto no indicado) |
| Tipos de cuantizacion | 4 bits weight-only (MatMulNBits, block 32) en encoder y decoder |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | openthai-community-license-1.1 |
| Formato de pesos | ONNX (encoder_model_q4.onnx, decoder_model_merged_q4.onnx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta whisper y la estructura encoder-decoder implícita en los ficheros exportados (encoder_model_q4.onnx y decoder_model_merged_q4.onnx). El decoder emplea la variante merged, habitual en las exportaciones ONNX de Whisper para transformers.js, que fusiona los modos de decodificación con y sin caché en un único grafo.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o ajuste supervisado. La innovación técnica destacable de esta publicación concreta es la cuantización weight-only a 4 bits con MatMulNBits (bloque de 32), que reduce el peso del repositorio a 0,8 GB y permite la inferencia en WebGPU o WASM dentro del navegador. Las configuraciones y el tokenizador se copian sin cambios del modelo base.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto) en tailandés e inglés.
- Ejecución en navegador mediante transformers.js sobre WebGPU o WASM.
- Funcionamiento offline una vez cargado el modelo en el cliente, sin dependencia de un servidor de inferencia.
- Integración con el proyecto ProfWhisper para aplicaciones de dictado o subtitulado en web.
- No se documentan capacidades de traducción, diarización de hablantes, marcas de tiempo por palabra ni tool calling en la información disponible.
- No se documentan modos de razonamiento extendido ni etiquetas think.

## Casos de uso

- Subtitulado de vídeo en tailandés en el navegador: el modelo puede transcribir pistas de audio directamente en el cliente, evitando enviar contenido audiovisual a servidores externos y reduciendo costes de infraestructura.
- Dictado por voz en aplicaciones web: integrado mediante transformers.js, permite introducir texto en tailandés o inglés en formularios y editores sin backend de ASR.
- Herramientas de accesibilidad: transcripción en tiempo real de conversaciones o contenido multimedia para usuarios con discapacidad auditiva, ejecutándose localmente en el dispositivo.
- Procesamiento de audio sensible: al no requerir envío de datos a la nube, encaja en entornos con requisitos de privacidad estrictos, como sanidad o atención legal.
- Aplicaciones de campo con conectividad limitada: al funcionar offline tras la carga inicial, es adecuado para dispositivos en zonas con red intermitente.
- Prototipado rápido de funciones de voz: el tamaño de 0,8 GB y la API de pipeline de transformers.js permiten incorporar ASR en demos web con pocas líneas de código.
- Preprocesado de corpus en tailandés: transcripción por lotes en cliente para generar conjuntos de datos de texto a partir de grabaciones, siempre que el rendimiento lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio de 0,8 GB en 4 bits sugiere un consumo de memoria moderado, apto para GPUs de gama media y para ejecución en WASM.
- GPU recomendadas: no especificadas; la model card menciona WebGPU como backend principal, sin listar modelos concretos.
- Compatibilidad con GPU de consumo: no documentada; la orientación a navegador con WebGPU hace plausible su uso en GPUs integradas y dedicadas modernas, pero no hay confirmación en la información disponible.
- Opciones de despliegue: transformers.js (WebGPU o WASM), con los ficheros encoder_model_q4.onnx y decoder_model_merged_q4.onnx. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo ASR de este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| OpenThai2.1-ASR-Offline-ONNX (este) | ASR encoder-decoder (Whisper) | th, en | ONNX 4 bits | openthai-community-license-1.1 | no disponible |
| iapp/OpenThai2.1-ASR-Offline-20261212 | ASR (modelo base) | th, en | no disponible | openthai-community-license-1.1 | no disponible |
| Whisper (variantes oficiales de OpenAI) | ASR encoder-decoder | multilingüe | PyTorch, ONNX, GGUF | MIT | ventana de audio propia de Whisper |

La comparación con otras alternativas de la misma categoría no puede completarse con datos de rendimiento porque no se han publicado benchmarks en la información disponible. La diferencia principal frente al modelo base es el formato ONNX cuantizado a 4 bits y la orientación a navegador; frente a Whisper oficial, el foco específico en tailandés y la licencia comunitaria en lugar de MIT.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el impacto de la cuantización a 4 bits en la precisión de transcripción es desconocido.
- El modelo solo cubre tailandés e inglés; no se documenta soporte para otras lenguas.
- La licencia OpenThai Community License 1.1 no es una licencia permisiva estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- Al derivar de un modelo ASR, es susceptible de errores en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario técnico poco frecuente; no hay datos que cuantifiquen este riesgo.
- La ejecución en navegador depende de la disponibilidad de WebGPU; en navegadores o dispositivos sin soporte se recurre a WASM, con rendimiento presumiblemente inferior (no medido).
- No se documentan capacidades de diarización, puntuación automática ni marcas de tiempo; conviene verificar el comportamiento real antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reclusive908/OpenThai2.1-ASR-Offline-ONNX
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212
- Proyecto ProfWhisper: https://github.com/iceman951/profwhisper
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Licencia (referenciada en el repo): LICENSE dentro del repositorio del modelo
