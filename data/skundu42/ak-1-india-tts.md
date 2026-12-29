# skundu42/ak-1-india-tts

## Resumen

AK-1 India TTS (`skundu42/ak-1-india-tts`) es un modelo de síntesis de voz (text-to-speech) de 1,7B parámetros desarrollado por el usuario `skundu42`, que cubre las 22 lenguas programadas de la India, el inglés indio y el cambio de código (code-switching) natural entre ellas. Resuelve el problema de la cobertura y la fidelidad fonética en lenguas índicas: en lugar de un vocabulario BPE general de 151.936 tokens, utiliza un tokenizador Unigram alineado a sílabas ortográficas (*aksharas*) con 24.576 tokens sin pérdida, lo que elimina la fragmentación en bytes UTF-8 de escrituras como devanagari, tamil, gurmukhi, perso-arábigo o ol chiki.

El modelo parte de `Qwen/Qwen3-TTS-12Hz-1.7B-Base` y se ha ajustado con 603 horas de voz en estudio y datos filtrados por calidad de `ai4bharat/Rasa`, `ai4bharat/indicvoices_r` y `blabble-io/libritts_r`, entrenando en un clúster de 8× NVIDIA H200. Sus capacidades diferenciales son la clonación de voz cero-shot (similitud de hablante ECAPA media de 0,9866 en 24 evaluaciones de idioma) y el control explícito de emoción y estilo de entrega.

