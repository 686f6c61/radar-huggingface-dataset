# skundu42/ak-1-india-tts-mlx-8bit

## Resumen

AK-1 India TTS (8-bit MLX) es la cuantización oficial de 8 bits para Apple Silicon del modelo `skundu42/ak-1-india-tts`, un sistema de texto a voz (TTS) de 1,7B de parámetros derivado de Qwen3-TTS-12Hz-1.7B-Base con un tokenizador Akshara de 24k tokens. Resuelve la síntesis de voz natural en las 22 lenguas programadas de la India, inglés indio y code-switching, con clonación de voz zero-shot y control explícito de emoción y estilo.

La relevancia del checkpoint está en su despliegue local en Apple Silicon: la cuantización affine de 8 bits (q_bits=8, group_size=64) sobre las capas lineales del Talker y del Code Predictor reduce el peso en disco a aproximadamente 2,4 GB, manteniendo a precisión completa los módulos críticos para el timbre y la fidelidad silábica (`text_embedding`, `codec_embedding`, `speaker_encoder` ECAPA y `speech_tokenizer` 12Hz RVQ). Según el autor, el modelo sintetiza 1,75 veces más rápido que tiempo real (RTF 0,57x) en un Apple M3 Pro de 18 GB de memoria unificada.

El modelo está licenciado bajo Apache 2.0 y se distribuye en formato safetensors compatible con la librería `mlx-audio`, con salida de audio PCM WAV mono a 24 kHz. El repositorio tiene un tamaño de 2,6 GB y, en el momento de la consulta, cero descargas y cero «likes» en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS-12Hz-1.7B-Base (Talker + Code Predictor + tokenizador Akshara de 24k tokens, speech tokenizer RVQ 12Hz) |
| Parámetros totales | 1,7B (modelo base); recuento de parámetros del checkpoint cuantizado no verificado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 8-bit affine (q_bits=8, group_size=64) solo en capas lineales de Talker y Code Predictor; resto en precisión completa |
| Idiomas soportados | 22 lenguas programadas de la India (hindi, bengalí, tamil, telugu, maratí, guyaratí, panyabí, kannada, malayalam, odia, urdu, asamés, bodo, dogri, cachemir, konkani, maithili, manipuri, nepalí, sánscrito, santalí, sindhi) + inglés + code-switching automático |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería `mlx-audio`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-TTS en variante de 12 Hz y 1,7B parámetros: un módulo Talker que genera tokens de voz y un Code Predictor, junto con un speech tokenizer RVQ de 12 Hz que codifica y decodifica el audio a 24 kHz. El tokenizador de texto es Akshara, con un vocabulario de 24k tokens orientado a escrituras índicas. La cuantización afecta exclusivamente a las capas lineales del Talker y del Code Predictor, mientras que los embeddings de texto y códec, el encoder de hablante ECAPA y el speech tokenizer permanecen en precisión completa. El proceso de conversión documentado por el autor es `python -m mlx_audio.convert --hf-path skundu42/ak-1-india-tts --mlx-path ./ak-1-india-tts-mlx-8bit -q --q-bits 8 --q-group-size 64`.

El autor menciona datos de entrenamiento en tres etapas sobre 8 GPU H200 y conjuntos de datos como ai4bharat/Rasa, ai4bharat/indicvoices_r y blabble-io/libritts_r, aunque la descripción detallada de composición, número de tokens, fases de RLHF o DPO y curvas de entrenamiento queda referenciada a la model card del modelo base y no se detalla en el fragmento disponible.

## Capacidades

- Síntesis de voz TTS con salida PCM WAV mono a 24 kHz.
- Clonación de voz zero-shot mediante audio de referencia y su transcripción (`ref_audio`, `ref_text`).
- Control explícito de emoción y estilo: `happy`, `sad`, `angry`, `fear`, `surprise`, `disgust`, `news`, `storytelling`, `conversational`, `assistant`, `neutral`, además de instrucciones libres con `instruct="..."`.
- Soporte de guiones multi-bez («multi-beat») con control por segmento de emoción y duración.
- Cobertura multilingüe de 22 lenguas programadas de la India, inglés y code-switching automático (`auto`).
- Parámetros de muestreo ajustables: `temperature`, `top_p`, `repetition_penalty`.
- Inferencia local en Apple Silicon mediante `mlx-audio`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio de entrada más allá del audio de referencia para clonación.

