# seanlab007/Fun-CosyVoice3-0.5B-2512

## Resumen

Fun-CosyVoice3-0.5B-2512 es un sistema de síntesis de voz (text-to-speech) basado en un modelo de lenguaje grande desarrollado por FunAudioLLM (Alibaba). La versión publicada en este repositorio por el usuario seanlab007 replica el modelo base de 0,5 mil millones de parámetros lanzado en diciembre de 2025, orientado a la síntesis multilingüe zero-shot "in the wild", es decir, clonación de voz con referencias de habla no controladas.

El modelo cubre nueve idiomas (chino, inglés, japonés, coreano, alemán, español, francés, italiano y ruso), más de 18 dialectos y acentos del chino, y admite clonación de voz multilingüe y cross-lingual en modo zero-shot. Incorpora innovaciones como el "pronunciation inpainting" mediante pinyin chino y fonemas CMU ingleses, normalización de texto sin frontend tradicional y streaming bidireccional (texto de entrada y audio de salida) con una latencia anunciada de hasta 150 ms.

Su relevancia actual reside en que demuestra que un modelo TTS de 0,5B puede alcanzar métricas de consistencia de contenido y similitud de hablante competitivas con sistemas cerrados como Seed-TTS o MiniMax-Speech, manteniendo licencia Apache 2.0 y pesos abiertos en safetensors y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (sistema TTS basado en LLM; la model card no detalla la arquitectura interna) |
| Parámetros totales | 0,5B |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors y ONNX) |
| Idiomas soportados | zh, en, fr, es, ja, ko, it, ru, de; más 18+ dialectos/acentos del chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La model card describe Fun-CosyVoice 3.0 como un sistema TTS basado en modelos de lenguaje grandes (LLM) que supera a su predecesor CosyVoice 2.0 en consistencia de contenido, similitud de hablante y naturalidad prosódica. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset. Sí se indica que el modelo admite clonación de voz zero-shot multilingüe y cross-lingual, y que en el ecosistema del proyecto se ha incorporado soporte para entrenamiento con flow matching (desde julio de 2024), Repetition Aware Sampling (RAS) para estabilidad de la decodificación del LLM, caché KV y SDPA para optimización del factor de tiempo real, así como soporte de entrenamiento con GRPO (agosto de 2025), técnica de aprendizaje por refuerzo que se ha aplicado a la variante RL del modelo.

Entre las innovaciones técnicas anunciadas destacan el pronunciation inpainting con pinyin chino y fonemas CMU ingleses para mayor control en producción, la normalización textual integrada sin módulo frontend tradicional, el streaming bidireccional con latencia de hasta 150 ms y el soporte de instrucciones para controlar idioma, dialecto, emoción, velocidad y volumen. El ecosistema sobre el que se ha construido incluye soporte de ejecución con Triton/TRT-LLM y con vLLM para CosyVoice2-0.5B.

## Capacidades

- Generación de voz a partir de texto en nueve idiomas (chino, inglés, francés, español, japonés, coreano, italiano, ruso y alemán).
- Más de 18 dialectos y acentos del chino (Guangdong, Minnan, Sichuan, Dongbei, Shanxi, Shanghai, Tianjin, Shandong, Ningxia, Gansu, entre otros).
- Clonación de voz zero-shot multilingüe y cross-lingual.
- Soporte de instrucciones para controlar emoción, velocidad, volumen, dialecto e idioma.
- Pronunciation inpainting de pinyin chino y fonemas CMU ingleses.
- Normalización de texto: lectura de números, símbolos especiales y formatos variados sin frontend tradicional.
- Streaming bidireccional (entrada de texto y salida de audio) con latencia anunciada de hasta 150 ms.
- Integración de evaluación mediante el conjunto CV3-Eval y los scripts de entrenamiento e inferencia publicados.

## Casos de uso

