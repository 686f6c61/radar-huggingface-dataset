# songshua/Irodori-TTS-v5-Small-ZH

## Resumen

Irodori-TTS-v5-Small-ZH es un ajuste fino completo (full fine-tune) en mandarín del modelo de síntesis de voz Aratako/Irodori-TTS-v5-Small, publicado por el usuario songshua. El modelo base es una arquitectura de difusión (RF-DiT, Rectified Flow Diffusion Transformer) con un predictor de duración separado, de aproximadamente 1.190 millones de parámetros. El ajuste adapta el modelo original al chino mandarín mediante una representación fonética basada en pinyin agrupado por palabras, generada con jieba y pypinyin con tonos marcados.

El modelo resuelve la síntesis de voz en mandarín con clonación de voz a partir de un audio de referencia, manteniendo el flujo de inferencia del proyecto original Irodori-TTS. Se distribuye como una versión preview centrada en habla limpia y fluida; el susurro puro estilo ASMR está limitado en este checkpoint. También conserva capacidades en japonés heredadas del modelo base, aunque el entrenamiento se centra en mandarín.

Es relevante para desarrolladores que necesiten un TTS en chino con control de estilo mediante caption textual y clonación zero-shot, sobre una arquitectura de difusión moderna. La licencia es "other" con restricciones de uso no comercial derivadas de los modelos y datasets de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DiT (Rectified Flow Diffusion Transformer) + Duration Predictor |
| Parametros totales | ~1,19 mil millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la inferencia documentada usa bf16) |
| Idiomas soportados | zh (mandarín), ja |
| Licencia | other (uso de investigación y no comercial, según modelos y datasets de origen) |
| Formato de pesos | safetensors (checkpoint `model.safetensors` según el ejemplo de inferencia) |

## Arquitectura y entrenamiento

El modelo se basa en Aratako/Irodori-TTS-v5-Small, un sistema TTS con backbone de difusión RF-DiT y un predictor de duración independiente. Sobre esta base se realizó un ajuste fino completo en dos etapas: primero una etapa `rf` de 2.500 pasos con optimizadores muon y adamw en bf16, alcanzando un `val_loss` de 0,7063; después una etapa `duration_only` de 800 pasos que logró un `dur_mae` de 6,72 frames.

El conjunto de entrenamiento contiene aproximadamente 12.600 muestras mixtas: 10.000 enunciados de estudio limpio en mandarín de openspeech/BZNSYP (48 kHz mono, pinyin con corrección de sandhi y agrupación por palabras), 1.000 muestras multi-voz con etiqueta whisper autogeneradas a partir del modelo base (500 × 2) y 1.600 muestras emocionales y suaves/susurradas multihablante destiladas de BreezeBlue/Breeze-TTS-2 (400 × 4). La entrada de texto exige pinyin con tonos en estilo TONE3, con sílabas de una misma palabra unidas y separadas por espacios entre palabras.

## Capacidades

- Síntesis de voz en mandarín a partir de texto convertido a pinyin agrupado por palabras con tonos.
- Clonación de voz zero-shot mediante un audio de referencia (`--ref-wav`).
- Control de estilo mediante caption textual en inglés (por ejemplo, descripción de timbre y calidad).
- Soporte de etiqueta whisper para generación de habla susurrada, aunque el susurro puro no voiced está limitado en este checkpoint.
- Capacidad multilingüe limitada a chino mandarín y japonés (este último heredado del modelo base).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No se documentan capacidades de visión ni audio de entrada más allá del audio de referencia para clonación.

## Casos de uso

- Audiolibros y narración en mandarín: el modelo sintetiza texto largo convertido a pinyin agrupado por palabras, con voz de referencia para mantener un timbre consistente a lo largo de capítulos.
- Clonación de voz para doblaje: a partir de un `ref-wav` corto se replica el timbre de un hablante concreto, útil para localizar contenido al chino con la voz del actor original.
- Asistentes de voz embebidos: integración en pipelines de TTS para respuestas habladas en aplicaciones de atención al cliente en chino, usando bf16 para reducir requisitos de memoria.
- Generación de contenido para vídeo y pódcast: producción de locuciones en estudio con control de estilo mediante caption (por ejemplo, "clear, studio-quality natural Chinese female voice").
- Investigación en TTS y difusión: el checkpoint sirve como base para experimentos de ajuste fino en mandarín, dado que el pipeline de entrenamiento y las etapas están documentados.
- Prototipado de voces susurradas y emocionales: las muestras destiladas de Breeze-TTS-2 permiten explorar estilos suaves o susurrados, con la limitación conocida del susurro puro.
- Evaluación de representaciones fonéticas: el uso de pinyin agrupado por palabras con sandhi permite estudiar el impacto de la tokenización fonética en la naturalidad del habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: `val_loss=0,7063` en la etapa `rf` y `dur_mae=6,72` frames en la etapa `duration_only`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~1,19 mil millones de parámetros en bf16 el peso ronda los 2,4 GB, por lo que en la práctica cabría en GPUs de consumo con 6-8 GB o más, aunque no se confirma en la documentación.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una RTX 3060/4060 o superior debería ser suficiente, y A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: probablemente sí, en función de la precisión y del resto del pipeline de difusión, aunque no se documenta oficialmente.
- Opciones de despliegue: el proyecto Aratako/Irodori-TTS mediante `infer.py` con `--model-precision bf16`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-ZH | ~1,19 mil millones | zh, ja | Sí (ref-wav) | other (no comercial) | Hugging Face |
| Aratako/Irodori-TTS-v5-Small (base) | ~1,19 mil millones | no disponible | Sí | no disponible | Hugging Face |
| BreezeBlue/Breeze-TTS-2 | no disponible | no disponible | no disponible | solo investigación y no comercial | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento objetivo entre estos modelos.

## Limitaciones y advertencias

- El susurro puro no voiced (estilo ASMR) está limitado en este checkpoint preview.
- La entrada debe ser pinyin agrupado por palabras con tonos en estilo TONE3; el texto en hanzi sin conversión previa no es válido.
- Licencia "other" con restricción de uso de investigación y no comercial, heredada de los modelos y datasets de origen (Breeze-TTS-2 y BZNSYP); no apta para uso comercial sin revisión legal.
- Riesgo de alucinación o artefactos en la prosodia y pronunciación en textos fuera del dominio de entrenamiento (estudio limpio en mandarín).
- Cobertura limitada a chino mandarín y japonés; no se documenta soporte de otros idiomas.
- El control de estilo depende de captions en inglés; no se documenta una interfaz en chino para el mismo.
- Al ser una versión preview con pocas descargas y sin likes, la validación comunitaria es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/songshua/Irodori-TTS-v5-Small-ZH
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Repositorio de inferencia: https://github.com/Aratako/Irodori-TTS
- Dataset BZNSYP: https://huggingface.co/openspeech/BZNSYP
- Modelo de destilación Breeze-TTS-2: https://huggingface.co/BreezeBlue/Breeze-TTS-2