## Casos de uso

- Atención al cliente en lenguas índicas: el modelo puede sintetizar respuestas en hindi, bengalí, tamil y el resto de lenguas programadas con la emoción `assistant` o `conversational` y clonar la voz de un locutor corporativo a partir de unos segundos de referencia, lo que permite desplegar interfaces de voz en dispositivos Apple locales sin enviar audio a la nube.
- Audiolibros y narración: con estilo `storytelling` y el modo multi-beat de `synthesize_script`, un texto largo se puede segmentar en bloques con emociones distintas (por ejemplo, `conversational`, `storytelling`, `happy`) manteniendo la misma voz clonada y una cadencia uniforme.
- Publicidad y piezas de audio comerciales: el autor documenta la síntesis de un anuncio completo de 18 bloques de 163,72 s en 93,37 s de reloj en un M3 Pro, lo que permite iterar guiones y locuciones localmente sin coste de API.
- Accesibilidad y lectura en voz alta: la cobertura de las 22 lenguas programadas permite convertir contenido en hindi, urdu, asamés, sánscrito o sindhi en audio para usuarios con discapacidad visual, ejecutándose en un portátil Apple sin GPU dedicada.
- E-learning y contenidos formativos multilingües: un mismo guion puede renderizarse en varias lenguas y con distintos estilos (`news`, `conversational`, `assistant`) para cursos en nepalí, maratí o guyaratí, usando el mismo audio de referencia como identidad de voz del profesor.
- Doblaje y localización de vídeo: la clonación zero-shot permite reproducir el timbre de un actor original en otra lengua programada, y el control de emoción por segmento facilita ajustar la interpretación a la escena, siempre que los derechos de la voz de referencia lo permitan.
- Pruebas de concepto y prototipado sin servidor: la librería `mlx-audio` lleva el modelo a un Mac con 2,4 GB en disco, lo que sirve para evaluar voces y guiones en fases tempranas antes de pasar a un despliegue con GPU NVIDIA o en producción con más concurrencia.
- Automatización de avisos y locuciones cortas: con RTF de 0,57x, un script puede generar docenas de avisos breves en segundos en un Apple Silicon y almacenarlos como ficheros WAV para su distribución posterior.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad end-to-end sobre una tarea de clonación de voz zero-shot en hindi (RTF = tiempo de reloj / duración del audio; menor es mejor):

| Carga y runtime | Precisión | Audio generado | Tiempo de reloj | RTF medido | Velocidad frente a tiempo real |
|---|---|---|---|---|---|
| PyTorch MPS (`qwen-tts`, clip individual) | fp32 | 15,34 s | ~600 s | ~40,0x | 0,025x |
| Colab NVIDIA T4 (`qwen-tts`, anuncio de 18 bloques) | bf16 | 161,17 s | ~530 s | ~3,3x | 0,30x |
| MLX (`mlx-audio`, clip individual, M3 Pro) | bf16 | 8,08 s | 13,97 s | 1,73x | 0,58x |
| MLX 8-bit (clip individual, M3 Pro) | int8 (gs=64) | 9,28 s | 5,85 s | 0,63x | 1,59x más rápido |
| MLX 8-bit (anuncio de 18 bloques, M3 Pro) | int8 (gs=64) | 163,72 s (2,73 min) | 93,37 s (+ 1,76 s de carga) | 0,57x | 1,75x más rápido |

