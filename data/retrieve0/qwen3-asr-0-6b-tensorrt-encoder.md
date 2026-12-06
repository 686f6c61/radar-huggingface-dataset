# Retrieve0/Qwen3-ASR-0.6B-TensorRT-Encoder

## Resumen

Retrieve0/Qwen3-ASR-0.6B-TensorRT-Encoder es un export ONNX del codificador de audio del modelo Qwen/Qwen3-ASR-0.6B-hf, preparado especificamente para inferencia con TensorRT. No se trata de un modelo de reconocimiento de voz completo, sino de un componente: unicamente el encoder acustico, que debe combinarse con un decodificador de texto compatible (como el export EXL3 del mismo autor) para realizar transcripcion de extremo a extremo.

El modelo base Qwen3-ASR-0.6B pertenece a la familia Qwen3-ASR de Alibaba Qwen, orientada al reconocimiento automatico del habla (ASR). Este repositorio, mantenido por el usuario Retrieve0, no reentrena ni modifica los pesos: se limita a exportarlos a formato ONNX en precision BF16 y FP16 para acelerar la inferencia sobre GPUs NVIDIA mediante TensorRT. El tamano del repositorio es de 1,7 GB.

Su relevancia practica es acotada pero concreta: permite desplegar la parte de audio de un pipeline ASR con latencia reducida en hardware NVIDIA, incluyendo GPUs consumer que no soportan BF16 (via el export FP16). Esta pensado para desarrolladores que ya trabajan con Qwen3-ASR y quieren optimizar el rendimiento del encoder en produccion, no como sustituto autonomo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio (componente del modelo Qwen3-ASR); arquitectura interna del transformer no detallada en la informacion disponible |
| Parametros totales | 0,6 B (corresponden al modelo base Qwen3-ASR-0.6B; el export contiene solo el encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia) y FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder-window.bf16.onnx`, `encoder-window.fp16.onnx` con ficheros `.data` asociados); los `.engine` de TensorRT se generan localmente |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado de novo, sino un export del codificador de audio de Qwen3-ASR-0.6B a ONNX. El codificador procesa la senal de audio y produce representaciones que un decodificador de texto (por ejemplo, el export EXL3 del mismo autor) consume para generar la transcripcion. La model card no detalla la arquitectura interna del encoder (numero de capas, atencion, tipo de frontend acustico) ni los datos de entrenamiento del modelo base.

El export se ofrece en dos precisiones: BF16 como referencia para GPUs con soporte nativo, y FP16 como alternativa de compatibilidad para GPUs NVIDIA mas antiguas. No se mencionan procesos de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible. Los ficheros `.engine` de TensorRT no se distribuyen: deben compilarse localmente para la GPU y el entorno TensorRT concretos.

## Capacidades

- Extraccion de caracteristicas acusticas a partir de audio, como etapa de entrada de un pipeline ASR.
- Integracion con un decodificador de texto Qwen3-ASR compatible para producir transcripciones completas.
- Inferencia acelerada por TensorRT sobre GPUs NVIDIA (BF16 o FP16).
- Ejecucion mediante ONNX Runtime, segun la libreria declarada.
- No incluye capacidades autonomas de generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un encoder.
- Soporte multilingue: no disponible en la informacion proporcionada (depende del modelo base y del decodificador).

## Casos de uso

- Transcripcion de audio en produccion con latencia baja: el encoder ONNX compilado a TensorRT acelera la fase acustica de un pipeline ASR, adecuado para servicios de dictado o subtitulado donde el coste por segundo de audio importa.
- Subtitulado automatico de video: combinado con el decodificador EXL3, permite generar transcripciones por segmentos de audio en lotes, aprovechando la ventana de procesamiento del encoder.
- Despliegue en GPUs consumer sin BF16: el export FP16 permite ejecutar la parte acustica en tarjetas NVIDIA mas antiguas que no soportan BF16, ampliando el parque de hardware compatible.
- Integracion en aplicaciones de escritorio en Windows: la model card indica soporte probado en Windows, lo que facilita empaquetar un transcriptor local con CUDA y TensorRT.
- Prototipado de pipelines ASR personalizados: al ser un componente ONNX independiente, se puede insertar en arquitecturas propias que sustituyan el decodificador o anadan postprocesado.
- Evaluacion comparativa de rendimiento: util para medir el impacto de TensorRT frente a la inferencia PyTorch original del encoder en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con CUDA; el encoder en BF16 o FP16 requiere memoria muy inferior a los 0,6 B de parametros del modelo completo, aunque el consumo exacto no se detalla en la model card.
- Entorno de referencia: CUDA 12.8, TensorRT 11.4.0.106, Python 3.10-3.13.
- GPUs con soporte BF16 para el export de referencia; GPUs NVIDIA mas antiguas para el export FP16.
- Cabe en GPUs consumer con soporte CUDA; no se especifican modelos concretos ni VRAM minima.
- Despliegue mediante TensorRT (compilacion local de `.engine`) y ONNX Runtime; el repositorio fuente Qwen3-ASR-TensorRT integra encoder y decodificador.
- Windows probado y soportado; Linux deberia funcionar con paquetes CUDA, TensorRT, PyTorch y ExLlamaV3 compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Retrieve0/Qwen3-ASR-0.6B-TensorRT-Encoder | 0,6 B (solo encoder) | no disponible | ONNX (BF16/FP16) | Apache-2.0 | Export optimizado para TensorRT; requiere decodificador |
| Qwen/Qwen3-ASR-0.6B-hf | 0,6 B | no disponible | safetensors (modelo completo) | Apache-2.0 | Modelo original completo, sin optimizacion TensorRT |
| Retrieve0/Qwen3-ASR-0.6B-EXL3-Decoder | no disponible | no disponible | EXL3 | Apache-2.0 (segun el autor) | Decodificador complementario para el pipeline |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un decodificador compatible no produce transcripciones.
- Los ficheros `.engine` de TensorRT no se incluyen; hay que compilarlos para cada GPU y version de TensorRT, lo que anade complejidad operativa.
- Solo se publican precisiones BF16 y FP16; no hay cuantizaciones INT8 ni INT4 en este repositorio.
- La model card no detalla idiomas soportados, contexto de audio ni datos de entrenamiento; estas caracteristicas dependen del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; heredados del modelo base Qwen3-ASR.
- Compatibilidad Linux no verificada formalmente (solo Windows probado).
- Licencia Apache-2.0 permite uso comercial, pero exige mantener la atribucion y la licencia del modelo upstream Qwen3-ASR.
- El autor no ofrece garantias de soporte; el repositorio tiene 63 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Retrieve0/Qwen3-ASR-0.6B-TensorRT-Encoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Decodificador complementario: https://huggingface.co/Retrieve0/Qwen3-ASR-0.6B-EXL3-Decoder
- Repositorio del runtime: https://github.com/lost0427/Qwen3-ASR-TensorRT
