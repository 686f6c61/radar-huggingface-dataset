# suatkocar/koyal-ml-120m-1.0-GGUF

## Resumen

Koyal Malayalam 120M 1.0 (GGUF) es una conversión a formato GGUF del modelo de reconocimiento automático de voz `adalat-ai/koyal-ml-120m-1.0`, desarrollado por Adalat AI. El modelo original está especializado en transcripción de voz en idioma malayo (código ISO `ml`, malayalam) y esta versión cuantizada está pensada para ejecutarse localmente, sin conexión, en un Mac mediante la librería `transcribe.cpp`. La conversión ha sido realizada por el usuario `suatkocar` (proyecto Talkzz) y se distribuye bajo licencia CC BY 4.0.

El modelo cuenta con 119.807.110 parámetros (aproximadamente 120M) y se publica como un único archivo GGUF llamado `koyal-malayalam-120m-Q4_K_M.gguf` de 101 MB, con cuantización Q4_K_M. El repositorio ocupa 0,1 GB y la pipeline declarada es `automatic-speech-recognition`. No se ha entrenado ni ajustado nada adicional durante la conversión: únicamente se han volcado los pesos del archivo `.nemo` original al formato GGUF y redondeado las matrices grandes a 4 bits.

La relevancia de esta ficha radica en que ofrece una opción ligera y offline para dictado y transcripción en malayalam, un idioma con menos recursos que el inglés, ejecutable en hardware de consumo Apple. El modelo deriva, según la model card, de MahaDhwani, un Conformer entrenado por AI4Bharat sobre 279.000 horas de audio en 22 idiomas indios, lo que aporta una base de preentrenamiento amplia en lenguas de la India.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (derivado de MahaDhwani); en esta conversion no se incluye el segundo decoder CTC |
| Parametros totales | 119.807.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ml (malayalam) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (archivo `koyal-malayalam-120m-Q4_K_M.gguf`, 101 MB) |

## Arquitectura y entrenamiento

El modelo base es un Conformer, arquitectura que combina bloques convolucionales y mecanismos de self-attention para modelar audio. Según la model card, Koyal began como MahaDhwani, un Conformer que AI4Bharat entrenó sobre 279.000 horas de speech en 22 idiomas indios bajo licencia MIT. El modelo original de Adalat AI se distribuye en formato `.nemo` (commit `8135bc82`) y el conversor de `suatkocar` escribe los números de ese archivo en formato GGUF, redondeando las matrices grandes a 4 bits. La model card indica explícitamente que no se ha realizado entrenamiento adicional: es una cuantización, no un fine-tuning.

Una peculiaridad relevante de esta conversión es que el segundo decoder CTC del modelo original se ha omitido del archivo GGUF. Esto implica cambios en el comportamiento respecto al modelo original, aunque la model card remite a la página de Adalat AI para conocer el rendimiento real del modelo. No se dispone de información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas concretas más allá de lo indicado.

## Capacidades

- Reconocimiento automático de voz (ASR) en malayalam: transcripción de audio hablado a texto.
- Transcripción offline: el archivo GGUF permite ejecutar el modelo localmente, sin internet, en un Mac.
- Dictado en tiempo real o por lotes mediante `transcribe-cli`.
- Entrada de audio en formato WAV, 16 kHz, un canal.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio-vision, modo thinking ni otras capacidades especiales.
- Capacidad multilingüe limitada al idioma declarado (`ml`); no se reporta soporte de otros idiomas.

## Casos de uso

- Dictado personal offline en Mac: el modelo se integra con `transcribe-cli` para transcribir grabaciones WAV de 16 kHz mono sin conexión, gracias a su tamaño reducido (101 MB) y a la librería `transcribe.cpp` 0.6.0.
- Integración en aplicaciones de productividad tipo Talkzz: la model card indica que Talkzz usa este modelo para dictado, por lo que encaja en aplicaciones de escritura por voz en sistemas locales.
- Transcripción de notas de voz en malayalam: el modelo es adecuado para convertir grabaciones de reuniones o notas habladas en malayalam a texto en entornos sin acceso a nube.
- Procesamiento por lotes de audio en portátiles Apple: el tamaño y la cuantización Q4_K_M permiten ejecutar múltiples transcripciones en un Mac sin GPU dedicada.
- Prototipado de sistemas de subtitulado en malayalam: como base ligera para pipelines de ASR en investigación, con la ventaja de ser offline y reproducible.
- Servicios de accesibilidad lingüística: transcripción local de voz en malayalam para entornos con requisitos de privacidad, al no requerir envío de audio a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la página del modelo original (`adalat-ai/koyal-ml-120m-1.0`) para conocer su calidad de transcripción.

## Requisitos de hardware

- El archivo GGUF ocupa 101 MB, por lo que la huella de memoria del modelo es muy reducida y cabe en cualquier Mac moderno.
- La model card indica que está pensado para ejecutarse en un Mac sin conexión; no se proporcionan cifras de VRAM ni de RAM específicas.
- Opciones de despliegue: `transcribe.cpp` 0.6.0 (requiere una pequeña adición al proyecto, disponible en el repositorio Talkzz-models) y `transcribe-cli`.
- No se dispone de información sobre latencia o throughput estimados.
- No se indican GPU concretas recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo, aunque por tamaño es plausible en cualquier GPU de consumo; este dato no está confirmado en la información disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede indicar como referencia que el propio modelo base `adalat-ai/koyal-ml-120m-1.0` y el preentrenamiento `ai4bharat/MahaDhwani_pretrained_conformer` son los antecedentes directos, pero no se han encontrado datos comparativos de parámetros, contexto, rendimiento ni licencia de alternativas en la búsqueda web realizada.

## Limitaciones y advertencias

- El segundo decoder CTC del modelo original ha sido omitido en esta conversión, lo que puede afectar al comportamiento respecto al modelo original.
- La cuantización a 4 bits (Q4_K_M) introduce pérdida de precisión respecto al modelo `.nemo` original; la magnitud de esa pérdida no está documentada.
- La documentación remite al modelo original para conocer la calidad real de transcripción; no hay benchmarks publicados para esta versión GGUF.
- Alcance lingüístico limitado a malayalam (`ml`); no se reporta soporte multilingüe.
- Entrada restringida a WAV de 16 kHz mono; otros formatos o tasas de muestreo requieren preprocesado.
- Requiere la versión 0.6.0 de `transcribe.cpp` más una pequeña adición al proyecto, disponible en el repositorio del autor de la conversión; sin esa extensión el modelo no funcionará en `transcribe.cpp` estándar.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución. La model card pide conservar los nombres y enlaces de Adalat AI, MahaDhwani/AI4Bharat y Talkzz al redistribuir el archivo.
- Riesgo de alucinación en ASR (inserción de texto no dicho) no cuantificado en la información disponible.
- Este repositorio no incluye el modelo base ni entrenamiento adicional; las preguntas sobre el modelo original corresponden a su autor, Adalat AI.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/suatkocar/koyal-ml-120m-1.0-GGUF
- Modelo base original: https://huggingface.co/adalat-ai/koyal-ml-120m-1.0
- Preentrenamiento MahaDhwani (AI4Bharat): https://huggingface.co/ai4bharat/MahaDhwani_pretrained_conformer
- Repositorio de conversión y extensión para transcribe.cpp: https://github.com/suatkocar/Talkzz-models/tree/main/make y https://github.com/suatkocar/Talkzz-models/tree/main/engine
- Issues de la conversión: https://github.com/suatkocar/Talkzz-models/issues
- Librería transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Talkzz: https://talkzz.app
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
