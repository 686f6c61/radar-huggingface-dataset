# Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored

## Resumen

Inkling-2-Mini-20B-A4.20B-Uncensored es una variante podada del modelo multimodal Inkling 2 Mini Uncensored, publicada por Nitral-AI. Se trata de un transformer con arquitectura de mezcla de expertos (MoE) que conserva 96 de los 128 expertos enrutados por capa en cada una de las 24 capas del backbone de lenguaje, y eleva el top-k de enrutamiento de 8 a 16 expertos por token. El checkpoint resultante tiene 20.269.347.840 parametros totales (unos 20,27B), de los que aproximadamente 4,20B estan activos por token generado en el backbone de lenguaje. El modelo mantiene el codificador de vision y los pesos de proyeccion del modelo original.

El modelo parte de OpenUncensored/Inkling-2-Mini-Uncensored, a su vez derivado del modelo upstream de Thinking Machines. La poda se realizo con la implementacion REAP de Unsloth, adaptada localmente para soportar el decodificador con bucles (looped decoder) de Inkling, y elimino 6,12B de parametros de expertos enrutados (12,23 GB en BF16). La motivacion es reducir el coste de almacenamiento y computo manteniendo la mayor parte de la capacidad del modelo original.

Es relevante para quienes necesitan un modelo multimodal con ventana de contexto muy amplia (hasta 1.048.576 tokens segun configuracion) y sin filtros de contenido, con un footprint en disco de 40,54 GB en BF16. La model card no publica resultados de calidad comparativa, de vision ni de throughput para esta release, por lo que la evaluacion practica queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificador en bucle (inkling2_loop), vision encoder incluido |
| Parametros totales | 20.269.347.840 (~20,27B, incluye vision) |
| Parametros activos | ~4,20B por token de texto generado (backbone de lenguaje, estimacion tensorial) |
| Longitud de contexto | 1.048.576 tokens segun configuracion (limite de posicion upstream); longitud practica dependiente del runtime y la memoria |
| Tipos de cuantizacion | No disponible (solo se publica checkpoint BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), nueve shards indexados |
| Expertos enrutados por capa | 96 (de 128 originales) |
| Expertos seleccionados por token | 16 (top-k) |
| Capas del modelo de lenguaje | 24 |
| Expertos compartidos por capa | 0 |
| Parametros del backbone de lenguaje | ~19,95B |
| Tamano en disco | 40,54 GB (decimal, incluye pesos de vision) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con un decodificador "looped": las 12 capas centrales reutilizan sus pesos a lo largo de tres pasadas y pueden enrutar a expertos distintos en cada visita, mientras que las 12 capas exteriores contribuyen con una sola pasada. El backbone de lenguaje tiene 24 capas fisicas, 96 expertos enrutados por capa y ningun experto compartido. El checkpoint incluye el codificador de vision y los pesos de proyeccion, lo que habilita la modalidad image-text-to-text.

El proceso de poda empleo la implementacion REAP de Unsloth con soporte local para el decodificador en bucle. La calibracion se hizo sobre 512 muestras del dataset Open PerfectBlend; las 12 capas centrales aportaron puntuaciones de las tres pasadas y las 12 exteriores de su unica pasada. Se podo cada banco fisico de expertos una sola vez, eliminando 32 expertos por capa, y se fijo el top-k final en 16. No se documentan en la informacion disponible detalles sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre un reentrenamiento posterior a la poda; el modelo hereda el ajuste "uncensored" del checkpoint base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision incluido.
- Razonamiento y generacion de codigo, heredados del modelo base (sin evaluacion publicada para esta variante).
- Soporte de contexto muy largo segun configuracion (hasta 1.048.576 tokens teoricos).
- Respuestas sin filtros de contenido (variante "uncensored"), orientada a usos que requieren baja restriccion.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking ni audio.

## Casos de uso

- Procesamiento de documentos extensos: con una ventana configurada de hasta 1.048.576 tokens, el modelo puede ingerir libros, expedientes o bases de codigo completas en una sola pasada, aunque la longitud practica dependera de la memoria del runtime.
- Analisis de imagenes con descripcion textual: al incluir codificador de vision, sirve para tareas de image-text-to-text como captioning, extraccion de informacion de capturas o documentos escaneados.
- Generacion de codigo en pipelines locales: su tamano activo de ~4,20B por token permite desplegarlo en hardware mas modesto que el modelo completo de ~26B, integrandolo en flujos de autocompletado o revision.
- Investigacion sobre poda de MoE: la model card documenta el procedimiento REAP, la calibracion y el impacto en parametros, lo que lo convierte en referencia para estudiar el equilibrio entre top-k, expertos retenidos y capacidad.
- Asistentes conversacionales sin filtros: para entornos controlados de investigacion donde se necesita estudiar el comportamiento de modelos sin alineacion restrictiva.
- Prototipado multimodal en ingles: al estar en formato transformers y safetensors BF16, se carga directamente con la libreria transformers para experimentos de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad comparativa, la precision en contexto largo, la precision de vision y el throughput de esta release estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 40-45 GB solo para pesos, mas cache KV; no cabe en GPUs de consumo de 24 GB sin cuantizar.
- Cuantizacion: la informacion disponible solo publica BF16; no se ofrecen GGUF ni otras variantes cuantizadas, por lo que el uso en consumer GPU requeriria cuantizar manualmente.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; en consumer, RTX 4090 (24 GB) solo con cuantizacion agresiva no publicada.
- Despliegue: compatible con transformers (libreria declarada) y con endpoints; no se documenta soporte verificado de vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-20B-A4.20B-Uncensored | ~20,27B | ~4,20B | 1.048.576 (config) | Apache 2.0 | Variante podada REAP, top-16, vision incluida |
| OpenUncensored/Inkling-2-Mini-Uncensored (base) | ~26,39B | No disponible | 1.048.576 (config) | No disponible en la informacion | 128 expertos, top-8, checkpoint en mixed precision |
| Thinking Machines Inkling-2-Mini (upstream) | No disponible | No disponible | No disponible | No disponible en la informacion | Modelo original sin ajuste uncensored |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara cobertura multilingue.
- La poda y el aumento del top-k de 8 a 16 pueden alterar el comportamiento de generacion respecto al modelo base; no hay evaluacion publicada que cuantifique la degradacion.
- La variante "uncensored" reduce los filtros de seguridad, lo que incrementa el riesgo de contenido danino, sesgos y alucinaciones sin moderacion; requiere supervision en produccion.
- El limite de contexto de 1.048.576 tokens es teorico: la longitud practica depende del runtime y de la memoria disponible, y no hay resultados de precision en contexto largo.
- No se publican resultados de benchmarks, throughput ni precision de vision, lo que impide validar su calidad frente al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni evaluaciones de robustez; conviene auditar el modelo antes de desplegarlo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin comunidad de validacion documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored
- Modelo base: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Model card upstream de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ficheros del checkpoint base: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored/tree/main
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
