# software-mansion/whisper-tiny.en-ExecuTorch

## Resumen

whisper-tiny.en-ExecuTorch es la exportación del modelo de reconocimiento automático del habla Whisper Tiny (variante inglesa) de OpenAI al formato `.pte` de ExecuTorch, realizada por Software Mansion para su librería React Native ExecuTorch. El objetivo no es entrenar un modelo nuevo, sino empaquetar los pesos originales en programas ejecutables en dispositivo (on-device) con distintos backends de aceleración: Core ML, MLX, Vulkan y XNNPACK, en precisiones fp32, fp16, bf16 e int8.

El modelo resuelve la transcripción de audio a texto en inglés sobre hardware de consumo (móviles, portátiles y equipos de sobremesa) sin necesidad de enviar el audio a un servidor. Es relevante para desarrolladores que construyen aplicaciones React Native o apps nativas que necesitan ASR local con baja latencia y privacidad por diseño, ya que elimina la dependencia de APIs en la nube.

Whisper Tiny es la variante más pequeña de la familia Whisper, con arquitectura transformer encoder-decoder y aproximadamente 39 millones de parámetros. La ventana de contexto de audio es de 30 segundos por segmento y el modelo solo soporta inglés. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny, exportado a ExecuTorch) |
| Parametros totales | ~39 M (heredados de whisper-tiny.en) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento; 448 tokens de posición en el decoder |
| Tipos de cuantizacion | fp32, fp16, bf16, int8 (8da8w: activaciones int8 dinámicas, pesos int8 per-channel) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch); tokenizer en `tokenizer.json`; configs en `config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Tiny de OpenAI: un transformer encoder-decoder con atención multi-cabeza, entrenado sobre pares audio-texto para transcripción y traducción. El encoder procesa espectrogramas mel de 80 canales y el decoder genera tokens de texto de forma autorregresiva. Esta exportación no modifica la arquitectura ni reentrena el modelo; solo serializa el grafo en programas ExecuTorch optimizados para distintos backends.

Los datos de entrenamiento son los del modelo original de OpenAI (Whisper Tiny), no documentados en esta model card. La innovación técnica de esta versión es la compilación multi-backend: Core ML fp16 (72,9 MB), MLX bf16 (72,6 MB) e int8 (57,1 MB), Vulkan fp16 (204 MB) e int8 (124 MB), y XNNPACK fp32 (222 MB) e int8 (175 MB). La variante XNNPACK int8 usa cuantización dinámica de activaciones y per-channel de pesos, con una degradación de WER mínima (4,64 fp32 frente a 4,67 int8 en LibriSpeech test-clean con 150 clips). Los archivos están publicados para ExecuTorch v1.4.1 y no garantizan compatibilidad hacia adelante con runtimes anteriores.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto.
- Ejecución on-device con múltiples backends de aceleración (Core ML, MLX, Vulkan, XNNPACK).
- Cuantización int8 con pérdida mínima de precisión (WER 4,67 frente a 4,64 en fp32).
- Integración con React Native ExecuTorch mediante constantes del registro de modelos de la librería.
- Procesamiento por segmentos de hasta 30 segundos de audio.
- No soporta tool calling, function calling, agentes, visión, audio de entrada distinto de voz ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al inglés.

## Casos de uso

- Transcripción de notas de voz en apps móviles: el modelo procesa segmentos de hasta 30 segundos en el propio dispositivo, lo que permite transcribir mensajes de voz sin enviar audio a un servidor y sin coste por API.
- Subtitulado local de reuniones y videollamadas: integrado en una app React Native, transcribe en tiempo real o por lotes el audio capturado, con la variante XNNPACK int8 para minimizar el consumo de memoria en móviles de gama media.
- Asistentes de voz offline: combinado con un pipeline de comandos, el modelo convierte la entrada de voz en texto que luego se procesa localmente, útil en entornos sin conectividad o con requisitos de privacidad estrictos.
- Accesibilidad para personas con discapacidad auditiva: transcripción en directo de conversaciones presenciales en el dispositivo, sin latencia de red y sin almacenar audio en la nube.
- Dictado en aplicaciones de productividad: integración en editores de texto o apps de notas para dictar contenido en inglés con latencia baja gracias a los modelos de 57-72 MB (MLX int8/bf16).
- Prototipado y pruebas de ASR en investigación: el tamaño reducido (39 M de parámetros) permite iterar rápidamente en pipelines de evaluación de reconocimiento de voz sin necesidad de GPU dedicada.
- Aplicaciones de kiosco o punto de venta: transcripción de comandos de voz en inglés en dispositivos embebidos con Vulkan o XNNPACK, sin dependencia de conectividad.

## Benchmarks y rendimiento

| Benchmark | fp32 | int8 |
|---|---|---|
| WER LibriSpeech test-clean (150 clips, greedy) | 4,64 | 4,67 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo ASR y no de un LLM generativo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 57-72 MB en MLX int8/bf16, 72,9 MB en Core ML fp16, 124-204 MB en Vulkan, 175-222 MB en XNNPACK. El tamaño del repositorio (6,2 GB) incluye todas las variantes; en despliegue solo se carga una.
- GPU recomendadas: no requiere GPU dedicada; los backends están pensados para aceleradores integrados (Neural Engine de Apple vía Core ML, GPU Apple Silicon vía MLX, GPU Vulkan en Android/Linux, CPU vía XNNPACK).
- Cabe en cualquier GPU de consumo y en móviles de gama media; el factor limitante es la memoria disponible del dispositivo, no la potencia de cómputo.
- Opciones de despliegue: runtime ExecuTorch v1.4.1, React Native ExecuTorch, o integración directa en apps nativas con el runtime ExecuTorch.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-tiny.en-ExecuTorch | ~39 M | 30 s | en | Apache 2.0 | `.pte` (ExecuTorch) |
| openai/whisper-tiny.en | ~39 M | 30 s | en | Apache 2.0 | safetensors/PyTorch |
| openai/whisper-base.en | ~74 M | 30 s | en | Apache 2.0 | safetensors/PyTorch |
| whisper-tiny (multilingüe) | ~39 M | 30 s | multilingüe | Apache 2.0 | safetensors/PyTorch |

La diferencia clave frente a los modelos originales de OpenAI es el formato y el objetivo: esta versión está optimizada para ejecución on-device con backends específicos, mientras que los originales requieren PyTorch o un runtime de inferencia estándar. No se dispone de datos de rendimiento comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe ni traduce otros idiomas.
- Ventana de audio de 30 segundos por segmento; audios más largos requieren segmentación previa.
- Precisión limitada por el tamaño tiny: el WER en condiciones reales (ruido, acentos, audio telefónico) será notablemente superior al 4,64 de LibriSpeech test-clean.
- Riesgo de alucinación en pasajes con silencio, ruido o habla no inteligible, comportamiento conocido de la familia Whisper.
- Sesgos heredados del dataset de entrenamiento original de OpenAI, no documentados en esta model card.
- Compatibilidad estricta con ExecuTorch v1.4.1: runtimes anteriores pueden fallar al cargar los `.pte`; no hay garantía de compatibilidad hacia adelante.
- El repositorio incluye todas las variantes (6,2 GB); en producción debe seleccionarse y descargarse solo el archivo `.pte` correspondiente al backend objetivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo upstream de OpenAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/software-mansion/whisper-tiny.en-ExecuTorch
- Modelo upstream: https://huggingface.co/openai/whisper-tiny.en
- Librería React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
