# transcrisper/Transcrisper-NNEF-Q4

## Resumen

Transcrisper-NNEF-Q4 es un repositorio de pesos NNEF preconvertidos y cuantizados a Q4_0/INT8 que recopila una docena de modelos de reconocimiento automático del habla (ASR) y diarización de hablantes, empaquetados para su ejecución 100 % local en navegador mediante `tract` (WebGPU y WebAssembly). El objetivo no es entrenar un modelo propio, sino ofrecer derivados listos para usar de modelos upstream de terceros (Cohere Labs, Qwen, OpenAI, NVIDIA, IBM, Meta FAIR, AI4Bharat, Salute Devices, entre otros) en un formato de inferencia adecuado para entornos web sin servidor.

El repositorio tiene un tamaño de 6,7 GB y agrupa modelos con prefijos de fichero diferenciados (`parakeet-v3-*`, `qwen3-asr-0.6b-*`, `thewhisper-large-v3-turbo-*`, `granite-speech-5.0-470m-turboctc*`, etc.), junto con un vocabulario compartido `parakeet-vocab.txt` y un diarizador NVIDIA (`nemotron-3-diarizer.q40.nnef.tar`). La relevancia actual radica en la combinación de cuantización a 4 bits, formato NNEF y ejecución vía tract sobre WebGPU/WASM: permite transcripción y diarización en el propio cliente sin enviar audio a un servidor.

La licencia es múltiple y heredada: cada peso conserva la licencia de su modelo upstream (Apache 2.0, MIT, CC BY 4.0, OpenMDW-1.1), documentada en el fichero `NOTICE` y en el directorio `licenses/`. No hay información sobre parámetros totales, longitudes de contexto ni idiomas por cada submodelo más allá de lo que indican los propios nombres y las fichas upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR y diarizacion sobre modelos upstream heterogeneos (Whisper, Conformer/CTC, RNN-T/TDT, etc.), convertidos a NNEF |
| Parametros totales | No disponible de forma agregada; los submodelos declarados rondan entre 300M y 600M (p. ej. IndicConformer 600M, Parakeet TDT 0.6B v3, Qwen3-ASR 0.6B, OmniASR CTC 300M v2) |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 e INT8 (hf: NNEF, uncompressed Q4_0/INT8) |
| Idiomas soportados | No disponible a nivel de repositorio; los submodelos upstream cubren multilingue varIO (p. ej. IndicConformer para lenguas indicas, GigaAM v2 multilingual, Nemotron 3.5 ASR Streaming Multilingual) |
| Licencia | Multi-licencia heredada (`multi-license-see-notice`): Apache 2.0, MIT, CC BY 4.0 y OpenMDW-1.1 segun submodelo |
| Formato de pesos | NNEF (`.nnef.tar`) y vocabulario `parakeet-vocab.txt` |

## Arquitectura y entrenamiento

El repositorio no describe un entrenamiento propio: recoge conversiones de pesos procedentes de checkpoints ONNX o upstream y las compila a NNEF con cuantización Q4_0/INT8. La familia incluye arquitecturas de reconocimiento de habla muy distintas: CTC/Conformer (`indic-conformer-600m-*`, `omniasr-ctc-300m-v2*`), Transducers TDT/RNN-T (`parakeet-v3-*`, `parakeet-ultra-*`, `gigaam-v4-rnnt-*`), encode-decoder tipo Whisper (`thewhisper-large-v3-turbo-*`) y modelos más recientes como Qwen3-ASR 0.6B, Cohere Transcribe 2 Nano, Fluid Speech Pro, IBM Granite Speech 5.0 470M TurboCTC, Reson8 Rumble-2-Flash y Haas-ja v1.5, además de un diarizador específico (Nemotron 3 Diarization). Cada submodelo mantiene su arquitectura original; el aporte del repositorio es el formato de ejecución portable.

No se documentan volúmenes de tokens de entrenamiento, composición del dataset, ni si hubo ajuste con RLHF/DPO. La innovación práctica reside en el pipeline de despliegue: los pesos NNEF se ejecutan con `tract` tanto sobre WebGPU como sobre WebAssembly, lo que habilita inferencia en navegador o en entornos embebidos sin dependencias de backend de red neuronal fuera del propio runtime.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en navegador mediante tract/WebGPU/WASM.
- Diarización de hablantes mediante el submodelo `nemotron-3-diarizer.q40.nnef.tar`.
- Cobertura multilingüe heterogénea según el submodelo elegido (IndicConformer para lenguas indicas, GigaAM v2 multilingual, Nemotron 3.5 ASR Streaming Multilingual, etc.).
- Reconocimiento en streaming en los submodelos que lo soportan (p. ej. Nemotron 3.5 ASR Streaming 0.6B).
- Salidas CTC, TDT/RNN-T y encode-decoder según el modelo activo.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales adicionales (visión, audio a texto con grounding): no disponibles en la información proporcionada.

## Casos de uso

