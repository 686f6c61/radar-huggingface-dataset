# Xylolabs/SenseVoiceSmall-Tensix-Precision-Components

## Resumen

SenseVoiceSmall-Tensix-Precision-Components es una redistribución de pesos derivada de FunAudioLLM/SenseVoiceSmall, el modelo de reconocimiento automático de voz (ASR) desarrollado por FunAudioLLM (Alibaba Group). La aportación de Xylolabs consiste en exportar las proyecciones del encoder y la cabeza CTC en formatos de precisión reducida propios de los aceleradores Tenstorrent Tensix (Wormhole y Blackhole): BFP4, BFP8 y BF16. No se trata de un modelo nuevo ni de un fine-tune funcional, sino de un conjunto de componentes de pesos preparados para su integración en un runtime específico de hardware.

El modelo base SenseVoiceSmall es un transformer encoder no autorregresivo con CTC para transcripción de voz, entrenado sobre más de 400.000 horas de audio multilingüe. Esta release concreta declara únicamente el idioma coreano (`ko`) en sus metadatos, aunque el modelo original cubre chino, inglés, cantonés, japonés y coreano. El repositorio ocupa 1,9 GB e incluye dos carpetas con distintos perfiles de precisión.

La relevancia es acotada: está dirigida a desarrolladores que ejecutan inferencia en NPUs Tenstorrent y necesitan pesos preempaquetados en BFP4/BFP8 para explotar el formato nativo del hardware. No es utilizable directamente con PyTorch estándar sin el loader incluido y sin la arquitectura, el preprocesado y la decodificación de tokens del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder no autorregresivo con CTC (SAN-M), derivado de SenseVoiceSmall |
| Parámetros totales | no disponible (el modelo base SenseVoiceSmall ronda los 234 M, dato no confirmado en esta release) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4, BFP8, BF16 (formatos Tensix) |
| Idiomas soportados | coreano (`ko`) según metadatos de esta release; el modelo base soporta zh, en, ja, ko, yue |
| Licencia | FunASR Model Open Source License Agreement v1.1 (loader en Apache 2.0) |
| Formato de pesos | safetensors (componentes separados por carpeta) |

## Arquitectura y entrenamiento

El modelo base SenseVoiceSmall emplea una arquitectura de encoder transformer con atención SAN-M (Self-Attention with Non-autoregressive Modeling) y decodificación CTC, lo que permite transcripción no autorregresiva de baja latencia. Esta release no reentrena ni modifica la arquitectura: únicamente reexporta las proyecciones del encoder y los operandos de la cabeza CTC en formatos de precisión Tensix.

La carpeta `encoder-bfp4-bfp8-bf16/` contiene 280 proyecciones de encoder en BFP4, 281 operandos de proyección/CTC en BFP8 y 281 alternativas de proyección/cabeza en BF16 (1,37 GB). La carpeta `encoder-bfp8/` contiene 70 capas SAN-M y la cabeza CTC en BFP8/BF16 (0,52 GB). No se documentan en esta release datos de entrenamiento, composición del dataset ni procesos de RLHF/DPO; esos detalles pertenecen a la publicación original de FunAudioLLM.

## Capacidades

- Reconocimiento automático de voz (transcripción) mediante encoder CTC no autorregresivo.
- Ejecución en formatos de precisión reducida nativos de Tenstorrent Tensix (BFP4, BFP8).
- Alternativas en BF16 para componentes que requieren mayor fidelidad numérica.
- Carga selectiva de componentes individuales mediante el loader incluido (`load_components.py`).
- No incluye tool calling, function calling ni capacidades de agente.
- No incluye modo de razonamiento ni etiquetas think.
- Capacidades multilingües heredadas del modelo base, aunque esta release declara solo coreano.

## Casos de uso

- Transcripción de voz en despliegues sobre NPUs Tenstorrent: el modelo permite ejecutar ASR en Wormhole o Blackhole aprovechando el formato BFP4/BFP8 nativo del hardware, reduciendo el ancho de banda de memoria frente a BF16.
- Integración en pipelines de subtitulado en tiempo real: la decodificación CTC no autorregresiva del modelo base ofrece baja latencia, adecuada para streaming de audio.
- Procesamiento de audio en el borde con aceleradores Tensix: los pesos en BFP4 reducen la huella de memoria, lo que facilita el despliegue en entornos con recursos limitados.
- Evaluación comparativa de precisión BFP4 frente a BFP8 y BF16: el repositorio incluye las tres variantes, lo que permite medir el impacto de la cuantización en la calidad de transcripción.
- Investigación en cuantización de modelos ASR: útil para estudiar cómo afectan los formatos de bloque flotante a un encoder CTC.
- Prototipado de ASR sobre hardware Tenstorrent: sirve como punto de partida para desarrolladores que integran el runtime de Tensix y necesitan pesos ya convertidos.
- Transcripción de audio en coreano: dado que esta release declara ese idioma, es el escenario directo de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole). No está pensado para GPU convencionales.
- VRAM estimada: no disponible; el repositorio completo ocupa 1,9 GB en disco y los perfiles BFP4/BFP8 reducen la huella frente a BF16.
- GPU recomendadas: no aplica; el formato BFP4/BFP8 es específico de Tensix.
- Compatibilidad con GPU de consumo: no disponible; requiere el loader y la integración de arquitectura del modelo base.
- Opciones de despliegue: runtime de Tenstorrent con el loader `load_components.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/SenseVoiceSmall-Tensix-Precision-Components | no disponible | no disponible | ko (declarado) | FunASR 1.1 | Hugging Face |
| FunAudioLLM/SenseVoiceSmall | no disponible | no disponible | zh, en, ja, ko, yue | FunASR 1.1 | Hugging Face |
| csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | no disponible | no disponible | zh, en, ja, ko, yue | FunASR 1.1 | Hugging Face |
| Whisper small (OpenAI) | no disponible | no disponible | multilingüe | MIT | Hugging Face |

Los datos de parámetros y contexto de las alternativas no están confirmados en la información disponible; se indican como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere la arquitectura, el preprocesado y la decodificación de tokens del modelo base SenseVoiceSmall para funcionar.
- Los formatos BFP4/BFP8 son específicos de Tenstorrent Tensix; no son portables a GPU convencionales sin conversión.
- La cuantización BFP4 puede degradar la precisión de transcripción; el autor recomienda usar la cabeza CTC en BFP8 para conservar el perfil BFP4.
- La release declara solo coreano, aunque el modelo base es multilingüe; el rendimiento en otros idiomas no está garantizado en esta exportación.
- Riesgo de alucinación y errores de transcripción inherentes al modelo base, no evaluados en esta release.
- La licencia FunASR 1.1 impone atribución de autoría, retención del nombre del modelo y cláusulas de conducta comunitaria y terminación; revisar antes de uso comercial.
- Solo el loader de Xylolabs está bajo Apache 2.0; los pesos mantienen la licencia FunASR.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tensix-Precision-Components
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Export sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Repositorio del loader: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix/blob/main/LICENSE
- Código del loader: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix/blob/main/encoder-bfp4-bfp8-bf16/load_components.py
