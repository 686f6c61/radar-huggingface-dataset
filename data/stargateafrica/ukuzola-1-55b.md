# StargateAfrica/Ukuzola-1.55B

## Resumen

Ukuzola-1.55B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Stargate Africa, organizacion sudafricana centrada en tecnologia del habla para lenguas africanas. Se trata de un ajuste fino de openai/whisper-large-v3 orientado a las lenguas nguni: zulu (isiZulu), xhosa (isiXhosa), ndebele (isiNdebele) y swati (Siswati), con enfasis en acentos y patrones de habla de Sudafrica.

El modelo esta disenado exclusivamente para investigacion y evaluacion academica no comercial bajo la Stargate Africa Research and Academic Licence, con acceso condicionado (gated) que exige aceptar los terminos y declarar la organizacion y el uso previsto. Su relevancia radica en que las lenguas nguni estan infrarrepresentadas en los sistemas ASR comerciales: el propio autor documenta que el modelo base Whisper Large v3 produce tasas de error de palabras (WER) superiores al 100 % en estos idiomas en sus conjuntos de evaluacion, mientras que Ukuzola-1.55B las reduce hasta cifras de un dígito o dos dígitos bajos.

El repositorio incluye un artefacto GGML en F16 de 1.55B de parametros (3.1 GB en total), pensado para ejecucion con whisper.cpp y su envoltorio Python pywhispercpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (ajuste fino de openai/whisper-large-v3) |
| Parametros totales | 1.55B (según nomenclatura del modelo; tamano de repo 3.1 GB en F16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s estandar de Whisper, no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | F16 (unico artefacto publicado: ggml-Ukuzola-1.55B.bin) |
| Idiomas soportados | Zulu (zu), xhosa (xh), ndebele (nr), swati (ss) |
| Licencia | stargate-africa-research-academic-licence (uso solo investigacion y academico no comercial; acceso gated) |
| Formato de pesos | GGML (F16); uso mediante whisper.cpp / pywhispercpp |

## Arquitectura y entrenamiento

Ukuzola-1.55B es un ajuste fino del modelo openai/whisper-large-v3, un transformer encoder-decoder para transcripcion de audio a texto. El autor no publica detalles sobre la arquitectura interna modificada, el numero de tokens de audio o texto empleados en el ajuste fino, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si se congelaron capas o se reentrenaron modulos de atencion o el decoder.

La model card indica que el modelo debe evaluarse frente a conjuntos de datos de habla nguni para establecer su precision y limitaciones, y proporciona dos benchmarks propios: Mzansi Voice 100 y Mzansi Lekker Voice 100, cada uno con 100 enunciados por idioma (400 en total). El autor senala que los resultados se obtuvieron con el artefacto F16 GGML y enrutado de idioma estandar, sin detallar hiperparametros de decodificacion ni tecnica de ajuste.

## Capacidades

- Transcripcion automatica de voz (ASR) en zulu, xhosa, ndebele y swati, en escritura latina.
- Enrutado de idioma estandar de Whisper, con seleccion explicita del idioma de entrada.
- Reconocimiento orientado a acentos y patrones de habla de Sudafrica, segun el autor.
- Inferencia offline mediante el formato GGML y whisper.cpp / pywhispercpp.
- No se documentan capacidades de traduccion automatica, diarizacion de hablantes, timestamps a nivel de palabra, vision, audio clasificacion ni tool calling / function calling.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion linguistica computacional sobre lenguas nguni: el modelo sirve como linea base reproducible para medir mejoras en ASR en zulu, xhosa, ndebele y swati frente a Whisper Large v3, cuyos WER superan el 100 % en estos idiomas segun los propios datos del autor.
- Evaluacion academica y tesis: investigadores pueden transcribir corpus de habla sudafricana para analisis fonetico, morfologico o sociolinguistico con un modelo ajustado al dominio, sin depender de API comerciales con cobertura deficiente de estos idiomas.
- Construccion de corpus anotados en un proyecto universitario: la transcripcion automatica con Ukuzola-1.55B puede usarse como paso de preanotacion revisada manualmente, dado su WER agregado de 14 % en Mzansi Voice 100.
- Prototipado de sistemas de accesibilidad para hablantes de lenguas nguni: subtitulacion experimental de contenidos en las cuatro lenguas del modelo, en entornos de investigacion no comerciales.
- Evaluacion comparativa de pipelines ASR en entornos sin GPU de gran tamano: el formato GGML F16 permite ejecutar el modelo en CPU con whisper.cpp, util para laboratorios academicos con recursos limitados.
- Estudio de disparidad de rendimiento entre variantes dialectales: los resultados publicados muestran diferencias marcadas por idioma (WER de 4.100 % en xh frente a 20.400 % en zu en Mzansi Voice 100), lo que permite investigar los factores que explican estas brechas.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor. Control: openai/whisper-large-v3. Modelo de prueba: ggml-Ukuzola-1.55B.bin (F16). 100 enunciados por idioma. WER mas bajo es mejor. La columna de diferencia se expresa en puntos porcentuales (pp).

**Mzansi Voice 100** (WER agregado de Ukuzola: 14.001 %)

| Idioma | Enunciados | Control WER | Test WER | Diferencia (pp) |
|---|---:|---:|---:|---:|
| nr (ndebele) | 100 | 119.700 % | 9.000 % | -110.700 |
| ss (swati) | 100 | 240.500 % | 15.800 % | -224.700 |
| xh (xhosa) | 100 | 149.600 % | 4.100 % | -145.500 |
| zu (zulu) | 100 | 118.500 % | 20.400 % | -98.100 |

**Mzansi Lekker Voice 100** (WER agregado de Ukuzola: 26.433 %)

| Idioma | Enunciados | Control WER | Test WER | Diferencia (pp) |
|---|---:|---:|---:|---:|
| nr (ndebele) | 100 | 119.700 % | 9.000 % | -110.700 |
| ss (swati) | 100 | 240.500 % | 15.800 % | -224.700 |
| xh (xhosa) | 100 | 153.100 % | 39.700 % | -113.400 |
| zu (zulu) | 100 | 123.400 % | 25.300 % | -98.100 |

No se han publicado resultados en benchmarks externos (FLEURS, Common Voice, MMLU, HumanEval o similares) en la informacion disponible. Las filas de nr y ss son identicas en ambos conjuntos, un detalle que conviene verificar al reproducir los resultados.

## Requisitos de hardware

- El unico artefacto publicado es GGML F16 de 1.55B parametros, con un repositorio de 3.1 GB.
- VRAM estimada para inferencia en F16: aproximadamente 3 GB de pesos mas el estado de atencion y buffers de Whisper; en la practica es viable en GPUs consumer con 6-8 GB de VRAM, y tambien en CPU mediante whisper.cpp.
- GPUs recomendadas: dado el tamano reducido, cualquier GPU consumer NVIDIA con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; no se requieren A100 ni H100.
- Despliegue: whisper.cpp / pywhispercpp es la via documentada. No se mencionan vLLM, TGI ni Ollama; Ollama no soporta Whisper de forma estandar, por lo que no se recomienda. La cuantizacion a Q8/Q5 con whisper.cpp reduciria el consumo apor debajo de 2 GB, aunque el autor solo publica F16.
- Latencia y throughput: no disponibles en la model card. La inferencia es offline por lotes sobre ventanas de 30 s de audio.
- SHA-256 del artefacto F16: `4d34fc5b57a65572b2b694e938d699f7fb25f0e2c41094b1aee6b8cf67f7358e`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas foco | Licencia | Acceso | Rendimiento en lenguas nguni |
|---|---|---|---|---|---|---|
| StargateAfrica/Ukuzola-1.55B | 1.55B | ventana Whisper (30 s, no confirmado) | zu, xh, nr, ss | Research & Academic (solo no comercial) | Gated, requiere solicitud | WER 14.001 % en Mzansi Voice 100; 26.433 % en Mzansi Lekker Voice 100 |
| openai/whisper-large-v3 | 1.55B | 30 s | multilingue (99 idiomas) | MIT | Abierto | WER 118.500 %-240.500 % en los mismos conjuntos (segun el autor) |
| Otros ajustes ASR para lenguas nguni | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables adicionales documentados en la informacion proporcionada. Conviene senalar que Whisper Large v3 y Ukuzola-1.55B comparten arquitectura y numero de parametros, por lo que la comparativa principal es directamente valida.

## Limitaciones y advertencias

- Licencia restrictiva: la stargate-africa-research-academic-licence prohibe el uso comercial, en productos comerciales, servicios de pago o para ventaja comercial sin permiso previo por escrito de Stargate Africa NPC. Para uso comercial hay que contactar en contact@stargateafrica.org.
- Acceso condicionado: el modelo es gated (gated: auto) y exige completar campos de organizacion, uso previsto y aceptar los terminos en https://stargateafrica.org/model-terms.
- Cobertura limitada a cuatro idiomas nguni; no se documenta comportamiento fuera de ellos.
- Riesgo de alucinacion: como todo Whisper ajustado, puede generar texto plausible en segmentos de silencio o ruido; no se documentan filtros de confianza ni deteccion de habla no presente.
- Diferencias de rendimiento notables entre idiomas: en Mzansi Voice 100, el WER del modelo va de 4.100 % en xh a 20.400 % en zu; en Mzansi Lekker Voice 100, de 9.000 % en nr a 39.700 % en xh. El zulu es el idioma con peor rendimiento en ambos conjuntos.
- Riesgo de sesgo de dominio: los benchmarks provienen de conjuntos del propio autor (100 enunciados por idioma), lo que limita la generalizacion de los resultados.
- No se publican detalles de entrenamiento, datos de origen ni hiperparametros, lo que complica la reproducibilidad.
- No se documenta soporte para timestamps, diarizacion ni traduccion, funcionalidades que algunos usuarios pueden asumir en modelos basados en Whisper.
- En el repositorio solo se publica un artefacto GGML F16 con 0 descargas y 1 like en el momento de redactar la ficha; no hay evidencia comunitaria de calidad en produccion.
- Las cifras de comparacion frente al control son extremadamente altas (WER superiores al 100 % en Whisper Large v3 para estas lenguas); conviene aplicar procedimientos de normalizacion y verificacion propios antes de citar los deltas como si fueran definitivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Ukuzola-1.55B
- Terminos y condiciones de la licencia: https://stargateafrica.org/model-terms
- Organizacion: https://stargateafrica.org
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset Mzansi Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_voice_100
- Dataset Mzansi Lekker Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_lekker_voice_100
- PyWhisperCPP (cliente Python para whisper.cpp): https://github.com/absadiki/pywhispercpp
- Contacto comercial: contact@stargateafrica.org
