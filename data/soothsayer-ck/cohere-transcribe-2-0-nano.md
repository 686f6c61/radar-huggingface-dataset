# Soothsayer-CK/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Cohere Labs y redistribuido en este repositorio por el usuario Soothsayer-CK para su uso en el proyecto Soothsayer Saga. El modelo transcribe audio en 14 idiomas y se distribuye en dos formatos cuantizados: GGUF (Q4_K_M) y ONNX con cuantización int8, pensados para ejecución en CPU y entornos con recursos limitados.

El repositorio no contiene los pesos originales en precisión completa, sino conversiones derivadas: el GGUF proviene de handy-computer sin modificaciones, mientras que la versión ONNX fue exportada desde el mismo modelo con pesos redondeados a 7 bits por canal (algunas capas mantenidas en coma flotante de 16 bits) y con el preprocesado de audio integrado para aceptar audio a 16 kHz. El total de parámetros de los pesos publicados en el Hub es de 456.018.823, con un tamaño de repositorio de 1,1 GB.

Su relevancia radica en ofrecer una alternativa ligera y de licencia permisiva (Apache-2.0) para transcripción multilingüe en entornos sin GPU o con CPU sin soporte AVX2, un caso frecuente en despliegues embebidos y aplicaciones de escritorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; el repositorio incluye encoder y decoder separados en ONNX) |
| Parámetros totales | 456.018.823 (según metadatos del Hub) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M; ONNX int8 (pesos redondeados a 7 bits por canal, algunas capas en fp16) |
| Idiomas soportados | 14 idiomas (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, ONNX |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna del modelo base. Los artefactos publicados revelan una estructura encoder-decoder: la versión ONNX incluye `encoder.int8.onnx` (0,59 GB) y `decoder.int8.onnx` (0,14 GB), además de `tokens.txt` (0,2 MB) para el vocabulario. El GGUF Q4_K_M ocupa 0,33 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La única innovación técnica documentada en este repositorio es la conversión a ONNX con cuantización a 7 bits por canal y preprocesado de audio integrado (entrada a 16 kHz), orientada a CPU sin AVX2. El GGUF es una conversión de terceros (handy-computer) sin cambios respecto al original.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 14 idiomas.
- Ejecución en CPU mediante ONNX Runtime (versión int8) o mediante llama.cpp y derivados (versión GGUF).
- Preprocesado de audio integrado en la variante ONNX: acepta audio a 16 kHz directamente.
- Compatibilidad con entornos sin AVX2 gracias a la exportación ONNX específica.
- No se documentan capacidades de traducción, diarización de hablantes, timestamps, tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Transcripción de reuniones en equipos de escritorio: la variante ONNX int8 (0,73 GB en total entre encoder y decoder) permite transcribir audio a 16 kHz en CPU sin AVX2, adecuada para aplicaciones locales que procesan grabaciones sin enviar datos a la nube.
- Subtitulado de vídeo en 14 idiomas: el modelo puede alimentar pipelines de generación de subtítulos en herramientas de edición, ejecutándose en la misma máquina que el editor sin requerir GPU dedicada.
- Asistentes de voz embebidos: el GGUF Q4_K_M de 0,33 GB cabe en dispositivos con poca memoria y puede integrarse en aplicaciones de escritorio o sistemas embebidos mediante llama.cpp.
- Dictado por voz en aplicaciones ofimáticas: la licencia Apache-2.0 permite integrar el modelo en productos comerciales de dictado sin restricciones de redistribución.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones de llamadas o podcasts para construir índices de texto consultables, aprovechando el bajo consumo de recursos de la versión cuantizada.
- Accesibilidad: generación de transcripciones para contenido audiovisual en entornos educativos o institucionales, donde el despliegue en CPU reduce costes de infraestructura.
- Prototipado de pipelines ASR: la disponibilidad simultánea de GGUF y ONNX facilita comparar rendimiento entre llama.cpp y ONNX Runtime antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para las variantes publicadas, diseñadas para CPU. La variante ONNX int8 ocupa aproximadamente 0,73 GB en disco (encoder 0,59 GB + decoder 0,14 GB); el GGUF Q4_K_M ocupa 0,33 GB.
- GPU recomendadas: no disponibles; el repositorio no documenta requisitos de GPU.
- Cabe en GPU de consumo: no hay datos específicos, aunque por tamaño (menos de 1 GB) cabría en cualquier GPU con al menos 1-2 GB de VRAM si el runtime lo soporta.
- Opciones de despliegue: ONNX Runtime (variante int8, CPU sin AVX2), llama.cpp y derivados compatibles con GGUF (variante Q4_K_M).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es CohereLabs/cohere-transcribe-2.0-nano, del que este repositorio es una conversión cuantizada; no se han encontrado en la información disponible alternativas con datos verificables para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Este repositorio es una redistribución no oficial: Cohere Labs no respalda esta copia, según indica la propia model card.
- Los pesos publicados están cuantizados (Q4_K_M en GGUF, 7 bits por canal en ONNX); la precisión y el rendimiento pueden diferir del modelo original en precisión completa.
- La lista concreta de los 14 idiomas soportados no está disponible en la información proporcionada.
- No hay datos de benchmarks, latencia ni throughput que permitan evaluar la calidad de la transcripción.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento en audio ruidoso o con múltiples hablantes.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de una conversión de terceros conviene verificar la procedencia y los checksums (`SHA256SUMS`) antes de desplegar en producción.
- El repositorio tiene muy poca tracción (237 descargas, 0 likes) y fue creado y actualizado el mismo día, lo que reduce la evidencia comunitaria sobre su fiabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soothsayer-CK/cohere-transcribe-2.0-nano
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
