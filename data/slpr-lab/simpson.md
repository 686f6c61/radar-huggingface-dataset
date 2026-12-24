# slpr-lab/Simpson

## Resumen

Simpson es un modelo de extraccion de caracteristicas de hablante (speaker embedding) desarrollado por slpr-lab, disenado especificamente para medir similitud perceptual de voz en lugar de verificacion binaria de hablante. Se presenta como sustituto de los modelos clasicos de speaker verification (ECAPA-TDNN, WavLM-ECAPA) en tareas de evaluacion de TTS y conversion de voz, donde la metrica relevante es cuanto se parece una voz sintetizada a la referencia percibida por un oyente humano.

El modelo parte de microsoft/wavlm-large truncado a 3 capas, al que anade una cabeza ECAPA y una ruta de estadisticas por capa, con 61,4 millones de parametros en total (0,2 GB en el repositorio). Genera embeddings de 256 dimensiones (vectores unitarios) y devuelve tanto el coseno bruto como una puntuacion reescalada entre 0 y 1 sobre el conjunto de entrenamiento VoxSim.

Su relevancia actual radica en que la evaluacion objetiva de similitud de voz con modelos de verificacion clasicos correlaciona mal con el juicio humano: el paper asociado reporta un SRCC de -0,010 para ECAPA-TDNN en pares de hablantes distintos de VoxSim, frente a 0,785 para Simpson + DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-Large truncado a 3 capas + cabeza ECAPA + ruta de estadisticas por capa |
| Parametros totales | 61.445.000 (61,4 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | safetensors (`model.safetensors`, unico fichero) |

## Arquitectura y entrenamiento

Simpson es un extractor de embeddings de hablante de tipo encoder-con-cabeza. El backbone es WavLM-Large adaptado y truncado a 3 capas, con una cabeza ECAPA para el pooling y agregacion temporal, y una ruta adicional de estadisticas por capa que combina informacion de las distintas capas del encoder. La salida es un vector unitario de 256 dimensiones. El fichero `model.safetensors` incluye tanto el backbone WavLM (truncado) como la cabeza y la ruta de estadisticas, y corresponde a la variante "Simpson + DPO" descrita en el paper.

El entrenamiento combina datos del conjunto VoxSim (usado tanto para el reescalado de la puntuacion coseno a 0-1 como para el entrenamiento) y una etapa de DPO (Direct Preference Optimization) que alinea el embedding con juicios humanos de similitud perceptual. Segun el paper, el modelo se evalua con correlacion de Spearman (SRCC) frente a valoraciones humanas en cuatro conjuntos: VoxSim, VCC2018, VCC2020 y TTSDS2. No se detallan en la informacion disponible el numero de tokens de audio, la composicion del dataset ni hiperparametros de entrenamiento.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones (vectores unitarios) a partir de audio.
- Calculo de similitud coseno bruta entre dos audios (`model.cosine`).
- Puntuacion de similitud reescalada en el rango 0-1 (`model.score`), calibrada sobre el conjunto VoxSim.
- Evaluacion de similitud de voz para sistemas TTS y conversion de voz (voice conversion).
- Sustitucion directa de modelos de speaker verification (ECAPA-TDNN, WavLM-ECAPA) en pipelines de evaluacion.
- No es un modelo generativo: no produce texto, codigo, razonamiento, tool calling ni capacidades de agentes.
- Capacidad multilingue: no disponible (los idiomas soportados no figuran en la informacion).

## Casos de uso

- Evaluacion de sistemas TTS: calcular la similitud entre el audio de referencia y la voz sintetizada con `model.score`, usando la puntuacion calibrada 0-1 para comparar variantes de modelo o de checkpoint durante el desarrollo.
- Conversion de voz: medir si la voz convertida conserva la identidad del hablante de origen mediante el embedding de 256 dimensiones y el coseno entre original y salida.
- Filtrado de datos de entrenamiento para TTS: descartar pares referencia-sintesis con similitud baja (por ejemplo, puntuacion cercana a 0,04, el nivel de hablantes de distinto genero en VoxSim) antes de incorporarlos a un dataset.
- Benchmarking interno de modelos de voz: construir un panel de evaluacion con VCC2018, VCC2020 o TTSDS2 y calcular SRCC frente a valoraciones humanas para validar que la metrica objetiva es fiable.
- Deteccion de regresiones en pipelines de clonacion de voz: integrar `model.score` como test automatico en CI que compare muestras generadas antes y despues de un cambio de modelo o de decodificador.
- Analisis de similitud perceptual en estudios con anotadores: usar la puntuacion reescalada 0-1 como referencia objetiva junto a las valoraciones de oyentes (0,65 frente a 0,68 para mismo hablante en VoxSim).
- Verificacion rapida de identidad en corpus de audio: comparar segmentos de distinta duracion y condiciones mediante embeddings coseno para detectar posibles etiquetados erroneos de hablante.

## Benchmarks y rendimiento

Correlacion de Spearman (SRCC) con valoraciones humanas de similitud. El modelo publicado corresponde a "Simpson + DPO" en el paper.

| Modelo | VoxSim (hablantes distintos) | VCC2018 | VCC2020 | TTSDS2 |
|---|---:|---:|---:|---:|
| ECAPA-TDNN | -0,010 | 0,484 | 0,683 | 0,308 |
| WavLM(Large)-ECAPA | 0,061 | 0,400 | 0,647 | 0,320 |
| **Simpson + DPO** | **0,785** | **0,569** | **0,752** | **0,452** |

Puntuaciones medias en el conjunto de test de VoxSim:

| Par de audios | Puntuacion del modelo | Oyentes (escalado a 0-1) |
|---|---:|---:|
| Mismo hablante | 0,65 | 0,68 |
| Distinto hablante, mismo genero | 0,28 | 0,28 |
| Distinto hablante, distinto genero | 0,04 | 0,02 |

## Requisitos de hardware

- Con 61,4 millones de parametros y un fichero de 0,2 GB, la inferencia cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4070, RTX 4090) e incluso en CPU para audios cortos.
- VRAM estimada: inferior a 1 GB en fp32 (unos 0,25 GB solo en pesos, mas activaciones y buffers de audio); en fp16 aproximadamente la mitad de los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para procesamiento por lotes de datasets grandes, A100 o H100 no son necesarias, pero permiten throughput muy alto al ser un modelo pequeno.
- Opciones de despliegue: la distribucion oficial es el paquete `simpson` instalable desde `pip install git+https://github.com/slpr-lab/Simpson.git`, con `Simpson.from_pretrained("slpr-lab/Simpson")`. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible, ya que no es un modelo generativo de texto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | SRCC VoxSim (hablantes distintos) | SRCC VCC2020 | Disponibilidad |
|---|---|---|---|---:|---:|---|
| ECAPA-TDNN | no disponible | Speaker verification / embedding | no disponible | -0,010 | 0,683 | referencia en literatura |
| WavLM(Large)-ECAPA | derivado de WavLM-Large (base ~317 M) | Speaker verification / embedding | no disponible | 0,061 | 0,647 | WavLM-Large en Hugging Face |
| Simpson + DPO | 61,4 M | Speaker similarity embedding | CC BY-SA 3.0 | 0,785 | 0,752 | Hugging Face, GitHub, demo |