Es relevante ahora porque cubre un hueco real en TTS abierto: cobertura paníndica con licencia Apache 2.0, sin depender de servicios propietarios, y con despliegue local viable tanto en GPU PyTorch como en Apple Silicon mediante una variante MLX de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3TTSForConditionalGeneration`: Talker de 1,7B + Code Predictor de 5 capas + encoder de hablante ECAPA |
| Parametros totales | 1.667.844.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la información proporcionada) |
| Tipos de cuantizacion | 8 bits en la variante MLX (`ak-1-india-tts-mlx-8bit`); cuantizaciones adicionales no disponibles |
| Idiomas soportados | 22 lenguas programadas de la India (asamés, bengalí, bodo, dogri, guyaratí, hindi, kannada, cachemirí, konkani, maithili, malayalam, manipurí, maratí, nepalí, odia, panyabí, sánscrito, santalí, sindhi, tamil, telugu, urdu), inglés y code-switching (`auto`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; variante MLX de 8 bits en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-TTS: un componente Talker de 1,7B parámetros, un Code Predictor de 5 capas y un encoder de hablante ECAPA. El códec de voz opera a 12,5 Hz (etiquetado como 12Hz) con 16 codebooks RVQ y salida de onda a 24 kHz. La condicionación de idioma se hace con slots dedicados de `codec_language_id`: 22 ranuras índicas (2072–2093), 10 idiomas base y el modo `auto`. La condicionación de emoción se inyecta por la vía de texto con el prefilling del canal de texto (`<|im_start|>user\n{instruct}<|im_end|>\n`), sin embedding de códec, con máscara de pérdida `-100` y dropout CFG. La clonación de voz admite dos modos: ICL (con `ref_audio` y `ref_text`) y solo x-vector (con `ref_audio`).

La innovación principal es el tokenizador Akshara (`skundu42/akshara-tts-24k`), un Unigram sin pérdida de 24.576 tokens alineado a sílabas ortográficas, trasplantado con 5.387 copias exactas y 18.932 inicializaciones por media de subpalabras. El entrenamiento se hizo en tres etapas sobre 603 horas de audio (estudio y datos filtrados estrictamente por calidad), con una fase final de ajuste únicamente con `Rasa` y `LibriTTS-R` (`val_c0_loss = 1,0306`, `val_sub_loss = 4,5856`), incluyendo datos bengalíes curados con acento urbano y de Kolkata. No se informa de número total de tokens de entrenamiento ni de uso de RLHF o DPO.

## Capacidades

- Generación de voz a partir de texto en 24 idiomas (22 índicos + inglés) con condicionación de idioma nativa por `codec_language_id`.
- Cambio de código natural (hindi-inglés, etc.) mediante el modo `auto`.
- Clonación de voz cero-shot en dos modalidades: ICL (audio de referencia + transcripción) y solo x-vector (solo audio de referencia).
- Control explícito de emoción: 6 emociones (`happy`, `sad`, `angry`, `fear`, `surprise`, `disgust`), estado `neutral` e instrucciones libres.
- Control de estilo de entrega con 4 estilos de estudio: `news`, `storytelling`, `conversational` y `assistant`.
- Síntesis por lotes (batched) en PyTorch GPU, con código del Code Predictor de 15 pasos y `torch.compile` con CUDA Graph.
- Ejecución local en Apple Silicon mediante la variante MLX de 8 bits.
- Soporte de escrituras diversas: devanagari, bengalí-asamés, gurmukhi, guyaratí, odia, tamil, telugu, kannada, malayalam, perso-arábigo, Meetei Mayek y ol chiki.
- No dispone de vision, audio de entrada ni capacidades de razonamiento general: es un modelo exclusivamente de text-to-speech.

## Casos de uso

- **Locución de noticieros regionales**: con el estilo `news` y condicionación de idioma por `codec_language_id`, se generan boletines en cualquiera de las 22 lenguas programadas manteniendo un timbre de presentador fijo mediante clonación x-vector.
- **Audiolibros y narración**: el estilo `storytelling` y el control de emoción (`happy`, `sad`, `fear`) permiten segmentar un capítulo por escenas y asignar tono a cada una sin recortar el audio.
- **Asistentes de voz para servicios públicos**: el estilo `assistant` en modo `conversational` cubre atención telefónica o de kiosco en hindi, tamil, bengalí o maratí con un mismo modelo y una única referencia de voz.
- **Doblaje y localización de vídeo**: la combinación de ICL (`ref_audio` + `ref_text`) y code-switching `auto` permite doblar contenido que mezcla inglés e hindi sin cambiar de modelo ni de referencia.
- **Accesibilidad y lectura de pantalla**: síntesis en tiempo casi real (1,75× más rápido que tiempo real, RTF 0,57× en Apple M3 Pro con MLX 8 bits) para leer textos largos en lenguas con poca cobertura en TTS comercial.
- **Generación de datos sintéticos para entrenar ASR**: al ser Apache 2.0 y cubrir 24 variedades con control de emoción, se puede generar corpus etiquetados de voz en estudio para modelos de reconocimiento de habla índica.
- **Contenido educativo en sánscrito y lenguas minoritarias**: santalí (ol chiki), manipurí (Meetei Mayek), bodo, dogri o maithili, que no suelen estar cubiertos por TTS propietarios, se pueden sintetizar con el tokenizador Akshara sin fragmentación de script.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER/MOS) en la información disponible. Los únicos datos cuantitativos publicados son de similitud de hablante y de velocidad de inferencia:

| Metrica | Valor |
|---|---|
| Similitud ECAPA media (24 evaluaciones ICL con clips neutros de estudio) | 0,9866 |
| Mejor idioma (nepalí) | 0,9922 |
| Peor idioma (asamés) | 0,9757 |
| Suite de emociones (27 clips, 5 idiomas) | 0,9839 |
| Hindi | 0,9888 |
| Hinglish / code-switch (`auto`) | 0,9880 |
| Inglés | 0,9861 |
| Bengala | 0,9870 |
| Tamil | 0,9869 |
| Telugu | 0,9896 |
| Panyabí | 0,9914 |
| Maratí | 0,9910 |
| Guyaratí | 0,9875 |
| Kannada | 0,9899 |
| Malayalam | 0,9913 |
| Odia | 0,9807 |
| Urdu | 0,9859 |
| Asamés | 0,9757 |
| Bodo | 0,9790 |
| Dogri | 0,9814 |
| Cachemirí | 0,9830 |
| Konkani | 0,9894 |
| Maithili | 0,9881 |
| Manipurí | 0,9847 |
| Sánscrito | 0,9871 |
| Santalí | 0,9887 |
| Sindhi | 0,9859 |
| RTF local en Apple M3 Pro (MLX 8 bits) | 0,57× (1,75× más rápido que tiempo real) |
| Pérdidas de validación finales | `val_c0_loss = 1,0306`, `val_sub_loss = 4,5856` |

## Requisitos de hardware

- **VRAM estimada**: con 1,667.844.160 parámetros, en fp16/bf16 los pesos ocupan aproximadamente 3,3 GB y el total de inferencia se sitúa en torno a 5–7 GB con los buffers del códec y el encoder ECAPA; no se publica una cifra oficial de VRAM.
- **GPU recomendadas**: el entrenamiento se realizó en 8× NVIDIA H200; para inferencia se menciona soporte de GPU PyTorch con síntesis por lotes y `torch.compile` con CUDA Graph, sin lista explícita de modelos recomendados.
- **Consumer GPU**: con ~4,1 GB de repositorio en safetensors, puede caber en tarjetas de 8 GB o más, aunque no se documenta una configuración concreta.
- **Apple Silicon**: la variante `ak-1-india-tts-mlx-8bit` se ejecuta a 0,57× RTF en un M3 Pro, es decir, 1,75× más rápido que tiempo real.
- **Opciones de despliegue**: librería `qwen-tts`, PyTorch GPU, MLX (8 bits) en Apple; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: solo se publica el RTF de 0,57× en M3 Pro con MLX 8 bits; el resto no está disponible.

## Comparativa con modelos similares

No hay datos de benchmark comparativos publicados frente a otros modelos de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AK-1 India TTS | 1,7B | no disponible | ECAPA 0,9866 (24 idiomas); RTF 0,57× en M3 Pro (MLX 8 bits) | Apache 2.0 | Hugging Face (safetensors, MLX 8 bits) |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | no disponible | no disponible | no disponible | Hugging Face (modelo base del que deriva AK-1) |
| Alternativas de TTS índico de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos**: el entrenamiento se apoya en corpus con predominio de voz en estudio y datos curados con acento urbano/Kolkata en bengalí; las variedades dialectales rurales y las voces no profesionales pueden quedar peor representadas.
- **Alucinación y artefactos**: como TTS, los riesgos son de pronunciación errónea, prosodia atípica o artefactos del códec; no se han publicado métricas de WER invertido o MOS que permitan cuantificarlo.
- **Cobertura de idioma**: las cifras de similitud de hablante más bajas corresponden al asamés (0,9757), bodo (0,9790) y odia (0,9807), lo que sugiere menor fidelidad en esas lenguas.
- **Licencia**: Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, que no se detalla en la información disponible; conviene verificarla antes de distribuirlo.
- **Reproducibilidad y soporte**: el repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-29, por lo que no hay evidencia pública de uso en producción; la documentación no especifica longitudes de contexto ni límites de texto de entrada.
- **Dependencias de despliegue**: fuera de PyTorch GPU y MLX en Apple Silicon, no se documenta compatibilidad con los ecosistemas habituales de serving; la cuantización a 8 bits solo está verificada en la ruta MLX.
- **Riesgo de uso indebido de la clonación**: el modelo permite clonar voces con pocos segundos de referencia; en producción conviene aplicar controles de consentimiento y detección de voz sintética.
- **Consistencia de datos**: la model card aparece truncada en el apartado de emociones y no incluye resultados de benchmarks estandarizados.

## Enlaces

- [Modelo en Hugging Face: skundu42/ak-1-india-tts](https://huggingface.co/skundu42/ak-1-india-tts)
- [Tokenizador Akshara: skundu42/akshara-tts-24k](https://huggingface.co/skundu42/akshara-tts-24k)
- [Variante MLX 8 bit: skundu42/ak-1-india-tts-mlx-8bit](https://huggingface.co/skundu42/ak-1-india-tts-mlx-8bit)
- [Modelo base: Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base)
- Dataset `ai4bharat/Rasa`
- Dataset `ai4bharat/indicvoices_r`
- Dataset `blabble-io/libritts_r`
