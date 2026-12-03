# OzzyGT/sheetsage2_custom_blocks

## Resumen

SheetSage2 Modular Diffusers es un conjunto de bloques de código para la librería diffusers que implementa el modelo SheetSage2 de m-a-p, orientado a la transcripción musical automática. Su función es convertir una grabación de audio en una partitura en notación ABC que incluye melodía principal, acordes, pulsos, tonalidad y secciones estructurales de la pieza. Los bloques no contienen pesos: el código se publica en este repositorio y las ponderaciones se descargan desde el repositorio asociado OzzyGT/sheetsage2_diffusers.

El modelo se construye sobre MERT-v2-FullSong (m-a-p/MERT-v2-FullSong) como extractor de representaciones musicales y sobre la arquitectura SheetSage2, adaptada al sistema ModularPipelineBlocks de diffusers. El autor es OzzyGT y el modelo se publica bajo licencia Apache-2.0 para el código, mientras que los pesos quedan sujetos a CC BY-NC 4.0, lo que restringe el uso comercial de la inferencia.

La relevancia actual del modelo reside en su enfoque modular: al integrarse como bloques de diffusers, se puede encadenar con otros pipelines, como el modelo de generación musical YuE2, para transformar una melodía transcrita en una nueva interpretación con otro estilo. El repositorio registra 39 descargas y ninguna interacción social, lo que indica un proyecto de nicho y reciente (creado en noviembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SheetSage2 sobre extractor MERT-v2-FullSong; empaquetado como ModularPipelineBlocks de diffusers |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio completo de una cancion, sin cifra publicada) |
| Tipos de cuantizacion | no disponible; el ejemplo de uso carga en float32 |
| Idiomas soportados | en (etiqueta de idioma del repositorio; la salida es notacion ABC, no texto libre) |
| Licencia | codigo Apache-2.0; pesos CC BY-NC 4.0 (no comercial) |
| Formato de pesos | pesos alojados en repositorio separado (OzzyGT/sheetsage2_diffusers); formato concreto no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SheetSage2, un sistema de transcripcion musical que produce una partitura en notacion ABC a partir de audio. Se apoya en MERT-v2-FullSong, un modelo de representacion musical preentrenado, como base para extraer caracteristicas del audio de entrada. La tarea por defecto genera una partitura completa (melodia, acordes, pulsos, tonalidad y secciones), y admite la tarea "melody" para omitir los acordes.

Este repositorio no contiene pesos ni informacion sobre el proceso de entrenamiento: no se detallan el volumen de datos, la composicion del dataset ni si hubo ajuste fino con RLHF o DPO. La innovacion tecnica del paquete es de integracion: expone el modelo como bloques modulares de diffusers (ModularPipelineBlocks) con carga de componentes y ejecucion sobre GPU mediante `pipe.to("cuda")`, y permite encadenar la salida ABC con otros pipelines generativos.

## Capacidades

- Transcripcion de audio musical a notacion ABC con melodia, acordes, pulsos, tonalidad y secciones.
- Modo "melody" para generar solo la melodia sin acordes.
- Deteccion de estructura por secciones (introduccion, estrofa, etc.) anotada en la partitura.
- Separacion de voces: el ejemplo muestra pistas de melodia vocal e instrumental.
- Integracion con pipelines de diffusers mediante ModularPipelineBlocks.
- Encadenamiento con modelos de generacion musical (YuE2) para reinterpretar la melodia transcrita en otro estilo.
- Lectura de archivos de audio con FFmpeg.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de canciones para musicos: convertir una grabacion en una partitura ABC editable que sirva como base para arreglos o para aprender la pieza.
- Generacion de lead sheets: obtener melodia y acordes de una cancion para interpretacion en directo o para publicacion en formato compacto.
- Analisis musical automatizado: extraer tonalidad, pulsos y estructura de secciones para estudios de corpus o catalogacion de repertorio.
- Reinterpretacion de canciones: pasar la partitura ABC resultante a un modelo como YuE2 para generar una version de la misma melodia con otro estilo o instrumentacion.
- Educacion musical: producir partituras de referencia a partir de grabaciones para ejercicios de analisis o practica.
- Prototipado en investigacion: usar los bloques modulares de diffusers para integrar la transcripcion en pipelines experimentales de procesamiento musical.
- Preproduccion musical: generar bocetos de partitura que sirvan de punto de partida antes de la transcripcion manual definitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el ejemplo oficial carga el pipeline en float32 sobre CUDA, lo que implica un consumo superior al de una carga en precision reducida.
- GPU recomendadas: no disponibles; el ejemplo solo requiere una GPU compatible con CUDA.
- Compatibilidad con GPU de consumo: no confirmada; sin cifras de parametros no se puede asegurar que quepa en tarjetas como RTX 4090.
- Opciones de despliegue: pipeline de diffusers con `ModularPipelineBlocks.from_pretrained(..., trust_remote_code=True)` e `init_pipeline()`; requiere FFmpeg para leer audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de transcripcion musical que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia de los pesos CC BY-NC 4.0: el uso comercial de la inferencia esta restringido, aunque el codigo de los bloques sea Apache-2.0.
- El repositorio no contiene pesos; depende de un segundo repositorio (OzzyGT/sheetsage2_diffusers) para funcionar.
- El codigo original de SheetSage2 no declara licencia, lo que introduce incertidumbre juridica sobre la adaptacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor.
- Dependencia externa de FFmpeg para la lectura de audio.
- No hay informacion sobre sesgos, tasa de alucinacion en la transcripcion ni robustez ante generos musicales diversos.
- El idioma declarado es solo ingles, aunque la salida es notacion musical y no texto.
- Proyecto con muy poca adopcion (39 descargas, 0 likes) y sin validacion comunitaria publicada.
- No se documentan limites de duracion de audio ni de calidad de la grabacion de entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/sheetsage2_custom_blocks
- Repositorio de pesos: https://huggingface.co/OzzyGT/sheetsage2_diffusers
- Modelo base SheetSage2: https://huggingface.co/m-a-p/SheetSage2
- Modelo base MERT-v2-FullSong: https://huggingface.co/m-a-p/MERT-v2-FullSong
- Modelo de generacion musical YuE2 Modular: https://huggingface.co/OzzyGT/YuE2-Modular
- FFmpeg: https://ffmpeg.org/
- mir_eval (parseo de acordes, MIT): https://github.com/mir-evaluation/mir_eval
- Audio de ejemplo: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/yue2/city_lights.mp3
