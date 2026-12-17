# zhaomingyu/qwen-music

## Resumen

`zhaomingyu/qwen-music` no es un modelo de lenguaje, sino un repositorio de codigo que implementa desde cero la seccion 2.4.3 ("Acoustic Data Quality Pipeline") del informe tecnico Qwen-Music, identificado con el arXiv 2607.11699. El paquete, denominado `acoustic_qc`, evalua la calidad acustica de ficheros de audio para decidir si son aptos como datos de entrenamiento, aplicando cinco modulos de reglas definidos en la Tabla 3 del informe y una capa adicional de agregacion.

La implementacion cubre metadatos y encoder (M1), bitrate (M2), sonoridad segun BS.1770 y EBU 3342 (M3), deteccion de falso estereo (M4) y corte de frecuencia (M5), y produce una decision final `pass` / `review` / `reject` junto con una puntuacion escalar de 0 a 100 marcada explicitamente como heuristica (`heuristic-v1`). Es relevante porque permite reproducir y auditar el filtrado de calidad de audio de un pipeline de datos a gran escala sin depender de la implementacion original del informe.

El repositorio no publica pesos, arquitectura de red neuronal ni datos de entrenamiento: es una herramienta de procesamiento de audio basada en reglas. La informacion disponible sobre licencia, idiomas y pipeline es inexistente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: pipeline de reglas de calidad acustica (no es una red neuronal) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible; entrada en formatos de audio (FLAC, MP3, AAC, Opus, PCM) y salida en JSON/decisiones |

## Arquitectura y entrenamiento

El sistema es un pipeline modular escrito en Python con cinco modulos de reglas y una capa de agregacion. `m1_meta.py` inspecciona etiquetas de metadatos mediante un escaneo estrecho del campo `ENCODER` y un barrido amplio con `mutagen`. `m2_bitrate.py` comprueba la monotonicidad de los PTS por stream, la utilizacion del bitrate, la media del top-10 y la variacion VBR. `m3_loudness.py` calcula LUFS-I, true-peak por canal segun BS.1770, LRA segun EBU 3342 y PLR. `m4_fake_stereo.py` mide la proporcion de muestras con `|L-R| < eps` para detectar mono duplicado. `m5_cutoff.py` aplica las ecuaciones (7) y (8) del informe con procesamiento multichannel phase-safe y clasifica el corte como `hard_cutoff`, `suspicious`, `natural` o `undetermined`. La carga de audio se realiza con `ffprobe`, `mutagen` y `soundfile`.

No existe entrenamiento ni ajuste de pesos: los umbrales provienen de la Tabla 3 del informe y se almacenan en `configs/thresholds.yaml`, donde los parametros heuristicos estan marcados como tales. La capa `aggregate.py` fusiona las salidas en `bitrate_quality_tier`, `cutoff_label`, `overall_decision`, `raw_quality_score`, `quality_score`, `module_scores` y `metric_scores`; el informe no define una puntuacion escalar unificada, por lo que esta capa se versiona como `heuristic-v1`. El repositorio incluye generadores de senales sinteticas en `tests/synth/` y pruebas unitarias en `tests/test_pipeline.py`.

## Capacidades

