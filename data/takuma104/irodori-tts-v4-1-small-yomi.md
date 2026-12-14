# takuma104/Irodori-TTS-v4.1-Small-Yomi

## Resumen

Irodori-TTS-v4.1-Small-Yomi es un ajuste fino (fine-tune) del modelo de sintesis de voz Irodori-TTS-v4.1-Small, desarrollado por el usuario takuma104 y publicado en Hugging Face bajo licencia MIT. Su proposito concreto es mejorar la precision en la lectura de kanjis en japones, reduciendo confusiones entre lecturas on'yomi y kun'yomi, asi como errores en palabras poco frecuentes. Es relevante para cualquier pipeline de TTS en japones donde la fidelidad de la pronunciacion de nombres propios, terminos literarios o vocabulario especializado sea critica.

El modelo conserva la arquitectura completa del modelo base: un codificador de texto compartido basado en ModernBERT de 25 capas, un predictor de duracion, un codificador de hablante, un RF-DiT (Diffusion Transformer con flow matching) y un codec de audio. El ajuste solo modifica la ruta de codificacion de texto: las 4 capas superiores del codificador ModernBERT, su normalizacion final, el proyector de texto y el `text_norm`. El resto de componentes permanece congelado.

El checkpoint tiene 766.052.385 parametros y un tamano de repositorio de 9,2 GB. El modelo base se entrena exclusivamente con texto, sin audio grabado, mediante una tecnica de autodestilacion por sustitucion a kana. Esto lo convierte en un ejemplo interesante de como mejorar la pronunciacion de un TTS sin necesidad de un corpus de voz etiquetado foneticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con codificador de texto ModernBERT (25 capas), RF-DiT (flow matching), predictor de duracion, codificador de hablante y codec de audio |
| Parametros totales | 766.052.385 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno del modelo base Irodori-TTS-v4.1-Small. El texto se procesa mediante un codificador ModernBERT compartido de 25 capas; en este fine-tune solo se entrenaron las 4 capas superiores y la normalizacion final, junto con el proyector de texto y el `text_norm`. El proyector de caption se reajusto posteriormente para alinearse con el codificador actualizado. Los componentes generativos (RF-DiT, predictor de duracion, codificador de hablante y codec) no se modificaron.

El entrenamiento utiliza una tecnica de autodestilacion por sustitucion a kana (kana-substitution self-distillation), sin audio grabado. El modelo base congelado actua como profesor: cuando la palabra objetivo se escribe en katakana, el modelo base la lee correctamente con mucha mas frecuencia, por lo que genera los latentes de audio de referencia. El estudiante ve la frase original en kanji y se entrena para que el RF-DiT congelado prediga la misma velocidad sobre los latentes ruidosos del profesor y para que el predictor de duracion prediga la misma longitud. Se aplica mineria dura: el profesor de kana solo se usa en frases que el modelo base lee mal en kanji; las que ya lee bien conservan la salida del propio modelo base como objetivo. Se anaden perdidas de preservacion para mantener los estados de texto de otros tokens y de frases generales de Wikipedia cercanos al codificador base.

Las palabras objetivo provienen de JMdict, JmdictFurigana y KANJIDIC2. Las frases de ejemplo se obtuvieron de tres fuentes: frases generadas por un LLM local (Qwen3.6-27B), frases de Wikipedia japonesa donde UniDic, Sudachi y JMdict coinciden en la lectura (con homografos verificados por el LLM) y lecturas con ruby de obras de Aozora Bunko. Se usaron aproximadamente 107.000 frases dificiles con el profesor de kana y 13.000 frases de contraste. El entrenamiento se realizo con batch size 32 en una RTX 5090: v1 con 90.000 pasos, v2 con 60.000 pasos adicionales aplicando ponderacion por ventana objetivo (los frames alrededor de la palabra objetivo se ponderan 5x), y v3 como media de los pesos de v2 y de una continuacion de 90.000 pasos mas con datos nuevos. La version v3 tambien incorpora frases de contraste para kanjis con lecturas dependientes del contexto y mas frases por palabra (6 nuevas por palabra generadas por LLM, mas frases con ruby de 2.000 obras adicionales de Aozora Bunko).

## Capacidades

