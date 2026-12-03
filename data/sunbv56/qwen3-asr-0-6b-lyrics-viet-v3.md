# sunbv56/Qwen3-ASR-0.6B-Lyrics-Viet-v3

## Resumen

Qwen3-ASR-0.6B-Lyrics-Viet-v3 es un ajuste fino del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B, desarrollado por el usuario sunbv56, especializado en la transcripcion de letras de canciones en vietnamita con voz cantada y musica de fondo. El modelo parte de la arquitectura Qwen3-ASR de Alibaba (familia Qwen) y se ha adaptado mediante LoRA para un dominio muy concreto: audio musical en vietnamita, incluyendo canciones infantiles, rap y lanzamientos recientes.

Se trata de la version ligera (0.6B) de una familia que tambien incluye una variante de 1.7B, y sucede a la version v1 del mismo autor. La v3 amplia el conjunto de entrenamiento a 102.992 fragmentos (9.741 canciones, 470,9 horas) y corrige la configuracion de prompt y padding respecto a la version anterior, ademas de ensenar al modelo a emitir la etiqueta de idioma "Vietnamese" de forma explicita.

Su relevancia radica en que aborda una tarea notoriamente dificil (ASR sobre canto con acompanamiento musical) con un modelo pequeno que puede ejecutarse en hardware modesto, ofreciendo un equilibrio entre precision y coste computacional frente a la variante de 1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento de voz), ajuste fino con LoRA fusionado |
| Parametros totales | 782.426.112 (segun safetensors); etiquetado comercial como 0.6B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; los clips de audio de hasta unos 20 segundos coinciden con los datos de entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en bf16/safetensors en el repo) |
| Idiomas soportados | vietnamita (entrenamiento); conserva capacidad residual en ingles (evaluado en LibriSpeech) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 1,6 GB |
| Modelo base | Qwen/Qwen3-ASR-0.6B |
| Datasets de entrenamiento | sunbv56/song_dataset_training_20s_cleaned, sunbv56/song_dataset_v2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-ASR del modelo base Qwen/Qwen3-ASR-0.6B, un sistema de reconocimiento automatico del habla de la familia Qwen3. Sobre esa base se aplico un ajuste fino con LoRA de rango 32 y alpha 64 sobre las proyecciones de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, fc1, fc2), que posteriormente se fusiono en los pesos base. El entrenamiento se realizo durante 2 epocas (12.874 pasos, tamano de lote 16, tasa de aprendizaje 1e-4, precision bf16).

El conjunto de datos de la v3 es el mismo que el de la variante de 1.7B: el dataset v2 limpiado mas canciones vietnamitas recien rastreadas y filtradas de Zing MP3, con enfasis en canciones infantiles, rap y lanzamientos recientes, sumando 102.992 fragmentos de 9.741 canciones (470,9 horas). La innovacion principal respecto a la v1 es la correccion de la configuracion de prompt y padding y la ensenanza de la etiqueta de idioma explicita "Vietnamese", de modo que el modo automatico (`language=None`) coincide con el forzado (`language="Vietnamese"`) en audio vietnamita.

## Capacidades

