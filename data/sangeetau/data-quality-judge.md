# SangeetaU/data-quality-judge

## Resumen

Data Quality Judge es un adaptador LoRA publicado por SangeetaU que convierte al modelo base Qwen/Qwen3.5-4B en un juez de calidad de datos para conjuntos de entrenamiento de IA. Recibe como entrada un par formado por una pregunta y una respuesta candidata, y devuelve una salida estructurada con un veredicto (Keep / Fix / Reject), una puntuacion de 1 a 5, el defecto principal detectado, una razon de una linea y, en caso de veredicto Fix, una respuesta mejorada.

El modelo se presenta como una herramienta de filtrado y curacion de datasets sinteticos o mixtos, un caso de uso creciente a medida que los equipos construyen pipelines de datos para ajuste fino y RLHF. Al estar construido sobre un modelo de 4.000 millones de parametros y distribuirse como adaptador LoRA bajo licencia Apache 2.0, su coste de despliegue es bajo frente a alternativas de mayor tamano usadas como jueces.

La relevancia actual radica en la popularizacion del paradigma "LLM-as-judge" para evaluar y depurar datos a escala, donde un modelo pequeno y especializado puede sustituir a evaluadores humanos en la primera pasada de revision. La model card reporta una tasa de victoria del 54% frente al 46% del modelo base en el conjunto de datos del autor, sin que se publiquen detalles metodologicos del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | 4.000 millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El adaptador se entrena con instrucciones (instruction tuning) para realizar una tarea concreta de evaluacion de calidad de pares pregunta-respuesta, produciendo una salida estructurada con veredicto, puntuacion, defecto principal, razon y respuesta corregida.

Segun la model card, los datos de entrenamiento se generaron de forma sintetica con las herramientas Adaption Adaptive Data y Adaption, y el ajuste se ejecuto con AutoScientist. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si el adaptador modifica todas las capas o solo un subconjunto, ni el rango y alpha del LoRA.

## Capacidades

- Evaluacion de calidad de pares pregunta-respuesta para conjuntos de datos de entrenamiento.
- Clasificacion en tres veredictos: Keep, Fix y Reject.
- Asignacion de una puntuacion numerica de 1 a 5.
- Identificacion del defecto principal de una respuesta candidata.
- Generacion de una razon breve de una linea que justifica el veredicto.
- Reescritura de la respuesta cuando el veredicto es Fix.
- Salida estructurada orientada a pipelines automatizados de curacion de datos.
- Capacidades multilingues: no disponibles (los idiomas no se especifican en la model card).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Filtrado previo de datasets sinteticos: el modelo se aplica sobre cada par pregunta-respuesta generado por otro LLM para descartar ejemplos con veredicto Reject antes de incorporarlos a un conjunto de ajuste fino, reduciendo el coste de revision humana.
- Curacion de datos de ajuste instruccional: en un pipeline de instruction tuning, el modelo puntua cada ejemplo de 1 a 5 y permite fijar un umbral (por ejemplo, mantener solo los de puntuacion 4 o 5) para mejorar la calidad media del dataset.
- Reparacion automatica de respuestas defectuosas: cuando el veredicto es Fix, la respuesta mejorada generada por el modelo puede sustituir a la original en el dataset, evitando descartar ejemplos recuperables.
- Auditoria de conjuntos de datos existentes: aplicar el juez sobre un dataset ya publicado para obtener una distribucion de veredictos y defectos principales, y detectar patrones sistematicos de baja calidad.
- Control de calidad en pipelines de RLHF: usar el veredicto y la puntuacion como senal auxiliar para priorizar que ejemplos requieren revision humana antes de entrar en la fase de preferencias.
- Generacion de informes de calidad por lote: agregar las razones y defectos principales devueltos por el modelo sobre miles de ejemplos para producir un diagnostico resumido del dataset.
- Deteccion de respuestas incompletas o evasivas: el campo de defecto principal permite clasificar errores frecuentes (falta de informacion, respuesta irrelevante, etc.) y ajustar los prompts del generador de datos.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base |
|---|---|---|
| Tasa de victoria (AutoScientist, dataset del autor) | 54% | 46% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la tasa de victoria interna del 54% frente al 46% del modelo base, sin detalle del protocolo de evaluacion, tamano de la muestra ni intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 4.000 millones de parametros, la inferencia en FP16 requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits del orden de 3-4 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, cabria esperar ejecucion en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU consumer: previsiblemente si, en funcion de la cuantizacion aplicada al modelo base; no confirmado por el autor.
- Opciones de despliegue: no disponibles. Al ser un adaptador LoRA sobre Qwen/Qwen3.5-4B, seria necesario cargar el modelo base y aplicar el adaptador; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Data Quality Judge (SangeetaU) | 4.000 M (base) + LoRA | no disponible | Juez de calidad de datos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4.000 M | no disponible | LLM generalista | no disponible | Hugging Face |
| Alternativas especificas de LLM-as-judge | no disponible | no disponible | Juez de calidad | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada. La unica comparacion disponible es frente al modelo base Qwen/Qwen3.5-4B, con una tasa de victoria del 54% frente al 46% en el dataset del autor.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos, lo que puede introducir sesgos y patrones artificiales que no reflejen la distribucion real de los datos de produccion.
- La model card reconoce que algunas etiquetas y puntuaciones son inconsistentes.
- Los ejemplos con veredicto Reject son raros (aproximadamente el 8% del dataset original), por lo que la capacidad del modelo para detectar ejemplos claramente defectuosos puede estar infrarepresentada.
- La puntuacion de 1 a 5 es menos fiable que el veredicto, segun el propio autor.
- El modelo puede equivocarse; la model card recomienda revision humana de las salidas antes de tomar decisiones definitivas.
- No se especifican los idiomas soportados, por lo que el rendimiento fuera del idioma o idiomas de entrenamiento es desconocido.
- No se documenta la longitud de contexto efectiva del adaptador ni del modelo base en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial del adaptador depende tambien de la licencia del modelo base Qwen/Qwen3.5-4B, que no se detalla en la informacion proporcionada.
- No se han publicado detalles sobre el protocolo de evaluacion del 54% de tasa de victoria, lo que impide verificar la significancia estadistica del resultado.

## Enlaces

- Hugging Face: https://huggingface.co/SangeetaU/data-quality-judge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
