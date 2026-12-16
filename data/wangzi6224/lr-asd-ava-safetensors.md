# wangzi6224/LR-ASD-AVA-safetensors

## Resumen

LR-ASD (Lightweight and Robust network for Active Speaker Detection) es un modelo de deteccion de hablante activo (active speaker detection, ASD) en video audio-visual, desarrollado por Junhua Liao et al. y publicado en IJCV 2025. Este repositorio concreto, `wangzi6224/LR-ASD-AVA-safetensors`, no es un modelo nuevo: es una conversion de los pesos oficiales a formato safetensors para su uso con MLX, sin reentrenamiento ni cuantizacion.

La tarea que resuelve es, para cada fotograma de una pista facial (recortes en escala de grises de 112x112 de la region de la boca a 25 fps) junto con 13 coeficientes MFCC del audio, emitir una puntuacion por fotograma que indica si esa cara esta hablando. Es util en pipelines de diarizacion, edicion automatica de video, transcripcion con atribucion de hablante y analisis de reuniones.

Su relevancia es limitada en terminos de adopcion (0 descargas, 0 likes, repositorio de 0.0 GB en el momento de la consulta), pero es relevante para desarrolladores en Apple Silicon que quieran ejecutar LR-ASD en MLX sin pasar por PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal audio-visual ligera (LR-ASD); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo por fotograma sobre pistas faciales); entrada de 112x112 en escala de grises a 25 fps y 13 MFCC de audio |
| Tipos de cuantizacion | no disponible (la conversion no aplica cuantizacion; pesos sin cuantizar) |
| Idiomas soportados | no disponible (el modelo no procesa texto; depende de la calidad del audio y de los recortes faciales) |
| Licencia | MIT (copyright Liao Junhua) |
| Formato de pesos | safetensors (`lr-asd-ava.safetensors`, 168 tensores) |

## Arquitectura y entrenamiento

LR-ASD es una red ligera y robusta para deteccion de hablante activo que combina informacion visual (recortes de la region de la boca, 112x112 en escala de grises a 25 fps) con informacion acustica (13 coeficientes MFCC). El modelo produce una puntuacion por fotograma indicando si el rostro de la pista esta hablando. La informacion disponible no detalla el numero de capas, el tipo de bloques ni el numero de parametros.

El entrenamiento se realizo sobre el conjunto AVA-ActiveSpeaker (anotaciones bajo CC BY 4.0; los videos son peliculas de YouTube). No se menciona en la informacion proporcionada el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo discriminativo de vision y audio. La innovacion destacable de este repositorio es unicamente de empaquetado: los 168 tensores del checkpoint oficial `pretrain_AVA.model` se han convertido a safetensors con nombres y valores sin cambios, verificados byte a byte frente a una conversion independiente. Existe un script `scripts/convert_torch_weights.py` para reproducir la conversion, que requiere `torch` y `safetensors`.

## Capacidades

- Deteccion de hablante activo por fotograma: dada una pista facial y el audio sincronizado, devuelve una puntuacion por fotograma indicando si esa cara esta hablando.
- Procesamiento audio-visual conjunto: combina recortes visuales de la region de la boca (112x112, escala de grises, 25 fps) con 13 MFCC de audio.
- Ejecucion en MLX: los pesos estan preparados para el framework MLX de Apple, orientado a Apple Silicon.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de procesamiento de lenguaje; su comportamiento depende del audio y de la calidad de los recortes faciales.
- No dispone de modo de razonamiento (thinking mode), ni de audio generativo, ni de otras capacidades especiales mas alla del ASD.

## Casos de uso