- Atención al cliente automatizada: el modelo permite gestionar conversaciones de voz en varios idiomas con salida en streaming y latencia baja (hasta 150 ms anunciados), lo que encaja en agentes telefónicos o chatbots de voz con respuesta casi en tiempo real.
- Audiolibros y narración multilingüe: con nueve idiomas y control de instrucciones de velocidad y emoción, se puede narrar contenido largo en distintos idiomas manteniendo una voz de referencia coherente mediante clonación zero-shot.
- Doblaje y localización de vídeo: la clonación cross-lingual permite conservar las características del hablante original al doblar contenido de un idioma a otro, con control de pinyin o fonemas CMU para nombres propios y términos técnicos.
- Locución publicitaria y avisos corporativos: las instrucciones de emoción, velocidad y volumen permiten generar variantes de una misma locución sin regrabar, útiles para campañas o avisos de megafonía.
- Accesibilidad y lectura de pantalla: la normalización integrada de números y símbolos y el soporte de nueve idiomas lo hacen adecuado para convertir documentos, notificaciones o interfaces en audio inteligible.
- Atención al público y avisos en dialectos chinos: los 18+ dialectos y acentos permiten generar mensajes o sistemas de megafonía dirigidos a públicos regionales concretos dentro del mercado chino.
- Evaluación comparativa de investigación TTS: el conjunto CV3-Eval y los scripts de inferencia publicados permiten reproducir benchmarks de CER/WER y similitud de hablante en un entorno open source.

## Benchmarks y rendimiento

| Modelo | Open source | Tamaño | test-zh CER (%) ↓ | test-zh SS (%) ↑ | test-en WER (%) ↓ | test-en SS (%) ↑ | test-hard CER (%) ↓ | test-hard SS (%) ↑ |
|---|---|---|---|---|---|---|---|---|
| Human | - | - | 1,26 | 75,5 | 2,14 | 73,4 | - | - |
| Seed-TTS | No | - | 1,12 | 79,6 | 2,25 | 76,2 | 7,59 | 77,6 |
| MiniMax-Speech | No | - | 0,83 | 78,3 | 1,65 | 69,2 | - | - |
| F5-TTS | Sí | 0,3B | 1,52 | 74,1 | 2,00 | 64,7 | 8,67 | 71,3 |
| Spark TTS | Sí | 0,5B | 1,20 | 66,0 | 1,98 | 57,3 | - | - |
| CosyVoice2 | Sí | 0,5B | 1,45 | 75,7 | 2,57 | 65,9 | 6,83 | 72,4 |
| FireRedTTS2 | Sí | 1,5B | 1,14 | 73,2 | 1,95 | 66,5 | - | - |
| Index-TTS2 | Sí | 1,5B | 1,03 | 76,5 | 2,23 | 70,6 | 7,12 | 75,5 |
| VibeVoice-1.5B | Sí | 1,5B | 1,16 | 74,4 | 3,04 | 68,9 | - | - |
| VibeVoice-Realtime | Sí | 0,5B | - | - | 2,05 | 63,3 | - | - |
| HiggsAudio-v2 | Sí | 3B | 1,50 | 74,0 | 2,44 | 67,7 | - | - |
| VoxCPM | Sí | 0,5B | 0,93 | 77,2 | 1,85 | 72,9 | 8,87 | 73,0 |
| GLM-TTS | Sí | 1,5B | 1,03 | 76,1 | - | - | - | - |
| GLM-TTS RL | Sí | 1,5B | 0,89 | 76,4 | - | - | - | - |
| Fun-CosyVoice3-0.5B-2512 | Sí | 0,5B | 1,21 | 78,0 | 2,24 | 71,8 | 6,71 | 75,8 |
| Fun-CosyVoice3-0.5B-2512_RL | Sí | 0,5B | 0,81 | 77,4 | 1,68 | 69,5 | 5,44 | 75,0 |

## Requisitos de hardware

- El repositorio ocupa 9,7 GB, por lo que el almacenamiento necesario para los pesos en safetensors y ONNX ronda esa cifra.
- VRAM estimada de inferencia: no disponible de forma explícita en la información proporcionada. Un modelo de 0,5B en precisión completa (FP16) ocupa alrededor de 1 GB; en cuantización de 8 bits o 4 bits el requisito sería menor, pero el soporte real de cuantización no está documentado en la model card.
- GPU recomendadas: no disponibles en la información proporcionada. El ecosistema del proyecto menciona soporte de vLLM para CosyVoice2-0.5B y de Triton/TRT-LLM, lo que sugiere despliegue en GPU NVIDIA, si bien no se indican modelos concretos.
- Cabe en GPU de consumo: no se confirma en la documentación; por el tamaño del modelo (0,5B) es plausible en GPU de consumo con 8-16 GB de VRAM, pero debe verificarse con los scripts de inferencia.
- Opciones de despliegue: scripts de inferencia oficiales del repositorio CosyVoice, FastAPI server y client, vLLM (documentado para CosyVoice2-0.5B), Triton/TRT-LLM, y pesos en ONNX. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: el streaming bidireccional anuncia latencia de hasta 150 ms; el throughput concreto no está disponible.