Simpson es entre 5 y 10 veces mas pequeno que el backbone completo de WavLM-Large al truncarse a 3 capas, y supera ampliamente a los modelos de verificacion en correlacion con el juicio humano de similitud, especialmente en pares de hablantes distintos (0,785 frente a 0,061 de WavLM-ECAPA).

## Limitaciones y advertencias

- La puntuacion 0-1 esta reescalada sobre el conjunto de entrenamiento VoxSim; su interpretacion fuera de ese dominio (otro idioma, otro canal, otro tipo de audio) no esta validada en la informacion disponible.
- Los benchmarks publicados cubren VoxSim, VCC2018, VCC2020 y TTSDS2; no se reportan resultados en otros idiomas ni en audio con ruido o telefono.
- No es un modelo generativo ni de razonamiento: no debe esperarse capacidad de transcripcion, texto o codigo.
- Riesgo de sesgo: no se documentan analisis de sesgo por genero, acento, edad o idioma; la tabla de VoxSim muestra que la separacion por genero es fuerte (0,28 mismo genero frente a 0,04 distinto genero), lo que puede afectar a la calibracion.
- Licencia CC BY-SA 3.0 heredada de WavLM-Large: permite uso comercial, pero exige atribucion y compartir derivados bajo la misma licencia (share-alike). Es una restriccion relevante si se integra en productos propietarios.
- El modelo es la variante "Simpson + DPO"; no se publican pesos de la variante sin DPO en este repositorio.
- Repositorio con 0 descargas y creado en diciembre de 2026: ecosistema y mantenimiento aun por validar por terceros.
- No hay informacion sobre cuantizacion, longitudes maximas de audio de entrada ni requisitos de preprocesado (frecuencia de muestreo, normalizacion), por lo que conviene revisar el codigo del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slpr-lab/Simpson
- Paper (OpenReview, ICLR 2027): https://openreview.net/forum?id=yAeuz6RyBD
- Repositorio GitHub: https://github.com/slpr-lab/Simpson
- Demo page: https://slpr-lab.github.io/Simpson/
- Modelo base WavLM-Large: https://huggingface.co/microsoft/wavlm-large
