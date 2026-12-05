# sil-ai/mlv-mntnt-audio-aligned-speecht5-ms70-clean

## Resumen

mlv-mntnt-audio-aligned-speecht5-ms70-clean es un modelo de síntesis de voz (text-to-audio) desarrollado por sil-ai, un grupo de investigación vinculado al desarrollo de tecnologías del habla. Se trata de un ajuste fino (fine-tuning) del modelo microsoft/speecht5_tts, la implementación de referencia de SpeechT5 para TTS de Microsoft, entrenado sobre un corpus no especificado en la model card (referido como "None dataset") con el objetivo de generar voz alineada con un conjunto de audio concreto.

El modelo tiene 144.440.034 parámetros y un tamaño de repositorio de 2,3 GB, lo que lo sitúa en la categoría de modelos TTS ligeros, aptos para inferencia en CPU o GPU de consumo. La relevancia de este tipo de ajustes radica en la personalización de la voz: al partir de SpeechT5 y afinar sobre un dataset específico, el modelo aprende las características acústicas y prosódicas de un hablante o dominio concreto, algo útil para clonación de voz controlada, doblaje o asistentes con identidad vocal propia.

La información pública es escasa: la model card es autogenerada por el Trainer de Hugging Face y no documenta el dataset, los idiomas soportados ni los usos previstos. Los únicos datos verificables son la pérdida de validación (0,0702) y los hiperparámetros de entrenamiento. Cualquier evaluación de calidad debe hacerse por escucha directa, no por benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con pre-net y post-net, variante TTS) |
| Parametros totales | 144.440.034 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la longitud se mide en frames de mel, no en tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estándar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/speecht5_tts |
| Framework | transformers 4.57.1, PyTorch 2.8.0+cu128 |

## Arquitectura y entrenamiento

SpeechT5 es una arquitectura encoder-decoder unificada para tareas de habla y texto. En su variante TTS, el encoder procesa la secuencia de texto y el decoder autoregresivo genera frames de espectrograma mel, que posteriormente se convierten en forma de onda mediante un vocoder (típicamente HiFi-GAN). El modelo incluye un speaker embedding que condiciona la identidad vocal; en este ajuste, el embedding del hablante objetivo no está documentado en la model card.

El entrenamiento se realizó con AdamW fused (betas 0,9 y 0,999, epsilon 1e-8), learning rate 1e-4, scheduler coseno con 2.000 pasos de warmup, batch total de 32 (batch 8 × acumulación 4), precisión mixta AMP nativa y semilla 42. Se ejecutaron 20.000 pasos, equivalentes a unas 952 épocas sobre el dataset de entrenamiento, lo que sugiere un corpus muy pequeño (del orden de decenas de horas o menos). La pérdida de entrenamiento descendió de 0,0655 a 0,0270, mientras que la de validación tocó mínimo en 0,0580 (pasos 3.000 y 5.000) y repuntó hasta 0,0702 al final, indicando sobreajuste a partir de aproximadamente el paso 6.000. No se documenta el uso de RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) condicionada por un speaker embedding.
- Generación de espectrogramas mel que requieren un vocoder externo (HiFi-GAN u otro compatible con SpeechT5) para obtener audio final.
- Ajuste específico a un hablante o dominio acústico concreto, derivado del fine-tuning sobre audio alineado.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente generativo de audio.
- No dispone de modo thinking, visión, audio de entrada ni capacidades multimodales más allá del TTS.
- Capacidades multilingües no documentadas; el ajuste probablemente esté limitado al idioma del corpus de entrenamiento, que no se especifica.

## Casos de uso

