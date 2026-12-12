# NeuralCodecs/neutts-air-bf16-ONNX

## Resumen

NeuTTS Air ONNX (CUDA bf16) es una exportación a ONNX Runtime GenAI del modelo de síntesis de voz neuphonic/neutts-air, un TTS de 0,5 mil millones de parámetros basado en Qwen2 con clonación de voz instantánea. Lo desarrolla NeuralCodecs y se publica bajo licencia Apache 2.0. El modelo recibe un clip de referencia codificado como códigos NeuCodec, su transcripción y el texto a sintetizar, y continúa generando códigos de habla en la voz de referencia que después se decodifican a audio de 24 kHz.

La relevancia de esta ficha concreta reside en el formato de despliegue: pesos en bf16 y el operador GroupQueryAttention de ONNX Runtime GenAI, lo que permite ejecutar la inferencia en GPU NVIDIA con una velocidad de unos 160 tokens por segundo en una RTX 3090 (frente a los 50 tok/s que marca el tiempo real), aproximadamente 1,45 veces más rápido que la exportación fp32 y con la mitad de tamaño (1,1 GB).

Es una pieza de infraestructura para quien quiera integrar clonación de voz en producción sobre ONNX Runtime, con la salvedad de que requiere CUDA (no funciona en el proveedor de CPU) y de que el redondeo bf16 altera la selección de tokens respecto a fp32, por lo que se recomienda la exportación fp32 cuando la salida deba coincidir fielmente con la implementación de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder basado en Qwen2 (24 capas) con GroupQueryAttention, exportado a ONNX Runtime GenAI |
| Parametros totales | 0,5 mil millones (aproximado, según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la caché KV ocupa unos 25 MB a 2048 tokens |
| Tipos de cuantizacion | bf16 (esta exportación); existe exportación fp32 (NeuralCodecs/neutts-air-ONNX); fp16 no es viable (desborda y produce NaN); el decodificador NeuCodec tiene variante int8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx y model.onnx.data), con genai_config.json y tokenizer en JSON/BPE |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de 24 capas basado en Qwen2 que opera sobre un vocabulario ampliado: la tokenización de Qwen2 más 65.536 tokens de habla y tokens de control de NeuTTS, hasta un total de 217.652 entradas. La exportación utiliza el operador GroupQueryAttention de ONNX Runtime GenAI, que gestiona la caché KV, el muestreo y el tokenizador. El modelo no genera audio directamente, sino códigos NeuCodec que un decodificador separado (por ejemplo, neuphonic/neucodec-onnx-decoder) convierte en audio mono a 24 kHz.

El flujo de inferencia combina tres componentes: espeak-ng (a través de phonemizer) para la fonemización del texto de referencia y del texto objetivo, el modelo ONNX para la generación de códigos de habla y el decodificador NeuCodec para la síntesis final. El decodificador NeuCodec corre en CPU a unas 40 veces el tiempo real. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a 24 kHz.
- Clonación de voz instantánea a partir de un clip de referencia limpio de 3 a 15 segundos de un único hablante.
- Continuación de códigos de habla en la voz de referencia: el prompt incluye los fonemas del texto de referencia, los fonemas del texto objetivo y los códigos de habla de referencia.
- Fonemización mediante espeak-ng para el texto de entrada y de referencia.
- Generación con opciones de muestreo configurables, semilla (--seed) y marca de agua opcional (--watermark).
- Integración con ONNX Runtime GenAI para gestión de caché KV, muestreo y tokenizador.
- Uso desde Python (inference_example.py, encode_reference.py) y desde C# mediante la librería NeuralCodecs 0.5.0.
- Codificación de referencias propias con el codificador NeuCodec en PyTorch (encode_reference.py).

## Casos de uso

- Clonación de voz para locuciones: a partir de un clip de 3-15 segundos del hablante deseado se generan nuevos textos en esa misma voz, útil para audiolibros, doblaje o contenido formativo con una voz consistente.
- Asistentes de voz en aplicaciones: el modelo sintetiza respuestas en inglés a 24 kHz con una latencia adecuada para interacción, ya que en una RTX 3090 procesa unos 160 tok/s frente a los 50 tok/s que marca el tiempo real.
- Generación de audio para prototipos y demos: el repositorio incluye referencias listas (samples/dave y samples/jo) con códigos y transcripciones, lo que permite obtener un WAV de extremo a extremo en pocos pasos.
- Integración en pipelines de producción sobre ONNX Runtime: al usar ONNX Runtime GenAI con GroupQueryAttention, encaja en infraestructuras ya basadas en ONNX y GPU NVIDIA Ampere o superior.
- Aplicaciones en C#/.NET: la librería NeuralCodecs 0.5.0 descarga el modelo y el decodificador int8 y expone una API para generar audio desde código C#, útil en entornos empresariales .NET.
- Personalización de voces para contenidos localizados: combinando encode_reference.py con el modelo se pueden preparar voces propias y reutilizarlas en la generación de múltiples textos.
- Marcado de agua de audio: la opción --watermark permite incrustar una marca en la salida, relevante para trazabilidad de contenido sintético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí aporta métricas de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Velocidad en RTX 3090 | ~160 tokens/s |
| Umbral de tiempo real | ~50 tokens/s |
| Aceleración frente a fp32 | ~1,45x |
| Tamano de pesos | 1,1 GB (bf16) |
| Cache KV a 2048 tokens | ~25 MB |
| Decodificador NeuCodec en CPU | ~40x tiempo real |

