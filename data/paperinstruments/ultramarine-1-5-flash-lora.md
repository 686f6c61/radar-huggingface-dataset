# paperinstruments/Ultramarine-1.5-Flash-LoRA

## Resumen

Ultramarine 1.5 Flash LoRA es un adaptador LoRA multimodal (texto e imagen) publicado por Paper Instruments sobre el modelo base Inkling 2 Small de Thinking Machines. El repositorio contiene únicamente el adaptador sin fusionar, no los pesos completos del modelo, y está orientado a tareas de trabajo intelectual que combinan texto e imágenes.

El adaptador se entrenó mediante aprendizaje por refuerzo con el objetivo Stable REINFORCE de Tinker, sin penalización KL, exclusivamente con esfuerzo de razonamiento medio y un tamaño de lote de 128 grupos de 8 rollouts. Según el autor, pese a entrenar con un único nivel de esfuerzo, las mejoras se observan en todos los niveles; en su benchmark propio PI Knowledge Work, Ultramarine 1.5 Flash en esfuerzo bajo iguala a Ultramarine 1 Flash en esfuerzo máximo con aproximadamente la mitad del coste.

Es relevante porque demuestra una estrategia de post-entrenamiento eficiente (RL sin KL con esfuerzo fijo) que transfiere a niveles de esfuerzo no vistos durante el entrenamiento, y porque el adaptador se publica bajo Apache 2.0 con atribución, lo que facilita su reutilización sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Inkling 2 Small (modelo multimodal texto-imagen; arquitectura del base no disponible) |
| Parametros totales | No disponible (adaptador con 8,36B parametros entrenables; parametros del base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; factor de precision FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con atribucion en NOTICE) |
| Formato de pesos | safetensors (adaptador LoRA sin fusionar) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 32, con factor de precision FP32, aplicado sobre las proyecciones de atencion y la puerta de atencion, los expertos enrutados y la cabeza LM del modelo base Inkling 2 Small. La cobertura sobre "expertos enrutados" sugiere que el modelo base emplea una arquitectura de mezcla de expertos (MoE), aunque la model card no detalla la arquitectura del base. El adaptador fue exportado desde Tinker.

El post-entrenamiento uso el objetivo Stable REINFORCE de Tinker sin penalizacion KL, con esfuerzo de razonamiento medio, lote de 128 grupos de 8 rollouts, optimizador Adam y tasa de aprendizaje 1 x 10^-4. Segun el autor, se siguio la receta de datos de Ultramarine 1 Flash con cambios en la configuracion de entrenamiento. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas previas de SFT o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento con niveles de esfuerzo configurables (bajo, medio, maximo); el adaptador se entreno en esfuerzo medio pero el autor reporta mejoras en todos los niveles.
- Procesamiento de imagenes junto con texto, orientado a trabajo intelectual ("knowledge work").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles en la informacion.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, escaneos o diagramas junto con instrucciones de texto para extraer y resumir informacion, aprovechando su naturaleza multimodal texto-imagen.
- Asistencia en investigacion y revision de literatura: procesar figuras y tablas de articulos junto con el texto para generar resumenes o comparaciones, con niveles de esfuerzo de razonamiento ajustables al presupuesto de coste.
- Automatizacion de tareas de conocimiento con control de coste: usar el nivel de esfuerzo bajo, que segun el autor iguala al esfuerzo maximo de la version anterior con aproximadamente la mitad del coste, en flujos donde la latencia y el gasto importan.
- Extraccion de informacion estructurada de documentos visuales: convertir formularios, recibos o informes con imagenes en datos estructurados, siempre que se valide la salida por el riesgo de alucinacion.
- Clasificacion y enrutamiento de contenido multimodal: analizar imagenes y texto para categorizar tickets, incidencias o solicitudes antes de derivarlas a otros sistemas.
- Prototipado rapido sobre Inkling 2 Small: cargar el adaptador LoRA sobre el base para experimentar con post-entrenamiento por RL sin necesidad de reentrenar el modelo completo, dado que solo se distribuye el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona cualitativamente que, en su benchmark propio PI Knowledge Work, Ultramarine 1.5 Flash en esfuerzo bajo iguala a Ultramarine 1 Flash en esfuerzo maximo con aproximadamente la mitad del coste, sin cifras numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 33,4 GB, lo que da una referencia del tamano en disco del adaptador y artefactos asociados, pero no permite estimar la VRAM necesaria para el modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la informacion; al ser un adaptador LoRA en safetensors sobre un modelo base, requerira cargar el base y fusionar o aplicar el adaptador con un framework compatible con el base (no especificado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultramarine 1.5 Flash LoRA | Adaptador con 8,36B parametros entrenables sobre Inkling 2 Small | No disponible | Mejora cualitativa frente a Ultramarine 1 Flash segun el autor | Apache 2.0 | Hugging Face (adaptador sin fusionar) |
| Ultramarine 1 Flash | No disponible | No disponible | Referencia del autor; igualado por 1.5 Flash en esfuerzo bajo con la mitad de coste | No disponible | No disponible en la informacion |
| Inkling 2 Small (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (thinkingmachines/Inkling-2-Small) |

No se dispone de datos suficientes para comparar con modelos de la misma categoria fuera del ecosistema del autor.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA sin fusionar; es necesario disponer del modelo base Inkling 2 Small para usarlo.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones independientes.
- Riesgo de alucinacion: no cuantificado; en tareas de extraccion de informacion de imagenes conviene validar las salidas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige atribucion segun el archivo NOTICE; deben revisarse tambien las condiciones del modelo base.
- El adaptador se entreno exclusivamente con esfuerzo de razonamiento medio; el comportamiento en otros niveles se basa en la afirmacion del autor, sin datos publicados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni soporte de la comunidad.
- No se especifican requisitos de hardware ni frameworks de despliegue compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/paperinstruments/Ultramarine-1.5-Flash-LoRA
- Modelo base Inkling 2 Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Documentacion de Tinker: https://tinker-docs.thinkingmachines.ai/
- Licencia: https://huggingface.co/paperinstruments/Ultramarine-1.5-Flash-LoRA/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/paperinstruments/Ultramarine-1.5-Flash-LoRA/blob/main/NOTICE
