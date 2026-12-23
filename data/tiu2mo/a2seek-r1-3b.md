# tiu2mo/A2Seek-R1-3B

## Resumen

A2Seek-R1-3B es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario tiu2mo, construido sobre la base de Qwen2.5-VL y orientado a la deteccion y clasificacion de anomalias en imagenes aereas. El modelo recibe cuatro imagenes de 896x448 en orden cronologico (offsets 0, 16, 32 y 48), donde la primera actua como objetivo y las tres restantes aportan contexto temporal, y predice la categoria de anomalia junto con su bounding box. Con 3.754.622.976 parametros, es un modelo de ~3,75B adecuado para despliegue en hardware moderado.

Su relevancia radica en que aborda una tarea especializada (deteccion de anomalias aereas con razonamiento temporal) con un modelo de tamano contenido, publicado junto a un paper (arXiv:2505.21962), un repositorio de inferencia y evaluacion, y un dataset asociado (tiu2mo/A2Seek). La model card reporta resultados de reproduccion muy cercanos a los del paper (AP_c de 53,35 % frente a 53,14 %, y mIoU de 26,01 % frente a 26,03 %), lo que respalda su reproducibilidad. La licencia no esta indicada explicitamente en los metadatos, aunque se remite a ficheros LICENSE y NOTICE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen2.5-VL (transformer multimodal vision-language), con extension a2seek |
| Parametros totales | 3.754.622.976 (~3,75B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada de 4 imagenes de 896x448) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en metadatos; la model card remite a LICENSE y NOTICE |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen2.5-VL, un transformer multimodal vision-language, y anade la especializacion a2seek para la tarea de deteccion de anomalias aereas. La entrada consiste en cuatro imagenes de 896x448 dispuestas en orden cronologico (offsets 0, 16, 32 y 48); la primera es la imagen objetivo y las tres siguientes proporcionan contexto temporal, lo que permite al modelo razonar sobre cambios entre frames. La salida incluye la categoria de anomalia y su bounding box.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se indica que el entrenamiento y la evaluacion se apoyan en las anotaciones `cot_video` del dataset tiu2mo/A2Seek, y que el modelo forma parte del proyecto A2Seek descrito en arXiv:2505.21962, que incluye un pipeline de inferencia y evaluacion en el repositorio de GitHub. No se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de categorias de anomalias aereas a partir de imagenes.
- Localizacion de anomalias mediante bounding boxes.
- Razonamiento temporal sobre cuatro frames en orden cronologico (contexto temporal con offsets 0, 16, 32 y 48).
- Procesamiento multimodal image-text-to-text (pipeline declarado).
- Soporte de entrada de imagenes de 896x448.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni multilingueismo especifico.

## Casos de uso

- Deteccion de anomalias en inspeccion aerea de infraestructuras: el modelo recibe cuatro frames cronologicos y localiza anomalias con bounding box, adecuado para revision de carreteras, tendidos o instalaciones a partir de secuencias de dron.
- Analisis de secuencias de video aereo muestreadas: al usar offsets fijos (0, 16, 32, 48) el modelo permite evaluar cambios temporales entre frames sin procesar el video completo, reduciendo coste de inferencia.
- Monitorizacion medioambiental: clasificacion de eventos anomalos en imagenes aereas con contexto temporal para distinguir cambios reales de ruido entre frames.
- Control de calidad en pipelines de vision: integracion como modulo de clasificacion y localizacion en flujos automatizados de analisis de imagenes aereas, apoyandose en el repositorio de inferencia y evaluacion publicado.
- Investigacion y reproduccion: el modelo y su script de inferencia permiten reproducir los resultados del paper (AP_c 53,35 %, mIoU 26,01 %), util como baseline para experimentos en deteccion de anomalias aereas.
- Evaluacion comparativa de modelos multimodales: al estar construido sobre Qwen2.5-VL y liberar dataset y codigo, sirve para comparar estrategias de razonamiento temporal en tareas de deteccion.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes; AP_c es la precision de primera etiqueta promediada por escena sobre 4.703 muestras ID y OOD; mIoU sobre el split ID de 2.327 muestras):

| Metrica (%) | AP_c (ID + OOD) | mIoU (ID) |
|---|---:|---:|
| Table 3 (paper) | 53,14 | 26,03 |
| A2Seek-R1-3B | 53,35 | 26,01 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~3,75B parametros en safetensors (repo de 15,0 GB), la inferencia en precision completa requiere del orden de 8-10 GB de VRAM, y con cuantizacion de 8 o 4 bits podria reducirse a rangos de 4-6 GB y 2-4 GB respectivamente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano, cabria en GPUs consumer de gama alta (p. ej. RTX 4090, 24 GB) y en GPUs de datacenter (A100, H100).
- Compatibilidad con GPU consumer: probable en tarjetas con 8 GB o mas en cuantizacion, aunque no confirmado.
- Opciones de despliegue: no se documentan frameworks especificos; la model card remite a un script de inferencia propio en el repositorio de GitHub (seccion "Four-frame inference"). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se construye sobre Qwen2.5-VL (~3B), pero no se ofrecen datos comparativos de parametros, contexto, rendimiento ni licencia frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A2Seek-R1-3B | ~3,75B | No disponible | AP_c 53,35 %, mIoU 26,01 % | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; al ser un modelo de deteccion con salida de categoria y bounding box, conviene validar las predicciones en produccion.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la tarea esta restringida a imagenes aereas de 896x448 en grupos de cuatro frames con offsets fijos.
- Restricciones de licencia: la licencia no aparece en los metadatos del Hub; la model card remite a los ficheros LICENSE y NOTICE, por lo que debe revisarse antes de uso comercial.
- Caveats para produccion: el modelo esta especializado en una unica tarea (anomalias aereas) y no se documentan capacidades generales de texto, codigo o tool calling; el repo ocupa 15,0 GB, lo que implica pesos de precision alta y requisitos de almacenamiento y VRAM considerables para su tamano.
- El modelo tiene un uso muy limitado en el Hub (29 descargas, 0 likes) y fue creado/actualizado en fechas de 2026, sin comunidad de validacion documentada.

## Enlaces

- Hugging Face: https://huggingface.co/tiu2mo/A2Seek-R1-3B
- Paper: https://arxiv.org/abs/2505.21962
- Repositorio de inferencia y evaluacion: https://github.com/2-mo/A2Seek#4-four-frame-inference
- Dataset: https://huggingface.co/datasets/tiu2mo/A2Seek
- Imagen de overview: https://huggingface.co/tiu2mo/A2Seek-R1-3B/resolve/main/assets/overview.png
