# supermanai6666/ACE-Music-V1-Flash

## Resumen

ACE Music V1 Flash es un modelo de generación de música a partir de texto (text-to-audio) desarrollado por supermanai6666, entrenado específicamente para inferencia local. Se construye sobre Qwen/Qwen3.5-2B-Base, modificado como un transformer con bucle (looped transformer), y es capaz de generar canciones completas de hasta 10 minutos en 48 kHz estéreo, con voz cantada en 30 idiomas o instrumentales, a partir de una descripción y letras opcionales.

El modelo destaca por su velocidad: la primera señal de audio aparece a los 4,4 s en una RTX 5090 y 10,7 s en un M5 Max, y una canción de 3 min 40 s se completa en 55 s. Además, puede escribir primero la melodía y los acordes en notación ABC, permitir su edición y hacer versiones (covers).

Su relevancia actual radica en que combina calidad y control en pesos abiertos (repo de 26,5 GB), superando en las evaluaciones publicadas por el autor a YuE2 en SongBench (6,582 frente a 6,494) y en adherencia al prompt Q3O (4,791 frente a 4,682) sobre WildSongBench, con despliegue desde 8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (basado en Qwen/Qwen3.5-2B-Base) |
| Parametros totales | 2B (modelo base Qwen3.5-2B-Base); el repo completo ocupa 26,5 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la app selecciona automáticamente la configuración según la GPU) |
| Idiomas soportados | 30: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACE Music V1 Flash parte de Qwen/Qwen3.5-2B-Base, un transformer de 2B parámetros, que se ha modificado para funcionar como un looped transformer (reutilización iterativa de capas, según el lema "Loop Is All You Need for SOTA Music Generation"). El modelo genera audio de 48 kHz estéreo, con capacidad de producir una canción completa de hasta 10 minutos, tanto cantada como instrumental, y puede generar primero la partitura en notación ABC (melodía y acordes) para permitir control y edición.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La información publicada indica que el modelo se evalúa en WildSongBench (benchmark del paper de YuE2) y en ACE Song Bench (ASB), y que la edición v1 completa se sitúa primera en el ranking vocal de Artificial Analysis (Elo 1158, según la captura del 3 de diciembre de 2026).

## Capacidades

- Generación text-to-music: canciones completas de hasta 10 minutos, estéreo 48 kHz, cantadas o instrumentales, a partir de una descripción y letras opcionales.
- Voz cantada en 30 idiomas, incluyendo castellano.
- Generación y edición de partitura en notación ABC: el modelo escribe melodía y acordes antes del audio y puede seguir modificaciones del usuario.
- Covers: puede versionar una canción proporcionada por el usuario.
- Streaming: el audio se reproduce mientras se genera ("streams whole songs on your own machine faster than they play").
- Control mediante prompts de descripción (evaluado con Q3O en WildSongBench).
- Despliegue como aplicación de escritorio, página web, línea de comandos, servicio en segundo plano con API HTTP y agent skill, a través del programa `acemusic`.
- 200 ejemplos integrados para pruebas rápidas.
- No se menciona soporte de tool calling, agentes de razonamiento general ni visión.

## Casos de uso

- Producción musical rápida en local: generar una canción de 3 min 40 s en 55 s en una RTX 5090 permite iterar sobre ideas musicales sin recurrir a servicios en la nube, con la privacidad de que todo el audio se genera en la máquina del usuario.
- Composición asistida por partitura: escribir primero melodía y acordes en notación ABC y editar esos cambios antes de renderizar el audio permite a compositores corregir la armonía sin regenerar la canción desde cero.
- Covers y versiones: el modelo puede versionar una canción dada, adecuado para majores de contenido que necesitan reinterpretaciones instrumentales o vocales con control de estilo.
- Bandas sonoras y música instrumental: la generación instrumental en estéreo 48 kHz sirve para vídeo, juegos o fondos de contenido, con la opción de limitar la duración a la necesaria.
- Generación multilingüe: con 30 idiomas, entre ellos castellano, es adecuado para demos musicales o anuncios cantados en mercados locales sin un vocalista.
- Integración en servicios y pipelines: el modo de servicio en segundo plano con API HTTP permite automatizar la generación de cortes musicales en aplicaciones o flujos de producción.
- Prototipado sin instalación: la demo en Hugging Face Space o acemusic.ai permite evaluar la calidad antes de descargar los 26,5 GB de pesos y el programa local.

