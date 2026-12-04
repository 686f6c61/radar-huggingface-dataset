# Roland2531/CosyVoice3-2512-RDNA-HIP

## Resumen

CosyVoice3-2512-RDNA-HIP es un paquete de inferencia nativo para Windows x64 que permite ejecutar el modelo de síntesis de voz CosyVoice3-2512 sobre GPUs AMD de las arquitecturas RDNA 3 y RDNA 4 mediante ROCm e HIP, sin necesidad de instalar el SDK de ROCm en el caso del bundle portable para RX 9070. Lo publica el usuario Roland2531 como build no oficial de la comunidad, e incluye tanto el motor de ejecución (binario `rdna_cosyvoice.exe` y un ZIP portable con las DLLs de ROCm 10.2) como los pesos del modelo TTS ya convertidos al formato propietario `.rcv3`, más un módulo opcional de superresolución de audio (BWE, band-width extension) de 24 kHz a 48 kHz basado en AP-BWE.

El modelo base es CosyVoice3-2512 de FunAudioLLM (Alibaba), un sistema TTS de 24 kHz nativo con licencia Apache-2.0 que soporta nueve idiomas (chino, inglés, japonés, coreano, alemán, español, francés, italiano y ruso). Este repositorio no contiene el modelo original en safetensors ni GGUF, sino una conversión a un formato empaquetado propio (`.rcv3`) con dos variantes de precisión: F16 "audio-lossless" (1,41 GiB) y Q8I-G64 cuantizada a 8 bits (957,9 MiB). El objetivo es ofrecer una vía de despliegue en hardware AMD de consumo (RX 9070, RX 9070 XT, RX 7900 XTX, etc.) donde habitualmente el ecosistema TTS carece de soporte nativo.

