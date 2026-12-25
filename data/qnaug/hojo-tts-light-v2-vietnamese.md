# qnaug/Hojo-TTS-Light-V2-Vietnamese

## Resumen
Hojo-TTS-Light-V2-Vietnamese es un ajuste fino de HojoAI/Hojo-TTS-Light-V2, un modelo de síntesis de voz (TTS) small de 24 kHz con clonación de voz zero-shot sin transcripción del audio de referencia. Lo publica el usuario qnaug (no vinculado oficialmente al autor del modelo base) bajo licencia Apache-2.0, y amplía el soporte idiomático del modelo base (inglés y chino) añadiendo vietnamita, vietnamita con palabras inglesas (code-switching) e inglés.

El modelo clona una voz a partir de los primeros 8 segundos de una grabación de referencia, sin necesitar su transcripción, y normaliza números, fechas y unidades a palabras en vietnamita. Usa un cabezal de difusión destilada con flow matching (4 pasos por defecto, 2 en modo rápido) y una estrategia de múltiples lecturas por frase (3 por defecto, hasta 9 en frases cortas o con extranjeros) seleccionadas con un reconocedor de voz de 33 M de parámetros.

Su relevancia actual radica en el hueco de TTS vietnamita open source de calidad con code-switching vi-en, en un tamaño de repo de 1,0 GB que permite inferencia en una sola GPU consumidora y con resultados reportados por el autor de 1,15 % de WER medio y 76,50 de SIM en 249 frases del conjunto del Open TTS Leaderboard.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS zero-shot con flow matching y cabezal de difusión destilada (detalle de backbone no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en tokens; referencia de audio limitada a los primeros 8 segundos |
| Tipos de cuantización | no disponible (pesos safetensors; no se documentan variantes GGUF/INT4/INT8) |
| Idiomas soportados | vietnamita (vi), vietnamita con palabras inglesas (code-switching), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB); incluye reconocedor auxiliar `cuda/listener.safetensors` de 33 M de parámetros |
| Frecuencia de muestreo | 24 kHz |
| Pipeline | text-to-speech |
| Modelo base | HojoAI/Hojo-TTS-Light-V2 |
| Tamaño del repo | 1,0 GB |

## Arquitectura y entrenamiento
El modelo es un fine-tune de HojoAI/Hojo-TTS-Light-V2, un TTS zero-shot de clonación de voz basado en flow matching con un cabezal de difusión destilada que permite generar audio en 4 pasos por defecto (`steps=2` como modo rápido), guidance strength de 2,0 y umbral de parada de 0,3. La salida comienza con 0,16 s de silencio y, si la referencia tiene un nivel muy bajo (por debajo de aproximadamente -28 dBFS), se normaliza a unos -20 dBFS antes de usarla, con la opción `level_refs=False` para desactivarlo.

La última ronda completa de entrenamiento usó 753 horas de audio (369.804 emisiones) procedentes de DongLaoAudio-Vi-5000h (voces sintéticas en vietnamita, Apache-2.0), LSVSC (voces humanas en vietnamita, CC BY 4.0), DongLaoAudio-Vi-En-2000h (133 h de vietnamita con frases en inglés, voces sintéticas, CC BY 4.0) y parte de train-clean-360 de LibriTTS-R; la model card también lista los datasets doof-ferb/fpt_fosd y tensorxt/ViMedCSS en los metadatos, sin detallar su volumen. No se documentan detalles de RLHF o DPO.

Una innovación destacable es el mecanismo de verificación en inferencia: cada frase se lee por defecto tres veces con ruido distinto (nueve veces en frases de hasta ocho palabras y en frases vietnamitas con palabras extranjeras, con esas palabras entrecomilladas en lecturas alternas) y un reconocedor de 33 M de parámetros (`cuda/listener.safetensors`) comprueba la fidelidad al texto mientras el codificador de hablante del propio modelo verifica la similitud con la voz de referencia; sobre las 249 frases del leaderboard se hicieron 4,6 lecturas por frase de media, unas cinco veces el coste de una sola lectura. Además hay reintentos con ruido nuevo hasta cuatro veces cuando una lectura no termina o resulta demasiado larga, omitiendo la puntuación interna en la tercera y cuarta tentativa de frases de hasta ocho palabras, lo que redujo la proporción de intentos atascados del 21 % al 5,5 % en 16 pares voz-frase.

