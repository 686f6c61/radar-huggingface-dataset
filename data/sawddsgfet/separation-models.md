# SAWDDSGFET/separation-models

## Resumen

`SAWDDSGFET/separation-models` no es un modelo de IA generativa ni un modelo de lenguaje, sino un repositorio de preservación (backup) de pesos de modelos de separación de fuentes musicales (music source separation). Lo publica el usuario SAWDDSGFET y su función es mantener operativo el cuaderno de inferencia de Colab del proyecto jarredou, cuyos enlaces originales de descarga han desaparecido. El repositorio agrupa copias byte a byte de checkpoints entrenados por terceros (anvuew, unwa, viperx, aufr33, jarredou, kwatcharasupat, entre otros), sin reentrenamiento ni modificación alguna.

El contenido son modelos de arquitectura Roformer (BS-Roformer, MelBand-Roformer, MDX23C, BandIt v2) orientados a tareas de separación de pistas: voces, instrumental, karaoke, batería, bajo y stems múltiples. Cada checkpoint va acompañado de su fichero YAML de configuración, que define la arquitectura y los hiperparámetros necesarios para cargarlo. El tamaño total del repositorio es de 7,9 GB y las licencias individuales de cada modelo son heterogéneas (el campo global figura como `other`).

Es relevante ahora porque muchos de estos pesos solo sobrevivían en re-subidas de terceros tras la desaparición de las cuentas originales. El repositorio actúa como espejo de conservación para que herramientas gratuitas de separación de audio sigan funcionando, con una política explícita de descarga desde la fuente original del autor cuando aún existe y uso del respaldo solo cuando esa fuente ya no está disponible. No hay parámetros de lenguaje, contexto ni cuantización en el sentido habitual de un LLM: los datos técnicos relevantes son arquitectura de red, tamaño del checkpoint y rendimiento SDR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Roformer (BS-Roformer, MelBand-Roformer), MDX23C, BandIt v2 (redes de separación de audio, no transformer de lenguaje) |
| Parametros totales | no disponible (no se publica recuento de parámetros; se indica tamaño de checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de audio; la ventana depende del segmento de audio configurado en el YAML) |
| Tipos de cuantizacion | no disponible (checkpoints `.ckpt` en precisión de entrenamiento; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (procesan audio musical, independiente del idioma) |
| Licencia | other (licencias individuales de cada autor; ver model card) |
| Formato de pesos | `.ckpt` (PyTorch) + `.yaml` de configuración; un fichero `.py` (`bs_roformer.py`) |

Tamaños de checkpoint por modelo (según la model card): VOCALS-BS-Roformer voc_mag v2 ~195 MiB; Resurrection 2 quality test ~227 MiB; BS-Roformer LargeV1 ~706 MiB; BS-Roformer_1297 ~610 MiB; BS-Roformer_1296 ~610 MiB; Male Female Beta 7 ~503 MiB; Karaoke MelBand-Roformer ~871 MiB; OTHER-BS-Roformer_1053 ~375 MiB; 6STEMS-BS-Roformer-SW ~667 MiB; CINEMATIC-BandIt_v2 multi ~142 MiB; DrumSep MDX23C 5-stem ~417 MiB; DrumSep MDX23C 6-stem ~417 MiB.

## Arquitectura y entrenamiento

Los modelos alojados son redes de separación de fuentes musicales. La familia dominante es Roformer (BS-Roformer y MelBand-Roformer), una arquitectura basada en atención con representación espectral por bandas, adecuada para separar componentes de una mezcla musical. También se incluyen MDX23C (empleada en los modelos DrumSep de jarredou y aufr33) y BandIt v2 (modelo cinematográfico multi-stem de kwatcharasupat). Cada checkpoint se acompaña de un YAML que describe la configuración de la red y los parámetros de inferencia requeridos por el cargador.

No se ha reentrenado ni modificado ningún peso: el repositorio es una copia de preservación. Por tanto, no hay información sobre número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que no aplica a este tipo de modelos. Los nombres de fichero incluyen indicadores de rendimiento (por ejemplo, `sdr_12.9755`, `sdr_10.8059`, `sdr_7.2889`), que reflejan el SDR (signal-to-distortion ratio) reportado por los autores originales en sus entrenamientos. La innovación técnica relevante no está en el repositorio sino en las arquitecturas subyacentes: atención por bandas y representaciones MelBand para mejorar la separación de voces e instrumental.

## Capacidades

- Separación de voces e instrumental (modelos VOCALS, categoría BS-Roformer y MelBand-Roformer).
- Separación de karaoke (modelo KARAOKE-MelBand-Roformer de aufr33 y viperx).
- Separación por género vocal masculino/femenino (Male Female Beta 7 de aufr33).
- Separación de batería en múltiples stems (DrumSep MDX23C de 5 y 6 stems, de jarredou y aufr33).
- Separación multi-stem de 6 pistas (6STEMS-BS-Roformer-SW).
- Separación cinematográfica multi-stem (CINEMATIC-BandIt_v2 multi de kwatcharasupat).
- Separación de instrumental (INST-BS-Roformer Inst-FNO de unwa).
- Carga mediante ficheros YAML de configuración junto al checkpoint.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente procesamiento de audio.

## Casos de uso

- Producción musical y remezclas: extraer la pista vocal o instrumental de una mezcla para reutilizarla en un remix, usando los modelos VOCALS-BS-Roformer con SDR reportado en torno a 12,9.
- Karaoke automático: generar versiones sin voz de canciones con el modelo KARAOKE-MelBand-Roformer (871 MiB), pensado específicamente para eliminar la voz principal.
- Separación de batería para edición y sampling: aislar bombo, caja, hi-hats y otros componentes con DrumSep MDX23C de 5 o 6 stems y reutilizarlos en producción.
- Limpieza de audio para podcast o vídeo: separar voz de música de fondo con los modelos VOCALS y procesar después la pista vocal por separado.
- Investigación en separación de fuentes: reproducir experimentos con los checkpoints y sus YAML asociados, comparando SDR entre variantes (por ejemplo, BS-Roformer_1297 frente a _1296).
- Restauración de material audiovisual: usar CINEMATIC-BandIt_v2 multi para separar diálogo, música y efectos en bandas sonoras.
- Clasificación por género vocal: emplear Male Female Beta 7 para dividir voces masculinas y femeninas en tareas de análisis musical.
- Docencia y demostraciones: ejecutar el cuaderno de Colab de jarredou con estos pesos como respaldo cuando los enlaces originales no estén disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos indicadores de rendimiento son los valores de SDR incluidos en los nombres de fichero de los autores originales (por ejemplo, `sdr_12.9755`, `sdr_12.9628`, `sdr_10.8059`, `sdr_10.5309`, `sdr_10.1956`, `sdr_7.2889`), que corresponden a las métricas reportadas por dichos autores y no a una evaluación independiente realizada por el mantenedor del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamaño de checkpoint, los modelos pequeños (BandIt v2, 142 MiB; voc_mag v2, 195 MiB) son ligeros, mientras que los grandes (Karaoke MelBand-Roformer, 871 MiB; BS-Roformer LargeV1, 706 MiB) requieren más memoria, especialmente al procesar segmentos de audio largos.
- GPU recomendadas: no disponible en la model card; por el tamaño de los pesos, caben en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3060/4070 en adelante), si bien no se documentan requisitos mínimos.
- Cabe en GPU de consumo: probable para la mayoría de checkpoints individuales por su tamaño (entre 142 MiB y 871 MiB), aunque el consumo real depende del segmento de audio y del framework de inferencia.
- Opciones de despliegue: el ecosistema asociado es el cuaderno de Colab de jarredou y herramientas de separación de audio (audio-separator, MSST-WebUI, Music-Source-Separation-Training de ZFTurbo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SAWDDSGFET/separation-models (este repo) | Colección de checkpoints de separación | 7,9 GB total; 142-871 MiB por modelo | no aplica | SDR reportado por autores (hasta ~12,98 en nombres de fichero) | other (heterogénea por autor) | Hugging Face, respaldo de enlaces caídos |
| Demucs (Meta) | Separación de fuentes | no disponible en la información | no aplica | no disponible | MIT (según proyecto original) | Repositorio oficial de Meta |
| Spleeter (Deezer) | Separación de fuentes | no disponible en la información | no aplica | no disponible | MIT (según proyecto original) | Repositorio oficial de Deezer |
| UVR (Ultimate Vocal Remover) | Suite de separación con múltiples modelos | no disponible en la información | no aplica | no disponible | varía según modelo | Proyecto comunitario |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- El repositorio no es autoría del mantenedor: todos los derechos pertenecen a los autores originales (anvuew, unwa, viperx, aufr33, jarredou, kwatcharasupat, entre otros).
- Licencia global `other`: cada checkpoint puede tener condiciones distintas; es imprescindible revisar la licencia del autor original antes de cualquier uso comercial.
- Riesgo de artefactos y alucinaciones de audio: como todo modelo de separación, puede introducir artefactos, sangrado entre pistas o pérdida de información en pasajes complejos.
- Rendimiento dependiente del material: los SDR reportados por los autores no garantizan el mismo resultado en grabaciones distintas a las de su conjunto de evaluación.
- Sin información sobre sesgos: no se documentan sesgos demográficos ni musicales, pero al ser modelos entrenados con datasets no especificados, pueden rendir peor en géneros o idiomas poco representados.
- Integridad: se ofrecen hashes sha256 parciales en la model card; conviene verificarlos antes de usar los pesos.
- Algunos ficheros figuran como "unknown" o "shared weights" (6STEMS-BS-Roformer-SW), lo que dificulta la atribución y el cumplimiento de licencias.
- No apto para tareas de lenguaje, razonamiento ni generación de texto: es exclusivamente un conjunto de modelos de separación de audio.
- El mantenedor ofrece retirar o renombrar modelos a petición de sus autores mediante issue o discusión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SAWDDSGFET/separation-models
- Cuaderno de inferencia de Colab (jarredou): https://github.com/dsh04daaf/Colab-Inference-from-jarredou
- Music-Source-Separation-Training (ZFTurbo): https://github.com/ZFTurbo/Music-Source-Separation-Training
- Repositorio de modelos de TRvlvr: https://github.com/TRvlvr/model_repo
- Datos de aplicación de TRvlvr: https://github.com/TRvlvr/application_data
- Colab para modelos MDX/UVR: https://github.com/deton24/Colab-for-new-MDX_UVR_models
- Origen de voc_mag v2 y Resurrection 2: https://huggingface.co/noblebarkrr/mvsepless_resources
- Origen de BS-Roformer LargeV1: https://huggingface.co/Sucial/MSST-WebUI
- Origen de pymss: https://huggingface.co/baicai1145/pymss
- Origen de Male Female Beta 7: https://huggingface.co/RareSirMix/AIModelRehosting
- Configuración chorus male/female: https://huggingface.co/Sucial/Chorus_Male_Female_BS_Roformer
- Origen de Inst-FNO: https://huggingface.co/listra92/MyModels
- Origen de Karaoke MelBand-Roformer: https://huggingface.co/Eddycrack864/audio-separator-models
- Origen de 6STEMS-BS-Roformer-SW: https://huggingface.co/enerjazzer/BS-ROFO-SW-Fixed
- Origen de CINEMATIC-BandIt_v2: https://huggingface.co/Politrees/UVR_resources
- Origen de DrumSep: https://huggingface.co/xavriley/source_separation_mirror
