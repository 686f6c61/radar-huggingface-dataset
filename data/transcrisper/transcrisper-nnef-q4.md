# transcrisper/Transcrisper-NNEF-Q4

## Resumen

Transcrisper-NNEF-Q4 es un repositorio de pesos cuantizados en formato NNEF (`Q4_0` e `INT8`) que empaqueta conversiones de diez modelos de reconocimiento automático del habla (ASR) y diarización de hablantes, destinados a ejecutarse íntegramente en el navegador mediante `tract` (Sonos) sobre WebGPU y WebAssembly. Lo publica el proyecto Transcrisper, que utiliza estos artefactos en su producto de transcripción local (transcrisper.com), de modo que el audio del usuario no abandona el dispositivo.

No se trata de un modelo único entrenado por el autor, sino de un conjunto de derivados cuantizados de modelos de terceros: Cohere Transcribe 2 Nano, FluidVoice Fluid Speech Pro, Qwen3-ASR 0.6B, Whisper Large v3 Turbo, GigaAM Multilingual v2, Granite Speech 5.0 470M TurboCTC, Parakeet Ultra, Parakeet TDT 0.6B v3, Nemotron 3.5 ASR Streaming 0.6B, Nemotron 3 Diarization y Sortformer v2.1. El repositorio ocupa 4,8 GB y su relevancia radica en que ofrece una vía práctica para desplegar ASR y diarización de calidad en el cliente sin servidor, algo poco habitual en este ecosistema.