## Capacidades
- Síntesis de voz en vietnamita con normalización automática de números, fechas y unidades de medida a palabras.
- Clonación de voz zero-shot a partir de una grabación de referencia de unos segundos, sin necesidad de transcripción (se usan los primeros 8 segundos).
- Mezcla de idiomas (code-switching): lee vietnamita con palabras inglesas intercaladas y también inglés.
- Voz por defecto sintética incluida si no se pasa referencia.
- Generación por lotes: `generate` acepta una lista de textos y una lista de referencias.
- Modo rápido con 2 pasos de difusión frente a los 4 por defecto.
- Control de robustez de salida: verificación con ASR interno, puntuación de similitud de hablante y reintentos con nueva semilla.
- Ajuste de nivel de referencias silenciosas y opción para desactivarlo.
- No se documentan capacidades de tool calling, agentes, visión o audio de entrada distinto a la referencia de voz.

## Casos de uso
- Audiolibros y locución en vietnamita: el modelo permite clonar la voz de un narrador con pocos segundos de muestra y generar capítulos completos por lotes de 32 frases, con normalización automática de fechas y números para textos literarios o de no ficción.
- Atención al cliente en vietnamita con términos técnicos en inglés: el soporte de code-switching y las nueve lecturas en frases con extranjeros lo hacen adecuado para guiones que mezclan vietnamita con nombres de producto o siglas en inglés.
- Asistentes de voz y IVR: la inferencia de 4 pasos y la GPU consumidora permiten servir respuestas cortas con baja latencia; el coste de una lectura base es inferior al de las múltiples lecturas, por lo que `readings=1` puede usarse en producción si se relajan los requisitos de calidad.
- Generación de voces para vídeo y formación e-learning: la voz por defecto sintética y la clonación con referencias de voz sintéticas (donde el autor reporta 1,18 % de WER y 84,1 de SIM) facilitan contenido multilingüe con una voz coherente.
- Preproducción de doblaje y podcasts: se puede probar una voz clonada antes de la locución real y comparar referencias humanas; el autor advierte de mayor variabilidad con voces humanas reales (1,77 % de WER en 72 frases).
- Investigación en TTS y evaluación: el pipeline de verificación con ASR interno y puntuación de hablante sirve como base para estudiar métricas de fidelidad textual y similitud de hablante, y para reproducir la evaluación con el código del Open TTS Leaderboard.

## Benchmarks y rendimiento
Evaluación del autor con el código del Open TTS Leaderboard (ASR: Qwen3-ASR-1.7B; SIM: WavLM-Large + ECAPA-TDNN), clonación de voz, sobre una NVIDIA L4 y ajustes por defecto del paquete (3 o 9 lecturas por frase, se conserva una). No son resultados oficiales del leaderboard.

| Conjunto (vietnamita), una semilla | Frases | WER ↓, voz clonada | SIM ↑, voz clonada | WER ↓, voz incluida |
|---|--:|--:|--:|--:|
| MiniMax multilingual | 100 | 0,45 % | 74,85 | 0,31 % |
| ZTTS2-Eval Mini, limpio | 149 | 1,84 % | 78,14 | 2,03 % |
| **Media** | 249 | **1,15 %** | **76,50** | **1,17 %** |

Con lotes de 32 frases en la L4, el cómputo fue de un segundo por cada 3,6 segundos de audio generado, incluyendo todas las lecturas.

Conjuntos de prueba propios del autor, WER medio de tres semillas (seis para los conjuntos con palabras extranjeras), no usados en entrenamiento:

