# Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components

## Resumen

SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components es una exportación de pesos derivada de FunAudioLLM/SenseVoiceSmall, un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por FunAudioLLM (Alibaba Group). La versión publicada por Xylolabs no contiene el modelo completo, sino componentes de precisión alternativa (proyecciones del encoder y cabeza CTC) preparados para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole).

El objetivo de esta release es ofrecer operandos cuantizados en formatos propietarios BFP4, BFP8 y BF16 que permitan ejecutar la inferencia de SenseVoiceSmall sobre NPUs de Tenstorrent. El repositorio incluye dos carpetas: una con 280 proyecciones del encoder en BFP4, 281 operandos BFP8 de proyección/cabeza CTC y 281 alternativas BF16; otra con 70 capas SAN-M y la cabeza CTC en BFP8/BF16.

Es relevante para desarrolladores que trabajen con despliegues de ASR sobre hardware Tenstorrent, ya que proporciona pesos pre-cuantizados en los formatos nativos del silicio Tensix, aunque requiere integrar la arquitectura, los operandos compartidos, el preprocesado y la decodificación de tokens por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base SenseVoiceSmall, con capas SAN-M y cabeza CTC) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4, BFP8, BF16 |
| Idiomas soportados | Coreano (ko) según la model card; el modelo base SenseVoiceSmall soporta más idiomas, pero esta release declara solo ko |
| Licencia | funasr-model-license-1.1 (código del loader de Xylolabs bajo Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Esta release no entrena un modelo nuevo: redistribuye pesos del modelo base FunAudioLLM/SenseVoiceSmall en formatos de precisión adaptados a Tenstorrent Tensix. El modelo base es un sistema de reconocimiento automático del habla con arquitectura basada en capas SAN-M (Self-Attention with Non-autoregressive Modeling) y una cabeza CTC para decodificación no autorregresiva. La model card de esta release menciona 70 capas SAN-M en la carpeta `encoder-bfp8/`, junto con la cabeza CTC.

La cuantización se ha realizado en formatos BFP (block floating point) específicos de Tensix: BFP4 y BFP8 para proyecciones y operandos del encoder, y BF16 como alternativa de mayor precisión. La model card indica que para mantener el perfil BFP4 guardado debe usarse la cabeza CTC BFP8 suministrada en el mismo paquete. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) no autorregresivo mediante cabeza CTC.
- Inferencia sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) con operandos pre-cuantizados en BFP4, BFP8 y BF16.
- Carga selectiva de componentes mediante el script `load_components.py` incluido en cada carpeta.
- Soporte declarado para coreano (ko) en esta release.
- No se documentan capacidades de traducción, emoción, detección de eventos de audio ni tool calling en esta release; el modelo base SenseVoiceSmall las ofrece, pero esta exportación no las declara explícitamente.

## Casos de uso

- Transcripción de audio en coreano sobre hardware Tenstorrent: la release proporciona pesos BFP8/BF16 listos para cargar en NPUs Wormhole o Blackhole, adecuados para despliegues de ASR en entornos con aceleradores Tensix.
- Evaluación de precisión BFP4 frente a BFP8 y BF16: las tres variantes permiten medir el impacto de la cuantización en la tasa de error de palabras (WER) sobre el mismo modelo base.
- Integración en pipelines de sherpa-onnx: la model card cita la exportación de sherpa-onnx como referencia, por lo que estos pesos pueden servir como entrada para despliegues edge con ese runtime.
- Investigación en cuantización block floating point: el repositorio expone operandos individuales (280 proyecciones BFP4, 281 BFP8, 281 BF16) útiles para estudiar el efecto de la precisión por capa.
- Prototipado de ASR en placas Tenstorrent: permite validar la integración de la arquitectura SenseVoiceSmall con el stack de Tensix antes de pasar a producción.
- Benchmarking de hardware Tensix: al ser componentes aislados, facilitan medir throughput y latencia de operaciones de proyección y cabeza CTC en NPUs Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- VRAM/DRAM estimada: no disponible; el tamaño del repositorio es de 1,9 GB, repartido en dos carpetas (1,37 GB y 0,52 GB).
- GPU consumer: no aplica; esta release está orientada a NPUs Tenstorrent, no a GPUs NVIDIA/AMD.
- Opciones de despliegue: carga manual de componentes con PyTorch y safetensors mediante `load_components.py`; se requiere integrar arquitectura, operandos compartidos, preprocesado y decodificación de tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components | No disponible | No disponible | ko (declarado) | funasr-model-license-1.1 | Tenstorrent Tensix |
| FunAudioLLM/SenseVoiceSmall | No disponible | No disponible | zh, en, ja, ko, yue | funasr-model-license-1.1 | GPU/CPU genéricos |
| csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | No disponible | No disponible | zh, en, ja, ko, yue | No disponible | CPU/edge (sherpa-onnx) |

## Limitaciones y advertencias

- Esta release no es un modelo autónomo: contiene solo componentes de proyección y cabeza CTC; requiere la arquitectura SenseVoiceSmall, operandos compartidos, preprocesado y decodificación de tokens para funcionar.
- El idioma declarado en esta release es únicamente coreano (ko), aunque el modelo base soporta más idiomas.
- La licencia funasr-model-license-1.1 impone atribución de autoría y retención del nombre del modelo; incluye cláusulas de propósito de referencia/aprendizaje, conducta comunitaria, terminación y revisión que deben revisarse antes de uso comercial.
- El código del loader de Xylolabs está bajo Apache 2.0, pero los pesos mantienen la licencia FunASR.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.
- No se han publicado métricas de precisión (WER) para las variantes BFP4/BFP8/BF16, por lo que el impacto de la cuantización no está cuantificado.
- Riesgo de alucinación en transcripción: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Exportación sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Repositorio del loader: https://github.com/XylolabsInc/tensix-bfp-gptq