## Comparativa con modelos similares

| Modelo | Open source | Tamaño | test-zh CER (%) ↓ | test-en WER (%) ↓ | test-zh SS (%) ↑ | Licencia |
|---|---|---|---|---|---|---|
| Fun-CosyVoice3-0.5B-2512 | Sí | 0,5B | 1,21 | 2,24 | 78,0 | Apache 2.0 |
| CosyVoice2-0.5B | Sí | 0,5B | 1,45 | 2,57 | 75,7 | Apache 2.0 |
| F5-TTS | Sí | 0,3B | 1,52 | 2,00 | 74,1 | no disponible en la información |
| Spark TTS | Sí | 0,5B | 1,20 | 1,98 | 66,0 | no disponible en la información |
| VoxCPM | Sí | 0,5B | 0,93 | 1,85 | 77,2 | no disponible en la información |
| Index-TTS2 | Sí | 1,5B | 1,03 | 2,23 | 76,5 | no disponible en la información |

Fun-CosyVoice3-0.5B-2512 destaca en similitud de hablante en chino (78,0 %) frente a sus alternativas del mismo tamaño, mientras que VoxCPM presenta mejor CER en chino (0,93 %) y mejor WER en inglés (1,85 %). La variante RL de CosyVoice3 mejora el CER en chino hasta 0,81 % y el WER en inglés a 1,68 %, a costa de una ligera caída en similitud de hablante. Se incluye también Seed-TTS como referencia cerrada con 1,12 % CER en chino y 79,6 % de similitud, aunque no es de código abierto.

## Limitaciones y advertencias

- Riesgo de alucinación y degradación en contenido fuera de distribución: como todo TTS, puede generar errores de pronunciación o contenido inconsistente, especialmente en textos largos, nombres propios o dominios técnicos; de ahí que se ofrezca pronunciation inpainting como mitigación.
- Sesgo y clonación de voz: la capacidad de clonación zero-shot conlleva riesgos de suplantación de identidad y uso indebido, con implicaciones legales y éticas que la licencia no cubre por sí sola.
- Contexto e idiomas: no se especifica longitud de contexto; la cobertura declarada son nueve idiomas y los benchmarks publicados se centran en chino e inglés, sin datos para el resto de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero es responsabilidad del usuario verificar el cumplimiento en el despliegue y en la gestión de datos de voz.
- Caveat de producción: la latencia de 150 ms corresponde a streaming bidireccional en condiciones anunciadas por el proyecto; el rendimiento real depende del hardware y del despliegue. No se documentan requisitos de cuantización ni de GPU en la model card.
- Repositorio espejo: este repo es una copia publicada por el usuario seanlab007 (0 descargas y 0 likes), por lo que se recomienda contrastar con el repositorio oficial FunAudioLLM/Fun-CosyVoice3-0.5B-2512 para pesos y documentación actualizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/seanlab007/Fun-CosyVoice3-0.5B-2512
- Repositorio oficial en Hugging Face: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- ModelScope: https://www.modelscope.cn/models/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Paper CosyVoice 3.0: https://arxiv.org/abs/2505.17589
- Demos de CosyVoice 3.0: https://funaudiollm.github.io/cosyvoice3/
- CV3-Eval: https://github.com/FunAudioLLM/CV3-Eval
- Demos de CosyVoice 2.0: https://funaudiollm.github.io/cosyvoice2/
- Paper de CosyVoice 2.0: https://arxiv.org/abs/2412.10117
- CosyVoice 2.0 en Hugging Face: https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B
- CosyVoice 1.0 en Hugging Face: https://huggingface.co/FunAudioLLM/CosyVoice-300M
- Repositorio de código de CosyVoice: https://github.com/FunAudioLLM/CosyVoice
- Referencia adicional arXiv: https://arxiv.org/abs/2407.05407
