# usenamehere/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generación de música y canciones a partir de texto desarrollado por ACE Music. Se construye sobre Qwen3.5-2B-Base, modificado para funcionar como un transformer con bucles (looped transformer), lo que permite generar canciones completas de hasta 10 minutos en audio estéreo de 48 kHz, con voz cantada en 30 idiomas o en versión instrumental, a partir de una descripción y letra opcional.

Su relevancia radica en que combina inferencia local rápida con calidad de generación. Según la documentación del autor, ACE Music v1 ocupa el primer puesto en la lista de vocals de Artificial Analysis y Flash obtiene el mejor índice global (83,28) y la mejor puntuación de calidad (6,582 en SongBench) entre los modelos de pesos abiertos evaluados en WildSongBench, además de la mayor adherencia al prompt (4,791 en Q3O). El modelo puede generar la primera señal de audio en 4,4 s en una RTX 5090 y completar una canción de 3 min 40 s en 55 s.

La propuesta diferencial es la generación en streaming: el usuario escucha la canción mientras se está escribiendo. El repositorio de Hugging Face contiene los pesos; el programa de inferencia (`acemusic`) se distribuye en un repositorio de código aparte con aplicaciones de escritorio, web, línea de comandos, servicio HTTP y skill para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer derivado de Qwen3.5-2B-Base |
| Parametros totales | 2B (modelo base Qwen3.5-2B-Base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30 idiomas: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (licencia "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACE Music V1 Flash parte de Qwen3.5-2B-Base, un modelo de 2.000 millones de parámetros, y lo transforma en un looped transformer. Esta arquitectura repite el bloque del transformer para aumentar la capacidad efectiva de cómputo sin incrementar el número de parámetros almacenados, algo especialmente relevante en generación de audio de larga duración como canciones completas. El modelo produce audio estéreo a 48 kHz con una duración máxima de 10 minutos.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que el modelo puede escribir primero la melodía y los acordes en notación ABC, seguir modificaciones del usuario sobre esa partitura y realizar versiones (covers) de canciones proporcionadas. La inferencia está optimizada para streaming, de modo que el primer audio llega en 4,4 s en una RTX 5090 y en 10,7 s en un M5 Max, y una canción de 3 min 40 s se completa en 55 s.

## Capacidades

- Generación de canciones completas a partir de texto: descripción más letra opcional, con voz cantada o instrumental.
- Salida de audio estéreo a 48 kHz con hasta 10 minutos de duración.
- Canto multilingüe en 30 idiomas, incluidos español, inglés, chino, japonés, coreano, francés, alemán, portugués, ruso, italiano, hindi, árabe (no listado), entre otros.
- Generación en streaming: el audio se reproduce mientras se genera.
- Control mediante partitura: escritura previa de melodía y acordes en notación ABC y seguimiento de ediciones del usuario.
- Capacidad de cover: adaptar una canción proporcionada por el usuario.
- Interfaz de programa único (`acemusic`) con aplicación de escritorio, página web local, línea de comandos, servicio en segundo plano con API HTTP y skill para agentes.
- 200 ejemplos integrados para generar canciones de referencia.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Composición musical asistida en estudio: el músico describe la canción y, si lo desea, aporta letra; el modelo escribe primero melodía y acordes en ABC, que el usuario puede editar antes de renderizar el audio final. Es adecuado porque permite iterar sobre la partitura sin regenerar todo el audio.
- Generación de bandas sonoras para vídeo y publicidad: se pueden crear piezas de hasta 10 minutos en estéreo a 48 kHz a partir de una descripción, con la ventaja de que el streaming permite previsualizar el resultado en segundos y decidir si ajustar el prompt.
- Prototipado rápido de canciones con voz en 30 idiomas: útil para demos multilingües o para validar una idea melódica cantada en español, inglés o cualquier otro idioma soportado sin contratar vocalistas.
- Covers y versiones: el modelo puede tomar una canción existente y producir una versión adaptada, lo que sirve para explorar arreglos alternativos o adaptaciones de idioma.
- Integración en pipelines de producción mediante API HTTP: el servicio en segundo plano expone una API local, de modo que una aplicación web o un backend puede solicitar canciones bajo demanda y recibir el audio en streaming.
- Automatización con agentes: la skill para agentes permite que un asistente automatizado genere música como parte de un flujo mayor, por ejemplo para acompañar contenido generado por otros modelos.
- Uso en equipos con hardware modesto: al caber en GPUs de 8 GB y funcionar también en Apple silicon, AMD, Vulkan o CPU, es viable para creadores individuales que no disponen de clústeres.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| WildSongBench, índice global | 83,28 | Mejor entre modelos de pesos abiertos; solo Mureka 9 (83,94) queda por encima, con 16 s hasta el primer audio |
| WildSongBench, SongBench (calidad) | 6,582 | Mejor de pesos abiertos; YuE2 obtiene 6,494 |
| WildSongBench, Q3O (adherencia al prompt) | 4,791 | Mejor de pesos abiertos; YuE2 obtiene 4,682 |
| Artificial Analysis, leaderboard de vocals | Elo 1158, primer puesto | Datos del 3 de diciembre de 2026, para el ACE Music v1 alojado |
| Tiempo hasta el primer audio | 4,4 s (RTX 5090), 10,7 s (M5 Max) | Inferencia en streaming |
| Tiempo total de generación | 55 s para una canción de 3 min 40 s | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros de texto) en la información disponible, ya que el modelo está orientado a generación de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: a partir de 8 GB de memoria de GPU, según la guía de instalación del autor.
- Espacio en disco: aproximadamente 13 GB para el programa y los modelos.
- GPU recomendadas: RTX 5090 (4,4 s hasta el primer audio) y Apple M5 Max (10,7 s). Compatible con NVIDIA, AMD, Vulkan, Apple silicon y CPU.
- Cabe en GPU de consumo: sí, hasta en portátiles con GPU de 8 GB.
- Opciones de despliegue: programa `acemusic` con aplicación de escritorio, página web local en http://127.0.0.1:23765, línea de comandos, servicio en segundo plano con API HTTP y skill para agentes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primera señal de audio en 4,4 s en RTX 5090 y 10,7 s en M5 Max; una canción de 3 min 40 s se completa en 55 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (WildSongBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash | 2B (base Qwen3.5-2B-Base) | no disponible | Índice global 83,28; SongBench 6,582; Q3O 4,791 | ace-music-v1-flash-community-license | Pesos en Hugging Face; código en GitHub |
| YuE2 | no disponible | no disponible | SongBench 6,494; Q3O 4,682 | no disponible | no disponible |
| Mureka 9 | no disponible | no disponible | Índice global 83,94; 16 s hasta el primer audio | no disponible | no disponible |

La información disponible solo permite comparar estos tres sistemas en WildSongBench. Flash es el más rápido en tiempo hasta el primer audio y el mejor entre los modelos de pesos abiertos en índice global, calidad y adherencia al prompt; Mureka 9 supera ligeramente el índice global pero tarda 16 s en empezar a sonar. No se dispone de datos de parámetros, contexto ni licencia de los competidores.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un modelo de generación musical entrenado sobre datos de audio, es razonable esperar sesgos en estilos, idiomas y voces, pero no se cuantifican.
- Riesgo de alucinación: no aplica en el sentido habitual de texto, pero el modelo puede generar canciones que no se ajusten exactamente al prompt; la documentación reporta una adherencia de 4,791 en Q3O, la mejor entre los modelos comparados, sin garantía de fidelidad total.
- Limitaciones de contexto: la longitud de contexto no está disponible; la duración máxima de audio es de 10 minutos.
- Restricciones de licencia: la licencia es "ace-music-v1-flash-community-license", una licencia comunitaria con condiciones específicas; antes de un uso comercial es necesario revisar el archivo LICENSE del repositorio.
- El repositorio de Hugging Face solo contiene los pesos; la inferencia requiere el programa `acemusic` del repositorio de código, lo que añade una dependencia externa.
- El modelo está orientado exclusivamente a generación de audio; no se documentan capacidades de texto, código o razonamiento.
- La información de benchmarks proviene del propio autor y de WildSongBench; no se han publicado evaluaciones independientes adicionales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/usenamehere/ACE-Music-V1-Flash
- Repositorio de código: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Space de demostración: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Sitio web: https://acemusic.ai
- Página del proyecto: https://acemusic.ai/acemusic-v1-flash/
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- Leaderboard de vocals de Artificial Analysis: https://artificialanalysis.ai/music/leaderboard/vocals
- Dataset WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Resultados ASB: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md#ace-song-bench-asb
- Guía de instalación: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Última release: https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest
