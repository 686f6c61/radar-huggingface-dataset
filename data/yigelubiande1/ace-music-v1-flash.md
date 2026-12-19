# Yigelubiande1/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generación de música y canciones a partir de texto desarrollado por ACE Music (Yigelubiande1 en Hugging Face). Se presenta como la edición de ACE Music v1 optimizada para inferencia local, construida sobre Qwen3.5 2B Base modificado en una arquitectura de transformer con bucles (looped transformer). Su objetivo es generar canciones completas de hasta 10 minutos en estéreo a 48 kHz, con voz cantada en 30 idiomas o instrumentales, a partir de una descripción textual y letras opcionales.

El modelo destaca por su velocidad: según la model card, produce el primer audio en 4,4 s en una RTX 5090 y 10,7 s en un M5 Max, y completa una canción de 3 min 40 s en 55 s. Además, puede escribir la partitura (melodía y acordes) en notación ABC antes de generar el audio, permitiendo editar y seguir cambios en la composición. Se distribuye con pesos en safetensors y una aplicación (`acemusic`) que funciona como app de escritorio, página web, línea de comandos, servicio HTTP y skill para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (basado en Qwen3.5 2B Base) |
| Parametros totales | No disponible (el modelo base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 30 idiomas: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 2B Base y lo transforma en un looped transformer, una arquitectura en la que el bloque transformer se aplica repetidamente en bucle para aumentar la profundidad efectiva sin incrementar el número de parámetros. Esta aproximación, según la model card, es la clave del rendimiento del modelo ("Loop Is All You Need for SOTA Music Generation"). El modelo genera audio estéreo a 48 kHz y puede producir canciones de hasta 10 minutos.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el modelo puede escribir melodía y acordes en notación ABC antes de generar el audio, lo que sugiere un entrenamiento conjunto de representación simbólica (partitura) y audio. El repositorio ocupa 26,5 GB, lo que incluye los pesos y posibles artefactos adicionales.

## Capacidades

- Generación de música y canciones completas a partir de texto (text-to-music / song-generation).
- Generación de audio estéreo a 48 kHz con duración de hasta 10 minutos.
- Voz cantada en 30 idiomas o modo instrumental.
- Acepta descripción textual y letras opcionales como entrada.
- Escritura de partitura en notación ABC (melodía y acordes) antes de generar el audio, editable y seguible.
- Capacidad de "cover": puede versionar una canción proporcionada.
- Streaming de audio: el usuario escucha la canción mientras se genera.
- Interfaz múltiple: app de escritorio, web, CLI, servicio HTTP con API y skill para agentes.
- 200 ejemplos integrados para generar canciones.

## Casos de uso

- Producción musical rápida para creadores de contenido: generar canciones originales con letra en cualquiera de los 30 idiomas soportados para vídeos, pódcast o redes sociales, con streaming que permite escuchar el resultado mientras se genera.
- Composición asistida con partitura editable: el modelo escribe melodía y acordes en notación ABC; el músico puede modificar la partitura y regenerar el audio siguiendo los cambios, lo que facilita iterar sobre arreglos.
- Generación de bandas sonoras instrumentales: descripciones textuales sin letra para fondos musicales de vídeo, juegos o presentaciones, con hasta 10 minutos de duración y 48 kHz estéreo.
- Covers y versiones: usar la capacidad de cover para transformar una canción existente en una nueva versión con otro estilo o instrumentación.
- Integración en pipelines de producción mediante HTTP API: el servicio en segundo plano expone una API HTTP que permite automatizar la generación de música desde aplicaciones o flujos CI/CD.
- Asistente para agentes: la skill de agente permite que un sistema autónomo solicite canciones bajo demanda como parte de un flujo mayor (por ejemplo, generar una sintonía para un vídeo producido automáticamente).
- Prototipado musical en local: con 8 GB de VRAM en un portátil es posible generar canciones sin depender de servicios en la nube, útil para pruebas y demos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa |
|---|---|---|
| WildSongBench (índice global) | 83,28 | Mejor entre modelos open-weight; solo Mureka 9 (83,94) supera, con 16 s hasta el primer audio |
| WildSongBench (SongBench, calidad) | 6,582 | Mejor open-weight; YuE2 segundo con 6,494 |
| WildSongBench (Q3O, adherencia al prompt) | 4,791 | Mejor open-weight; YuE2 segundo con 4,682 |
| Artificial Analysis vocal leaderboard | Elo 1158 (ACE Music v1 alojado, 3 dic 2026) | Primer puesto |

Datos de velocidad según la model card: primer audio en 4,4 s en RTX 5090 y 10,7 s en M5 Max; canción de 3 min 40 s completada en 55 s.

## Requisitos de hardware

- VRAM estimada: desde 8 GB de GPU según la guía de instalación; unos 13 GB de disco.
- GPU recomendadas: RTX 5090 (primer audio en 4,4 s), Apple M5 Max (10,7 s).
- Compatibilidad: Apple silicon, NVIDIA, AMD, Vulkan y CPU; funciona en portátiles con GPU de 8 GB.
- Opciones de despliegue: aplicación `acemusic` (escritorio, web, CLI, servicio HTTP con API y skill de agente); instaladores para macOS, Windows y Linux; instalación desde terminal con `install.sh` / `install.ps1`.
- Latencia y throughput: primer audio en 4,4 s (RTX 5090) / 10,7 s (M5 Max); throughput de 3 min 40 s de canción en 55 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento WildSongBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash | Base 2B (looped transformer) | No disponible | Índice 83,28; SongBench 6,582; Q3O 4,791 | ace-music-v1-flash-community-license | Pesos en HF + app local |
| YuE2 | No disponible | No disponible | SongBench 6,494; Q3O 4,682 | No disponible | Open-weight |
| Mureka 9 | No disponible | No disponible | Índice 83,94 (16 s hasta primer audio) | No disponible | No disponible |

Flash lidera entre los modelos open-weight comparados en WildSongBench y en adherencia al prompt; Mureka 9 solo lo supera en índice global pero con mayor latencia inicial.

## Limitaciones y advertencias

- La licencia es "ace-music-v1-flash-community-license" (other): es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial antes de desplegarlo en producción.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en idiomas de bajos recursos dentro de los 30 soportados.
- Riesgo de alucinación y de adherencia imperfecta al prompt en descripciones ambiguas; la propia model card mide la adherencia con Q3O (4,791), lo que indica que no es perfecta.
- No se han publicado detalles sobre la longitud de contexto, tipos de cuantización ni composición del dataset de entrenamiento.
- El modelo está orientado a generación de audio; no debe esperarse capacidad de razonamiento textual general más allá de la necesaria para la partitura en ABC.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Yigelubiande1/ACE-Music-V1-Flash
- Repositorio de código: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Demo en Hugging Face Space: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Página del proyecto: https://acemusic.ai/acemusic-v1-flash/
- Sitio principal: https://acemusic.ai
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- Guía de instalación: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Resultados ASB: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md#ace-song-bench-asb
- WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Leaderboard vocal de Artificial Analysis: https://artificialanalysis.ai/music/leaderboard/vocals
