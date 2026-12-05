# yeowon/index-tts-ko

## Resumen

IndexTTS-KO es un ajuste fino (finetune) en coreano del modelo de síntesis de voz IndexTTS-2 desarrollado por el equipo IndexTeam de Bilibili. Lo publica el usuario yeowon como adaptación especializada para la síntesis de habla coreana con clonación de voz zero-shot y clonación de emoción. El modelo parte de los pesos de IndexTTS-2 y se entrena durante 180.100 pasos sobre un manifiesto derivado de los corpus Emilia y YODAS, incorporando un tokenizador BPE coreano dedicado de 16.000 tokens.

La relevancia de esta ficha radica en que IndexTTS-2 no estaba optimizado para coreano, y este finetune cubre ese hueco manteniendo las capacidades de clonación de timbre y prosodia emocional del modelo base. El resultado es un TTS que genera audio a 22,05 kHz a partir de un clip de referencia corto y texto en hangul, con pesos de inferencia limpios (estados de optimizador eliminados) y verificación bit-exacta de los 665 tensores GPT frente al checkpoint entrenado.

El repositorio ocupa 5,9 GB e incluye los pesos del GPT autorregresivo, el módulo de síntesis semántico-a-mel, el codificador de emoción basado en Qwen-0.6B y el tokenizador. La licencia es la bilibili Model Use License Agreement, que impone restricciones para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS autorregresivo basado en GPT + módulo semantic-to-mel (s2mel) + vocoder BigVGAN v2; condicionamiento de hablante y emoción |
| Parámetros totales | no disponible (pesos: gpt.pth 3,53 GB; s2mel.pth 1,20 GB; qwen0.6bemo4-merge 1,19 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (soporte nativo en inferencia); no se documentan otras cuantizaciones |
| Idiomas soportados | coreano (principal); etiquetas declaran ko, en, zh, ja |
| Licencia | bilibili-model-use-license-agreement (other) |
| Formato de pesos | .pth (PyTorch), safetensors en tags; tokenizador BPE (bpe.model) |
| Frecuencia de muestreo de salida | 22,05 kHz |
| Tokenizador | BPE coreano de 16.000 tokens |
| Pasos de entrenamiento | 180.100 |
| Modelo base | IndexTeam/IndexTTS-2 |
| Tamaño del repo | 5,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de IndexTTS-2: un generador autorregresivo basado en GPT que predice tokens acústicos a partir de texto y condiciones de hablante/emoción, seguido de un módulo semantic-to-mel (s2mel.pth) que convierte representaciones semánticas en espectrogramas mel, y un vocoder BigVGAN v2 a 22 kHz para la waveform final. El condicionamiento de hablante y emoción se extrae mediante un codificador Qwen-0.6B fusionado (qwen0.6bemo4-merge) junto con matrices de características (feat1.pt, feat2.pt) y estadísticas de normalización de wav2vec2-BERT.

El entrenamiento se realizó durante 180.100 pasos sobre el manifiesto `emilia-yodas/KO_preprocessed`, derivado de los corpus Emilia y YODAS (el audio crudo no se redistribuye). Se sustituyó el tokenizador original por un BPE coreano de 16.000 tokens, lo que obliga a usar conjuntamente el config.yaml y el bpe.model incluidos para evitar desajustes de dimensión de vocabulario. Los pesos publicados son de solo inferencia: se eliminaron los estados del optimizador, se retiraron los prefijos `_orig_mod.` de torch.compile y se preservaron los dtypes originales, con verificación de igualdad bit-exacta de los 665 tensores GPT.

## Capacidades

- Síntesis de voz en coreano a 22,05 kHz a partir de texto en hangul.
- Clonación de voz zero-shot: reproduce el timbre del hablante a partir de un clip de referencia corto (reference.wav).
- Clonación de emoción y prosodia: el codificador de emoción permite transferir la expresividad del audio de referencia.
- Normalización de texto específica para coreano mediante `tts.normalizer.preferred_language = "ko"`.
- Etiquetas del modelo declaran soporte multilingüe (ko, en, zh, ja), aunque el finetune está orientado al coreano.
- Inferencia en FP16 con soporte opcional de CUDA kernel y DeepSpeed (desactivados en la configuración de referencia).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Audiolibros y narración en coreano: el modelo sintetiza pasajes largos clonando la voz de un narrador de referencia, manteniendo timbre y prosodia consistentes gracias al condicionamiento de hablante.
- Doblaje y localización de contenido al coreano: a partir de un clip del actor original se genera una pista de voz clonada, útil para vídeo, e-learning o podcasts.
- Asistentes de voz y atención al cliente: integración en pipelines de TTS para respuestas habladas en coreano con una voz de marca fija definida por un único clip de referencia.
- Accesibilidad y lectura de pantalla: conversión de texto a voz natural en coreano para aplicaciones de lectura, con control de emoción para adaptar el tono.
- Prototipado de personajes y videojuegos: generación de voces de personajes con distintas emociones a partir de referencias cortas, sin entrenamiento adicional por personaje.
- Investigación en TTS y clonación de voz: modelo de referencia para experimentos de zero-shot TTS en coreano, con pesos abiertos sin gate y manifiesto de verificación SHA-256.
- Generación de contenido educativo: locuciones en coreano con pronunciación controlada escribiendo números y unidades en hangul según se desea pronunciar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una prueba de humo (smoke test) en una NVIDIA RTX 4090 en FP16 con `use_cuda_kernel=False` y `use_deepspeed=False`, que produjo salida finita al sintetizar una frase de prueba; no se aportan métricas objetivas como MOS, WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos suman aproximadamente 5,9 GB, por lo que en FP16 se requiere holgura por encima de esa cifra para activaciones y módulos auxiliares (wav2vec2-BERT, MaskGCT, CAM++ y BigVGAN se descargan en el primer uso).
- GPU recomendadas: NVIDIA RTX 4090 verificada en el smoke test; previsiblemente compatible con A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, al menos en RTX 4090 según la prueba reportada; no se confirma para GPUs con menos VRAM.
- Opciones de despliegue: repositorio edu-ide/index-tts (commit 80060cced8cd0015dfaaaadfc70509fdec5bfb1f) con Python 3.10 y uv; inferencia mediante la clase IndexTTS2 con `use_fp16=True`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; solo se confirma que la síntesis en RTX 4090 FP16 produce salida válida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndexTTS-KO (este) | no disponible (repo 5,9 GB) | no disponible | ko (etiquetas: ko, en, zh, ja) | bilibili Model Use License | Hugging Face, sin gate |
| IndexTeam/IndexTTS-2 | no disponible | no disponible | multilingüe (no detallado) | bilibili Model Use License | Hugging Face |
| Modelos TTS zero-shot alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El finetune está orientado al coreano; aunque las etiquetas declaran en, zh y ja, el rendimiento en esos idiomas no está verificado y podría degradarse respecto al modelo base.
- Es obligatorio usar conjuntamente el config.yaml y el bpe.model incluidos; mezclar con los del IndexTTS-2 base provoca desajustes de dimensión de vocabulario.
- La normalización de texto debe forzarse con `tts.normalizer.preferred_language = "ko"`; de lo contrario el texto puede enrutarse por rutas CJK/inglés inadecuadas. Los números y unidades deben escribirse en hangul según la pronunciación deseada.
- Riesgo de alucinación acústica y de artefactos en prosodia o pronunciación, habitual en TTS zero-shot; no se documentan evaluaciones de calidad (MOS/WER).
- La licencia bilibili Model Use License Agreement impone restricciones para uso comercial; debe revisarse el archivo LICENSE antes de cualquier despliegue productivo.
- El audio de entrenamiento no se redistribuye; el uso del modelo debe respetar las condiciones de los corpus Emilia y YODAS.
- Riesgo de uso indebido de la clonación de voz (suplantación, deepfakes); no se documentan salvaguardas en la model card.
- En el primer uso se descargan módulos auxiliares (facebook/w2v-bert-2.0, amphion/MaskGCT, funasr/campplus, nvidia/bigvgan_v2_22khz_80band_256x), lo que añade dependencias externas y requisitos de red.
- No se documentan sesgos específicos del modelo; al entrenarse sobre Emilia/YODAS, puede heredar sesgos de distribución de hablantes y dominios de esos corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeowon/index-tts-ko
- README en coreano: https://huggingface.co/yeowon/index-tts-ko/blob/main/README_ko.md
- README en chino: https://huggingface.co/yeowon/index-tts-ko/blob/main/README_zh.md
- README en japonés: https://huggingface.co/yeowon/index-tts-ko/blob/main/README_ja.md
- Tablón de discusiones (solicitudes): https://huggingface.co/yeowon/index-tts-ko/discussions/1
- Modelo base IndexTTS-2: https://huggingface.co/IndexTeam/IndexTTS-2
- Repositorio de inferencia edu-ide/index-tts: https://github.com/edu-ide/index-tts
- Dataset Emilia: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Dataset YODAS: https://huggingface.co/datasets/espnet/yodas2
- facebook/w2v-bert-2.0: https://huggingface.co/facebook/w2v-bert-2.0
- amphion/MaskGCT: https://huggingface.co/amphion/MaskGCT
- funasr/campplus: https://huggingface.co/funasr/campplus
- nvidia/bigvgan_v2_22khz_80band_256x: https://huggingface.co/nvidia/bigvgan_v2_22khz_80band_256x
- Apoyo al autor: https://buymeacoffee.com/tripleyoung