- Edicion automatica de video y podcasts: el modelo puntua por fotograma que rostro esta hablando, lo que permite generar cortes de camara automaticos o resaltar al hablante activo en montajes multicamara.
- Diarizacion y transcripcion con atribucion de hablante: combinado con un sistema de reconocimiento de voz, las puntuaciones por fotograma permiten asignar cada segmento transcrito a la cara correcta en videos con varios interlocutores.
- Analisis de reuniones y videollamadas: sobre grabaciones con varias pistas faciales, el modelo indica quien habla en cada instante, util para resumenes, actas y metricas de participacion.
- Accesibilidad y subtitulado: ayuda a decidir que hablante debe aparecer resaltado o etiquetado en subtitulos y descripciones de video.
- Investigacion en analisis audiovisual: sirve como componente base para experimentos de sincronizacion labial, deteccion de turnos de palabra o analisis de comportamiento en video.
- Prototipado en Apple Silicon: al estar en formato safetensors para MLX, permite integrar el detector en aplicaciones locales de macOS sin depender de PyTorch ni de GPU dedicadas.
- Filtrado previo en pipelines de video a gran escala: al ser un modelo ligero, puede ejecutarse por fotograma sobre muchas pistas faciales para descartar segmentos sin habla antes de etapas mas costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (por ejemplo, mAP sobre AVA-ActiveSpeaker) ni comparaciones numericas con otros sistemas de ASD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el numero de parametros no se indica en la informacion proporcionada, por lo que no puede estimarse con rigor. Al tratarse de un modelo descrito como ligero y ejecutarse en MLX, es previsible que quepa en memoria unificada de equipos Apple Silicon, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible. El repositorio esta orientado a MLX, es decir, a Apple Silicon (serie M). No se indica compatibilidad ni rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el formato MLX apunta a equipos Mac con chip Apple, no a GPU NVIDIA de consumo.
- Opciones de despliegue: MLX (libreria declarada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo discriminativo de audio y vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de este modelo en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable con alternativas de ASD como TalkNet-ASD, LoCoNet o el propio LR-ASD en su version PyTorch original.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LR-ASD (esta conversion, MLX) | no disponible | no aplica (por fotograma) | no disponible | MIT | Hugging Face, formato safetensors para MLX |
| LR-ASD original (PyTorch) | no disponible | no aplica (por fotograma) | no disponible en la informacion | MIT | Repositorio GitHub Junhua-Liao/LR-ASD |
| Otras alternativas de ASD (TalkNet-ASD, LoCoNet) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada. Al entrenarse con AVA-ActiveSpeaker (peliculas de YouTube), es previsible que herede sesgos de ese corpus en cuanto a demografia, iluminacion, idiomas y calidad de audio, aunque no hay datos confirmados.
- Riesgo de alucinacion: no aplica en el sentido generativo; el modelo emite puntuaciones por fotograma, no texto. El riesgo equivalente es de falsos positivos y falsos negativos en la deteccion de habla.
- Limitaciones de contexto o idioma: el modelo no procesa texto; su rendimiento depende de la calidad de los recortes faciales (112x112 en escala de grises a 25 fps) y de los 13 MFCC del audio. No hay informacion sobre su comportamiento con idiomas distintos de los presentes en AVA-ActiveSpeaker.
- Restricciones de licencia: licencia MIT, igual que el proyecto original. El copyright es de Liao Junhua. Los autores originales no respaldan esta conversion. Las anotaciones de AVA-ActiveSpeaker son CC BY 4.0, pero los videos son peliculas de YouTube, lo que puede afectar al uso de los datos de entrenamiento en contextos comerciales.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y no indica pipeline en Hugging Face; el autor de la conversion no es el autor original del modelo. Conviene validar los pesos frente al checkpoint oficial `pretrain_AVA.model` (sha256 `85e6c77fc981595234790d1e128ebb60352d37726b2445e0ef8891e2512fe9e3`) antes de usarlos en produccion. El repositorio figura con un tamano de 0.0 GB, lo que puede indicar que los pesos no estan realmente alojados o que la medicion no se ha actualizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wangzi6224/LR-ASD-AVA-safetensors
- Codigo y pesos originales (GitHub): https://github.com/Junhua-Liao/LR-ASD/tree/1b6dcd2
- Paper: LR-ASD: Lightweight and Robust Network for Active Speaker Detection (IJCV 2025), Junhua Liao et al. (sin URL directa en la informacion proporcionada)
- Dataset AVA-ActiveSpeaker: no disponible en la informacion proporcionada
- Demo: no disponible
