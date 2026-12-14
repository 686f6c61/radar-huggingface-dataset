# saswattulo/whisper-small-en

## Resumen

`saswattulo/whisper-small-en` es un ajuste fino (fine-tuning) del modelo `openai/whisper-small` de OpenAI, orientado a reconocimiento automático del habla (ASR) en inglés. Lo publica el usuario `saswattulo` en Hugging Face con licencia Apache 2.0 y un total de 241.734.912 parámetros, coherente con la arquitectura encoder-decoder transformer de la familia Whisper Small.

El modelo parte del checkpoint preentrenado de OpenAI y se ha reentrenado con el `Trainer` de la librería `transformers` sobre un conjunto de datos que el autor no especifica ("unknown dataset"). El resultado declarado en la model card es una pérdida de validación de 0,2688 y un WER de 8,1703 (7,4512 tras normalización) en el conjunto de evaluación, lo que sugiere una mejora respecto al punto de partida en el dominio concreto de ese conjunto.

Su relevancia es limitada pero práctica: se trata de un modelo pequeño de ASR en inglés, con pesos en `safetensors` y compatible con `transformers` y endpoints de inferencia, útil como punto de partida para transcripción ligera o como base para nuevos ajustes. No obstante, la ausencia de documentación sobre los datos de entrenamiento y de benchmarks comparativos publicados obliga a tratarlo con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en la arquitectura Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior posible con herramientas externas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder con 241,7 millones de parámetros, diseñado para ASR sobre ventanas de audio de 30 segundos y salida de tokens de texto. El ajuste fino se realizó con el `Trainer` de `transformers` (versión 5.20.2), PyTorch 2.11.0+cu130, `datasets` 4.8.5 y `tokenizers` 0.23.3.

Los hiperparámetros declarados son: learning rate de 1e-05, `train_batch_size` y `eval_batch_size` de 16, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con 100 pasos de warmup, 1000 pasos de entrenamiento y precisión mixta nativa (AMP). La evolución del entrenamiento muestra que el mejor punto en validación se alcanza alrededor del paso 500 (validation loss 0,2688, WER 8,1703), con sobreajuste posterior (loss de validación 0,3002 en el paso 1000). No se especifica el conjunto de datos de entrenamiento ("unknown dataset") ni si hubo técnicas de RLHF o DPO, que en un modelo ASR no serían de aplicación estándar.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés.
- Transcripción de audio a texto mediante la pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- Ajuste fino adicional sobre el checkpoint base de Whisper Small.
- No dispone de capacidades de generación de texto libre, visión, tool calling, agentes ni modo de razonamiento extendido (no aplicables a un modelo ASR).
- Capacidad multilingüe limitada: solo inglés (`en`).

## Casos de uso

- Transcripción de reuniones en inglés: el modelo convierte audio de reuniones en texto con una ventana de 30 segundos por segmento, adecuado para actas automáticas y búsqueda en grabaciones.
- Subtitulado de vídeo en inglés: integrado en un pipeline de `transformers` o `ffmpeg`, genera subtítulos con un modelo pequeño que puede ejecutarse en GPU de consumo.
- Atención al cliente basada en voz: transcripción de llamadas en inglés para alimentar sistemas de análisis de sentimiento o resumen posterior.
- Investigación y docencia en ASR: sirve como base para experimentos de ajuste fino con datasets propios en inglés, dado su tamaño reducido (241,7 M de parámetros).
- Prototipado de asistentes de voz: transcripción en tiempo casi real en entornos de desarrollo con recursos limitados.
- Análisis de contenido audiovisual: indexación de podcasts o conferencias en inglés para búsqueda por palabras clave.
- Punto de partida para ajustes específicos de dominio: al ser un fine-tune del checkpoint de OpenAI, puede reentrenarse sobre jerga técnica o acentos concretos.

## Benchmarks y rendimiento

Los únicos resultados declarados por el autor proceden de la model card (conjunto de evaluación no especificado):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,2688 |
| WER | 8,1703 |
| WER normalizado | 7,4512 |
| Model Preparation Time | 0,0063 |

Evolución durante el entrenamiento:

| Paso | Epoch | Validation Loss | WER | WER normalizado |
|---|---|---|---|---|
| 250 | 1,3369 | 0,2511 | 8,3159 | 7,5676 |
| 500 | 2,6738 | 0,2688 | 8,1703 | 7,4512 |
| 750 | 4,0107 | 0,2954 | 8,4160 | 7,6393 |
| 1000 | 5,3476 | 0,3002 | 8,3432 | 7,6034 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,5-1 GB para los pesos (241,7 M de parámetros), más overhead de activaciones y buffers de audio; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). En CPU también es viable para transcripción por lotes.
- Cabe en GPU de consumo: sí, en todas las RTX modernas e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face, `faster-whisper` (si se convierte a CTranslate2), `whisper.cpp` (si se convierte a GGML), y servidores de inferencia compatibles con `transformers`.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones). Con un modelo de este tamaño, la transcripción suele ser varias veces más rápida que tiempo real en GPU de consumo, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saswattulo/whisper-small-en | 241,7 M | 30 s por ventana | en | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | 30 s por ventana | multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-base | ~74 M | 30 s por ventana | multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-medium | ~769 M | 30 s por ventana | multilingue | Apache 2.0 | Hugging Face |

El modelo de `saswattulo` comparte arquitectura y tamaño con `openai/whisper-small`, pero está especializado en inglés y ajustado sobre un dataset no documentado. Frente a `whisper-base` es más grande y presumiblemente más preciso, y frente a `whisper-medium` es sustancialmente más ligero. No hay benchmarks comparativos publicados que permitan cuantificar la mejora frente al checkpoint original.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado ("unknown dataset"), lo que impide evaluar sesgos, cobertura de acentos y dominio de aplicación.
- Solo soporta inglés; no debe usarse para otros idiomas.
- Riesgo de alucinación en ASR: Whisper puede generar texto plausible en segmentos con silencio o ruido, especialmente en modelos pequeños.
- El WER declarado (8,17) corresponde a un conjunto de evaluación no especificado y no es directamente comparable con otros modelos.
- Sobreajuste observado tras el paso 500 (loss de validación aumenta hasta 0,3002 en el paso 1000).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre los datos de entrenamiento puede plantear dudas sobre su procedencia.
- El tamaño del repositorio (11,6 GB) es desproporcionado para un modelo de 241,7 M de parámetros, probablemente por artefactos de entrenamiento; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saswattulo/whisper-small-en
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio oficial de Whisper: https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
