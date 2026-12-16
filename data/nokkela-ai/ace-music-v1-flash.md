# nokkela-ai/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generacion de musica y canciones a partir de texto desarrollado por ACE Music (con un fork independiente publicado por Nokkela.AI bajo el identificador `nokkela-ai/ACE-Music-V1-Flash`). El modelo genera canciones completas de hasta 10 minutos en estereo a 48 kHz, con voz cantada o instrumentales, a partir de una descripcion textual y letras opcionales, y es capaz de producir audio en streaming mientras se genera.

Tecnicamente se construye sobre Qwen3.5 2B Base, modificado en una arquitectura de transformer con bucles (looped transformer), lo que permite iterar sobre el mismo bloque de capas para aumentar la profundidad efectiva sin incrementar el numero de parametros. El modelo se distribuye con pesos en safetensors (repositorio de 26,5 GB) y una licencia propia denominada ace-music-v1-flash-community-license.

Su relevancia actual radica en que combina inferencia local rapida (primer audio en 4,4 s sobre una RTX 5090 y 10,7 s sobre un M5 Max) con resultados lideres entre modelos de pesos abiertos en los benchmarks WildSongBench y ACE Song Bench, ademas de soporte para edicion de partituras en notacion ABC y cobertura de 30 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer derivado de Qwen3.5 2B Base |
| Parametros totales | No disponible (modelo base de 2B; el total del sistema de generacion de audio no se detalla) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 30 idiomas: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (etiqueta `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACE Music V1 Flash parte de Qwen3.5 2B Base y lo transforma en un looped transformer, una variante en la que un mismo bloque de capas se aplica repetidamente, lo que incrementa la profundidad efectiva del modelo manteniendo el coste de parametros. El modelo se presenta como una variante "Flash" de ACE Music v1 optimizada especificamente para inferencia local, con el objetivo de reducir el tiempo hasta el primer audio y el tiempo total de generacion manteniendo la calidad de las versiones de mayor tamano.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas de alineacion como RLHF o DPO. El modelo es capaz de generar partituras en notacion ABC (melodia y acordes) antes de sintetizar el audio, lo que permite al usuario editar la partitura y que el modelo siga esos cambios, asi como realizar covers de canciones proporcionadas.

## Capacidades

- Generacion de canciones completas de hasta 10 minutos en estereo a 48 kHz a partir de texto.
- Generacion de voz cantada o instrumentales, con letras opcionales.
- Streaming de audio: el modelo comienza a emitir audio antes de terminar la generacion completa.
- Edicion de partituras en notacion ABC: escritura previa de melodia y acordes y seguimiento de cambios del usuario.
- Capacidad de cover: adaptacion de una cancion proporcionada por el usuario.
- Soporte multilingue en 30 idiomas.
- Interfaz mediante aplicacion de escritorio, pagina web, linea de comandos, servicio en segundo plano con API HTTP y skill para agentes.
- Integracion con biblioteca `ace-music` y pipeline `text-to-audio`.

## Casos de uso

- Composicion rapida de canciones para creadores de contenido: el modelo genera una cancion completa de hasta 10 minutos desde una descripcion y letras, lo que permite producir bandas sonoras para videos sin depender de servicios en la nube.
- Prototipado musical con edicion de partitura: al escribir melodia y acordes en notacion ABC, el usuario puede modificar la partitura y regenerar el audio, lo que resulta util para compositores que quieren iterar sobre arreglos.
- Generacion de covers: el modelo puede adaptar una cancion existente proporcionada por el usuario, util en proyectos de versiones y experimentacion sonora.
- Produccion local con GPU de consumo: con requisitos de 8 GB de VRAM y 13 GB de disco, es viable ejecutar el modelo en portatiles con GPU dedicada, lo que permite flujos de trabajo offline y privados.
- Integracion en pipelines automatizados mediante API HTTP: el servicio en segundo plano expone un endpoint HTTP que puede consumirse desde scripts de generacion masiva de audio para catalogos o demos.
- Uso como skill de agente: la distribucion incluye una skill para agentes, lo que permite que un agente de IA genere musica bajo demanda en flujos conversacionales.
- Generacion multilingue para mercados internacionales: con 30 idiomas soportados, el modelo puede producir canciones cantadas en distintos idiomas para campanas o contenido localizado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| WildSongBench (indice global) | 83,28 | Mayor indice entre modelos de pesos abiertos comparados |
| WildSongBench (SongBench media) | 6,582 | El mas alto de diez modelos de pesos abiertos; YuE2 segundo con 6,494 |
| WildSongBench (Q3O prompt adherence) | 4,791 | El mas alto de diez modelos; YuE2 segundo con 4,682 |
| Artificial Analysis (vocal leaderboard) | Elo 1158 | ACE Music v1 hospedado, primero el 3 de diciembre de 2026 |

Datos de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Tiempo hasta primer audio (RTX 5090) | 4,4 s |
| Tiempo hasta primer audio (M5 Max) | 10,7 s |
| Tiempo total para cancion de 3 min 40 s | 55 s |

## Requisitos de hardware

- VRAM estimada: desde 8 GB de GPU para la configuracion minima.
- Disco: aproximadamente 13 GB.
- GPU recomendadas: NVIDIA (RTX 5090 como referencia de rendimiento), AMD, Apple silicon (M5 Max como referencia), Vulkan y CPU.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM.
- Opciones de despliegue: aplicacion de escritorio (macOS, Windows, Linux), linea de comandos `acemusic`, servicio en segundo plano con API HTTP en `http://127.0.0.1:23765`, pagina web local, skill para agentes. Instalacion mediante script `install.sh` (macOS/Linux) o `install.ps1` (Windows).
- Latencia y throughput: primer audio en 4,4 s en RTX 5090 y 10,7 s en M5 Max; cancion de 3 min 40 s completada en 55 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WildSongBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash | Base Qwen3.5 2B (looped transformer) | No disponible | Indice 83,28; SongBench 6,582; Q3O 4,791 | ace-music-v1-flash-community-license | Pesos abiertos en Hugging Face y ModelScope |
| YuE2 | No disponible | No disponible | SongBench 6,494; Q3O 4,682 | No disponible | No disponible |
| Mureka 9 | No disponible | No disponible | No disponible (mas lento y con menor puntuacion segun la model card) | No disponible | No disponible |

La model card indica que Flash es el sistema mas rapido y con mayor indice global entre once sistemas comparados en WildSongBench, y que todos los sistemas excepto Mureka 9 son mas lentos y obtienen menor puntuacion.

## Limitaciones y advertencias

- No se dispone de informacion detallada sobre sesgos del modelo ni sobre su comportamiento en dominios especificos.
- Riesgo de alucinacion en la generacion musical: no se documenta en la informacion disponible.
- La longitud de contexto no esta especificada, lo que limita la planificacion de prompts muy largos o letras extensas.
- La licencia es `ace-music-v1-flash-community-license` con etiqueta `license: other`, por lo que las condiciones de uso comercial deben consultarse en el archivo LICENSE del repositorio antes de desplegar en produccion.
- El modelo es un fork independiente de Nokkela.AI sobre ACE-Music/ACE-Music-V1-Flash; conviene verificar que la version forkeada mantiene paridad con el modelo original.
- El repositorio tiene un numero muy bajo de descargas y likes en el momento de la consulta, lo que puede indicar una adopcion limitada de este fork concreto.
- La generacion de audio de hasta 10 minutos requiere recursos de disco y memoria considerables; en configuraciones minimas de 8 GB de VRAM el rendimiento puede degradarse.
- El modelo esta orientado a generacion musical; no debe asumirse capacidad de generacion de texto general ni de codigo pese a estar basado en un modelo de lenguaje.

## Enlaces

- Hugging Face (fork de Nokkela.AI): https://huggingface.co/nokkela-ai/ACE-Music-V1-Flash
- Hugging Face (modelo original): https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio de codigo: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Space de demostracion: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Sitio web: https://acemusic.ai
- Pagina del proyecto: https://acemusic.ai/acemusic-v1-flash/
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- Resultados de benchmarks: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md#ace-song-bench-asb
- Guia de instalacion: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Releases: https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest
- Dataset WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Leaderboard de voces de Artificial Analysis: https://artificialanalysis.ai/music/leaderboard/vocals
- Modelo base Qwen3.5 2B: https://huggingface.co/Qwen/Qwen3.5-2B-Base
