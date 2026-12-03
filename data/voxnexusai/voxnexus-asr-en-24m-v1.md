# voxnexusai/VoxNexus-ASR-en-24M-v1

## Resumen

VoxNexus-ASR-en-24M-v1 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por voxnexusai, con aproximadamente 24 millones de parámetros y orientado a inferencia en streaming. Está construido sobre la arquitectura Zipformer, una variante de conformer con downsampling jerárquico que reduce coste computacional manteniendo precisión, y se distribuye en formatos ONNX y MNN para su uso con sherpa-onnx.

El modelo resuelve el problema del reconocimiento de voz de baja latencia en dispositivos con recursos limitados: su tamaño reducido (repo de 0,3 GB) permite ejecución en CPU y en hardware embebido, algo relevante para aplicaciones de dictado, subtitulado en vivo y asistentes de voz que no pueden depender de GPUs. La ventana de contexto y los detalles de entrenamiento no se especifican en la información disponible.

Es relevante ahora porque los modelos ASR compactos y exportables a ONNX/MNN están desplazando a los pipelines tradicionales basados en Kaldi en aplicaciones edge, y porque sherpa-onnx ofrece una ruta de despliegue multiplataforma consolidada. El acceso al repositorio está restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (variante de conformer con downsampling jerárquico) |
| Parametros totales | ~24 M (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y MNN; cuantizaciones específicas no indicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | voxnexus-asr-community-1.0 (license:other) |
| Formato de pesos | ONNX, MNN (compatible con sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo emplea Zipformer, una arquitectura presentada originalmente por el equipo de Icefall/k2 que reorganiza el conformer en un U-Net con tasas de muestreo variables: las capas iniciales operan a mayor resolución temporal y las finales a menor, lo que reduce el coste de atención y permite decodificación en streaming con estado limitado. El tag `streaming` confirma que está diseñado para reconocimiento incremental por chunks, no solo para transcripción offline de audio completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de aumento de datos (speed perturbation, SpecAugment), ni sobre si hubo ajuste con RLHF o DPO (poco habitual en ASR). Tampoco se detalla el tokenizador ni el decodificador (CTC, transducer o attention-based). Todos estos datos deben considerarse no disponibles.

## Capacidades

- Reconocimiento automático del habla en inglés, con soporte de modo streaming por fragmentos.
- Exportación a ONNX y MNN, lo que permite inferencia en CPU, dispositivos móviles y sistemas embebidos.
- Integración nativa con sherpa-onnx, que aporta decodificación, gestión de features (fbank) y API en varios lenguajes.
- Tamaño reducido (~24 M de parámetros) que favorece latencia baja y huella de memoria pequeña.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión, audio más allá del ASR ni modo thinking.
- Capacidad multilingüe: limitada a inglés según los tags del repositorio.

## Casos de uso

- Subtitulado en vivo en aplicaciones de videoconferencia: el modo streaming permite emitir transcripciones parciales con latencia de pocos cientos de milisegundos, adecuado para reuniones en inglés.
- Dictado por voz en aplicaciones de escritorio y móviles: el tamaño de 24 M y la exportación a MNN permiten ejecución en el propio dispositivo sin enviar audio a la nube, reduciendo coste y mejorando la privacidad.
- Asistentes de voz embebidos: integración con sherpa-onnx en dispositivos tipo Raspberry Pi o cajas inteligentes para comandos de voz en inglés.
- Transcripción de centros de llamadas: procesamiento por lotes en CPU de grabaciones en inglés, con coste por hora muy inferior al de modelos grandes en GPU.
- Indexación y búsqueda de audio: conversión de archivos de audio a texto para alimentar motores de búsqueda o sistemas RAG sobre contenido hablado.
- Accesibilidad: generación de subtítulos automáticos en tiempo real para personas con discapacidad auditiva en contenido en inglés.
- Preprocesado en pipelines de voz: transcripción previa a un LLM para tareas de resumen o análisis de sentimiento en conversaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de cifras de WER (Word Error Rate) en LibriSpeech, Common Voice, GigaSpeech ni otros corpus, ni de comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoría de despliegues; el modelo está pensado para CPU. En GPU, la huella sería inferior a 1 GB en FP32 dado el tamaño de ~24 M de parámetros.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja significativa frente a CPU para este tamaño.
- Consumer GPU: cabe holgadamente en cualquier GPU de consumo, incluso integradas.
- Despliegue: sherpa-onnx (recomendado, con bindings en C++, Python, Java, Kotlin, Swift, C# y JavaScript), ONNX Runtime y MNN Runtime.
- Latencia y throughput: no disponibles en la información proporcionada; el modo streaming sugiere latencias de chunk bajo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Streaming | Formatos | Licencia |
|---|---|---|---|---|---|
| VoxNexus-ASR-en-24M-v1 | ~24 M | inglés | sí | ONNX, MNN | voxnexus-asr-community-1.0 (gated) |
| Whisper tiny | ~39 M | multilingüe | no (por chunks) | PyTorch, ONNX, GGML | MIT |
| Whisper base | ~74 M | multilingüe | no (por chunks) | PyTorch, ONNX, GGML | MIT |
| Zipformer streaming (Icefall) | variable (decenas de M) | según receta | sí | PyTorch, ONNX | Apache 2.0 |

La comparativa se basa en características públicas de esos modelos; no se dispone de datos de rendimiento (WER) de VoxNexus-ASR que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés; no debe usarse para otros idiomas sin validación previa.
- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face, lo que puede bloquear pipelines automatizados de descarga.
- La licencia voxnexus-asr-community-1.0 es de tipo "other" y no se detallan en la información disponible las condiciones de uso comercial; es imprescindible revisar el texto completo antes de integrarlo en producción.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes; al ser un modelo pequeño, la robustez será inferior a la de modelos grandes.
- No se documentan sesgos demográficos ni la composición del dataset, por lo que no puede evaluarse su comportamiento diferencial por acento, género o edad.
- Sin datos de benchmarks ni de WER, no es posible estimar su calidad frente a alternativas; se recomienda evaluar en un conjunto propio antes de adoptarlo.
- El repo tiene muy pocas descargas (12) y un solo like, lo que sugiere escasa validación por parte de la comunidad.
- No se especifican los tipos de cuantización disponibles ni el tokenizador, lo que complica la integración con pipelines existentes sin inspeccionar los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/voxnexusai/VoxNexus-ASR-en-24M-v1
- sherpa-onnx (runtime recomendado): https://github.com/k2-fsa/sherpa-onnx
- Icefall (recetas Zipformer): https://github.com/k2-fsa/icefall
- ONNX Runtime: https://onnxruntime.ai/
- MNN: https://github.com/alibaba/MNN