## Requisitos de hardware

- GPU NVIDIA con soporte bf16 (Ampere o superior) y espacio para 1,1 GB de pesos; la caché KV es pequeña (unos 25 MB a 2048 tokens).
- No funciona en el proveedor de CPU de ONNX Runtime; para uso solo en CPU hay que recurrir a la exportación fp32 o a las builds GGUF del modelo original.
- Entorno software: onnxruntime-genai-cuda (probado con 0.20.0 sobre onnxruntime 1.32.0), CUDA 13 y cuDNN 9.
- espeak-ng instalado (a través de phonemizer); en Windows, inference_example.py localiza C:\Program Files\eSpeak NG\libespeak-ng.dll automáticamente.
- Decodificador NeuCodec ONNX (neuphonic/neucodec-onnx-decoder, model.onnx), que corre en CPU a unas 40 veces el tiempo real.
- Despliegue mediante ONNX Runtime GenAI; la model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI en esta exportación.
- Latencia y throughput: ~160 tok/s en RTX 3090, aproximadamente 1,45 veces la exportación fp32; no se detallan cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralCodecs/neutts-air-bf16-ONNX | ~0,5B | No disponible (caché KV ~25 MB a 2048 tokens) | ~160 tok/s en RTX 3090; requiere CUDA | Apache 2.0 | Hugging Face (ONNX, bf16) |
| NeuralCodecs/neutts-air-ONNX (fp32) | ~0,5B | No disponible | ~1,45x más lento que bf16; mayor tamaño | Apache 2.0 | Hugging Face (ONNX, fp32) |
| neuphonic/neutts-air (original) | ~0,5B | No disponible | Implementación de referencia en PyTorch | Apache 2.0 | Hugging Face y builds GGUF |

No se dispone en la información proporcionada de datos comparativos de benchmarks con otros modelos TTS de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El redondeo bf16 cambia los tokens muestreados con más frecuencia que fp32, en una magnitud similar a ejecutar el modelo PyTorch en bf16; si la salida debe coincidir con la implementación de referencia, hay que usar la exportación fp32.
- fp16 no es una opción: el modelo desborda fp16 y devuelve logits NaN.
- No se ejecuta en el proveedor de CPU de ONNX Runtime; requiere GPU NVIDIA Ampere o superior.
- La clonación de voz exige un clip limpio de 3-15 segundos de un único hablante y su transcripción exacta; referencias de mala calidad degradan el resultado.
- Riesgo de uso indebido de la clonación de voz (suplantación, contenido sintético); la model card ofrece una opción de marca de agua (--watermark) como mitigación.
- No se detallan en la información disponible sesgos conocidos ni tasas de alucinación del modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes auxiliares (espeak-ng, decodificador NeuCodec y la variante int8, que está restringida y requiere aceptar términos en Hugging Face).
- El decodificador int8 (neuphonic/neucodec-onnx-decoder-int8) está gated: hay que aceptar sus términos y autenticarse con hf auth login antes de usarlo desde C#.
- Dependencia de torchao para encode_reference.py: si falla con No module named 'torchao.dtypes.nf4tensor', hay que instalar una versión de torchao compatible con la de torch (torchao 0.17.0 con torch 2.15).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralCodecs/neutts-air-bf16-ONNX
- Modelo base: https://huggingface.co/neuphonic/neutts-air
- Exportación fp32: https://huggingface.co/NeuralCodecs/neutts-air-ONNX
- Decodificador NeuCodec ONNX: https://huggingface.co/neuphonic/neucodec-onnx-decoder
- Decodificador NeuCodec int8 (gated): https://huggingface.co/neuphonic/neucodec-onnx-decoder-int8
- Repositorio NeuralCodecs (C#): https://github.com/DillionLowry/NeuralCodecs
- espeak-ng: https://github.com/espeak-ng/espeak-ng
