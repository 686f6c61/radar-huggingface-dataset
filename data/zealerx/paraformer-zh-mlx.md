# zealerx/paraformer-zh-mlx

## Resumen

Paraformer-zh-mlx es una conversión a MLX del modelo de reconocimiento automático de voz Paraformer-zh, desarrollado originalmente por el equipo FunASR del Instituto DAMO de Alibaba. El modelo realiza transcripción de voz en mandarín y esta reimplementado íntegramente en MLX (el framework de Apple para computación en silicio de Apple), con el frontend de filterbank en numpy. No requiere PyTorch ni la librería FunASR para funcionar.

La relevancia de esta versión radica en que permite ejecutar un modelo ASR de referencia para mandarín de forma nativa en Macs con Apple Silicon, eliminando la dependencia de PyTorch y facilitando el despliegue local en entornos macOS. La conversión la firma el usuario zealerx mediante la herramienta speech-mlx.

El repositorio ocupa 0,9 GB y la model card reporta paridad numérica prácticamente exacta con el modelo original de FunASR: encoder dentro de 8e-6, logits del decoder dentro de 3.2e-5 y argmax idéntico en 954 de 954 tokens sobre el audio de prueba. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer (encoder SAN-M, predictor CIF y decoder) reimplementado en MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una utterance a la vez) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos MLX (repositorio de 0,9 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Paraformer original: un encoder basado en SAN-M (self-attention network con memoria), un predictor CIF (continuous integrate-and-fire) que alinea las representaciones acústicas con los tokens de salida y un decoder autorregresivo. En esta versión, el encoder, el predictor CIF y el decoder están implementados en MLX, mientras que el frontend de extracción de características (filterbank) se ejecuta en numpy. No se emplea PyTorch ni FunASR en tiempo de inferencia.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste supervisado en esta conversión. Al tratarse de una conversión de pesos del modelo original funasr/paraformer-zh, el entrenamiento corresponde al modelo de Alibaba DAMO, no al autor de esta versión MLX. La model card documenta la paridad numérica con el original, lo que indica que la conversión preserva el comportamiento del modelo fuente.

## Capacidades

- Reconocimiento automático de voz en mandarín (transcripción de audio a texto).
- Procesamiento de audio de 16 kHz (el ejemplo de uso emplea ficheros `utterance_16k.wav`).
- Inferencia sin PyTorch ni FunASR, únicamente con MLX y numpy.
- Ejecución nativa en Apple Silicon.
- Procesamiento de una utterance a la vez; no soporta streaming ni audio largo sin segmentación previa.
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento.

## Casos de uso

- Transcripción local en macOS: desarrolladores que trabajan en Macs con Apple Silicon pueden transcribir audio en mandarín sin instalar PyTorch ni configurar entornos CUDA, usando únicamente MLX.
- Prototipado rápido de pipelines ASR: la API `Paraformer.from_pretrained(...).transcribe(...)` permite integrar la transcripción en scripts Python con pocas líneas de código.
- Procesamiento por lotes de grabaciones cortas: útil para transcribir conjuntos de utterances de 16 kHz segmentadas previamente, como notas de voz o clips de reuniones.
- Investigación en ASR comparativo: sirve como referencia de paridad para validar reimplementaciones en MLX frente al modelo original de FunASR.
- Aplicaciones de dictado en mandarín: integrable en herramientas de escritorio para macOS que requieran transcripción local sin enviar audio a servidores externos.
- Evaluación de despliegue en hardware Apple: permite medir latencia y consumo en chips M-series frente a alternativas basadas en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de paridad con el modelo original: encoder dentro de 8e-6, logits del decoder dentro de 3.2e-5 y argmax idéntico en 954/954 tokens sobre el audio de prueba con dither desactivado en el fbank.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0,9 GB, por lo que el modelo cabe holgadamente en memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: no aplica GPU discreta; el modelo está pensado para Apple Silicon (chips M1, M2, M3, M4 y posteriores).
- Cabe en consumer GPU: no se documenta soporte para GPU NVIDIA; el backend es MLX, específico de Apple.
- Opciones de despliegue: MLX mediante la librería speech-mlx (`pip install "speech-mlx[indextts,dots] @ git+https://github.com/xiaozealer/speech-mlx"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zealerx/paraformer-zh-mlx | no disponible | una utterance | mandarin | Apache 2.0 | Hugging Face, MLX |
| funasr/paraformer-zh (original) | no disponible | una utterance | mandarin | Apache 2.0 | Hugging Face, FunASR/PyTorch |
| Whisper (variantes de OpenAI) | variable (tiny a large) | 30 s por ventana | multilingüe | MIT | Hugging Face, múltiples backends |

La comparación con Whisper es orientativa por categoría (ASR); no se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre ambos en esta ficha.

## Limitaciones y advertencias

- Solo reconoce mandarín; no se documentan otros idiomas.
- Procesa una utterance a la vez: es necesario segmentar grabaciones largas antes de transcribir.
- No soporta streaming ni decodificación incremental.
- Dependencia exclusiva de Apple Silicon y MLX; no es ejecutable en GPU NVIDIA ni en CPU convencional sin adaptación.
- No se documentan sesgos específicos, pero al tratarse de un modelo ASR entrenado sobre datos de mandarín puede presentar peor rendimiento con acentos regionales, ruido de fondo o audio de baja calidad.
- Riesgo de alucinación en transcripciones con audio ambiguo o silencios, inherente a los modelos ASR.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero de licencia incluido en el repositorio, ya que la model card indica que se aplica la licencia del modelo original.
- El repositorio tiene muy pocas descargas (27) y ningún like, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zealerx/paraformer-zh-mlx
- Modelo base: https://huggingface.co/funasr/paraformer-zh
- Repositorio speech-mlx: https://github.com/xiaozealer/speech-mlx
- Documentación de paridad: https://github.com/xiaozealer/speech-mlx/blob/main/docs/PARITY.md