El autor indica, además, que la similitude de hablante ECAPA media en 24 lenguas alcanza 0,9866 en el modelo base; el detalle de la evaluación completa se remite a la model card del checkpoint original. No se han publicado en la información disponible resultados de benchmarks clásicos como MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa aproximadamente 2,4 GB en disco (1,8 GB de Talker cuantizado + 650 MB del speech tokenizer de 12 Hz). En Apple Silicon se ejecuta con memoria unificada compartida.
- GPU recomendadas: Apple Silicon con MLX (el autor valida en un Apple M3 Pro de 18 GB de memoria unificada). Para el modelo original en fp32/bf16 se citan NVIDIA T4 y 8x H200 (esta última para entrenamiento).
- Cabida en GPU de consumo: sí en Apple Silicon equipado con MLX; el preset está pensado exclusivamente para el stack de MLX, por lo que en GPUs NVIDIA convendría usar el checkpoint original.
- Opciones de despliegue: `mlx-audio` directamente, así como el wrapper `AksharaMLXModel` de la librería `akshara_tts.mlx_inference` para control de emoción y guiones multi-bez. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,57x en un M3 Pro para un guion de 163,72 s, con 1,76 s de carga adicional; RTF 0,63x para un clip corto.
- Tipo de cómputo: inferencia sobre Apple Silicon; no se documentan requisitos adicionales de memoria al margen de los ~2,4 GB de pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AK-1 India TTS MLX 8-bit | 1,7B (base) | no disponible | 22 lenguas programadas + inglés + code-switching | Apache 2.0 | Hugging Face (`skundu42`) |
| AK-1 India TTS (checkpoint original) | 1,7B (base) | no disponible | idem | Apache 2.0 | Hugging Face (`skundu42`) |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | no disponible | no detallado | no disponible en la información | no disponible en la información |

No se han proporcionado datos de otros modelos TTS índicos comparables; las métricas de velocidad del checkpoint cuantizado frente a MLX bf16 y PyTorch MPS figuran en la sección de benchmarks.

## Limitaciones y advertencias

- Riesgo de uso indebido en clonación de voz: la clonación zero-shot permite imitar voces con una referencia corta; es necesario contar con consentimiento explícito y cumplir la normativa aplicable de protección de datos y derechos de imagen y voz.
- Sesgos y cobertura: la model card no detalla sesgos por género, acento o variedad dialectal; las 22 lenguas programadas no cubren necesariamente todos los dialectos ni variedades regionales, y el comportamiento en variedades no vistas no está documentado.
- Evaluación: los números publicados por el autor (ECAPA 0,9866, RTF 0,57x) son cifras del propio proyecto y no se han contrastado con evaluaciones independientes en la información disponible.
- Contexto y metadatos: no se conoce la longitud máxima de texto por síntesis; los guiones largos requieren segmentación manual en bloques (el propio ejemplo del autor usa «multi-beat»).
- Plataforma: la cuantización MLX está optimizada para Apple Silicon; su uso fuera de macOS con MLX no está documentado.
- Precisión numérica: la cuantización 8-bit affine de las capas lineales del Talker y del Code Predictor puede introducir degradaciones sutiles en prosodia o fidelidad en pasajes largos, no medidas de forma específica en la información disponible.
- Licencia: Apache 2.0 permite uso comercial y redistribución con atribución y aviso de licencia; conviene verificar que el uso de las voces de referencia cuente con autorización independiente.
- Estado del repositorio: cero descargas y cero «likes» en el momento de la consulta, y fecha de creación del mismo día del análisis; no hay validación de la comunidad todavía.
- Idiomas adicionales: no se documenta soporte de otras lenguas fuera de las 22 programadas, el inglés y el code-switching automático.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/skundu42/ak-1-india-tts-mlx-8bit
- Modelo base: https://huggingface.co/skundu42/ak-1-india-tts
- Dataset de entrenamiento (Rasa): https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset de entrenamiento (IndicVoices-R): https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Dataset de entrenamiento (LibriTTS-R): https://huggingface.co/datasets/blabble-io/libritts_r
- Librería `mlx-audio`: no se ha proporcionado URL directa en la información disponible.
