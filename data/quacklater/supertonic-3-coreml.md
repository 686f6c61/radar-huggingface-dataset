# quacklater/supertonic-3-coreml

## Resumen

Supertonic-3 CoreML es la conversión a Core ML del modelo de síntesis de voz Supertonic-3 v1.7.3 de Supertone, realizada por FluidInference y redistribuida aquí por quacklater como espejo para su aplicación Quack Later. Se trata de un sistema TTS multilingüe que ejecuta la inferencia completamente en dispositivo sobre Apple Silicon, aprovechando la Neural Engine y la CPU/GPU del chip sin necesidad de conexión de red una vez descargados los pesos.

El modelo cubre 31 idiomas, genera audio mono a 44,1 kHz y emplea una arquitectura de difusión por flow-matching con classifier-free guidance en 8 pasos de denoising, junto con un vocoder ConvNeXt. El pipeline se descompone en cuatro módulos Core ML independientes: codificador de texto, predictor de duración, estimador vectorial y vocoder, con pesos en FP16 y variantes int8 para el estimador vectorial.

Su relevancia actual reside en que permite TTS de calidad alta y privacidad total en macOS 14+ e iOS 17+, con un rendimiento medido de RTFx ≈ 8,5× en un M2 y ≈ 17-19× cuando tres de los cuatro módulos se asignan a la ANE. El repositorio ocupa 1,1 GB y la licencia es BigScience OpenRAIL-M, con las restricciones de uso que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 4 etapas: text encoder, duration predictor, vector estimator (flow-matching diffusion con ConvNeXt y cross-attention) y vocoder ConvNeXt |
| Parametros totales | no disponible (tamaños por módulo: duration_predictor 1,8 MB; text_encoder 17 MB; vocoder 48 MB; vector_estimator 122 MB FP16 / 62 MB int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (texto se rellena a T=128; buckets latentes de L=128/256/512) |
| Tipos de cuantizacion | FP16 (pesos y activaciones); int8 weight-only con activaciones FP16 en vector_estimator |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | bigscience-openrail-m |
| Formato de pesos | Core ML (mlprogram), FP16; variantes int8 del vector estimator |

## Arquitectura y entrenamiento

El modelo es una conversión de Supertonic-3 v1.7.3 desde ONNX pasando por PyTorch hasta Core ML, realizada por FluidInference. La arquitectura consta de cuatro etapas encadenadas: un text encoder que proyecta embeddings de tokens a características contextuales de forma [B, 256, T]; un duration predictor que estima la duración del enunciado a partir de esas características; un vector estimator que aplica flow-matching diffusion en espacio latente con 8 pasos de denoising y classifier-free guidance implementado mediante duplicación de batch a tamaño 2, usando bloques ConvNeXt con cross-attention al texto y atención de estilo; y un vocoder ConvNeXt que decodifica a forma de onda a 44,1 kHz.

La granularidad temporal es de aproximadamente 11,6 ms por frame de vocoder y 69,7 ms por tick latente. La versión v2 de los bundles (fechada el 2026-10-07) corrige una fuga de padding de la v1: el padding replicate original de las convoluciones ConvNeXt se sustituye por relleno con el último frame válido, lo que eleva la SNR espectral de 1,0 dB (v1 int4) a 25,4 dB (v2 FP16) y reduce la energía en la cola del chunk de -47 dB a -79 dB, igualando al ONNX sin padding. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz multilingüe en 31 idiomas con salida mono a 44,1 kHz en Float32 PCM.
- Estilización de voz zero-shot mediante embeddings de estilo en formato JSON, uno por voz.
- Ejecución completamente en dispositivo sobre Apple Silicon (ANE + CPU + GPU), sin llamadas de red tras la descarga de pesos.
- Inferencia por lotes de segmentos de texto completos en macOS e iOS.
- Integración con el framework Swift FluidAudio para pipelines TTS en producción.
- Control de duración del enunciado mediante el duration predictor.
- Variantes de cuantización int8 para reducir el uso de memoria del estimador vectorial.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de visión o audio de entrada.

## Casos de uso

- Síntesis de voz local en aplicaciones de notas: el modelo permite dictar y reproducir texto en el dispositivo sin enviar datos a servidores, gracias a su ejecución íntegra en ANE y CPU con RTFx ≈ 8,5× en M2.
- Accesibilidad en macOS e iOS: lectura en voz alta de contenido para usuarios con discapacidad visual, con 31 idiomas disponibles y sin dependencia de conectividad.
- Herramientas creativas y edición de audio: generación de locuciones para podcasts o vídeos con estilización de voz zero-shot mediante embeddings JSON por voz.
- Integración en apps de producción mediante FluidAudio: el framework Swift permite incrustar el pipeline TTS en aplicaciones iOS 17+ y macOS 14+ con módulos Core ML ya empaquetados.
- Asistentes de voz embebidos: síntesis de respuestas en tiempo real con latencia de 0,74 s para 6,32 s de audio en M2, adecuada para interacción conversacional.
- Procesamiento por lotes de documentos: conversión de grandes volúmenes de texto a audio en local, aprovechando el throughput de 17-19× con asignación ANE de tres de los cuatro módulos.
- Aplicaciones de privacidad reforzada: sectores como salud o legal donde el audio no puede salir del dispositivo, con garantía de que no hay llamadas de red una vez descargados los modelos.

## Benchmarks y rendimiento

| Modulo | Tamano | Predict (M2, FP16) | Colocacion de computo |
|---|---|---|---|
| duration_predictor | 1,8 MB | 0,82 ms | CPU |
| text_encoder | 17 MB | 2,15 ms | 62 % ANE |
| vocoder | 48 MB | 1,17 ms | 100 % ANE |
| vector_estimator (FP16) | 122 MB | 9,29 ms | CPU + GPU |
| vector_estimator (int8) | 62 MB | ~igual | int8 weight-only / FP16 acts; ~10 % menos RSS pico, RMSE ≈ 0,016 vs FP16 |

Rendimiento extremo a extremo en M2 (macOS 26.5, FP16, 8 pasos de denoising): 0,74 s para sintetizar 6,32 s de audio de una frase en inglés, equivalente a RTFx ≈ 8,5×; con la asignación ANE actual (3 de 4 módulos en ANE) se alcanza RTFx ≈ 17-19×. La salida se verificó contra el ASR FluidAudio Parakeet TDT. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible, al tratarse de un modelo TTS.

## Requisitos de hardware

- Plataformas soportadas: macOS 14+ (se recomienda Apple Silicon) e iOS 17+; los módulos mlprogram exigen un target mínimo de despliegue iOS 18+.
- VRAM/ memoria unificada estimada: el repositorio completo ocupa 1,1 GB; el vector estimator FP16 son 122 MB y su variante int8 62 MB, con un ahorro de ~10 % de RSS pico en int8.
- GPU recomendadas: no aplica GPU dedicada; el modelo usa la Neural Engine, CPU y GPU integradas de Apple Silicon. El rendimiento documentado es en M2.
- Cabe en cualquier dispositivo Apple Silicon con macOS 14+ o iOS 17+, incluidos iPhone y iPad recientes.
- Opciones de despliegue: Core ML (mlprogram) directamente, o a través del framework Swift FluidAudio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: 0,74 s por frase de 6,32 s de audio en M2 (RTFx ≈ 8,5×); RTFx ≈ 17-19× con asignación ANE de 3 de 4 módulos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| supertonic-3-coreml (este) | no disponible (módulos de 1,8 a 122 MB) | no disponible | 31 | bigscience-openrail-m | Core ML, on-device Apple |
| Supertone/supertonic-3 (original) | no disponible | no disponible | 31 | bigscience-openrail-m | ONNX |
| FluidInference/supertonic-3-coreml | idéntico (es el original de esta conversión) | no disponible | 31 | bigscience-openrail-m | Core ML |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento objetiva con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia BigScience OpenRAIL-M: incluye restricciones de uso que se aplican a cualquier redistribución o uso de esta copia; es necesario revisar las cláusulas antes de un uso comercial.
- Este repositorio es un espejo de FluidInference/supertonic-3-coreml en el commit 2b5b939dfa1bca362c5212dcafeb8aadde90b1bc; los archivos de modelo no se han modificado, solo se añadió el aviso de espejo.
- El modelo está limitado a plataformas Apple (macOS 14+, iOS 17+, target de despliegue iOS 18+ para mlprogram); no es portable a otros sistemas sin reconversión.
- La versión v1 de los bundles presenta una fuga de padding que produce energía audible en los últimos ~250 ms de la mayoría de chunks y deriva en duración y embeddings de texto; debe usarse la v2 con FluidAudio igual o posterior al release con PR #1002.
- No se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada.
- El rendimiento medido corresponde a un M2; en dispositivos inferiores (iPhone, iPad) la latencia y el throughput pueden diferir.
- No se especifican límites de longitud de texto más allá del padding a T=128, ni comportamiento con entradas fuera de ese rango.
- El modelo es exclusivamente TTS: no procesa audio de entrada ni realiza otras tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/quacklater/supertonic-3-coreml
- Repositorio original de la conversión: https://huggingface.co/FluidInference/supertonic-3-coreml
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Script de conversión: https://github.com/FluidInference/mobius/tree/main/models/tts/supertonic-3/coreml
- Integración FluidAudio: https://github.com/FluidInference/FluidAudio/tree/main/Sources/FluidAudio/TTS/Supertonic3
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
- Discord: https://discord.gg/WNsvaCtmDe