La relevancia actual radica en que la verificación en silicio real se ha realizado únicamente sobre una RX 9070 (`gfx1201`); las arquitecturas `gfx1200` y RDNA 3 (`gfx1100`–`gfx1103`) están compiladas y auditadas a nivel de ISA (87/87 registros sin spill) pero no se han ejecutado en hardware físico. Es, por tanto, un proyecto de nicho orientado a usuarios avanzados con GPUs AMD que quieran probar TTS multiidioma de forma local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base CosyVoice3 (TTS con LLM + DiT + HiFT/F0); motor de inferencia nativo HIP/ROCm |
| Parametros totales | no disponible (pesos F16: 1,41 GiB; Q8I: 957,9 MiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (audio-lossless), Q8I-G64 (8 bits, Wave32-SoA); BWE opcional en F16 y Q8I |
| Idiomas soportados | zh, en, ja, ko, de, es, fr, it, ru |
| Licencia | Apache-2.0 (pesos y modelo base); MIT (binarios y BWE AP-BWE) |
| Formato de pesos | `.rcv3` (TTS principal), `.rbwe` (BWE 48 kHz); no safetensors ni GGUF |
| Plataforma | Windows x64 |
| GPUs soportadas | `gfx1200`, `gfx1201` (RDNA 4), `gfx1100`–`gfx1103` (RDNA 3) |
| Frecuencia de muestreo | 24 kHz nativo; 48 kHz con BWE opcional |
| Tamano del repo | 3,3 GB |

## Arquitectura y entrenamiento

El modelo base CosyVoice3-2512 emplea una arquitectura híbrida de TTS que combina un modelo de lenguaje (LLM) para la generación de tokens acústicos, un bloque DiT (Diffusion Transformer) para el modelado de la señal y un vocoder HiFT con modelado de F0 (pitch) para la síntesis final de forma de onda a 24 kHz. El repositorio no documenta el número exacto de parámetros del modelo base, la composición del dataset de entrenamiento ni si se aplicaron etapas de RLHF o DPO; esa información debe consultarse en la documentación oficial de FunAudioLLM/CosyVoice.

La innovación técnica de este repositorio no reside en el modelo sino en el motor de inferencia: un binario nativo HIP que implementa las operaciones del TTS sobre GPUs AMD sin depender de rocFFT, GGML ni FFmpeg. La conversión de pesos preserva el LLM y el DiT en F16 (o Q8I-G64 en la variante cuantizada) mientras mantiene en FP32 nativo el vocoder HiFT, el modelado de F0, las capas de normalización y la LM-head, lo que busca evitar degradación audible en la etapa de síntesis. El módulo BWE AP-BWE (ConvNeXt con pre/post/depthwise en FP32 y pwconv en F16) es independiente y opcional, y eleva la señal de 24 kHz a 48 kHz.

## Capacidades

- Síntesis de voz (TTS) multiidioma en nueve idiomas: chino, inglés, japonés, coreano, alemán, español, francés, italiano y ruso.
- Generación de audio a 24 kHz nativo, con opción de superresolución a 48 kHz mediante el módulo BWE AP-BWE.
- Dos niveles de fidelidad/precisión: F16 "audio-lossless" y Q8I-G64 con menor huella de VRAM.
- Inferencia nativa en GPUs AMD RDNA 3 y RDNA 4 mediante HIP/ROCm 10.2.
- Bundle portable para RX 9070 (`gfx1201`) que no requiere instalar el SDK de ROCm.
- No se documentan en la información disponible capacidades de clonación de voz, control de emoción, tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Síntesis de voz local en equipos con GPU AMD: usuarios con RX 9070 o RX 7900 XTX pueden generar audio TTS sin depender de servicios en la nube, usando el bundle portable o el binario standalone según su arquitectura.
- Doblaje y locución multiidioma: al soportar nueve idiomas, el modelo permite generar pistas de voz en español, inglés, alemán, francés, etc., para vídeos, audiolibros o material formativo, ajustando la precisión (F16 para máxima calidad, Q8I para menor VRAM).
- Accesibilidad y lectores de pantalla: integración en aplicaciones de escritorio Windows que conviertan texto en voz para personas con discapacidad visual, con la ventaja de funcionar sin conexión y sin enviar datos a terceros.
- Generación de audio para prototipos de videojuegos: diálogos de NPCs o narraciones en varias lenguas durante fases de preproducción, con la opción de BWE a 48 kHz para mejorar la fidelidad en mezclas finales.
- Investigación en TTS sobre hardware AMD: el repositorio permite a investigadores evaluar CosyVoice3 en GPUs RDNA sin reescribir el stack de inferencia, comparando variantes F16 frente a Q8I en términos de calidad percibida y consumo de VRAM.
- Creación de contenido para podcasts y audiolibros: generación de narraciones a 48 kHz con el módulo BWE para publicaciones que requieran mayor ancho de banda, manteniendo el proceso completamente local.
- Pruebas de integración en pipelines de audio: el binario puede invocarse desde scripts de automatización en Windows para generar lotes de audio a partir de ficheros de texto, útil en flujos de localización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta la verificación en silicio real de la RX 9070 (`gfx1201`) con salida limpia (`CLI_EXIT=0`, sin warnings en stderr) y la auditoría ISA de las seis arquitecturas (87/87 registros sin spill), pero no incluye métricas objetivas como MOS, WER, RTF ni comparaciones numéricas de calidad de audio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, los pesos ocupan 1,41 GiB (F16) y 957,9 MiB (Q8I); el módulo BWE añade 65,5 MiB (F16). El consumo real dependerá de los buffers de activación del LLM, DiT y HiFT, no documentados.
- GPUs verificadas en hardware: AMD Radeon RX 9070 (`gfx1201`), incluida prueba del ZIP portable con `PATH` limpio.
- GPUs compiladas y auditadas pero no ejecutadas en silicio: `gfx1200` (RDNA 4) y `gfx1100`, `gfx1101`, `gfx1102`, `gfx1103` (RDNA 3, p. ej. RX 7900 XTX, RX 7800 XT, RX 7700 XT).
- Sistema operativo: Windows x64 exclusivamente.
- Dependencias: driver AMD Adrenalin y Microsoft VC++ 2015–2022 Redistributable (x64); el bundle portable incluye las DLLs de ROCm 10.2 (`amdhip64_7.dll`, `rocblas.dll`, `amd_comgr.dll`, `rocm_kpack.dll`, `libhipblaslt.dll`, `libtensilelite-host.dll`, `origami.dll`) y las librerías de kernel por arquitectura.
- Opciones de despliegue: binario CLI `rdna_cosyvoice.exe`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Plataforma | Formato |
|---|---|---|---|---|---|
| CosyVoice3-2512-RDNA-HIP (este repo) | TTS con motor HIP nativo | 9 | Apache-2.0 / MIT | Windows x64, AMD RDNA 3/4 | `.rcv3`, `.rbwe` |
| CosyVoice3-2512 (FunAudioLLM, original) | TTS | 9 | Apache-2.0 | Multiplataforma (PyTorch) | safetensors / PyTorch |
| Build Vulkan/GGML del mismo autor (cosyvoice.cpp-AiTable-Vulkan-Windows-x64) | TTS con motor Vulkan | no disponible | no disponible | Windows x64, Vulkan | no disponible |
| AP-BWE (yxlu-0102) | Superresolución de audio 24k→48k | N/A (procesado de señal) | MIT | Multiplataforma | PyTorch |

La comparativa con otros motores TTS de la misma categoría (p. ej. XTTS, Piper, Kokoro) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Build no oficial de la comunidad: no está afiliado a FunAudioLLM ni a Alibaba; el soporte y la garantía de calidad recaen en el autor del repositorio.
- Verificación limitada: solo la RX 9070 (`gfx1201`) se ha probado en silicio real; el resto de arquitecturas (RDNA 4 `gfx1200` y RDNA 3) están compiladas y auditadas a nivel ISA, pero no ejecutadas, por lo que pueden aparecer fallos en tiempo de ejecución.
- Plataforma restringida: exclusivamente Windows x64; no hay builds para Linux ni macOS.
- Formato propietario: los pesos en `.rcv3` y `.rbwe` no son compatibles con safetensors, GGUF ni con el ecosistema estándar de Hugging Face; requieren el binario específico de este repositorio.
- El bundle portable incluye únicamente las librerías de kernel de `gfx1201`; los usuarios de otras arquitecturas deben aportar su propia instalación de ROCm compatible.
- No se documentan métricas de calidad (MOS, WER), sesgos, tasas de alucinación ni comportamiento en contextos largos; no es posible evaluar la robustez del modelo base a partir de esta información.
- Riesgo de alucinación y artefactos de audio: inherente a los sistemas TTS, aunque no cuantificado en la model card.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene revisar las licencias de las dependencias ROCm (AMD) y del módulo BWE (MIT) incluidas en `licenses/` y `THIRD_PARTY_NOTICES.md`.
- El repositorio no incluye prompts de voz privados ni LoRAs de personajes; solo pesos base estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Roland2531/CosyVoice3-2512-RDNA-HIP
- Código fuente y documentación (GitHub, rama `rdna-hip`): https://github.com/ruina37520198-a11y/cosyvoice.cpp/tree/main/rdna-hip
- Modelo base CosyVoice3-2512 (FunAudioLLM): https://github.com/FunAudioLLM/CosyVoice
- AP-BWE (superresolución 24k→48k): https://github.com/yxlu-0102/AP-BWE
- Build Vulkan/GGML del mismo autor: https://huggingface.co/Roland2531/cosyvoice.cpp-AiTable-Vulkan-Windows-x64
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
