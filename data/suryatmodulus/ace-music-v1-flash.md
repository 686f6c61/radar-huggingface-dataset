# suryatmodulus/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generacion de musica texto-a-audio desarrollado por suryatmodulus, construido sobre el modelo de lenguaje Qwen3.5 2B Base, que ha sido modificado para funcionar como un transformer con bucles (looped transformer). El modelo resuelve la generacion de canciones completas (hasta 10 minutos de audio estereo a 48 kHz, con voz cantada o instrumental) a partir de una descripcion textual y, opcionalmente, una letra. Su relevancia radica en que combina inferencia local rapida con puntuaciones de calidad y adherencia al prompt que superan a otros modelos de pesos abiertos en los benchmarks WildSongBench y ASB.

El modelo se presenta como la edicion especifica para inferencia local de la familia ACE Music v1, y segun la model card, la version alojada de ACE Music v1 ocupa el primer puesto en la clasificacion de voces de Artificial Analysis. Flash se distribuye con pesos en safetensors (23,3 GB de repositorio) y un programa independiente, `acemusic`, que funciona como aplicacion de escritorio, pagina web, linea de comandos, servicio con API HTTP y skill para agentes. La primera version de audio se genera en 4,4 s en una RTX 5090 y 10,7 s en un M5 Max, completando una cancion de 3 min 40 s en 55 s.