- Doblaje y locución automatizada: el modelo puede generar narraciones con la identidad vocal aprendida en el ajuste, útil para vídeos, audiolibros o podcasts donde se requiera consistencia de voz entre fragmentos.
- Asistentes de voz con marca propia: integrar el modelo en un pipeline TTS para que un asistente conversacional hable con una voz corporativa concreta, dado su tamaño reducido (144 M de parámetros) y su licencia MIT.
- Accesibilidad: convertir texto en audio para lectores de pantalla o interfaces de accesibilidad, con la ventaja de poder desplegarse en entornos con recursos limitados.
- Prototipado rápido de voces: al ser un ajuste fino ligero, sirve como base para experimentar con clonación de voz controlada en investigación, siempre que se respeten las consideraciones éticas y legales.
- Generación de avisos y mensajes pregrabados: sistemas de megafonía, IVR telefónico o notificaciones donde se necesita sintetizar frases cortas de forma dinámica.
- Evaluación comparativa de vocoders: al generar espectrogramas mel, puede usarse para probar distintos vocoders (HiFi-GAN, Parallel WaveGAN) sobre una misma salida acústica.

## Benchmarks y rendimiento

La model card declara un model-index sin resultados (`results: []`). El único dato cuantitativo disponible es la pérdida de validación final de 0,0702 (mínimo de 0,0580 en el paso 3.000). No se han publicado resultados de benchmarks objetivos (MOS, WER, MCD) en la información disponible.

| Metrica | Valor |
|---|---|
| Validation loss (final, paso 20.000) | 0,0702 |
| Validation loss (mínimo, paso 3.000) | 0,0580 |
| Training loss (final) | 0,0270 |
| MOS / WER / MCD | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 para los pesos del modelo (144 M de parámetros); el consumo real depende del vocoder y del tamaño del batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para frases cortas.
- Opciones de despliegue: transformers (pipeline text-to-audio), con vocoder externo tipo HiFi-GAN; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependerán del vocoder y del hardware. En CPU se espera latencia de varios segundos por frase; en GPU, del orden de fracciones de segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| mlv-mntnt-audio-aligned-speecht5-ms70-clean | 144 M | TTS ajustado a hablante concreto | MIT | Hugging Face |
| microsoft/speecht5_tts | ~144 M | TTS multihablante base | MIT | Hugging Face |
| Coqui TTS (XTTS v2) | ~470 M | TTS multilingüe con clonación zero-shot | Coqui Public Model License (no comercial) | Hugging Face |
| Piper TTS | variable (modelos pequeños) | TTS ligero para edge | MIT / GPL según modelo | Hugging Face / GitHub |

La comparativa con XTTS v2 o Piper es orientativa: no hay benchmarks comunes publicados para este ajuste, por lo que la elección debe basarse en pruebas de escucha y en los requisitos de licencia (MIT frente a licencias no comerciales).

## Limitaciones y advertencias

- La model card es autogenerada y no documenta el dataset, los idiomas, los usos previstos ni las limitaciones; la información es insuficiente para uso en producción sin evaluación previa.
- Sobreajuste evidente: la pérdida de validación mínima se alcanza en el paso 3.000 y empeora hasta el final del entrenamiento (0,0702), lo que puede traducirse en artefactos o falta de generalización a textos fuera del corpus.
- Riesgo de alucinación acústica: como todo modelo TTS, puede producir pronunciaciones incorrectas, ruidos o prosodia extraña en palabras o construcciones no vistas durante el ajuste.
- Sesgos y ética: al ser un ajuste sobre una voz concreta, existe riesgo de uso indebido para suplantación de identidad; se recomienda verificar el consentimiento del hablante original.
- Licencia MIT: permite uso comercial, pero no exime de las obligaciones legales sobre derechos de voz e imagen del hablante cuyos datos se usaron.
- Limitaciones de idioma y contexto: no documentadas; probablemente restringido al idioma del corpus de entrenamiento y a frases de longitud moderada.
- Requiere un vocoder externo para generar audio final; el repositorio no incluye uno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/mlv-mntnt-audio-aligned-speecht5-ms70-clean
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Paper de SpeechT5: https://arxiv.org/abs/2110.07205
- Repositorio oficial de SpeechT5 (Microsoft): https://github.com/microsoft/SpeechT5
- Documentación de transformers sobre SpeechT5: https://huggingface.co/docs/transformers/model_doc/speecht5
