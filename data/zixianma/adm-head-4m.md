# zixianma/ADM-Head-4M

## Resumen

ADM-Head-4M es una cabeza de decisión de acciones (Action Decision Model, ADM) de 4,4 millones de parámetros desarrollada por Zixian Ma y colaboradores en el marco del trabajo *Action Decision Models for Computer Use*. No es un modelo generativo autónomo: se trata de un módulo de selección que puntúa cinco acciones candidatas a partir de los estados ocultos de un actor web congelado (OpenWebRL-4B-SFT), de modo que no requiere ejecutar un segundo modelo grande en paralelo.

El problema que resuelve es el de la selección de acciones en agentes de uso de computador (computer use) y navegación web: en lugar de que el actor elija directamente una respuesta, se muestrean cinco candidatas y esta cabeza decide cuál ejecutar. Esto permite mejorar la fiabilidad de la acción final con un coste computacional marginal, ya que reutiliza las features ya calculadas por el actor.

El modelo es relevante por su planteamiento de eficiencia extrema: 4,4 millones de parámetros frente a los 4 mil millones del actor al que acompaña, con licencia Apache 2.0 y pesos en safetensors. Su utilidad está acotada al ecosistema OpenWebRL y al actor SFT-4B, por lo que debe entenderse como un componente de un pipeline concreto y no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de selección (scorer) sobre estados ocultos de un actor transformer congelado; no disponible el detalle de capas |
| Parametros totales | 4.424.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del actor OpenWebRL-4B-SFT, no especificada) |
| Tipos de cuantizacion | no disponible (pesos safetensors y checkpoint PyTorch original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, config.json, head.pt (PyTorch) |

## Arquitectura y entrenamiento

La cabeza ADM-4M se entrena sobre las features cacheadas del actor web congelado OpenWebRL-4B-SFT. Dado un prompt del actor, una captura de pantalla y cinco respuestas candidatas muestreadas, la cabeza produce una puntuación para cada candidata y devuelve el índice de la acción a ejecutar. Al operar sobre estados ocultos ya calculados, el coste adicional de inferencia es mínimo y no se necesita un segundo modelo de gran tamaño.

El entrenamiento utilizó 18.781 conjuntos de cinco candidatas etiquetados por GPT-5.5 con un horizonte de lookahead H = 4, recogidos en el dataset `zixianma/ADM-Web-Data` (subdirectorio `adm-training-data/`). Se optimizó con entropía cruzada suave (soft cross-entropy) y AdamW con learning rate 3e-4, seleccionando el mejor de 20 epochs sobre 1.727 conjuntos de validación reservados. El repositorio incluye además `adm_head.py` como scorer autónomo y `system_prompt.txt` con el prompt de sistema del actor.

## Capacidades

- Puntuación y selección de acciones entre cinco candidatas generadas por el actor SFT-4B en entornos de navegación web.
- Decisión de siguiente acción en tareas de computer use a partir de capturas de pantalla y prompt textual.
- Integración con el harness OpenWebRL: respeta el formato de prompt, respuestas y acciones del actor.
- Reutilización de features del actor congelado, sin inferencia adicional de un segundo modelo grande.
- No genera texto, código ni razonamiento propio: su salida es un índice de candidata.
- No soporta tool calling ni function calling de forma nativa.
- No dispone de capacidades multimodales propias más allá de consumir la representación del actor sobre la captura.
- Multilingüismo: no disponible; depende del actor y del prompt del sistema.

## Casos de uso

- Automatización de tareas web repetitivas: dado un objetivo y una captura de la página, el sistema muestrea cinco acciones con el actor y la cabeza elige la más fiable, reduciendo errores de clic o de formulario en flujos de back office.
- Agentes de navegación en producción con control de calidad: la selección entre candidatas actúa como filtro barato que descarta acciones de baja puntuación antes de ejecutarlas, lo que mejora la robustez sin multiplicar el coste de inferencia.
- Evaluación de políticas de agentes web: la cabeza permite comparar la calidad de las cinco candidatas de un actor y estudiar qué tipo de acciones tienden a seleccionarse, útil en investigación sobre computer use.
- Pipelines de RPA asistida por IA: integrada en el harness OpenWebRL, la cabeza puede insertarse entre la generación de candidatas y la ejecución de la acción en herramientas de automatización de escritorio y navegador.
- Investigación en selección de acciones: sirve como baseline ligero para estudiar el impacto del lookahead (H = 4) y del etiquetado con modelos fuertes en la calidad de la decisión.
- Despliegue con recursos limitados: al ser una cabeza de 4,4 M de parámetros, puede ejecutarse en la misma GPU que el actor sin necesidad de hardware adicional dedicado a un segundo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la cabeza: muy reducida, en el orden de decenas de MB en precisión completa; el cuello de botella es el actor OpenWebRL-4B-SFT, que debe cargarse junto con la cabeza.
- GPU recomendadas: no disponible de forma específica; el actor de 4B requiere típicamente GPUs con 16-24 GB o más según cuantización.
- Cabe en GPU de consumo: la cabeza sí; el conjunto actor + cabeza depende del actor y de su cuantización.
- Opciones de despliegue: instalación vía `pip` del paquete del repositorio `RAIVNLab/action-decision-models` (subdirectorio `web`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al reutilizar features cacheadas del actor, el coste añadido de la cabeza es marginal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADM-Head-4M | 4,4 M | no disponible | Selección de acciones sobre actor congelado | Apache 2.0 | Hugging Face |
| OpenWebRL-4B-SFT (actor base) | ~4 B | no disponible | Generación de acciones web | no disponible | Hugging Face |
| Otros ADM de la colección | no disponible | no disponible | Selección de acciones | Apache 2.0 (según colección) | Hugging Face |

No se dispone de modelos comparables de la misma categoría (cabezas de selección de acciones para computer use) con datos públicos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con candidatas generadas por el actor OpenWebRL-4B-SFT en el harness OpenWebRL; no es compatible con otros actores ni con otros formatos de prompt o acción.
- No es un modelo generativo: no produce texto, código ni razonamiento; su salida es un índice de candidata.
- Depende críticamente de la calidad del actor base y del etiquetado con GPT-5.5; los sesgos del etiquetador pueden propagarse a la selección.
- Riesgo de sobreajuste al dominio web y al formato concreto del dataset `ADM-Web-Data`; el rendimiento fuera de ese dominio no está documentado.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del actor y del prompt del sistema.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del actor SFT-4B obliga a revisar la licencia de este por separado.
- Sin resultados de benchmarks publicados en la información disponible; no se recomienda su adopción en producción sin una evaluación propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/zixianma/ADM-Head-4M
- Paper: https://arxiv.org/abs/2612.11711
- Código: https://github.com/RAIVNLab/action-decision-models
- Colección: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
- Dataset: https://huggingface.co/datasets/zixianma/ADM-Web-Data
- Actor base: https://huggingface.co/OpenWebRL/OpenWebRL-4B-SFT
