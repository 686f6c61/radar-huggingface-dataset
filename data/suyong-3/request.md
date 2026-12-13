# suyong-3/ReQuest

## Resumen

ReQuest es un conjunto de checkpoints de un selector de fotogramas (*frame selector*) consciente de la pregunta, diseñado como componente *plug-and-play* para tareas de *video question answering* (VideoQA) sobre vídeos de larga duración. Lo desarrolla el grupo ailab-kyunghee (autores Kim, Yun, Kim, Moon, Choi y Kim) y se presenta en el artículo «ReQuest: Rethinking-based Question-Aware Frame Selection for Long-Form Video QA», aceptado en ECCV 2026.

El modelo no es un MLLM completo, sino un módulo auxiliar que se acopla a un modelo vision-lenguaje existente (en los experimentos, LLaVA-Video-7B-Qwen2). Cuando el MLLM responde con baja confianza a una pregunta sobre un vídeo largo, ReQuest puntúa cada fotograma muestreado a 1 fps frente a la pregunta y fuerza una segunda respuesta del MLLM usando solo los fotogramas seleccionados. Este mecanismo de «repensar» (*rethinking*) mejora la precisión sin reentrenar el MLLM base.

Es relevante porque aborda uno de los cuellos de botella prácticos del VideoQA de larga duración: la ventana de contexto limitada de los MLLM frente a la gran cantidad de fotogramas de un vídeo. El repositorio ocupa 0,2 GB y contiene tres checkpoints en formato `.pth`, uno por benchmark (Video-MME, LongVideoBench y MLVU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de fotogramas consciente de la pregunta (componente auxiliar de un MLLM; arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre fotogramas muestreados a 1 fps) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch) |
| Tamano del repositorio | 0,2 GB |
| Modelo base asociado | LLaVA-Video-7B-Qwen2 |
| Benchmarks de referencia | Video-MME (sin subtitulos), LongVideoBench (val), MLVU (dev, m-avg) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del selector. Lo que sí se describe es su función: dado un vídeo muestreado a 1 fps y una pregunta, el selector puntúa cada fotograma en función de su relevancia respecto a la pregunta. El flujo completo es un bucle de dos pasadas: el MLLM (LLaVA-Video-7B-Qwen2) genera una primera respuesta; si su incertidumbre supera un umbral, se activa el selector, que reordena los fotogramas, y el MLLM vuelve a responder usando solo los fotogramas seleccionados.

Los tres checkpoints publicados corresponden a distintas épocas de un único entrenamiento realizado sobre las pseudo-etiquetas del dataset `suyong-3/ReQuest`. Cada checkpoint está calibrado para un benchmark concreto mediante un umbral `tau0`: 0,55 para Video-MME (época 20), 0,30 para LongVideoBench (época 2) y 0,45 para MLVU (época 1). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Selección de fotogramas relevante respecto a la pregunta en vídeos de larga duración.
- Puntuación por fotograma a una tasa de muestreo de 1 fps.
- Integración *plug-and-play* con MLLM existentes (validado con LLaVA-Video-7B-Qwen2).
- Mecanismo de repensamiento (*rethinking*) activado por umbral de incertidumbre (`tau0`).
- Evaluación reproducible mediante el harness `lmms-eval` y scripts del repositorio.
- Soporte de tres benchmarks de VideoQA de referencia: Video-MME, LongVideoBench y MLVU.
- Capacidades multilingües: no disponibles.
- Tool calling, agentes o *thinking mode*: no disponibles (no es un modelo generativo de propósito general).

## Casos de uso

- **VideoQA sobre vídeos largos en producción**: integrar ReQuest como paso de refinamiento tras una primera respuesta de un MLLM; cuando la confianza cae por debajo de `tau0`, el selector reduce los fotogramas a los realmente relevantes y mejora la precisión sin reentrenar el modelo base.
- **Análisis de grabaciones de vigilancia o reuniones**: con vídeos de decenas de minutos muestreados a 1 fps, el selector descarta fotogramas irrelevantes y permite responder preguntas concretas sobre eventos puntuales.
- **Sistemas de búsqueda y recuperación sobre archivos de vídeo**: usar las puntuaciones del selector como señal de relevancia para localizar los fotogramas que responden a una consulta en lenguaje natural.
- **Investigación en eficiencia de MLLM**: servir de componente de referencia para experimentos que comparen estrategias de muestreo de fotogramas frente a selección consciente de la pregunta.
- **Evaluación comparativa de modelos de vídeo**: emplear los checkpoints y scripts de `lmms-eval` para reproducir resultados en Video-MME, LongVideoBench y MLVU con LLaVA-Video-7B-Qwen2.
- **Prototipado de asistentes sobre vídeo bajo licencia permisiva**: al ser Apache 2.0, permite integrar el selector en prototipos comerciales internos sin restricciones de licencia, siempre que se respete la atribución.

## Benchmarks y rendimiento

Resultados reportados en la model card, correspondientes a LLaVA-Video-7B-Qwen2 con ReQuest:

| Checkpoint | Benchmark | Epoca | `tau0` | Precision |
|---|---|---|---|---|
| `request_selector_videomme.pth` | Video-MME (sin subtitulos) | 20 | 0,55 | 65,6 |
| `request_selector_longvideobench.pth` | LongVideoBench (val) | 2 | 0,30 | 60,1 |
| `request_selector_mlvu.pth` | MLVU (dev), m-avg | 1 | 0,45 | 71,7 |

No se han publicado en la información disponible resultados comparativos frente a otros selectores ni la línea base del MLLM sin ReQuest.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del MLLM base (LLaVA-Video-7B-Qwen2 requiere en torno a 16 GB en precisión completa, estimación no confirmada por el autor).
- GPU recomendadas: no especificadas; el modelo base asociado se ha evaluado con LLaVA-Video-7B-Qwen2.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: scripts de evaluación del repositorio `ailab-kyunghee/ReQuest` con `lmms-eval`; descarga vía `huggingface-cli`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre selectores de fotogramas alternativos (por ejemplo, métodos de muestreo uniforme o selectores entrenados para otros MLLM), por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, ReQuest se posiciona frente al muestreo uniforme de fotogramas (sin selección consciente de la pregunta) y frente a estrategias de selección genéricas no condicionadas por la consulta, pero no se aportan cifras comparativas en la model card.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un MLLM base compatible (validado solo con LLaVA-Video-7B-Qwen2).
- Cada checkpoint está ajustado a un benchmark concreto y a un umbral `tau0` específico; usarlo fuera de ese contexto puede degradar el rendimiento.
- La model card no documenta sesgos, composición del dataset de pseudo-etiquetas ni riesgos de alucinación del MLLM subyacente.
- Idiomas soportados no especificados.
- No se detallan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias del MLLM base y del dataset de pseudo-etiquetas antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/suyong-3/ReQuest
- Dataset de pseudo-etiquetas: https://huggingface.co/datasets/suyong-3/ReQuest
- Artículo (arXiv): https://arxiv.org/abs/2607.01737
- Código: https://github.com/ailab-kyunghee/ReQuest
- DOI: https://doi.org/10.1007/978-3-032-37235-2_23
