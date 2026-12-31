# Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix

## Resumen

SenseVoiceSmall-Tenstorrent-Tensix es una exportación cuantizada de SenseVoiceSmall, el modelo de reconocimiento automático del habla (ASR) multilingüe de FunAudioLLM (Alibaba Group), preparada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El paquete redistribuye pesos alternativos de proyecciones y cabeza CTC en formatos BFP4, BFP8 y BF16, con el objetivo de que el modelo pueda cargarse en NPUs de Tenstorrent mediante el runner propio de Xylolabs (tensix-runner) en lugar de GPUs convencionales.

El modelo base SenseVoiceSmall es un encoder de reconocimiento de voz no autorregresivo de tamaño pequeño (el repositorio ocupa 1,9 GB con las tres precisiones incluidas), orientado a transcripción de audio con baja latencia. Esta versión mantiene la arquitectura SAN-M del original pero reorganiza los operandos en componentes por carpeta, e incluye una cabeza CTC en BFP8 para conservar el perfil de precisión BFP4 de las proyecciones.

La relevancia de esta ficha radica en que muestra un caso práctico de cuantización específica para hardware NPU (block floating point de 4 y 8 bits) aplicada a un modelo de audio, un nicho con poca oferta pública. La licencia no es permisiva en sentido amplio: hereda la FunASR Model Open Source License v1.1, con obligaciones de atribución y retención del nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SAN-M (SenseVoiceSmall) no autorregresivo con cabeza CTC, exportado para Tenstorrent Tensix (Wormhole, Blackhole) |
| Parametros totales | no disponible (el repo de la exportación ocupa 1,9 GB en tres precisiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bf4_projections), BFP8 (bf8_projections), BF16 (bf16_projections); 70 capas SAN-M en BFP8/BF16 |
| Idiomas soportados | coreano (etiqueta `ko` en el repo); el modelo base SenseVoiceSmall soporta zh, en, ja, ko y yue segun el export sherpa-onnx referenciado |
| Licencia | FunASR Model Open Source License Agreement v1.1 (pesos); Apache 2.0 solo para el loader de Xylolabs |
| Formato de pesos | safetensors (componentes separados por carpeta) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SenseVoiceSmall, un encoder SAN-M no autorregresivo con decodificación CTC. Al no emplear decodificación autoregresiva, la latencia de inferencia es baja y el coste de cómputo se concentra en una única pasada del encoder sobre la secuencia de audio. La exportación de Xylolabs no modifica la topología: redistribuye las proyecciones del encoder y la cabeza CTC en operandos aptos para las unidades Tensix, que trabajan de forma nativa con formatos de coma flotante por bloques (BFP4, BFP8 y BF16).

El conjunto de archivos se organiza en dos carpetas: `encoder-bfp4-bfp8-bf16/` (1,37 GB) con 280 proyecciones BFP4 del encoder, 281 operandos BFP8 de proyección/cabeza CTC y 281 alternativas BF16; y `encoder-bfp8/` (0,52 GB) con 70 capas SAN-M y la cabeza CTC en BFP8/BF16. Xylolabs indica que para conservar el perfil BFP4 guardado debe usarse la cabeza CTC en BFP8 incluida en el paquete. No se documentan en esta ficha datos de entrenamiento propios: al ser una cuantización, los datos de preentrenamiento y ajuste corresponden íntegramente al SenseVoiceSmall original (no disponibles en la información proporcionada).

Como innovación técnica destacable, la exportación utiliza cuantización por bloques con precisión mixta (BFP4 en proyecciones, BFP8 en cabeza CTC) para reducir huella de memoria manteniendo estabilidad numérica en la salida de clasificación de tokens.

## Capacidades

