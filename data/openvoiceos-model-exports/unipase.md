# OpenVoiceOS-Model-Exports/unipase

## Resumen

UniPASE es un modelo generativo de mejora de voz (speech enhancement) desarrollado por Xiaobin-Rong (Rong et al., arXiv:2604.14606) que elimina ruido y reverberacion y regenera la voz limpia. Esta ficha cubre la exportacion ONNX del nucleo a 16 kHz, publicada por OpenVoiceOS-Model-Exports para el motor `unipase` de la libreria audiosronnx.

El modelo combina un encoder derivado de WavLM (Microsoft, MIT) con un adaptador y un vocoder basado en Vocos. La exportacion incluye dos grafos ONNX (`encoder_adapter` y `vocoder`) en precision fp32 y fp16, con un total de 3,4 GB en el repositorio. No incluye el modulo de packet loss concealment ni la red posterior de 48 kHz del modelo original.

Es relevante para pipelines de audio en tiempo real y procesamiento de voz en produccion, ya que ofrece una alternativa ONNX portable (opset 17) para limpieza de audio sin depender de PyTorch en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo WavLM + adaptador + vocoder tipo Vocos (generativa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 8 s a 16 kHz (128.000 muestras); audio largo por ventanas de 8 s con hop de 4 s |
| Tipos de cuantizacion | fp32 y fp16 (grafos ONNX separados) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache-2.0 (pesos); codigo MIT; encoder derivado de WavLM (MIT) |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

UniPASE es un modelo generativo de mejora de voz: no solo filtra, sino que regenera la senal de voz limpia a partir de la entrada ruidosa y reverberante. El encoder deriva de WavLM y se combina con un adaptador que produce caracteristicas de 1024 dimensiones a 50 Hz (400 frames por ventana de 8 s). El vocoder, basado en Vocos, transforma esas caracteristicas en 641 magnitudes logaritmicas y 641 fases, que se reconstruyen mediante STFT inversa con `n_fft` 1280 y hop 320.

La exportacion se realiza con `conversion/export_unipase.py` de audiosronnx a partir de `DeWavLM-Omni.pt` + `Adapter.pt` y `Vocoder_DWO-L1.pt`. El script valida la equivalencia numerica contra PyTorch con correlacion superior a 0,9999; entre los grafos fp16 y fp32 se reporta una correlacion de 0,99993. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Eliminacion de ruido (denoising) en voz a 16 kHz.
- Desreverberacion (dereverberation) de grabaciones con eco o sala.
- Regeneracion generativa de la voz limpia (audio-to-audio).
- Procesamiento por ventanas de 8 s con solapamiento (hop de 4 s) para audio de mayor duracion.
- Inferencia portable en ONNX Runtime (opset 17), en fp32 o fp16.
- No incluye packet loss concealment ni la red posterior de 48 kHz.
- No soporta tool calling, agentes, vision ni capacidades multilingues de texto.

## Casos de uso

- Limpieza de audio para asistentes de voz: el modelo puede preprocesar la entrada de microfono antes del ASR, eliminando ruido de fondo y reverberacion en ventanas de 8 s con hop de 4 s, lo que mejora la tasa de reconocimiento en entornos domesticos o de oficina.
- Transcripcion de reuniones y llamadas: aplicar UniPASE como etapa previa a un sistema de speech-to-text reduce errores causados por ruido ambiental y eco de sala.
- Telefonia VoIP y grabaciones de call center: el modelo regenera voz limpia a 16 kHz, adecuado para pipelines de atencion al cliente donde la calidad de la senal degrada la comprension.
- Preprocesado para modelos de reconocimiento de locutor o diarizacion: al eliminar reverberacion, las caracteristicas de voz resultan mas estables para tareas de identificacion.
- Produccion de podcast y contenido hablado: limpieza de grabaciones caseras antes de la edicion final, siempre que no se requiera la red posterior de 48 kHz.
- Despliegue en dispositivos con recursos limitados: la variante fp16 (960 MB encoder + 227 MB vocoder) permite ejecucion en CPU o GPU modesta mediante ONNX Runtime, sin dependencia de PyTorch.
- Prototipado de front-ends de audio en pipelines de investigacion: los grafos ONNX exponen entradas y salidas explicitas (`wav` [1, 128000] -> `feat` [1, 400, 1024] -> `spec` [1, 1282, frames]), lo que facilita integrar el modelo en frameworks propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano de grafos, la variante fp32 (1,72 GB encoder + 455 MB vocoder) requiere del orden de 4-6 GB en memoria, y la fp16 (960 MB + 227 MB) aproximadamente 2-3 GB, estimaciones no verificadas.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime CUDA; no se especifican modelos concretos en la informacion.
- Compatibilidad con GPU de consumo: la variante fp16 es plausible en RTX 3060/4060 y superiores, aunque no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA) a traves del motor `unipase` de audiosronnx; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de mejora de voz en la informacion recibida.

## Limitaciones y advertencias

- La exportacion no incluye packet loss concealment ni la red posterior de 48 kHz del modelo original; la salida se limita a 16 kHz.
- La ventana de entrada es fija (8 s, 128.000 muestras); audio mas largo debe procesarse por ventanas con hop de 4 s, lo que puede introducir artefactos en los bordes.
- El modelo es generativo: existe riesgo de distorsion o artefactos en la voz regenerada, especialmente con entradas muy degradadas.
- No se dispone de informacion sobre sesgos, idiomas o comportamiento con voces no presentes en el entrenamiento.
- Licencia Apache-2.0 para los pesos y MIT para el codigo; el encoder deriva de WavLM (MIT). Es necesario conservar avisos de licencia en redistribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion.
- La reconstruccion requiere recortar la magnitud logaritmica a [-20, 5] y aplicar la STFT inversa de Vocos con padding "same"; una implementacion incorrecta degrada la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/unipase
- Modelo base: https://huggingface.co/Xiaobin-Rong/unipase
- Codigo original: https://github.com/Xiaobin-Rong/unipase
- Paper: https://arxiv.org/abs/2604.14606
- Libreria audiosronnx: https://github.com/TigreGotico/audiosronnx
- Script de exportacion: https://github.com/TigreGotico/audiosronnx/blob/dev/conversion/export_unipase.py
- WavLM (Microsoft): https://github.com/microsoft/unilm/tree/master/wavlm