- Analisis de metadatos y deteccion de trazas de transcodificacion o conversion en etiquetas `encoder` y en el barrido completo de `mutagen`.
- Evaluacion de bitrate: monotonicidad de PTS por stream, utilizacion, media del top-10 y variacion VBR, con asignacion de un `bitrate_quality_tier`.
- Medicion de sonoridad conforme a BS.1770 (LUFS-I, true-peak por canal), EBU 3342 (LRA) y PLR.
- Deteccion de falso estereo mediante la proporcion de muestras con diferencia intercanal nula.
- Deteccion de corte de frecuencia con clasificacion en cuatro etiquetas y calculo de `cutoff_ratio`, `drop_db` y `valid_segments`.
- Decision de admision de datos de entrenamiento (`pass` / `review` / `reject`) con reglas codec-aware: los identificadores de encoder en codecs con perdida son informativos, mientras que en codecs sin perdida o desconocidos generan `review`.
- Puntuacion escalar heuristica de 0 a 100 con desglose por modulo y por metrica.
- Re-puntuacion de resultados existentes sin volver a decodificar audio mediante `python -m runner.score_results`.
- Interfaz de linea de comandos: `python -m acoustic_qc path/to/song.flac`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Curacion de corpus de audio para entrenamiento de modelos musicales: el pipeline aplica los cinco modulos de la Tabla 3 y emite `pass` / `review` / `reject`, de modo que solo los ficheros admisibles entran en el conjunto de entrenamiento.
- Deteccion de falso estereo en catalogos musicales: la regla M4 marca como `reject` cualquier fichero con `lr_diff_zero_ratio >= 0.99`, lo que evita entrenar renderizadores estereo con pistas que en realidad son mono duplicado.
- Control de calidad en plataformas de distribucion musical: M3 calcula LUFS-I, true-peak, LRA y PLR para detectar ficheros demasiado silenciosos, con clipping o con problemas dinamicos antes de su publicacion.
- Auditoria de transcodificaciones en archivos historicos: M1 distingue identificadores de encoder informativos (LAME, Lavf, Lavc, FFmpeg sobre codecs con perdida) de trazas explicitas de `transcode`/`convert`, que siempre generan `review`.
- Analisis de bitrate en ficheros VBR: M2 evalua monotonicidad de PTS, utilizacion y variacion VBR, con el top-10 tratado como senal informativa porque solo el 1,6 % de los AAC y el 7,6 % de los MP3 VBR del corpus de calibracion alcanzan el umbral de 1,2 con la interpretacion actual de 1 s.
- Validacion de ficheros sin perdida (FLAC/PCM): M5 marca `suspicious` como `review` en codecs sin perdida, donde un corte de frecuencia no es comportamiento esperado del codec.
- Integracion en pipelines de datos a escala: la CLI y el script `runner.score_results` permiten procesar lotes de resultados ya calculados y regenerar puntuaciones sin decodificar audio de nuevo.
- Reproduccion de resultados del informe Qwen-Music: el repositorio implementa las ecuaciones (7) y (8) y los umbrales de la Tabla 3, lo que facilita comparar implementaciones propias con las cifras publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el pipeline es CPU-bound y se apoya en `ffprobe`, `mutagen` y `soundfile`.
- Dependencias: Python con `requirements.txt` y `ffmpeg` / `ffprobe` disponibles en el `PATH`.
- VRAM estimada: no aplica (0 GB).
- GPU recomendadas: no aplica.
- Cabe en cualquier maquina con CPU; el coste depende del numero de ficheros y de la duracion del audio decodificado.
- Opciones de despliegue: ejecucion local via `python -m acoustic_qc` o `python -m runner.score_results`; no se documentan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp) porque no hay modelo de pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| `zhaomingyu/qwen-music` | Pipeline de reglas | Implementacion de la seccion 2.4.3 del informe Qwen-Music (M1-M5 + agregador heuristico) | No disponible | Hugging Face, 0 descargas, 0 likes |
| Implementacion de referencia del informe Qwen-Music | No disponible | No disponible | No disponible | No disponible |
| Herramientas genericas de analisis de audio (p. ej. `ffmpeg` + `ebur128`) | Utilidades de linea de comandos | Medicion de loudness y metadatos sin logica de admision | Variable | Ampliamente disponibles |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas equivalentes.

## Limitaciones y advertencias

- La capa de agregacion (`overall_decision`, `raw_quality_score`, `quality_score`, `module_scores`, `metric_scores`) no forma parte de la Tabla 3 del informe y sus reglas son heuristicas; no debe interpretarse como una metrica definida por el paper.
- El informe no define una puntuacion escalar unificada; la puntuacion 0-100 es una construccion propia versionada como `heuristic-v1`.
- El modelo de recompensa MOS con calidad graduada de la seccion 3.1 queda fuera del alcance de la implementacion.
- La construccion de segmentos complejos y ventanas para el top-10 de bitrate no esta definida en el informe; la interpretacion actual de 1 s falla en la mayoria de ficheros VBR ordinarios, por lo que la senal se trata como informativa.
- La senal `vbr_variation < 0.15` se trata como informativa por la misma razon de calibracion del corpus.
- Un true-peak bajo (`< -1 dBTP`) se considera informativo porque puede reflejar margen de masterizacion conservador; solo el limite superior (`> +2 dBTP`) actua como disparador de `review`.
- Los identificadores de encoder en codecs con perdida son informativos y no prueban por si mismos una transcodificacion de segunda generacion perjudicial.
- Un `suspicious` de M5 en codecs con perdida es informativo porque el comportamiento de paso bajo es normal en esos codecs.
- La licencia no esta declarada en la model card, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, sin senales de adopcion ni mantenimiento comunitario.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhaomingyu/qwen-music
- Informe tecnico Qwen-Music (arXiv 2607.11699): https://arxiv.org/abs/2607.11699