- Transcripcion de voz cantada en vietnamita con musica de fondo, incluyendo generos como canciones infantiles, rap y temas recientes.
- Emision de etiqueta de idioma explicita ("language Vietnamese") aprendida durante el ajuste fino.
- Funcionamiento en modo automatico de deteccion de idioma (`language=None`) y en modo forzado (`language="Vietnamese"`), con resultados equivalentes en audio vietnamita.
- Decodificacion con busqueda en haz configurable (1-beam y 4-beam evaluados; 4-beam mejora el WER).
- Capacidad residual de transcripcion en ingles (WER de 2,72% en LibriSpeech test-clean con `language="English"`).
- Procesamiento de fragmentos de audio de hasta unos 20 segundos, alineados con la distribucion de entrenamiento.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Generacion automatica de letras sincronizadas para plataformas de karaoke o streaming musical: el modelo transcribe fragmentos de hasta 20 segundos de canciones vietnamitas con musica de fondo, lo que permite alinear letras con marcas de tiempo tras segmentar el audio con un VAD.
- Indexacion y busqueda de catalogo musical: transcribir el audio de un catalogo de canciones vietnamitas para habilitar busqueda por letra, etiquetado tematico o moderacion de contenido, aprovechando su bajo coste computacional para procesar grandes volumenes.
- Subtitulado de videoclips musicales y contenido de redes sociales: al ser un modelo de 0.6B, puede desplegarse en infraestructura modesta para transcribir clips cortos de canciones virales, con la ventaja de manejar rap y musica con acompanamiento.
- Analisis de tendencias musicales: procesar lotes de lanzamientos recientes en vietnamita para extraer letras y analizar tematicas, ya que el modelo fue entrenado especificamente con canciones recientes de Zing MP3.
- Herramientas de accesibilidad para contenido musical: generar transcripciones para personas con discapacidad auditiva en plataformas de musica vietnamita, segmentando previamente las pistas largas en fragmentos de 20 segundos.
- Prototipado e investigacion en ASR musical: servir como punto de partida ligero para experimentos de reconocimiento de canto, con licencia Apache 2.0 que facilita su uso y modificacion en entornos academicos y comerciales.
- Preprocesamiento de datasets de audio musical: transcribir grandes colecciones de canciones para construir corpus etiquetados o para control de calidad de metadatos, dado su reducido consumo de recursos frente a la variante de 1.7B.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. WER/CER en porcentaje, texto en minusculas, sin puntuacion, con normalizacion `norm2` y `language="Vietnamese"`.

Conjunto principal de evaluacion (949 fragmentos, 404 canciones, etiquetas v3 corregidas):

| Modelo | Modo / decodificacion | WER (%) | CER (%) | Fragmentos >50% WER |
|---|---|---|---|---|
| Qwen3-ASR-0.6B-Lyrics-Viet-v3 (este modelo) | `language="Vietnamese"`, 1-beam | 12,13 | 7,17 | 3,37% |
| Qwen3-ASR-0.6B-Lyrics-Viet-v3 (este modelo) | `language=None` (auto), 1-beam | 12,13 | 7,17 | 3,37% |
| Qwen3-ASR-0.6B-Lyrics-Viet-v3 (este modelo) | `language="Vietnamese"`, 4-beam | 11,12 | 6,67 | no disponible |
| Qwen3-ASR-1.7B-Lyrics-Viet-v2 (referencia) | `language="Vietnamese"`, 1-beam | 11,35 | 6,67 | 2,53% |
| Qwen3-ASR-1.7B-Lyrics-Viet-v3 (referencia) | `language="Vietnamese"`, 1-beam | 9,73 | 5,90 | 1,48% |

Conjunto de validacion por genero (`eval_new`: 420 canciones, 4.117 fragmentos, sin solapamiento con entrenamiento):

| Subconjunto | Canciones / fragmentos | 0.6B v3 (1-beam) WER | 0.6B v3 (4-beam) WER | 1.7B v2 (1-beam) WER | 1.7B v3 (1-beam / 4-beam) WER |
|---|---|---|---|---|---|
| Global | 420 / 4.117 | 17,36 | 15,63 | 17,27 | 14,04 / 12,73 |
| Infantil (`new_kids`) | 100 / 872 | 19,43 | 16,64 | 17,68 | 15,02 / 13,15 |
| Rap (`new_rap`) | 120 / 1.032 | 23,06 | 20,89 | 22,79 | 18,80 / 17,27 |
| Reciente (`new_recent`) | 200 / 2.213 | 12,09 | 11,09 | 12,76 | 9,92 / 8,98 |

Fuera del dominio de entrenamiento (150 clips por conjunto, WER %):

| Conjunto | Modo | 0.6B v1 | 0.6B v3 (este modelo) | 1.7B v3 |
|---|---|---|---|---|
| Ingles leido (LibriSpeech test-clean) | `language="English"` | 2,24 | 2,72 | 2,05 |
| Ingles leido (LibriSpeech test-clean) | `language=None` | 2,44 (etiqueta vacia 150/150) | 2,79 | 1,92 |
| Vietnamita leido (FLEURS `vi_vn` test) | `language="Vietnamese"` | 11,38 | 14,68 | 7,39 |
| Vietnamita leido (FLEURS `vi_vn` test) | `language=None` | 12,83 (etiqueta vacia 150/150) | 14,78 | 7,39 |