## Benchmarks y rendimiento

Datos publicados por el autor (WildSongBench, benchmark del paper de YuE2, e índice comparativo):

| Metrica | ACE Music V1 Flash | Referencia mencionada |
|---|---|---|
| Indice global WildSongBench | 83,28 (open-weight) | Mureka 9: 83,94, no open-weight |
| SongBench (calidad) | 6,582 | YuE2: 6,494 |
| Q3O (adherencia al prompt) | 4,791 | YuE2: 4,682 |
| Tiempo hasta primer audio | 4,4 s (RTX 5090), 10,7 s (M5 Max) | Mureka 9: 16 s |
| Tiempo de canción de 3 min 40 s | 55 s | no disponible |
| Ranking vocal Artificial Analysis | Elo 1158, primero | Snap de 3 de diciembre de 2026 |

No hay datos de MMLU, HumanEval ni GSM8K, ya que no es un modelo de texto general. No se ha publicado la comparativa completa frente a todos los sistemas en los fragmentos disponibles.

## Requisitos de hardware

- Memoria de GPU: desde 8 GB de VRAM según la guía de instalación (GPU de portátil), con una configuración elegida automáticamente por la aplicación.
- Almacenamiento: aproximadamente 13 GB de disco para la instalación completa.
- GPU recomendadas: RTX 5090 (primera señal de audio en 4,4 s); Apple M5 Max (10,7 s); la guía indica además soporte para NVIDIA, AMD, Vulkan, Apple Silicon y CPU.
- Cabe en GPU de consumo: sí, desde un portátil con 8 GB de VRAM.
- Opciones de despliegue: instaladores de escritorio para macOS, Windows y Linux; instalación por terminal (`install.sh` / `install.ps1`); CLI `acemusic`; servicio HTTP en http://127.0.0.1:23765; agente skill. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 4,4 s hasta el primer audio y 55 s para 3 min 40 s en una RTX 5090; 10,7 s hasta el primer audio en un M5 Max. La generación en streaming es más rápida que la reproducción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad WildSongBench (SongBench) | Adherencia Q3O | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACE Music V1 Flash | 2B (base Qwen3.5-2B-Base) | no disponible | 6,582 | 4,791 | ace-music-v1-flash-community-license | Pesos abiertos en HF, app local, demo web |
| YuE2 | no disponible | no disponible | 6,494 | 4,682 | no disponible | Referencia del benchmark WildSongBench |
| Mureka 9 | no disponible | no disponible | Índice global 83,94 (ligeramente mayor) | no disponible | no disponible (no open-weight) | Servicio; 16 s hasta el primer audio |

No se dispone de datos de parámetros ni de licencias de los comparadores en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other" (ace-music-v1-flash-community-license): hay que revisar el archivo LICENSE antes de usar el modelo en productos comerciales.
- El modelo base es Qwen3.5-2B-Base; no se detalla cómo se compone el repo de 26,5 GB ni qué componentes adicionales incluye (vocoder, códecs, etc.).
- No se informa de longitud de contexto, tokens de entrenamiento ni composición del dataset en la model card.
- Al ser un modelo generativo de audio, existe riesgo de que las letras o la voz no coincidan exactamente con el prompt; la adherencia se mide en Q3O, pero no hay datos de alucinación o artefactos.
- Los benchmarks provienen del propio autor o de capturas citadas en la card; no se han verificado de forma independiente en el material disponible.
- No se especifican sesgos conocidos ni restricciones de idioma más allá de la lista de 30 idiomas soportados.
- La instalación requiere descargar 13 GB aproximadamente y soporte de hardware o CPU; no se documenta el rendimiento en CPU ni en GPU muy antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/supermanai6666/ACE-Music-V1-Flash
- Repositorio de código: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Demo en Hugging Face Space: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Web oficial: https://acemusic.ai
- Página del proyecto: https://acemusic.ai/acemusic-v1-flash/
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- Benchmark WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Resultados de ACE Song Bench: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/RESULTS.md#ace-song-bench-asb
- Guía de instalación: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Lista vocal de Artificial Analysis: https://artificialanalysis.ai/music/leaderboard/vocals
