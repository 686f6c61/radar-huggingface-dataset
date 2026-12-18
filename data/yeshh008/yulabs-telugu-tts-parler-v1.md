# yeshh008/yulabs-telugu-tts-parler-v1

## Resumen

YuLabs Telugu TTS Parler v1 es un ajuste fino (fine-tune) del modelo ai4bharat/indic-parler-tts, publicado por el usuario yeshh008 bajo el identificador yeshh008/yulabs-telugu-tts-parler-v1. Se trata de un modelo de síntesis de voz (text-to-speech) especializado en telugu (código de idioma `te`), desarrollado sobre la arquitectura Parler-TTS y entrenado sobre el corpus Rasa Telugu.

El propio autor lo describe como un experimento fallido: el modelo obtuvo un MOS de 2,56 y un CER del 3,9 %, cifras peores que las del modelo base indic-parler-tts (MOS 3,14 y CER 2,3 %), probablemente porque el modelo base ya había sido entrenado con el corpus Rasa. El autor recomienda explícitamente usar en su lugar yeshh008/yulabs-telugu-tts (MOS 3,66, CER 1,5 %).

Con 937,8 millones de parámetros y un tamaño de repositorio de 15,0 GB, este modelo tiene un interés limitado en producción, pero resulta útil como referencia documental de un caso de ajuste fino que degrada el rendimiento respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parler-TTS (modelo de síntesis de voz condicionado por descripción textual) |
| Parametros totales | 937.803.241 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Parler-TTS, un sistema de text-to-speech que genera audio condicionado por una descripción textual del estilo de voz. Parte del modelo base ai4bharat/indic-parler-tts, que ya incorpora soporte para lenguas índicas, y ha sido ajustado mediante fine-tuning sobre el corpus Rasa Telugu.

Según la model card, el ajuste fino no aportó mejoras: el modelo base ya había sido entrenado con Rasa, por lo que el fine-tune adicional degradó la calidad de la síntesis. No se dispone de información sobre el número de tokens, la composición exacta del dataset de ajuste ni sobre el uso de técnicas de alineación como RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en telugu a partir de texto.
- Generación de audio condicionada por descripción textual del estilo de voz, heredada de la arquitectura Parler-TTS.
- Soporte exclusivo del idioma telugu (`te`).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso, dado que es un modelo de TTS.
- No se ha documentado capacidad de visión ni de audio de entrada.

## Casos de uso

- Evaluación comparativa de fine-tunes: sirve como caso de estudio para medir el impacto de un ajuste fino sobre un modelo base ya entrenado con el mismo corpus, documentando la degradación de MOS y CER.
- Referencia negativa en pipelines de selección de modelos: puede incluirse en pruebas automatizadas para validar que un sistema de enrutamiento de TTS descarta variantes con métricas inferiores al modelo base.
- Investigación sobre sobreajuste en TTS: útil para analizar por qué un fine-tune sobre datos ya vistos por el modelo base empeora la calidad de síntesis.
- Docencia y formación: ejemplo práctico de cómo interpretar métricas MOS y CER en la evaluación de modelos de voz.
- Reproducción de experimentos: permite reproducir el ajuste fino y comparar resultados con el modelo base indic-parler-tts.
- Banco de pruebas de infraestructura de inferencia TTS: su tamaño de 15 GB permite validar despliegues de modelos Parler-TTS en entornos de prueba antes de usar la versión recomendada.
- No se recomienda su uso en producción para síntesis de voz en telugu; para ese fin el autor remite a yeshh008/yulabs-telugu-tts.

## Benchmarks y rendimiento

| Metrica | yulabs-telugu-tts-parler-v1 | indic-parler-tts (base) | yulabs-telugu-tts |
|---|---|---|---|
| MOS | 2,56 | 3,14 | 3,66 |
| CER | 3,9 % | 2,3 % | 1,5 % |

Los datos provienen de la model card del autor. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 937,8 millones de parámetros, la inferencia en precisión completa requeriría del orden de 4 GB de VRAM, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el modelo usa el formato safetensors y la librería parler_tts.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | MOS | CER | Licencia |
|---|---|---|---|---|---|
| yulabs-telugu-tts-parler-v1 | 937,8 M | telugu | 2,56 | 3,9 % | Apache 2.0 |
| ai4bharat/indic-parler-tts | no disponible | lenguas índicas | 3,14 | 2,3 % | no disponible |
| yeshh008/yulabs-telugu-tts | no disponible | telugu | 3,66 | 1,5 % | no disponible |

El autor indica que yeshh008/yulabs-telugu-tts supera a Sarvam Bulbul v3, aunque no se proporcionan métricas de este último en la información disponible.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo rinde peor que el modelo base (MOS 2,56 frente a 3,14; CER 3,9 % frente a 2,3 %).
- No se recomienda su uso en producción; el autor remite a yeshh008/yulabs-telugu-tts.
- Soporte limitado exclusivamente al idioma telugu.
- Riesgo de alucinación y artefactos en la síntesis de voz no cuantificado en la información disponible.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero la degradación de calidad desaconseja su empleo en entornos productivos.
- No se dispone de información sobre cuantización, contexto ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-tts-parler-v1
- Modelo base: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo recomendado por el autor: https://huggingface.co/yeshh008/yulabs-telugu-tts
