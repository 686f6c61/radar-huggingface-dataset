# OussamaAhmia/Arbitre-E2B-CPV

## Resumen

Arbitre-E2B-CPV es un adaptador LoRA sobre el modelo base google/gemma-4-E2B-it (cuantizado en 4 bits NF4) que implementa un modelo de decisión genérico: dado un estado (cualquier texto), una pregunta y una lista de opciones, devuelve una probabilidad por opción en un único forward pass. Lo desarrolla OussamaAhmia en el contexto de un trabajo académico que se presentará en EGC 2027, centrado en la clasificación multilingüe y multi-etiqueta de avisos de contratación pública.

La variante CPV está ajustada específicamente para asignar divisiones CPV (Common Procurement Vocabulary) a anuncios de licitación pública, partiendo de un modelo genérico entrenado sobre el dataset inglés OpenJevData-140k. La arquitectura combina el transformer del modelo base con un cabezal pointer (pointer_head.pth) que produce distribuciones de probabilidad sobre las opciones proporcionadas, en lugar de generar texto libre.

Es relevante porque propone un enfoque de clasificación por decisión probabilística en un solo paso, más determinista y eficiente que el prompting generativo para tareas de categorización cerrada, y porque se publica con licencia Apache 2.0 junto con el código de entrenamiento e inferencia en GitHub. El tamaño del repositorio es de 0,0 GB y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B-it) con adaptador LoRA y cabezal pointer para clasificación probabilística |
| Parametros totales | No disponible (depende del modelo base google/gemma-4-E2B-it; el adaptador LoRA y el cabezal son adicionales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en 4 bits NF4; adaptador LoRA en safetensors |
| Idiomas soportados | Inglés (según model card); el paper asociado aborda clasificación multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter_model.safetensors, adapter_config.json, pointer_head.pth |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it cuantizado en 4 bits NF4 y le añade un adaptador LoRA junto con un cabezal pointer que transforma la representación del modelo en una distribución de probabilidad sobre las opciones de entrada. La inferencia se realiza en un único forward pass, devolviendo una probabilidad por opción en el orden proporcionado, lo que evita la generación autoregresiva y reduce la latencia frente a enfoques de prompting generativo.

El adaptador genérico (Arbitre-E2B) se entrenó sobre el dataset inglés OpenJevData-140k, que agrega múltiples fuentes con licencias propias (por ejemplo, LogiQA 2.0 es CC-BY-NC-SA-4.0). La variante CPV que documenta esta ficha se ajustó posteriormente sobre avisos de contratación pública para la asignación de divisiones CPV. La configuración de entrenamiento está disponible en el archivo train_e2b_openjev_full.yaml, necesario también para cargar el modelo mediante la función load_trained() del repositorio de código. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación probabilística de texto: devuelve una probabilidad por cada opción proporcionada en un único forward pass.
- Asignación de divisiones CPV a avisos de contratación pública (variante CPV).
- Modelo de decisión genérico: acepta cualquier estado textual, pregunta y conjunto de opciones.
- Salida determinista y ordenada según las opciones de entrada.
- Entrenado sobre datos en inglés; el paper asociado plantea clasificación multilingüe y multi-etiqueta.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta soporte de generación de texto libre en esta variante (el adaptador es solo para el modelo de texto y la salida es probabilística).

## Casos de uso

- Clasificación de licitaciones públicas: asignar la división CPV correcta a un anuncio de contratación a partir de su descripción, usando la lista de divisiones como opciones y seleccionando la de mayor probabilidad.
- Enrutamiento de documentos administrativos: clasificar avisos o expedientes en categorías predefinidas de forma determinista, aprovechando la salida probabilística para umbrales de confianza.
- Etiquetado multi-etiqueta en pipelines de datos: aplicar el modelo sobre lotes de textos para generar distribuciones sobre categorías y filtrar por umbral.
- Moderación o triaje de contenido: decidir entre un conjunto cerrado de categorías con probabilidades auditables en lugar de texto generado.
- Investigación en clasificación zero-shot: usar el modelo genérico Arbitre-E2B como línea base para experimentos de decisión probabilística frente a prompting generativo.
- Integración en sistemas de gestión documental: sustituir reglas heurísticas por un clasificador probabilístico entrenable con pocas categorías y salida interpretable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU CUDA requerida según la documentación del repositorio de código (load_trained() y decide()).
- El modelo base se carga en 4 bits NF4, lo que reduce los requisitos de VRAM frente a la precisión completa; no se especifica la VRAM exacta necesaria.
- No se detallan GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- No se confirma si cabe en GPU de consumo; el uso de cuantización NF4 sugiere que podría ejecutarse en GPUs consumer con suficiente VRAM, pero no hay datos confirmados.
- Opciones de despliegue: carga mediante load_trained() del repositorio GitHub; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (el cabezal pointer requiere código propio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arbitre-E2B-CPV | No disponible (base Gemma 4 E2B-it) | No disponible | LoRA + cabezal pointer, clasificación probabilística | Apache 2.0 | Hugging Face + GitHub |
| Arbitre-E2B (genérico) | No disponible (base Gemma 4 E2B-it) | No disponible | LoRA + cabezal pointer, entrenado en OpenJevData-140k | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | No disponible | No disponible | Transformer generativo instruction-tuned | Términos de Gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado principalmente en inglés; el soporte multilingüe se plantea en el paper pero no se detalla en la model card.
- Riesgo de sesgo heredado de OpenJevData-140k y de las fuentes que lo componen.
- Posible riesgo de calibración deficiente de las probabilidades en opciones fuera de la distribución de entrenamiento.
- La licencia Apache 2.0 del adaptador no cubre necesariamente las licencias de los datasets de origen (por ejemplo, LogiQA 2.0 es CC-BY-NC-SA-4.0), lo que puede afectar a usos comerciales derivados.
- Requiere código propio y GPU CUDA; no es cargable directamente con AutoPeftModel por el cabezal pointer.
- Sin descargas ni validación comunitaria en el momento de la consulta; modelo muy reciente y de procedencia académica.
- No se documentan límites de longitud de contexto ni comportamiento con entradas largas.
- El paper asociado está pendiente de publicación (EGC 2027), por lo que no hay revisión por pares disponible aún.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OussamaAhmia/Arbitre-E2B-CPV
- Modelo genérico Arbitre-E2B: https://huggingface.co/oussamaahmia/Arbitre-E2B
- Código y entrenamiento: https://github.com/oussamaahmia/EGC2027
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset OpenJevData-140k: https://huggingface.co/datasets/shenjunhao/OpenJevData-140k
- Paper EGC 2027: pendiente de enlace (no disponible)
