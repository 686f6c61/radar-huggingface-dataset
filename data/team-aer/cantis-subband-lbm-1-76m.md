# Team-AER/cantis-subband-lbm-1.76m

## Resumen

Cantis Subband LBM 1.76M es un modelo de extension de ancho de banda para musica estereo a 48 kHz, desarrollado por Team-AER. Su tarea es estimar el contenido de agudos ausente cuando una pista ha sido sometida a un filtro paso bajo con frecuencias de corte entre 8 y 20 kHz, devolviendo el audio en la frecuencia de muestreo original. El pipeline declarado es audio-to-audio y el modelo se ejecuta en CPU.

Con 1.756.736 parametros en total, es un modelo muy pequeno orientado a inferencia local: usa un front-end de STFT de 1.024 puntos con salto de 512 muestras, un codec congelado que proyecta 128 bandas de amplitud estereo a 64 dimensiones latentes, y un bridge de cinco bloques transformer de anchura 192 y ocho cabezas que muestrea ventanas solapadas de 32 frames en 16 pasos. Se inspira en el trabajo de Li et al. sobre superresolucion de audio con modelos de puente latente, aunque la arquitectura, el entrenamiento y los pesos son propios de Cantis.

Es relevante para desarrolladores que necesitan restaurar grabaciones con limitacion de banda (archivos antiguos, streaming de baja tasa, fuentes filtradas) sin depender de GPU ni de servicios en la nube. El repo pesa 7,03 MB en SafeTensors y se publica sin datos de licencia ni de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente latente (latent bridge) con cinco bloques transformer; front-end STFT de 1.024 puntos, 128 bandas de amplitud estereo, codec congelado a 64 dimensiones latentes y decoder que reutiliza la fase de frecuencias bajas |
| Parametros totales | 1.756.736 (1.670.080 en el bridge y 86.656 en el codec) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de 32 frames con solapamiento; la memoria crece con la duracion de la pista porque el procesador retiene la forma de onda y el espectro completos |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors de 7,03 MB; procesador en PyTorch) |
| Idiomas soportados | no disponibles (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (7,03 MB), cargador de Python incluido; salida en WAV PCM de 24 bits o FLAC |

## Arquitectura y entrenamiento

El modelo parte de una STFT de 1.024 puntos con salto de 512 muestras que sirve de entrada a un codec congelado; este comprime 128 bandas de amplitud estereo a 64 dimensiones latentes. Sobre ese espacio latente opera un bridge de cinco bloques transformer de anchura 192 con ocho cabezas, entrenado como modelo de puente que predice amplitudes subbanda hasta 20 kHz. La inferencia muestrea ventanas de 32 frames solapadas en 16 pasos y el escalado del ruido muestreado se fijo en 0,25 tras validacion. El decoder reconstruye la envolvente de amplitud estimada y reutiliza la informacion de fase estereo de las frecuencias bajas. El residuo se restringe estrictamente al rango de frecuencias solicitado y un pico por encima de escala completa dispara una reduccion de ganancia sobre toda la forma de onda.

El entrenamiento partio de los pesos de Cantis 0.37M (366.656 parametros), ensanchando el bridge de 96 a 192 canales y anadiendo dos bloques residuales al bloque previo. Se realizaron 6.000 actualizaciones sobre el bridge ampliado y 8.000 actualizaciones adicionales con el split completo, conservando el paso 4.000 de la segunda fase. El fine-tuning se ejecuto en un Mac con subconjuntos crecientes de publicaciones estereo WAV y FLAC marcadas como CC0 o Public Domain Mark en Internet Archive. El split final contiene 201 grabaciones de 67 publicaciones y 21 grupos de artistas; los 3.821 fragmentos unicos de ocho segundos suman 8 h 29 min 28 s. Un grupo de artistas aporto el 65,6 % de la duracion de entrenamiento, aunque el porcentaje de muestreo se limito a un maximo del 18 % por grupo. Se reservaron 29 grabaciones de 7 publicaciones para validacion y 38 grabaciones de 8 publicaciones distintas para test, con artistas presentes en varios splits. La seleccion de checkpoint se hizo por error de amplitud logaritmica en las bandas ausentes a 10, 12, 16 y 18 kHz, obteniendo 5,219 dB en el checkpoint elegido.

## Capacidades

- Extension de ancho de banda en musica estereo a 48 kHz, con frecuencia de corte configurable entre 8 y 20 kHz.
- Deteccion automatica de corte espectral cuando no se especifica `--cutoff` (evita procesar audio que ya llega a 20 kHz).
- Prediccion de amplitudes subbanda hasta 20 kHz y reconstruccion del audio a la frecuencia de muestreo original.
- Salida en PCM de 24 bits o FLAC, sin sobrescritura de archivos existentes.
- Ejecucion local en CPU y en Apple silicon (probado con Python 3.11).
- Semilla determinista configurable (por defecto 1729).
- No dispone de tool calling, agentes, capacidades multimodales ni generacion de texto.

## Casos de uso

- Restauracion de archivos heredados: grabaciones digitalizadas con limitacion de banda (cortes a 12 o 16 kHz) pueden recuperar agudos plausibles antes de su publicacion o reutilizacion.
- Preprocesado en pipelines de catalogacion: un proceso por lotes en CPU puede aplicar `restore.py` sobre directorios de WAV/FLAC con un cutoff conocido antes del archivado.
- Mejora de audio de baja tasa: pistas recibidas por streaming de baja calidad pueden recuperar detalle en la banda 8-20 kHz de forma local, sin subir el audio a un tercero.
- Limpieza de material de dominio publico: para bibliotecas en Internet Archive o similar, el modelo encaja con material CC0 sin restricciones adicionales derivadas de los datos de entrenamiento.
- Verificacion de cortes en masters: usar el detector automatico de cutoff para clasificar pistas que aparentan llegar a 20 kHz y detectar falsos negativos por mezclas oscuras.
- Investigacion en superresolucion de audio: el modelo sirve como linea base ligera (1,76M parametros) reproducible en CPU con `test_model.py` para comprobar checkpoint y ruta de senal.
- Prototipado de filtros en tiempo no real: generar pares degradados/restaurados para evaluar algoritmos de extension de banda antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card: ViSQOL Audio MOS-LQO medio (visqol-python 3.8.0) sobre downmix mono, con corte conocido. Mayor es mejor.

| Conjunto | Cutoff | Entrada filtrada | 0.37M | 1.76M | Victorias vs 0.37M |
|---|---:|---:|---:|---:|---:|
| Held-out music | 12 kHz | 3,213 | 3,939 | 3,926 | 17 / 38 |
| New test recordings | 12 kHz | 3,253 | 4,087 | 4,045 | 3 / 13 |
| Held-out music | 16 kHz | 4,235 | 4,476 | 4,515 | 33 / 38 |
| New test recordings | 16 kHz | 4,282 | 4,523 | 4,554 | 12 / 13 |
| Cantis all | 12 kHz | 3,646 | 3,989 | 4,032 | 17 / 20 |
| Cantis instrumental | 12 kHz | 3,807 | 4,069 | 4,095 | 8 / 10 |
| Cantis vocal | 12 kHz | 3,484 | 3,909 | 3,968 | 9 / 10 |
| Cantis all | 16 kHz | 4,414 | 4,491 | 4,485 | 10 / 20 |
| Cantis instrumental | 16 kHz | 4,493 | 4,519 | 4,510 | 5 / 10 |
| Cantis vocal | 16 kHz | 4,334 | 4,462 | 4,461 | 5 / 10 |

Las mediciones son objetivas sobre degradaciones sinteticas y no establecen preferencia de oyentes, fidelidad estereo, precision del detector automatico de cutoff ni mejora sobre musica de banda completa. El error de banda ausente (amplitud logaritmica) en validacion fue de 5,219 dB en el checkpoint seleccionado, frente a 5,212 dB medidos antes de la ultima pasada sobre los mismos fragmentos.

## Requisitos de hardware

- Inference en CPU: el autor indica que se ejecuta localmente en CPU; los pesos ocupan 7,03 MB en SafeTensors.
- GPU: no disponible; no se han publicado requisitos ni benchmarks de GPU.
- Consumer GPU: el tamano de pesos permite desplegarlo en cualquier GPU consumer, aunque no hay datos publicados de VRAM ni latencia.
- Memoria: crece con la duracion de la pista porque el procesador retiene la forma de onda y el espectro completos.
- Opciones de despliegue: el repositorio incluye un cargador de Python (`restore.py`) y un script de prueba (`test_model.py`); no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; 16 pasos de muestreo sobre ventanas de 32 frames por inferencia, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (ViSQOL, held-out 16 kHz) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cantis Subband LBM 1.76M | 1.756.736 | Ventanas de 32 frames, 16 pasos | 4,515 | no disponible | Hugging Face (Team-AER) |
| Cantis 0.37M (predecesor) | 366.656 | no disponible | 4,476 | no disponible | Interno / referencia en la model card |
| Li et al. (Audio Super-Resolution with Latent Bridge Models) | no disponible | no disponible | no disponible | no disponible | Paper arXiv:2509.17609 |

No hay mas modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo estima detalle plausible; no puede recuperar la interpretacion exacta ausente.
- El detector automatico de cutoff puede confundir una mezcla naturalmente oscura con una filtrada y aplicar procesado innecesario.
- Riesgo auditiveeudio: exceso de siseo, sibilancia o platos metalicos fragiles; conviene escuchar el resultado en bandas altas.
- Sesgos del corpus: un grupo de artistas contribuyo el 65,6 % de la duracion de entrenamiento; el codec mantiene sesgos del corpus original mas pequeno.
- Los artistas pueden aparecer en varios splits (entrenamiento, validacion y test), lo que limita la independencia de la evaluacion.
- Los resultados de ViSQOL se obtuvieron sobre degradaciones sinteticas y downmix mono; no validan fidelidad estereo ni preferencia de oyentes.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- No se declara soporte de idiomas ni de tareas fuera del audio (texto, vision, tool calling).
- La memoria del procesador crece con la duracion de la pista; pistas largas pueden agotar memoria en equipos con poca RAM.
- El script `restore.py` exige una ruta de salida nueva y rechaza sobrescribir archivos existentes.

## Enlaces

- Hugging Face: https://huggingface.co/Team-AER/cantis-subband-lbm-1.76m
- Paper de referencia: https://arxiv.org/abs/2509.17609 (Li et al., Audio Super-Resolution with Latent Bridge Models)
- Repositorio: no disponible