- Reconocimiento automático del habla (ASR) mediante decodificación CTC no autorregresiva.
- Transcripción en coreano según la etiqueta del repo; el modelo base cubre además chino, inglés, japonés y cantonés.
- Inferencia de baja latencia al no requerir bucle autoregresivo.
- Ejecución nativa sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner`.
- Carga componente a componente desde safetensors con `load_components.py`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio más allá del ASR.
- No se documenta modo thinking ni etiquetas think en esta ficha.

## Casos de uso

- Transcripción de voz a texto en tiempo real sobre una NPU Tenstorrent Wormhole/Blackhole: el encoder no autorregresivo permite procesar audio en streaming con bajas latencias, integrándose en placas de bajo consumo para reconocimiento continuo.
- Servicios de subtitulado para contenido en coreano: el modelo decodifica fragmentos de audio completos en una pasada, adecuado para pipelines por lotes de generación de subtítulos.
- Integración en asistentes de voz locales: al ejecutarse en NPU con precisión BFP4/BFP8, se reduce la necesidad de GPU dedicada y permite despliegues en entornos Edge.
- Procesos de transcripción masiva offline: transcodificación de archivos de audio largos divididos en segmentos y decodificación CTC por segmento para obtener texto con menos VRAM efectiva que la versión BF16.
- Evaluación de hardware Tensix con modelos de audio: el paquete sirve como benchmark de referencia para validar runners y precisiones BFP en NPUs.
- Investigación en cuantización de modelos ASR: la disponibilidad simultánea de proyecciones BFP4, BFP8 y BF16 facilita estudios comparativos de degradación de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repositorio completo ocupa 1,9 GB, con la carpeta BFP4/BFP8/BF16 en 1,37 GB y la BFP8 en 0,52 GB. La huella efectiva dependerá de la carpeta cargada.
- GPU recomendadas: no aplica de forma directa; esta exportación está orientada a NPUs Tenstorrent Tensix (Wormhole y Blackhole).
- Compatibilidad con GPU convencionales: no documentada; el paquete solo incluye operandos preparados para Tensix y un loader en Python.
- Opciones de despliegue: `XylolabsInc/tensix-runner` (runner oficial del proyecto) y carga de componentes safetensors mediante `load_components.py`; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix | SAN-M encoder + CTC, BFP4/BFP8/BF16 para Tensix | no disponible | no disponible | FunASR Model License v1.1 | Hugging Face (40 descargas) |
| FunAudioLLM/SenseVoiceSmall | SAN-M encoder + CTC en BF16 | no disponible | no disponible en esta ficha | FunASR Model License v1.1 | Hugging Face (modelo base) |
| csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | Export ONNX de SenseVoiceSmall | no disponible | no disponible en esta ficha | FunASR Model License v1.1 | Hugging Face (export referenciado) |

## Limitaciones y advertencias

- La licencia FunASR Model Open Source License v1.1 restringe el uso más allá de la copia, modificación y compartición bajo sus términos; incluye cláusulas de atribución, retención del nombre del modelo, conducta comunitaria, terminación y revisión. No es una licencia permisiva tipo Apache/MIT y debe revisarse antes de uso comercial.
- Solo el loader de Xylolabs (`load_components.py`) usa Apache 2.0; los pesos conservan la licencia FunASR.
- El repo etiqueta únicamente coreano (`ko`), aunque el modelo base soporta más idiomas; no se garantiza el rendimiento en otros idiomas en esta exportación concreta.
- Requiere integración de arquitectura, operandos compartidos compatibles, preprocesamiento y decodificación de tokens, según indica la model card: no es un checkpoint cargable directamente en frameworks estándar.
- Es un proyecto comunitario independiente de Xylolabs; no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y Tensix, Wormhole y Blackhole son marcas de Tenstorrent.
- Riesgo de alucinación en transcripciones: inherente a modelos ASR, especialmente con audio ruidoso o de baja calidad; no se documentan métricas de WER en esta ficha.
- La cuantización BFP4 puede degradar la calidad de transcripción frente a BF16; se recomienda usar la cabeza CTC BFP8 suministrada para mantener el perfil guardado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Export sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Runner de Xylolabs: https://github.com/XylolabsInc/tensix-runner
- Repo tensix-bfp-gptq (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/sensevoicesmall-tenstorrent-tensix/
