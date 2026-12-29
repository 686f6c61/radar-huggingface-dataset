# XB82/nemotron-3-diarization-gguf

## Resumen

Nemotron 3 Diarization es un modelo de diarizacion de hablantes (identificacion de quien habla y cuando) desarrollado por NVIDIA, distribido aqui en una copia cuantizada en GGUF Q8_0 por el usuario XB82 para su uso con transcribe.cpp. El modelo base, nvidia/Nemotron-3-Diarization, esta orientado a tareas de voice activity detection y speaker diarization, y esta version GGUF esta pensada para ejecucion local en CPU dentro del proyecto PseudoCraft.

La ficha corresponde a un repositorio no oficial: la model card indica explicitamente que no es una publicacion de NVIDIA ni de handy-computer, sino una copia sin modificar de un archivo del repositorio handy-computer/Nemotron-3-Diarization-gguf en la revision dfb4385f. El archivo pesa 108.664.384 bytes (aproximadamente 0,1 GB) y los metadatos del Hub registran 99.259.800 parametros.

Su relevancia es practica: ofrece una via ligera (Q8_0, ~100 MB) para segmentar hablantes en audio mediante transcribe.cpp, sin necesidad de GPU. No obstante, el propio autor advierte de que el modelo solo indica quien habla y cuando, no transcribe el contenido, y presenta limitaciones conocidas en solapamiento de voces y en el numero maximo de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 99.259.800 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible (la model card fuente indica que los datos de entrenamiento son mayoritariamente ingles y mandarin) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF |
| Libreria | transcribe.cpp |
| Pipeline | voice-activity-detection |
| Tamano del archivo | 108.664.384 bytes |
| SHA-256 | 8bb6dbb3de10c94f2b413e83e0219f6a7c4a86e3a9be3074e2b46e17b9770028 |
| Modelo base | nvidia/Nemotron-3-Diarization |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, mecanismo de atencion, capas o dimensiones). Se sabe que los metadatos del Hub registran 99.259.800 parametros y que el modelo base es nvidia/Nemotron-3-Diarization, del que esta version es una cuantizacion Q8_0 sin modificar del archivo del repositorio handy-computer/Nemotron-3-Diarization-gguf.

Tampoco se proporcionan datos sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La unica referencia a datos de entrenamiento es la advertencia de que la model card fuente indica que los datos son mayoritariamente en ingles y mandarin. No se documenta ninguna innovacion tecnica especifica en esta ficha.

## Capacidades

- Diarizacion de hablantes: indica quien habla y cuando, asignando segmentos de audio a voces.
- Deteccion de actividad de voz (voice-activity-detection), segun el pipeline declarado.
- Soporte de hasta ocho hablantes como maximo, segun las limitaciones indicadas por el autor.
- Ejecucion local en CPU mediante transcribe.cpp.
- No realiza transcripcion: no dice que se dice, solo quien habla y cuando.
- No identifica nombres de personas.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; los datos de entrenamiento fuente son mayoritariamente ingles y mandarin.

## Casos de uso

- Diarizacion offline en CPU: el modelo pesa ~100 MB en Q8_0 y esta empaquetado para transcribe.cpp, por lo que puede ejecutarse en equipos sin GPU para etiquetar quien habla en grabaciones de reuniones o entrevistas.
- Preprocesado de audio para pipelines de transcripcion: al producir segmentos con hablante asignado, puede combinarse con un modelo ASR posterior para obtener transcripciones separadas por voz.
- Analisis de reuniones y llamadas: segmentacion de conversaciones multi-hablante (hasta ocho voces) para medir tiempos de intervencion o construir turnos de dialogo estructurados.
- Indexacion de archivos de audio: generar metadatos de hablante por intervalos de tiempo que permitan buscar o navegar por quien intervino en cada momento.
- Investigacion en procesamiento de voz: util como componente ligero de diarizacion en experimentos que requieren inferencia rapida y local sin depender de servicios en la nube.
- Integracion en aplicaciones de escritorio: al ser un GGUF de ~0,1 GB con libreria especifica, encaja en aplicaciones locales tipo PseudoCraft que necesitan diarizacion sin grandes requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se proporciona ninguna cifra de calidad en esta copia y remite a las model cards de origen para sus mediciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 99.259.800 parametros en Q8_0 el archivo ocupa 108.664.384 bytes (~0,1 GB), por lo que el espacio de memoria necesario para los pesos es del orden de cientos de MB.
- Disenado para ejecucion en CPU con transcribe.cpp, segun indica el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no documentada; el caso de uso declarado es CPU.
- Opciones de despliegue: transcribe.cpp (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XB82/nemotron-3-diarization-gguf | 99.259.800 | no disponible | OpenMDW-1.1 | GGUF (Q8_0) | Copia no oficial; CPU via transcribe.cpp; max. 8 hablantes |
| handy-computer/Nemotron-3-Diarization-gguf | no disponible | no disponible | no disponible | GGUF | Repositorio de origen del archivo copiado |
| nvidia/Nemotron-3-Diarization | no disponible | no disponible | no disponible | no disponible | Modelo base oficial de NVIDIA |

No se dispone de informacion suficiente para comparar rendimiento, contexto o calidad frente a alternativas de diarizacion; los datos de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo indica quien habla y cuando; no transcribe el contenido del audio ni nombra personas.
- Puede asignar palabras a la voz equivocada, fusionar o dividir hablantes, y admite como maximo ocho hablantes.
- El habla solapada (overlapping speech) es mas dificil de manejar.
- Los datos de entrenamiento del modelo fuente son mayoritariamente en ingles y mandarin, lo que puede afectar a otros idiomas.
- No se ofrece ninguna cifra de calidad en esta copia; hay que consultar las model cards de origen.
- Es una copia no oficial: no procede de NVIDIA ni de handy-computer.
- Licencia OpenMDW-1.1: requiere atribucion y registro de cambios segun LICENSE y NOTICE; conviene revisar los terminos antes de uso comercial.
- No hay datos de benchmarks publicados en la informacion disponible.
- Depende de la libreria transcribe.cpp para su ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/XB82/nemotron-3-diarization-gguf
- Repositorio de origen del archivo: https://huggingface.co/handy-computer/Nemotron-3-Diarization-gguf
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Libreria transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