- Sintesis de voz (TTS) en japones con lectura precisa de kanjis, incluyendo mejoras en palabras poco frecuentes y confusiones on'yomi/kun'yomi.
- Clonacion de voz a partir de un audio de referencia (`--ref-wav`).
- Diseno de voz mediante captions descriptivos (`--caption`).
- Control de estilo mediante emojis.
- Inferencia sin audio de referencia (`--no-ref`).
- Interfaz Gradio disponible a traves del codigo del modelo base.
- Compatible con la interfaz de inferencia del modelo base (mismos argumentos y formato de checkpoint).

## Casos de uso

- Audiolibros de literatura japonesa: el modelo mejora la lectura de kanjis arcaicos y poco frecuentes presentes en obras de Aozora Bunko, lo que lo hace adecuado para narrar textos literarios con pronunciacion correcta.
- Locucion de noticias y contenido editorial: la reduccion de errores en palabras poco comunes y nombres propios mejora la calidad de locuciones automaticas en medios.
- Asistentes de voz en japones: la clonacion de voz permite generar respuestas con una voz corporativa consistente, manteniendo la precision de lectura en terminos tecnicos.
- Accesibilidad y lectura de textos: conversion de documentos japoneses a audio para personas con discapacidad visual, con especial ventaja en textos con vocabulario especializado.
- Doblaje y produccion audiovisual: generacion de voces para personajes con control de estilo mediante captions y emojis, y clonacion de voz para mantener la identidad vocal.
- Aprendizaje de japones: generacion de audio con pronunciacion correcta de kanjis para materiales didacticos y ejercicios de lectura.
- Prototipado de interfaces conversacionales: integracion en pipelines de TTS para aplicaciones de voz en japones gracias a la interfaz de inferencia compatible con el modelo base.

## Benchmarks y rendimiento

Los datos disponibles son metricas de precision de lectura de kanjis, no benchmarks estandar de TTS.

| Version | Fecha | Commit | Aozora Bunko ruby | Wikipedia (palabras reservadas) | Notas |
|---|---|---|---|---|---|
| v3 (actual) | 2026-10-06 | – | 67,53% | 84,98% | mas frases por palabra; media de dos checkpoints |
| v2 | 2026-10-03 | `0206045` | 65,80% | 85,12% | 60.000 pasos adicionales con ponderacion por ventana objetivo |
| v1 | 2026-10-02 | `9023f92` | 63,30% | 84,37% | primera version |
| Base | – | – | 62,50% | 84,04% | modelo base sin ajuste |

En palabras que recibieron frases nuevas, el modelo base lee mal 576 items reservados de Aozora Bunko; v3 lee correctamente el 26,7% de ellos, frente al 20,1% de v2. La ejecucion continuada antes de promediar alcanzo el 34%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una RTX 5090; no se especifican requisitos de inferencia.
- Cabe en GPU consumer: no confirmado, aunque el entrenamiento en una RTX 5090 sugiere que la inferencia podria caber en GPUs de gama alta consumer.
- Opciones de despliegue: el codigo de inferencia del modelo base (repositorio Aratako/Irodori-TTS) con `uv run`; aplicaciones Gradio incluidas en el codigo del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Irodori-TTS-v4.1-Small-Yomi | 766 M | No disponible | MIT | TTS japones con lectura precisa de kanjis |
| Irodori-TTS-v4.1-Small (base) | No disponible | No disponible | No disponible | TTS japones base, sin ajuste de lectura de kanjis |
| Otros modelos TTS japoneses | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no se ha validado para otros idiomas.
- El ajuste se centra en la lectura de kanjis; puede persistir un sesgo hacia las lecturas presentes en los corpus de entrenamiento (JMdict, Wikipedia, Aozora Bunko).
- Riesgo de alucinacion en la pronunciacion de palabras no vistas durante el entrenamiento o con lecturas muy dependientes del contexto.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de entrenamiento (Aozora Bunko, Wikipedia, JMdict) para usos derivados.
- El modelo base y este fine-tune comparten la misma interfaz de inferencia; cambios en el codigo del modelo base pueden afectar la compatibilidad.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM, lo que limita la planificacion de despliegue en produccion.
- La evaluacion se basa en metricas de lectura de kanjis, no en evaluaciones perceptuales de calidad de voz (MOS) ni en benchmarks estandar de TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/takuma104/Irodori-TTS-v4.1-Small-Yomi
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Codigo de experimentos: https://github.com/takuma104/Irodori-TTS-Experiments
- Codigo de inferencia del modelo base: https://github.com/Aratako/Irodori-TTS
