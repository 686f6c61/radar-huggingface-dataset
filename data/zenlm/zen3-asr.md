# zenlm/zen3-asr

## Resumen
Zen ASR (repositorio `zenlm/zen3-asr`, con el slug `zenlm/zen-asr` mantenido por compatibilidad de enlaces) es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite independiente de especialistas Zen LM. Resuelve la transcripcion multilingue y el audio en streaming, orientado a agentes de voz y pipelines de transcripcion.

El modelo se publica con 2.349.217.408 parametros (aproximadamente 2.35 mil millones), arquitectura `qwen3_asr` en la libreria `transformers`, pesos en `safetensors` y un tamano de repositorio de 4.7 GB. Soporta ingles y chino, y se distribuye bajo licencia Apache-2.0, lo que facilita su integracion comercial.

Su relevancia radica en ser un especialista de ASR de codigo abierto con soporte explicito de streaming y transcripcion, con pesos abiertos y licencia permisiva, publicado en un ecosistema (Zen LM) que tambien ofrece un modelo menor (Zen ASR 0.6B) y un alineador (Zen Aligner).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_asr` (familia Qwen 3 ASR) |
| Parametros totales | 2.349.217.408 (aproximadamente 2.35 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 4.7 GB |
| Fecha de creacion | 2026-05-30 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento
La informacion proporcionada identifica el modelo con la arquitectura `qwen3_asr`, una variante orientada a reconocimiento automatico del habla dentro de la familia Qwen 3. El modelo cuenta con 2.349.217.408 parametros y se distribuye en formato `safetensors` para su carga mediante la libreria `transformers`. No se dispone de datos sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, ni sobre si incorpora componentes de encoder de audio especificos.

No se han publicado en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Las etiquetas del repositorio mencionan `streaming` y `transcription`, lo que indica soporte funcional para audio en streaming y transcripcion, pero sin especificar el mecanismo tecnico subyacente.

## Capacidades
- Reconocimiento automatico del habla (ASR) para transcripcion de audio.
- Soporte de audio en streaming, segun las etiquetas del repositorio.
- Transcripcion multilingue limitada a ingles y chino.
- Integracion con la libreria `transformers` mediante el pipeline `automatic-speech-recognition`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio generativo, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.

## Casos de uso
- Transcripcion de reuniones en ingles y chino: el modelo convierte grabaciones de audio en texto mediante el pipeline `automatic-speech-recognition`, adecuado para actas y minutas en entornos bilingues.
- Agentes de voz: al soportar streaming, puede alimentar pipelines de reconocimiento en tiempo real para asistentes conversacionales que requieran transcripcion continua del habla del usuario.
- Subtitulado de contenido audiovisual: generacion de transcripciones para videos en ingles y chino, aprovechando los pesos abiertos y la licencia Apache-2.0 para uso comercial.
- Atencion al cliente automatizada: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento en sistemas de soporte.
- Sistemas de accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en aplicaciones en tiempo real.
- Analisis de llamadas y compliance: transcripcion masiva de grabaciones para auditoria, busqueda y extraccion de informacion en ingles y chino.
- Integracion en pipelines de datos: procesamiento por lotes de audio para generar corpus etiquetados o datasets de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 2.35 mil millones de parametros en precision completa (FP32), se requeririan aproximadamente 9.4 GB solo para pesos; en FP16/BF16, alrededor de 4.7 GB; en cuantizacion de 8 bits, unos 2.4 GB; en 4 bits, unos 1.2 GB. Estas cifras son estimaciones a partir del numero de parametros y no estan confirmadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo puede ejecutarse en GPU de consumo con suficiente VRAM en FP16 o cuantizado.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB en cuantizacion de 4-8 bits, aunque no se confirma soporte de cuantizacion en la model card.
- Opciones de despliegue: `transformers` es la libreria oficial indicada. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Zen ASR (`zenlm/zen3-asr`) | 2.349.217.408 | no disponible | en, zh | Apache-2.0 | Arquitectura `qwen3_asr`, streaming |
| Zen ASR 0.6B (`zenlm/zen-asr-0.6b`) | aproximadamente 0.6 mil millones (segun nombre) | no disponible | no disponible | no disponible en la informacion | Version menor de la misma familia |
| Zen Aligner (`zenlm/zen-aligner`) | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo de alineacion complementario |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones detalladas de alternativas externas para una comparativa cuantitativa.

## Limitaciones y advertencias
- Cobertura linguistica limitada a ingles y chino; no se documenta soporte para castellano ni otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas ASR no esta verificado.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio ruidoso o con acentos no representados en el entrenamiento.
- No se documentan sesgos conocidos, pero al estar entrenado presumiblemente en datos en ingles y chino, puede presentar sesgos derivados de esas distribuciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y cumplimiento de los terminos de la licencia (ver `LICENSE` y `NOTICE` en el repositorio).
- No se documenta la longitud de contexto ni la duracion maxima de audio procesable, lo que limita la planificacion de despliegues con audios largos.
- La model card menciona el slug `zenlm/zen-asr` mientras que el ID del repositorio es `zenlm/zen3-asr`; conviene verificar la referencia correcta al integrar.
- Popularidad muy baja (77 descargas, 0 likes en el momento de la consulta), lo que implica escasa validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/zenlm/zen3-asr
- Sitio del proyecto: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Coleccion Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Zen ASR 0.6B: https://huggingface.co/zenlm/zen-asr-0.6b
- Zen Aligner: https://huggingface.co/zenlm/zen-aligner