- Transcripción en el navegador por privacidad: integrar el paquete NNEF con tract sobre WebGPU/WASM para transcribir reuniones o notas de voz sin enviar audio a un servidor, usando los 4 bits de cuantización para reducir transferencia.
- Diarización de grabaciones: combinar el submodelo ASR elegido con `nemotron-3-diarizer.q40.nnef.tar` para segmentar quién habla en entrevistas, pódcast o llamadas, ejecutado íntegramente en el cliente.
- Subtitulado/grabación asistida en aplicaciones web: pipeline ligero en WASM que puede correr en dispositivos sin cuota de GPU usando cualquiera de los checkpoints convertidos a INT8.
- Reconocimiento multilingüe en aplicaciones para lenguas indicas: usar `indic-conformer-600m-*` para transcripción en lenguas de la India sin dependencia de servicios en la nube.
- Procesado offline en campo: en entornos con conectividad limitada, desplegar un runtime tract embebido con un submodelo de 300–600M y cuantización Q4_0 para dictado o informes por voz en dispositivo.
- ASR en streaming para asistencia en tiempo real: emplear `nemotron-3.5-*` (0.6B streaming) para alimentar un panel de transcripción casi en vivo dentro de la página.
- Evaluaciones comparativas de checklist de ASR sin infraestructura: cargar varios submodelos en un mismo entorno tract y comparar calidad/velocidad sobre el mismo corpus antes de fijar un modelo para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Los modelos individuales rondan 0,3–0,6B y con cuantización Q4_0/INT8 caben en rangos de pocos cientos de MB a ~1 GB en memoria durante inferencia.
- GPU recomendadas: cualquiera con soporte WebGPU (p. ej. Apple M-series, NVIDIA RTX, AMD Radeon recientes). No se indican requisitos específicos de A100/H100.
- GPU de consumo: por tamaño (submodelos de 300M–600M) y cuantización de 4 bits, es razonable ejecutar en GPU integradas o de gama de entrada con soporte WebGPU; el repositorio no publica listados de compatibilidad verificados.
- Opciones de despliegue: tract (WebGPU y WebAssembly) es el runtime objetivo declarado. vLLM, llama.cpp, Ollama o TGI no figuran en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia |
|---|---|---|---|---|
| Transcrisper-NNEF-Q4 | 300M–600M por submodelo (agregado no disponible) | No disponible | NNEF cuantizado Q4_0/INT8, tract WebGPU/WASM | Multi-licencia heredada (Apache 2.0, MIT, CC BY 4.0, OpenMDW-1.1) |
| Whisper large-v3-turbo (OpenAI) | Turbo aproximadamente 809M | 30 s por ventana | PyTorch, safetensors, CTranslate2, ONNX | MIT |
| Parakeet TDT 0.6B v3 (NVIDIA) | 600M | No disponible | PyTorch, ONNX | CC BY 4.0 |
| Qwen3-ASR 0.6B (Alibaba) | 600M | No disponible | PyTorch, ONNX | Apache 2.0 |

## Limitaciones y advertencias

- Al ser un agregado de conversiones, la calidad final depende del submodelo upstream y de la fidelidad de la cuantización Q4_0/INT8; no se han publicado métricas que cuantifiquen la pérdida por cuantización.
- La licencia es múltiple y distinta por submodelo; es imprescindible revisar `NOTICE` y `licenses/` antes de uso comercial para cada archivo empleado.
- No hay datos de idiomas por submodelo ni de sesgos disponibles en la información del repositorio.
- No es un modelo de instrucciones: no hay soporte de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación y errores de transcripción en condiciones de ruido o acentos no representados en los datasets upstream; no medido en el repositorio.
- Restricciones de contexto y latencia no documentadas; el rendimiento real depende del soporte WebGPU del navegador y del modelo elegido.
- El tamaño del repositorio (6,7 GB) implica que no todo el paquete se carga en memoria simultáneamente; es necesario seleccionar submodelos y gestionar la descarga de forma específica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/transcrisper/Transcrisper-NNEF-Q4
- NOTICE de licencias: https://huggingface.co/transcrisper/Transcrisper-NNEF-Q4/blob/main/NOTICE
- Directorio de licencias: https://huggingface.co/transcrisper/Transcrisper-NNEF-Q4/tree/main/licenses
- Tract (runtime): https://github.com/sonos/tract
- Transcrisper (producto): https://transcrisper.com
- Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano y https://huggingface.co/onnx-community/cohere-transcribe-2.0-nano-ONNX
- FluidVoice Fluid Speech Pro: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro-onnx (base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- Qwen3-ASR 0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B y https://huggingface.co/andrewleech/qwen3-asr-0.6b-onnx
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo y https://huggingface.co/subthx/thewhisper-large-v3-turbo-onnx
- GigaAM Multilingual v2: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2 y https://huggingface.co/moonbox-dev/GigaAM-Multilingual-v2-ONNX
- GigaAM v4: https://huggingface.co/ai-sage/GigaAM-v4 y https://huggingface.co/ai-babai/gigaam-v4-onnx
- IBM Granite Speech 5.0 470M TurboCTC: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc y https://huggingface.co/diarizeapp/granite-speech-5.0-470m-turboctc-onnx
- Reson8 Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash y https://huggingface.co/csukuangfj/sherpa-onnx-rumble-2-flash-2026-12-04
- AI4Bharat IndicConformer 600M: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual y https://huggingface.co/WhyInat1/indic-conformer-600m-onnx
- Haas-ja v1.5: https://huggingface.co/third-intelligence/Haas-ja-v1.5 y https://huggingface.co/third-intelligence/Haas-ja-v1.5-ONNX
- OmniASR CTC 300M v2: https://huggingface.co/facebook/omniASR-CTC-300M-v2 y https://huggingface.co/EmreAkgul/omniASR-CTC-300M-v2-ONNX
- Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra y https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3, https://huggingface.co/grikdotnet/parakeet-tdt-0.6b-fp16 y https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Nemotron 3.5 ASR Streaming 0.6B: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b y https://huggingface.co/soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-FP16
- Nemotron 3 Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization y https://huggingface.co/onnx-community/Nemotron-3-Diarization-ONNX
