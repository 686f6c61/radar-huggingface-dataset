# yassssniw/penut-asr-hi-v0

## Resumen

penut-asr-hi-v0 es un modelo de reconocimiento automatico del habla (ASR) especializado en hindi y hinglish, desarrollado por el usuario yassssniw. Se trata de un fine-tuning del modelo Qwen/Qwen3-ASR-0.6B, sobre el que se ha aplicado un proceso de entrenamiento consciente de cuantizacion (QAT) para obtener pesos ternarios de 1.58 bits (valores en {-1, 0, +1}), empaquetados en un formato Base-3 personalizado de aproximadamente 144 MB.

El objetivo del modelo es ofrecer transcripcion de audio a texto puro en devanagari con un coste computacional minimo, permitiendo inferencia en CPU sin GPU dedicada. La arquitectura combina un codificador de audio de 18 capas (d_model=896) con un decodificador de texto de 28 capas (hidden_size=1024, 8 cabezas KV), heredados de Qwen3-ASR, con 304 capas BitLinear cuantizadas en total.

Es relevante por su enfoque agresivo de compresion: reduce un modelo de 0.6B parametros a un checkpoint de 144 MB manteniendo la funcionalidad ASR, lo que lo hace atractivo para despliegues en dispositivos con recursos limitados. No obstante, es una version v0 con cero descargas y sin licencia declarada, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASRForConditionalGeneration (qwen3_asr) |
| Parametros totales | no disponible (modelo base Qwen3-ASR-0.6B, ~0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1.58-bit ternaria (QAT), empaquetado Base-3 (5 pesos por byte); INT8 dinamico en carga |
| Idiomas soportados | hindi / hinglish (salida en devanagari) |
| Licencia | no disponible |
| Formato de pesos | safetensors empaquetado (`model_1.58bit_packed.safetensors`), formato `base3_5w_per_byte` |
| Capas cuantizadas | 304 BitLinear (108 codificador de audio + 196 decodificador de texto) |
| Tamano del checkpoint | ~144 MB |
| Entrada de audio | PCM mono 16 kHz, log-Mel de 128 bins (n_fft=400, hop_length=160) |
| Vocabulario | 576 tokens (poda via `kept_old_ids.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ASR de tipo encoder-decoder. El codificador de audio tiene 18 capas con d_model=896, 14 cabezas de atencion, encoder_ffn_dim=3584, downsample_hidden_size=480, output_dim=1024 y activacion GELU. El decodificador de texto tiene 28 capas con hidden_size=1024, intermediate_size=3072, 16 cabezas de atencion, 8 cabezas KV (head_dim=128), activacion SiLU y embeddings de palabras atados con vocab_size=576.

El entrenamiento parte de Qwen/Qwen3-ASR-0.6B y aplica Quantization-Aware Training para forzar pesos ternarios en 304 capas BitLinear. Los pesos ternarios se empaquetan en formato Base-3 con 5 pesos por byte uint8 (1.6 bits por peso), acompanados de escalas por capa y sesgos opcionales. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion principal es el empaquetado Base-3 con descompresion capa a capa a INT8 dinamico en CPU, con fallback a FP32.

## Capacidades

- Reconocimiento automatico del habla para hindi y hinglish.
- Transcripcion con salida en devanagari puro.
- Inferencia en CPU sin GPU dedicada gracias a la cuantizacion ternaria.
- Procesamiento de audio PCM mono a 16 kHz con extraccion de caracteristicas log-Mel.
- Generacion de texto autoregresiva mediante el decodificador Qwen3.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del hindi/hinglish.
- No se documentan modos especiales como thinking, vision o audio adicional.

## Casos de uso

- Transcripcion de notas de voz en hindi: el modelo convierte audio de 16 kHz en texto devanagari, adecuado para aplicaciones moviles o de escritorio que procesan dictados sin conexion.
- Subtitulado local de contenido en hinglish: al ejecutarse en CPU, puede integrarse en herramientas de escritorio que generan subtitulos sin depender de servicios en la nube.
- Asistentes de voz en dispositivos embebidos: el checkpoint de 144 MB permite desplegar ASR en hardware con poca memoria, como Raspberry Pi o mini-PC, para comandos y transcripcion basica.
- Digitalizacion de entrevistas o reuniones en hindi: util para pipelines de transcripcion por lotes donde el coste de GPU es prohibitivo.
- Prototipado e investigacion en ASR de bajo bit: sirve como referencia para estudiar el impacto de la cuantizacion ternaria en calidad de transcripcion.
- Preprocesado de datos para entrenamiento de modelos de lenguaje en hindi: transcripcion de corpus de audio a texto devanagari para construir datasets.
- Aplicaciones de accesibilidad: conversion de voz a texto en tiempo real en equipos sin GPU para usuarios de hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el checkpoint empaquetado ocupa ~144 MB y la descompresion a INT8 dinamico en CPU mantiene el uso de memoria moderado (no se especifica cifra exacta).
- GPU recomendadas: no aplica; el diseno es para CPU. Cualquier GPU moderna podria ejecutarlo, pero no es el objetivo.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos unos pocos GB de memoria, aunque el flujo documentado es CPU.
- Opciones de despliegue: carga manual con PyTorch y safetensors segun el script de la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato Base-3 empaquetado requiere loader personalizado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| penut-asr-hi-v0 | ~0.6B (base) | no disponible | 1.58-bit ternaria | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-ASR-0.6B | ~0.6B | no disponible | completa (FP) | no disponible | Hugging Face (modelo base) |
| Whisper small (referencia) | 244M | 30 s audio | FP16/INT8 | MIT | Amplia |

La comparativa con Whisper es orientativa por categoria ASR; no se dispone de datos de rendimiento del modelo para una comparacion cuantitativa.

## Limitaciones y advertencias

- Version v0 con 0 descargas y 0 likes: sin validacion comunitaria.
- Licencia no declarada: riesgo legal para uso comercial; no se puede asumir permisividad.
- Solo soporta hindi/hinglish; no es multilingue.
- La cuantizacion ternaria puede degradar la precision de transcripcion frente al modelo base, aunque no hay benchmarks que lo cuantifiquen.
- Requiere un loader personalizado para descomprimir Base-3; no funciona con `AutoModel.from_pretrained()` estandar.
- Riesgo de alucinacion y errores en audio con ruido, acentos no estandar o code-switching intenso.
- No se documentan sesgos especificos, pero al derivar de un modelo base puede heredar sesgos del corpus de entrenamiento original.
- El vocabulario podado a 576 tokens puede limitar la cobertura lexica.
- Fecha de creacion futura (2026-12-14) en los metadatos, lo que sugiere posible error o naturaleza experimental.

## Enlaces

- Hugging Face: https://huggingface.co/yassssniw/penut-asr-hi-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo base adicional: https://huggingface.co/maya-research/maya-transcribe
- Paper referenciado (arxiv:2601.21337): https://arxiv.org/abs/2601.21337
