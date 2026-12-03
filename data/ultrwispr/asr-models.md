# ultrwispr/asr-models

## Resumen

`ultrwispr/asr-models` no es un modelo único, sino un repositorio espejo que agrupa 76 artefactos de pesos de reconocimiento automático del habla (ASR) de código abierto, distribuidos por Ultrwispr. El repositorio empaqueta versiones cuantizadas en formato GGUF (67 archivos) y archivos heredados Whisper/ONNX (9 archivos), sumando un total de 67,40 GB. Cada archivo se publica sin modificar y se referencia mediante un catálogo de producción firmado por Ultrwispr en un commit inmutable.

El inventario cubre una amplia gama de familias de modelos ASR: Breeze-ASR-25, Fun-ASR Nano y Multilingual, Qwen3-ASR (0,6B y 1,7B), SenseVoice Small, Voxtral Mini 3B y 4B Realtime y Small 24B, Canary (180M Flash, 1B Flash, 1B v2 y Qwen 2,5B), Cohere Transcribe (general y árabe), GigaAM v3 en sus variantes CTC, E2E-CTC y RNN-T, Granite Speech 4.0 y 4.1, y Moonshine Base en varios idiomas. La mayoría de los pesos son cuantizaciones Q5_K_M o Q8_0 de los modelos originales.

El repositorio resulta relevante porque centraliza en un único punto pesos verificados con SHA-256 y listos para `transcribe.cpp`, lo que facilita el despliegue local de ASR sin depender de las descargas individuales de cada upstream. No se re-licencian los pesos: cada archivo mantiene su licencia original (Apache-2.0, MIT, CC-BY-4.0, FunASR, NVIDIA Open Model License, entre otras).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diversas (según modelo upstream: encoder-decoder, CTC, RNN-T, transformer multimodal) |
| Parámetros totales | 1.543.321.440 (dato agregado del safetensors del repo; varía por artefacto, de 77,5 MB a 17,1 GB) |
| Parámetros activos | no disponible (no es un modelo MoE único) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q5_K_M, Q8_0 (GGUF); archivos ONNX heredados |
| Idiomas soportados | no disponible (depende del modelo; hay variantes específicas para árabe, japonés, coreano, ucraniano y vietnamita) |
| Licencia | mixta: Apache-2.0, MIT, CC-BY-4.0, FunASR, NVIDIA Open Model License y otras licencias upstream |
| Formato de pesos | GGUF, ONNX, safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: es un espejo de pesos. Cada artefacto conserva la arquitectura de su modelo de origen. Los modelos ASR incluidos abarcan enfoques encoder-decoder tipo Whisper (Canary, Voxtral, Breeze), arquitecturas CTC y RNN-T (GigaAM v3), modelos compactos tipo Moonshine (base, con variantes por idioma) y modelos multimodales de lenguaje con capacidad de transcripción (Qwen3-ASR, Granite Speech, Cohere Transcribe). Las cuantizaciones GGUF están pensadas para el motor `transcribe.cpp` de Ultrwispr.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que esa información pertenece a las model cards de los modelos upstream y no se incluye en este repositorio. La innovación técnica destacable es la verificación SHA-256 de cada archivo y la referencia a un commit inmutable, lo que garantiza reproducibilidad en producción.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Variantes multilingües y específicas por idioma (árabe, japonés, coreano, ucraniano, vietnamita).
- Modelos en tiempo real (Voxtral Mini 4B Realtime).
- Modelos compactos para entornos con recursos limitados (Moonshine Base, Canary 180M Flash, SenseVoice Small).
- Modelos de mayor tamaño para mayor precisión (Voxtral Small 24B, Canary-Qwen 2,5B).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Transcripción local de reuniones: usar Voxtral Mini 3B o Canary 1B Flash en formato GGUF con `transcribe.cpp` para transcribir audio sin enviar datos a la nube.
- Subtitulado automático en tiempo real: Voxtral Mini 4B Realtime permite transcripción de baja latencia para streaming de audio.
- Procesamiento por lotes en servidores modestos: Canary 180M Flash y Moonshine Base (77,5 MB) caben en CPU y permiten transcribir grandes volúmenes con bajo coste.
- Transcripción multilingüe: Fun-ASR-MLT-Nano o Qwen3-ASR 1,7B para audio en varios idiomas sin cambiar de motor.
- Dictado y asistentes de voz en dispositivos: SenseVoice Small (252,7 MB) o Moonshine Base por su reducido tamaño y licencia permisiva.
- Investigación en ASR: el repositorio permite comparar múltiples familias (Canary, Voxtral, GigaAM, Granite) con pesos verificados y cuantizaciones homogéneas.
- Integración en aplicaciones de escritorio: el catálogo firmado y los pesos GGUF facilitan el empaquetado de un motor ASR local en aplicaciones de usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde menos de 1 GB (Moonshine Base, Canary 180M Flash en Q8_0) hasta unos 18 GB (Voxtral Small 24B en Q5_K_M).
- GPU recomendadas: RTX 3060/4090 para modelos pequeños y medianos; A100/H100 para Voxtral Small 24B o procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, la mayoría de artefactos (Moonshine, Canary 180M/1B, SenseVoice, GigaAM, Qwen3-ASR 0,6B/1,7B, Granite Speech 1B/2B). Voxtral Small 24B requiere GPU de 24 GB o superior.
- Opciones de despliegue: `transcribe.cpp` (motor nativo de Ultrwispr), llama.cpp para los GGUF compatibles, ONNX Runtime para los archivos heredados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ultrwispr/asr-models (conjunto) | 1,5B (agregado safetensors) | no disponible | mixta upstream | GGUF, ONNX, safetensors | Hugging Face |
| openai/whisper-large-v3 | 1,55B | 30 s de audio | MIT | safetensors, GGUF | Hugging Face |
| nvidia/canary-1b-flash | 1B | no disponible | CC-BY-4.0 | safetensors | Hugging Face |
| mistralai/Voxtral-Mini-3B-2507 | 3B | no disponible | Apache-2.0 | safetensors | Hugging Face |

## Limitaciones y advertencias

- No es un modelo único: las capacidades, idiomas y rendimiento dependen del artefacto concreto que se descargue.
- Las licencias son mixtas y heredadas de los upstream; algunas (FunASR, NVIDIA Open Model License) imponen restricciones adicionales para uso comercial.
- No se incluyen datos de benchmarks ni de evaluación en este repositorio.
- No se especifican los idiomas soportados de forma agregada; hay que consultar cada modelo upstream.
- Riesgo de alucinación y errores de transcripción inherente a cada modelo ASR, no evaluado aquí.
- El tamaño del repo (67,4 GB) exige descarga selectiva de artefactos, no clonado completo.
- La fecha de creación indicada (2026-12-02) es futura respecto a la información habitual; verificar la vigencia del catálogo firmado antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ultrwispr/asr-models
- Sitio de Ultrwispr: https://ultrwispr.com
- Modelos upstream citados (referencia): https://huggingface.co/MediaTek-Research/Breeze-ASR-25, https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512, https://huggingface.co/Qwen/Qwen3-ASR-1.7B, https://huggingface.co/mistralai/Voxtral-Mini-3B-2507, https://huggingface.co/nvidia/canary-1b-flash, https://huggingface.co/ibm-granite/granite-4.0-1b-speech, https://huggingface.co/ai-sage/GigaAM-v3
