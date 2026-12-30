# yuwy-thu/CosyVoice2-0.5B

## Resumen

CosyVoice2-0.5B es un modelo de síntesis de voz (text-to-speech) desarrollado por FunAudioLLM y distribuido originalmente a través de ModelScope. Este repositorio de Hugging Face, gestionado por el usuario yuwy-thu, es un espejo del checkpoint original que preserva la configuración `cosyvoice.yaml`, los pesos del modelo, el tokenizador, las exportaciones ONNX y los archivos de codificadores, además de motores TensorRT precompilados.

El modelo aborda la generación de voz natural y expresiva con capacidades de clonación de voz zero-shot, síntesis bilingüe y multilingüe (chino, inglés, japonés y coreano, además de dialectos chinos), y soporte para streaming bidireccional con latencias de hasta 150 ms. Su relevancia radica en que combina alta precisión de pronunciación con estabilidad de timbre y control emocional, lo que lo hace apto para aplicaciones de producción que requieren baja latencia y calidad de audio consistente.

Con 0,5B parámetros, CosyVoice2-0.5B se posiciona como un modelo de tamaño medio que puede desplegarse en GPUs de consumo y de servidor, ofreciendo una alternativa open source (licencia Apache 2.0) frente a soluciones propietarias de TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de síntesis de voz basado en LLM; el repositorio incluye configuración CosyVoice y exportaciones ONNX/TensorRT) |
| Parametros totales | 0,5B (según nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (motores TensorRT); no se detallan otras cuantizaciones |
| Idiomas soportados | Chino, inglés, japonés, coreano; dialectos chinos (cantonés, sichuanés, shanghainés, tianjinés, wuhanés, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX, TensorRT (planes `.plan`), configuración YAML |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna completa del modelo. La model card lo describe como un modelo de síntesis de voz integrado en el framework CosyVoice, con soporte para modelado offline y streaming, y con capacidades de clonación de voz zero-shot. El repositorio incluye exportaciones ONNX y cuatro motores TensorRT en FP16 (para A10, L20, V100 y un plan local `mygpu.plan`), lo que indica que el modelo está optimizado para inferencia acelerada en hardware NVIDIA.

Respecto al entrenamiento, la información proporcionada no especifica el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona mejoras respecto a CosyVoice 1.0 en precisión de pronunciación (reducción de errores del 30 % al 50 %), consistencia de timbre, síntesis entre idiomas y calidad prosódica (MOS de 5,4 a 5,53). También se menciona el uso de Repetition Aware Sampling (RAS) para estabilidad de inferencia y soporte de flow matching en el entrenamiento.

## Capacidades

- Generación de voz a partir de texto (TTS) en chino, inglés, japonés y coreano, además de varios dialectos chinos.
- Clonación de voz zero-shot, incluyendo escenarios entre idiomas y con cambio de código (code-switching).
- Streaming bidireccional con latencia de primer paquete de hasta 150 ms.
- Control de emociones y ajuste de acento (según la model card).
- Soporte de inferencia offline y en streaming con caché KV y SDPA para optimización de RTF.
- Compatibilidad con exportaciones ONNX y motores TensorRT para despliegue acelerado.
- No se indica soporte de tool calling, agentes ni capacidades de visión o audio de entrada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas de voz naturales en chino, inglés, japonés y coreano, con clonación de voz para mantener una identidad de marca consistente y latencia de 150 ms para interacciones en tiempo real.
- Audiolibros y narración de contenido: síntesis de voz de alta calidad con control de emociones y prosodia, adecuada para generar narraciones largas en varios idiomas y dialectos.
- Doblaje y localización de vídeo: la clonación de voz zero-shot y el soporte entre idiomas permiten doblar contenido manteniendo el timbre del hablante original, con cambio de código para términos técnicos.
- Asistentes de voz embebidos: el tamaño de 0,5B y las exportaciones ONNX/TensorRT facilitan el despliegue en GPUs de consumo o servidores con latencia baja para asistentes en tiempo real.
- Generación de voz para accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en múltiples idiomas y dialectos chinos.
- Producción de contenido multimedia: generación de locuciones para vídeos, pódcasts y anuncios con ajuste de acento y emoción, integrable en pipelines de producción mediante la API FastAPI incluida en el framework CosyVoice.
- Sistemas de respuesta vocal interactiva (IVR): streaming bidireccional y baja latencia permiten gestionar menús y respuestas dinámicas en centros de llamadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card menciona que el modelo alcanza el menor carácter error rate (CER) en el conjunto de prueba difícil de Seed-TTS y que mejora la puntuación MOS de 5,4 a 5,53 respecto a CosyVoice 1.0, pero no se proporcionan tablas con valores concretos ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,5B parámetros en FP16, la estimación teórica ronda 1-2 GB para pesos, más overhead de runtime y buffers de audio.
- GPU recomendadas: la model card incluye motores TensorRT para A10, L20 y V100, además de un plan local `mygpu.plan`; se recomienda empezar con `load_trt=False` si no se conoce la compatibilidad del motor.
- GPU de consumo: el tamaño de 0,5B sugiere que cabe en GPUs de consumo como RTX 4090, aunque no se confirma en la información disponible.
- Opciones de despliegue: framework CosyVoice (Python), servidor FastAPI incluido, exportaciones ONNX y TensorRT; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de primer paquete de hasta 150 ms en streaming; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CosyVoice2-0.5B (este) | 0,5B | No disponible | Menor CER en Seed-TTS hard; MOS 5,53 | Apache 2.0 | Hugging Face (espejo), ModelScope |
| CosyVoice 1.0 (300M) | 300M | No disponible | MOS 5,4; errores de pronunciación mayores | No disponible en la información | ModelScope, GitHub |
| CosyVoice-300M-SFT | 300M | No disponible | No disponible | No disponible en la información | ModelScope |
| CosyVoice-300M-Instruct | 300M | No disponible | No disponible | No disponible en la información | ModelScope |

No se dispone de datos de benchmarks numéricos ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; los modelos TTS pueden heredar sesgos de los datos de entrenamiento en voces, acentos y dialectos.
- Riesgo de alucinación: no aplica de forma directa en TTS, pero puede haber errores de pronunciación o artefactos en textos fuera de dominio.
- Limitaciones de contexto o idioma: solo se soportan chino, inglés, japonés, coreano y dialectos chinos; no se indica cobertura de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el espejo añade un archivo LICENSE propio; se recomienda revisar los términos del checkpoint original y del framework CosyVoice.
- Caveats para producción: los motores TensorRT son dependientes del hardware y del runtime; el plan `mygpu.plan` es una compilación local y puede no ser portable. La model card recomienda `load_trt=False` si no se conoce la compatibilidad. El repositorio es un espejo de terceros (yuwy-thu) con 0 descargas y 0 likes, por lo que la procedencia y el mantenimiento deben verificarse frente al repositorio original de FunAudioLLM.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/yuwy-thu/CosyVoice2-0.5B
- Hugging Face (original): https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B
- ModelScope: https://www.modelscope.cn/models/iic/CosyVoice2-0.5B
- Paper: https://arxiv.org/abs/2412.10117
- Demos: https://funaudiollm.github.io/cosyvoice2/
- Repositorio GitHub: https://github.com/FunAudioLLM/CosyVoice
- Space de demostración: https://huggingface.co/spaces/FunAudioLLM/CosyVoice2-0.5B
- CosyVoice 1.0 demos: https://fun-audio-llm.github.io
- CosyVoice 1.0 paper: https://funaudiollm.github.io/pdf/CosyVoice_v1.pdf