| Conjunto de prueba | Frases | WER ↓ | SIM ↑ | WER de grabaciones reales | WER del modelo base |
|---|--:|--:|--:|--:|--:|
| Vietnamita, voces de referencia sintéticas | 200 | 1,18 % | 84,1 | 1,10 % | no disponible |
| Vietnamita, voces de referencia humanas | 72 | 1,77 % | 76,8 | 3,97 % | no disponible |
| Vietnamita, frases cortas (2 a 8 palabras) | 30 | 0,46 % | 56,8 | no disponible | no disponible |
| Vietnamita con palabras inglesas cotidianas | 60 | 1,40 % | 70,5 | no disponible | no disponible |
| Vietnamita con términos médicos | 60 | 3,03 % | 77,3 | 19,26 % | no disponible |
| Inglés, conjunto 1 | 48 | 1,68 % | 59,2 | no disponible | 1,82 % |
| Inglés, conjunto 2 | 141 | 1,06 % | 56,2 | no disponible | 1,83 % |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente; el repo ocupa 1,0 GB en safetensors, por lo que cabe en GPU consumidora con holgura según el framework.
- GPU recomendadas: el autor reporta pruebas en una NVIDIA L4; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumidora: sí, previsiblemente en cualquier GPU con suficiente VRAM para un modelo de menos de 1 GB más los entornos de ejecución; no hay cifras concretas publicadas.
- Opciones de despliegue: el paquete se ejecuta con PyTorch 2.7.1 y torchaudio 2.7.1 (CUDA 12.8), transformers 4.57.3, peft 0.19.1, lightning 2.6.6 y dependencias como soundfile y safetensors, mediante el módulo `hojo_vi.HojoVi` incluido en el snapshot; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: con lotes de 32 frases en una L4, un segundo de cómputo por cada 3,6 segundos de habla generada, incluyendo todas las lecturas; el pipeline usa de media 4,6 lecturas por frase en el leaderboard, unas cinco veces el coste de una lectura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / referencia | Idiomas | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|---|
| Hojo-TTS-Light-V2-Vietnamese | no disponible (repo 1,0 GB) | primeros 8 s de referencia | vi, en (code-switching) | Apache-2.0 | WER 1,15 %, SIM 76,50 en 249 frases | Hugging Face, 0 descargas |
| HojoAI/Hojo-TTS-Light-V2 (base) | no disponible | no disponible | en, zh | no disponible en la información | WER en inglés 1,82 % y 1,83 % en los conjuntos del autor | Hugging Face, como base del fine-tune |
| Otros TTS vietnamita open source | no disponible | no disponible | vi | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales en la información proporcionada. La comparación directa disponible es frente al modelo base en los conjuntos de inglés, donde el fine-tune obtiene 1,68 % y 1,06 % de WER frente a 1,82 % y 1,83 % del base, aunque el modelo base no cubre vietnamita.

## Limitaciones y advertencias
- Riesgo de errores en términos médicos: 3,03 % de WER en frases con términos médicos, y el propio reconocedor de evaluación comete errores con términos médicos (su WER sobre grabaciones reales de esas mismas frases es del 19,26 %), por lo que las métricas en ese dominio deben interpretarse con cautela.
- La similitud de hablante es más baja en inglés (59,2 y 56,2) y en frases cortas (56,8) que en vietnamita con voces sintéticas (84,1).
- Las referencias humanas reales producen peor resultado que las sintéticas: 1,77 % frente a 1,18 % de WER y 76,8 frente a 84,1 de SIM.
- Sesgos conocidos: no se documentan sesgos específicos en la model card.
- Riesgo de alucinación: no es aplicable como en LLM de texto, pero sí hay riesgo de pronunciación incorrecta o de lecturas que no terminan; el modelo mitiga esto con reintentos (hasta cuatro) y verificación con ASR interno.
- Los conjuntos de prueba del autor se puntuaron tras varias rondas iterativas de entrenamiento, por lo que los resultados pueden estar parcialmente optimizados hacia esas frases; el autor lo advierte explícitamente.
- Al usar `readings=1` se desactiva la verificación múltiple y "the scores below then no longer apply", según la model card; las frases con caracteres desconocidos para el reconocedor (como dígitos con `normalize=False`) se leen una sola vez.
- El coste computacional por defecto es unas cinco veces superior a una sola lectura (4,6 lecturas por frase en el leaderboard).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias propias (Apache-2.0, CC BY 4.0) que conviene revisar para producción, especialmente LSVSC y DongLaoAudio-Vi-En-2000h.
- El modelo lo publica una cuenta de terceros (qnaug) como fine-tune del base de HojoAI; no es una publicación oficial de HojoAI.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/qnaug/Hojo-TTS-Light-V2-Vietnamese
- Modelo base: https://huggingface.co/HojoAI/Hojo-TTS-Light-V2
- Open TTS Leaderboard (código de evaluación): https://github.com/huggingface/open-tts-leaderboard
- Dataset DongLao/DongLaoAudio-Vi-5000h: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h
- Dataset DongLao/DongLaoAudio-Vi-En-2000h: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Dataset LSVSC (mirror): https://huggingface.co/datasets/doof-ferb/LSVSC
- Artículo LSVSC: https://www.mdpi.com/2079-9292/13/5/977
- Dataset doof-ferb/fpt_fosd: https://huggingface.co/datasets/doof-ferb/fpt_fosd
- Dataset tensorxt/ViMedCSS: https://huggingface.co/datasets/tensorxt/ViMedCSS
- Dataset mythicinfinity/libritts_r: https://huggingface.co/datasets/mythicinfinity/libritts_r
- LibriTTS-R (OpenSLR): https://www.openslr.org/141/