La licencia es múltiple: cada archivo hereda la licencia de su modelo original (Apache 2.0, MIT, CC BY 4.0, OpenMDW-1.1 y NVIDIA Open Model License), documentadas en el directorio `licenses/` y en el fichero `NOTICE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo de modelos ASR y diarización (encoder-decoder tipo Whisper, CTC/TDT, streaming ASR, diarización tipo Sortformer); cada submodelo conserva su arquitectura original |
| Parametros totales | Variable por submodelo; los identificados en los nombres van de 0,47B a ~0,6B (p. ej. Granite 470M, Qwen3-ASR 0.6B, Parakeet TDT 0.6B, Nemotron 0.6B); Whisper Large v3 Turbo y otros no especifican cifra en la información disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende de la ventana de audio de cada submodelo) |
| Tipos de cuantizacion | `Q4_0` (cuantización simétrica por bloques de 32, 4 bits) en capas lineales de encoder/diarizador; `INT8` en embeddings de tokens de Qwen3-ASR |
| Idiomas soportados | No disponibles en la ficha; algunos submodelos son multilingües por su origen (Whisper, GigaAM Multilingual, Nemotron Streaming Multilingual) |
| Licencia | Múltiple (`multi-license-see-notice`): Apache 2.0, MIT, CC BY 4.0, OpenMDW-1.1 y NVIDIA Open Model License según el submodelo |
| Formato de pesos | NNEF sin comprimir (`.nnef.tar`) y binarios de embeddings cuantizados; origen ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: realiza normalización de grafos para compatibilidad con WebGPU y WebAssembly en `tract` 0.23.11+, cuantización selectiva a 4 bits (`Q4_0`, bloques simétricos de 32) de las capas lineales de encoder y diarizador, cuantización `INT8` de los embeddings de tokens de Qwen3-ASR, y exportación a archivos `.nnef.tar` sin compresión. Los modelos base proceden de fuentes ONNX publicadas por la comunidad (por ejemplo, `onnx-community`, `istupakov`, `andrewleech`) o directamente de los creadores originales.

Las arquitecturas subyacentes son diversas: Whisper Large v3 Turbo (encoder-decoder transformer), Parakeet TDT 0.6B v3 (transducer TDT), Granite Speech 5.0 470M TurboCTC (CTC), Qwen3-ASR 0.6B (modelo basado en Qwen3), GigaAM Multilingual v2, Nemotron 3.5 ASR Streaming 0.6B (streaming) y los diarizadores Nemotron 3 Diarization y Sortformer v2.1 (streaming de hasta 4 hablantes). No se detallan en la información disponible los datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en los modelos originales.

## Capacidades

- Reconocimiento automático del habla (ASR) con múltiples motores alternativos según el caso de uso (precisión, streaming, multilingüe, tamaño reducido).
- Diarización de hablantes, incluyendo streaming con Sortformer v2.1 (hasta 4 hablantes) y Nemotron 3 Diarization.
- Ejecución 100% local en navegador mediante `tract` sobre WebGPU y WebAssembly, sin envío de audio a servidores.
- Compatibilidad con modelos multilingües (Whisper Large v3 Turbo, GigaAM Multilingual v2, Nemotron 3.5 ASR Streaming Multilingual 0.6B).
- Soporte de streaming ASR con Nemotron 3.5 ASR Streaming 0.6B.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal ni visión: el ámbito es exclusivamente audio a texto y diarización.

## Casos de uso

- Transcripción en el navegador con privacidad por diseño: integrar los `.nnef.tar` en una aplicación web con `tract` + WebGPU para transcribir reuniones o notas de voz sin que el audio salga del dispositivo; adecuado por la naturaleza local y por la variedad de motores disponibles.
- Actas de reuniones con separación de hablantes: combinar un motor ASR (p. ej. Parakeet TDT 0.6B v3 o Whisper Large v3 Turbo) con Sortformer v2.1 para etiquetar intervenciones de hasta cuatro participantes en tiempo real.
- Subtitulado y transcripción de vídeo en el cliente: usar Whisper Large v3 Turbo cuantizado para generar subtítulos multilingües en editores web o extensiones de navegador sin backend.
- Dictado y accesibilidad: emplear un motor ligero (Granite Speech 470M TurboCTC o Qwen3-ASR 0.6B) para dictado en campos de formulario con baja latencia y bajo consumo de memoria.
- Transcripción en streaming para atención al cliente: Nemotron 3.5 ASR Streaming 0.6B permite transcripción incremental en llamadas o chats de voz dentro de una aplicación web.
- Procesamiento offline en dispositivos con recursos limitados: los modelos cuantizados `Q4_0` reducen la huella de memoria y permiten ejecución en portátiles sin GPU dedicada mediante WebAssembly.
- Anonimización y análisis de audio sensible: al ejecutarse localmente, encaja en flujos con requisitos de cumplimiento (sanidad, legal) donde no se permite subir grabaciones a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, DER ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 4,8 GB; cada submodelo individual es mucho menor (los identificados rondan 0,47B–0,6B parámetros, con cuantización `Q4_0`/`INT8`, lo que sugiere huellas del orden de cientos de MB por modelo, aunque no se detalla cifra exacta).
- GPU recomendadas: no se especifican; el diseño apunta a WebGPU en el navegador, por lo que cualquier GPU con soporte WebGPU (integrada o dedicada) es candidata.
- Compatibilidad con GPU de consumo: sí, el objetivo declarado es ejecución en navegador sobre hardware de consumo; no se indican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: `tract` 0.23.11+ (WebGPU y WebAssembly); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Transcrisper-NNEF-Q4 | 0,47B–0,6B por submodelo (aprox.) | No disponible | No disponible | Múltiple (Apache 2.0, MIT, CC BY 4.0, OpenMDW-1.1, NVIDIA OML) | Hugging Face, formato NNEF para `tract` |
| Whisper Large v3 Turbo (original) | No disponible en la ficha | No disponible | No disponible | MIT | Hugging Face, múltiples formatos (safetensors, GGUF, ONNX) |
| NVIDIA Parakeet TDT 0.6B v3 (original) | 0,6B | No disponible | No disponible | CC BY 4.0 | Hugging Face, NeMo |
| Qwen3-ASR 0.6B (original) | 0,6B | No disponible | No disponible | Apache 2.0 | Hugging Face |

La diferencia clave frente a los originales es el formato: NNEF cuantizado para `tract` en navegador, no safetensors ni GGUF. No hay datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- Licencia múltiple: cada submodelo conserva su licencia original; es obligatorio revisar `NOTICE` y `licenses/` antes de uso comercial. Sortformer v2.1 está bajo NVIDIA Open Model License y Qwen3-ASR requiere mantener el aviso de copyright de Alibaba Cloud.
- Los creadores originales no respaldan Transcrisper ni el uso de estos modelos.
- La cuantización `Q4_0` e `INT8` puede degradar la precisión respecto a los modelos originales en fp16/fp32; no se documenta el impacto medido en WER o DER.
- No se especifican idiomas soportados ni longitud de contexto; conviene validar por submodelo antes de producción.
- La ejecución en navegador depende de WebGPU y de `tract` 0.23.11+; la compatibilidad con navegadores y dispositivos concretos no está documentada.
- Riesgo de alucinación típico de modelos ASR en audio ruidoso o con solapamiento de hablantes; no hay métricas publicadas que lo cuantifiquen.
- El repositorio no incluye código de inferencia ni pipeline de referencia; el usuario debe integrar `tract` por su cuenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/transcrisper/Transcrisper-NNEF-Q4
- Aviso de licencias: https://huggingface.co/transcrisper/Transcrisper-NNEF-Q4/blob/main/NOTICE
- Directorio de licencias: https://huggingface.co/transcrisper/Transcrisper-NNEF-Q4/tree/main/licenses
- Producto Transcrisper: https://transcrisper.com
- `tract` (Sonos): https://github.com/sonos/tract
- Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- FluidVoice Fluid Speech Pro: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro-onnx
- Qwen3-ASR 0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Whisper Large v3 Turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- GigaAM Multilingual v2: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Granite Speech 5.0 470M TurboCTC: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Nemotron 3.5 ASR Streaming 0.6B: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Nemotron 3 Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Sortformer v2.1: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