En el benchmark original de 589 fragmentos, la 0.6B v3 obtiene 18,03% WER con etiquetas originales sin limpiar y 14,24% WER con etiquetas limpiadas (1-beam).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,6 GB en safetensors (bf16). En bf16 se puede estimar en torno a 2-3 GB de VRAM incluyendo overhead; en cuantizaciones de 8 bits o 4 bits el requisito seria menor, aunque el autor no publica cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes. El modelo esta pensado para ejecutarse en hardware de consumo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo con 6 GB o mas de VRAM.
- Opciones de despliegue: el autor documenta el uso mediante la libreria `qwen_asr` (`Qwen3ASRModel.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La decodificacion con 4-beam mejora el WER pero aumenta el coste computacional frente a 1-beam.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (conjunto principal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Lyrics-Viet-v3 (este modelo) | 782 M | clips de ~20 s | 12,13% (1-beam) / 11,12% (4-beam) | apache-2.0 | Hugging Face |
| Qwen3-ASR-1.7B-Lyrics-Viet-v3 | no disponible (familia 1.7B) | clips de ~20 s | 9,73% (1-beam) | no disponible | Hugging Face |
| Qwen3-ASR-1.7B-Lyrics-Viet-v2 | no disponible (familia 1.7B) | clips de ~20 s | 11,35% (1-beam) | no disponible | Hugging Face |
| Qwen3-ASR-0.6B-Lyrics-Viet (v1) | no disponible (familia 0.6B) | clips de ~20 s | no disponible en el conjunto principal; 2,24% WER en LibriSpeech | no disponible | Hugging Face |

La variante de 1.7B ofrece mayor precision (especialmente en rap y canciones infantiles) a cambio de un mayor coste computacional; la 0.6B v3 es la opcion ligera y con mejor relacion precision/recursos dentro de la familia. Los datos de parametros y contexto de las variantes 1.7B no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Las canciones infantiles y el rap siguen siendo mas dificiles: WER de 16,64%-19,43% en `new_kids` y de 20,89%-23,06% en `new_rap`. Para maxima precision con musica de fondo intensa o rap rapido se recomienda la variante de 1.7B.
- El etiquetado automatico de idioma esta sesgado hacia "Vietnamese": en habla leida en ingles con `language=None`, 145 de 150 clips se etiquetaron como "Vietnamese", aunque el WER de transcripcion se mantuvo en 2,79%. Para audio no vietnamita debe pasarse `language="English"` de forma explicita.
- Compromiso con el habla leida limpia en vietnamita: al ajustarse exclusivamente con audio cantado, el WER en FLEURS `vi_vn` empeoro de 11,38% (0.6B v1) a 14,68% (0.6B v3).
- Entrenado solo con audio de hasta unos 20 segundos; es necesario segmentar audios mas largos previamente (por ejemplo con un VAD).
- Dominio limitado al vietnamita cantado; no es un modelo ASR generalista y su rendimiento en otros idiomas o en habla espontanea no esta garantizado.
- Riesgo de alucinacion y errores en pasajes con mucha instrumentacion, coros superpuestos o letras poco inteligibles, coherente con los WER superiores al 10% en varios conjuntos.
- No se documentan sesgos especificos mas alla del sesgo de etiquetado de idioma; el dataset proviene de Zing MP3, lo que puede introducir sesgos de dominio (generos y artistas populares en esa plataforma).
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones de los datasets de origen y de las canciones utilizadas en la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunbv56/Qwen3-ASR-0.6B-Lyrics-Viet-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Variante de 1.7B v3: https://huggingface.co/sunbv56/Qwen3-ASR-1.7B-Lyrics-Viet-v3
- Version anterior 0.6B v1: https://huggingface.co/sunbv56/Qwen3-ASR-0.6B-Lyrics-Viet
- Dataset de entrenamiento: https://huggingface.co/datasets/sunbv56/song_dataset_training_20s_cleaned
- Dataset de entrenamiento v2: https://huggingface.co/datasets/sunbv56/song_dataset_v2
