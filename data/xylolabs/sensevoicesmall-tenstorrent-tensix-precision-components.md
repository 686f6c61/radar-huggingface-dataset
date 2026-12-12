# Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components

## Resumen

SenseVoiceSmall-Tenstorrent-Tensix es una redistribución de pesos del modelo de reconocimiento de voz FunAudioLLM/SenseVoiceSmall, preparada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de un conjunto de componentes de proyección y cabecera exportados en formatos de precisión reducida propietarios del hardware Tensix: BFP4, BFP8 y BF16. El repositorio incluye 280 proyecciones del encoder en BFP4, 281 operandos BFP8 (proyecciones del encoder y cabecera CTC) y 281 alternativas BF16, además de una exportación BFP8 independiente con 70 capas SAN-M y la cabecera CTC.

El modelo base SenseVoiceSmall es un sistema de reconocimiento automático del habla (ASR) de Alibaba/FunAudioLLM orientado a transcripción multilingüe, detección de emoción y eventos acústicos. La arquitectura subyacente combina un encoder no autorregresivo con capas SAN-M (Self-Attention with Non-autoregressive Modeling) y una cabecera CTC para la decodificación, lo que permite inferencia de baja latencia sin generación token a token.

La relevancia de esta ficha es acotada: el repositorio es un artefacto de despliegue para hardware específico, no un modelo listo para usar con bibliotecas estándar. Requiere integración manual de arquitectura, preprocesado de audio y decodificación de tokens, y está etiquetado únicamente para coreano (`ko`), aunque el modelo base soporta más idiomas. Su interés principal reside en quienes despliegan ASR sobre NPUs Tenstorrent y necesitan pesos cuantizados en formatos nativos del silicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder no autorregresivo con capas SAN-M + cabecera CTC (base SenseVoiceSmall) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4, BFP8, BF16 |
| Idiomas soportados | coreano (`ko`) segun etiqueta del repo; el modelo base soporta mas idiomas |
| Licencia | FunASR Model Open Source License Agreement v1.1 (cargador Xylolabs bajo Apache 2.0) |
| Formato de pesos | safetensors (componentes BFP4/BFP8/BF16) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: redistribuye pesos derivados de FunAudioLLM/SenseVoiceSmall en tres precisiones para Tensix. El encoder se descompone en 280 proyecciones BFP4 y 281 operandos BFP8 (proyecciones y cabecera CTC), con 281 alternativas BF16 para las mismas piezas. La segunda carpeta contiene la exportación BFP8 del encoder completo: 70 capas SAN-M más la cabecera CTC. El bloque BFP4/BFP8/BF16 ocupa 1,37 GB y el BFP8 0,52 GB, sobre un repositorio total de 1,9 GB.

No se documentan en la información disponible los datos de entrenamiento, el número de tokens, ni si hubo RLHF o DPO. La model card indica que para retener el perfil BFP4 guardado debe usarse la cabecera CTC BFP8 incluida, y que la integración requiere implementar la arquitectura, los operandos compartidos compatibles, el preprocesado y la decodificación de tokens. El cargador `load_components.py` permite iterar componentes por nombre (`bf4_projections`, `bf8_projections`, `bf16_projections`).

## Capacidades

- Reconocimiento automático del habla (ASR) no autorregresivo mediante encoder SAN-M y decodificación CTC.
- Transcripción de audio con baja latencia al evitar generación token a token.
- El modelo base SenseVoiceSmall incorpora detección de emoción y de eventos acústicos, aunque la model card de esta redistribución no detalla su disponibilidad en los componentes exportados.
- Soporte multilingüe heredado del modelo base; la etiqueta de este repositorio solo declara coreano.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta modo de razonamiento extendido ni capacidades de visión o audio más allá del ASR.

## Casos de uso

- Transcripción de audio en despliegues sobre NPUs Tenstorrent: el repositorio está pensado para cargar componentes BFP4/BFP8/BF16 directamente en Wormhole o Blackhole, reduciendo el ancho de banda de memoria frente a BF16.
- Integración en pipelines de ASR de baja latencia: la arquitectura no autorregresiva con cabecera CTC permite transcribir sin generación secuencial, adecuada para subtitulado en tiempo real.
- Evaluación de cuantización en hardware Tensix: los tres perfiles de precisión permiten comparar exactitud y rendimiento entre BFP4, BFP8 y BF16 sobre el mismo encoder.
- Investigación en formatos de bloque de coma flotante: útil para estudiar el impacto de BFP4/BFP8 en un encoder de voz concreto.
- Despliegue en entornos con memoria limitada: el bloque BFP8 de 0,52 GB reduce la huella frente a alternativas en BF16.
- Desarrollo de cargadores y tooling para Tensix: el script `load_components.py` sirve como referencia para iterar componentes safetensors en este hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Wormhole, Blackhole). No está orientado a GPU convencionales.
- VRAM estimada en GPU: no disponible; el repositorio no documenta ejecución en CUDA.
- Huella en disco: 1,37 GB para el bloque BFP4/BFP8/BF16 y 0,52 GB para el bloque BFP8; 1,9 GB en total.
- GPU recomendadas: no aplica; el formato BFP4/BFP8 es específico de Tensix.
- Despliegue: carga manual con PyTorch y safetensors mediante `load_components.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| SenseVoiceSmall-Tenstorrent-Tensix (este repo) | no disponible | no disponible | coreano (etiqueta) | FunASR License 1.1 | safetensors BFP4/BFP8/BF16, Tensix |
| FunAudioLLM/SenseVoiceSmall (base) | no disponible | no disponible | multilingüe | FunASR License 1.1 | PyTorch, GPU/CPU |
| csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | no disponible | no disponible | zh, en, ja, ko, yue | FunASR License 1.1 | ONNX, sherpa-onnx |

La comparación se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks ni de parámetros para contrastar con otros sistemas ASR.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere integrar arquitectura, preprocesado de audio y decodificación de tokens por parte del usuario.
- Formatos BFP4/BFP8 específicos de Tensix; no ejecutables directamente en GPU o CPU estándar.
- Etiqueta de idioma limitada a coreano, pese a que el modelo base es multilingüe; la cobertura real de idiomas en estos componentes no está documentada.
- Riesgo de degradación de exactitud con BFP4; la model card exige usar la cabecera CTC BFP8 para conservar el perfil BFP4.
- Licencia FunASR Model Open Source License Agreement v1.1: permite copia, modificación y compartición con atribución de autoría y retención del nombre del modelo; incluye cláusulas de uso referencial/aprendizaje, conducta comunitaria, terminación y revisión. Solo el cargador de Xylolabs es Apache 2.0.
- Riesgo de alucinación y sesgos del modelo base no documentados en esta redistribución.
- Repositorio sin descargas ni likes en el momento de la ficha; madurez y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Exportación sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Repositorio de código del cargador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