La arquitectura parte de un modelo de lenguaje de 2B parametros convertido en looped transformer para la generacion musical, con soporte para 30 idiomas y salida de audio estereo de alta fidelidad. Esta ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (basado en Qwen3.5 2B Base) |
| Parametros totales | no disponible (modelo base de 2B parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30 idiomas: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACE Music V1 Flash se construye modificando el modelo de lenguaje Qwen3.5 2B Base en un looped transformer, una variante arquitectonica en la que el modelo aplica repetidamente un bloque de capas para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El modelo genera audio musical completo (hasta 10 minutos, 48 kHz estereo) condicionado por texto y, opcionalmente, letra, e incluye la capacidad de escribir primero melodia y acordes en notacion ABC para permitir edicion y control de la partitura. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacada es el uso del bucle ("Loop Is All You Need for SOTA Music Generation") para lograr calidad de estado del arte con un modelo compacto y rapido. El modelo admite inferencia en Apple Silicon, NVIDIA, AMD, Vulkan y CPU, con un minimo de 8 GB de VRAM en GPU de portatil y unos 13 GB de disco. La generacion es en streaming, de modo que el audio empieza a reproducirse mientras se escribe la cancion.

## Capacidades

- Generacion de canciones completas a partir de una descripcion textual, con hasta 10 minutos de audio estereo a 48 kHz.
- Generacion de voz cantada en 30 idiomas o de piezas instrumentales.
- Aceptacion de letras opcionales proporcionadas por el usuario.
- Escritura de melodia y acordes en notacion ABC antes de la sintesis de audio, con posibilidad de editar y seguir los cambios del usuario.
- Capacidad de "cover": versionar una cancion proporcionada por el usuario.
- Inferencia en streaming con baja latencia de primer audio.
- Interfaz multiple: aplicacion de escritorio, pagina web, linea de comandos, servicio en segundo plano con API HTTP y skill para agentes.
- 200 ejemplos integrados de uso listos para ejecutar.

## Casos de uso

- Produccion musical asistida: un compositor describe la cancion y obtiene una maqueta cantada de hasta 10 minutos en FLAC, que puede usar como base para arreglos posteriores; la salida en notacion ABC permite editar melodia y acordes.
- Creacion de bandas sonoras para videojuegos o audiovisual: el modelo genera piezas instrumentales o con voz en el idioma requerido, con la ventaja de la baja latencia en local y sin depender de servicios en la nube.
- Prototipado rapido de jingles y publicidad: a partir de una descripcion y una letra breve se obtiene una version cantada en segundos, lo que permite iterar sobre varias propuestas en una sola sesion.
- Localizacion musical multilingue: la cobertura de 30 idiomas permite generar la misma cancion en distintos idiomas para campanas o contenidos regionales.
- Integracion en pipelines automatizados: el servicio con API HTTP y la skill para agentes permiten encadenar la generacion musical dentro de flujos de produccion de contenido o agentes autonomos.
- Uso en equipos con hardware modesto: al funcionar desde 8 GB de VRAM y en CPU, permite a estudios pequenos y creadores individuales generar musica sin infraestructura dedicada.
- Educacion y experimentacion: los 200 ejemplos integrados y la edicion de partituras en ABC facilitan el aprendizaje de composicion y la experimentacion con prompts.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| WildSongBench, indice global | 83,28 | Mejor entre modelos de pesos abiertos; Mureka 9 (83,94) es el unico superior |
| WildSongBench, SongBench (calidad) | 6,582 | Por delante de YuE2 (6,494) |
| WildSongBench, Q3O (adherencia al prompt) | 4,791 | Por delante de YuE2 (4,682) |
| Artificial Analysis, clasificacion de voces | Elo 1158 (ACE Music v1 alojado) | Primer puesto a 3 de diciembre de 2026 |
| Tiempo hasta el primer audio | 4,4 s (RTX 5090); 10,7 s (M5 Max) | no disponible comparativa completa |
| Tiempo de generacion | 55 s para una cancion de 3 min 40 s | no disponible comparativa completa |

## Requisitos de hardware

- VRAM estimada: desde 8 GB de GPU en portatiles; el modelo base es de 2B parametros y el repositorio ocupa 23,3 GB, por lo que la VRAM concreta depende de la configuracion elegida por el instalador.
- GPU recomendadas: RTX 5090 (4,4 s hasta el primer audio) y Apple M5 Max (10,7 s); compatible con NVIDIA, AMD, Apple Silicon, Vulkan y CPU.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM segun la model card.
- Almacenamiento: unos 13 GB de disco para la instalacion.
- Opciones de despliegue: aplicacion de escritorio (macOS, Windows, Linux), linea de comandos `acemusic`, servicio en segundo plano con API HTTP en el puerto 23765, pagina web local y skill para agentes.
- Latencia y throughput: primer audio en 4,4 s en RTX 5090; una cancion de 3 min 40 s se completa en 55 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (SongBench) | Adherencia (Q3O) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACE Music V1 Flash | 2B (base) | no disponible | 6,582 | 4,791 | ace-music-v1-flash-community-license | Pesos abiertos en Hugging Face |
| YuE2 | no disponible | no disponible | 6,494 | 4,682 | no disponible | Pesos abiertos |
| Mureka 9 | no disponible | no disponible | indice global 83,94 | no disponible | propietaria | Servicio alojado |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo; al generarse voz cantada en 30 idiomas, es previsible que existan sesgos culturales y linguisticos en los estilos musicales y en la pronunciacion.
- Riesgo de alucinacion en la letra y en la adherencia al prompt: aunque la puntuacion Q3O es alta (4,791), no es perfecta y las canciones pueden desviarse de la descripcion.
- La licencia es "other" (ace-music-v1-flash-community-license), por lo que las condiciones de uso comercial deben consultarse en el archivo LICENSE del repositorio antes de desplegar en produccion.
- El modelo depende de un programa externo (`acemusic`) para la inferencia; los pesos por si solos no son suficientes sin el codigo del repositorio de GitHub.
- No se dispone de informacion sobre la longitud de contexto, los tipos de cuantizacion ni los datos de entrenamiento, lo que limita la evaluacion de riesgos de contaminacion de datos.
- El uso de voces cantadas sinteticas puede plantear cuestiones de derechos de imagen y de propiedad intelectual si se imitan estilos o artistas concretos.
- Las cifras de rendimiento proceden de la propia model card y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/ACE-Music-V1-Flash
- Repositorio de codigo: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Space de demostracion: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Sitio web: https://acemusic.ai
- Pagina del proyecto: https://acemusic.ai/acemusic-v1-flash/
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- Clasificacion de voces de Artificial Analysis: https://artificialanalysis.ai/music/leaderboard/vocals
- Dataset WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Resultados ASB: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md#ace-song-bench-asb
- Guia de instalacion: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
