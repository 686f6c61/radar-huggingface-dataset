# wonderland21127/REAX-G2-K75

## Resumen

REAX-G2-K75 es un modelo de decisión por elección múltiple publicado por el usuario wonderland21127 en Hugging Face. Se trata de un fine-tune del modelo MachinePulseAI/karpo-decision-31B, del que hereda arquitectura, tokenizador, configuración y formato de lectura. No es un modelo generativo: dado un bloque de contexto con una pregunta y un conjunto de opciones, produce una distribución de probabilidad restringida a las opciones de esa pregunta mediante la lectura del estado oculto final en el último token del bloque, aplicando un soft-cap y una máscara sobre las opciones válidas.

El modelo tiene 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) y un tamaño de repositorio de 62,6 GB en precisión bf16. La arquitectura se etiqueta como "gemma4" en los tags del repositorio y consta de una pila de texto de 60 capas decodificadoras más un componente de visión, ya que el pipeline declarado es image-text-to-text y la tarea es text-classification. El fine-tune se aplicó mediante LoRA sobre todas las proyecciones de atención y MLP de las 60 capas del stack de texto, fusionado en los pesos bf16, mientras que embeddings, normas, parte de visión y el fichero de lectura (`readout.safetensors`) se mantienen idénticos al modelo padre byte a byte.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de nicho orientado a la evaluación de decisiones en formato de elección múltiple, con licencia Apache-2.0, pensado para integrarse en el ecosistema de evaluación REAX. No hay información pública sobre idiomas soportados, benchmarks ni detalles del dataset de entrenamiento más allá de lo que declara la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con pila de texto de 60 capas y componente de visión (etiquetado como "gemma4" en los tags) |
| Parametros totales | 31.273.088.876 (aproximadamente 31,3 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en bf16; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (se conservan `LICENSE` y `NOTICE` del modelo padre) |
| Formato de pesos | safetensors (bf16), más `readout.safetensors` para la cabeza de lectura |
| Modelo base | MachinePulseAI/karpo-decision-31B (relación: finetune) |
| Tarea declarada | text-classification (elección múltiple sobre opciones de una pregunta) |
| Tamaño del repositorio | 62,6 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

La arquitectura es la del modelo padre: un transformer decodificador con 60 capas en el stack de texto y un componente de visión, con tokenizador y configuración idénticos. El modelo no genera texto; en su lugar, procesa un bloque que contiene una pregunta y sus opciones, y lee el estado oculto tras la norma final en el último token del bloque a través de `readout.safetensors`, aplica un soft-cap y restringe la distribución resultante a las opciones de esa pregunta concreta. Este diseño convierte al modelo en un clasificador de elección múltiple puro, no en un generador.

El entrenamiento consistió en un único run de LoRA aplicado a todas las proyecciones de atención y MLP de las 60 capas del stack de texto, entrenado en el mismo entorno de scoring que el modelo padre (mismo layout de bloque, máscaras de atención y lectura) y fusionado en los pesos bf16 con un escalado del delta de 0,75 al estilo WiSE-FT (Wortsman et al., 2022), que según el autor conserva las ganancias en las familias objetivo y elimina la mayor parte de la deriva en otras habilidades del padre. El objetivo fue entropía cruzada suave sobre las opciones de cada pregunta, con una mezcla de etiqueta dorada y distribución de respuestas del propio padre (autodestilación, 0,7 padre / 0,3 dorada) en las filas públicas de entrenamiento de REAX, y etiqueta dorada suavizada en el resto de datasets.

Los datos de entrenamiento se detallan en `reax-lineage.json` e incluyen los datos públicos SN92 de REAX (excluyendo filas cuya procedencia nombra familias de modelos de términos cerrados), splits de entrenamiento (no test) de datasets con licencia abierta convertidos al formato de decisión, preguntas propias sobre registros de dominio público e ítems generados por código propio. El autor declara explícitamente que no se usó ningún ítem de test del Decision Index ni de los kits de evaluación de REAX.

## Capacidades

- Clasificación de elección múltiple: dado un bloque con una pregunta y sus opciones, devuelve una distribución de probabilidad restringida a las opciones de esa pregunta.
- Decisión sobre contexto multimodal: al heredar el componente de visión del padre, el modelo puede procesar entradas image-text-to-text en el formato de bloque del padre.
- Lectura mediante cabeza de clasificación: usa `readout.safetensors` con soft-cap sobre el estado oculto final, sin generación de tokens.
- Integración con el ecosistema REAX: compatible con el setup `karpo` del modelo padre sin cambios, solo sustituyendo el identificador del modelo.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no genera texto ni cadenas de razonamiento).
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Modo thinking: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluación de modelos en el benchmark REAX: el modelo está diseñado para responder preguntas de elección múltiple del Decision Index y de los kits de evaluación de REAX, por lo que su uso principal es como sistema evaluado o como referencia de decisión dentro de ese ecosistema.
- Clasificación de decisiones con opciones cerradas: en cualquier escenario donde la respuesta deba elegirse entre un conjunto fijo de opciones (por ejemplo, selección de categoría, etiqueta o acción), el modelo produce directamente una distribución sobre las opciones válidas sin generar texto libre.
- Investigación en autodestilación y fusión LoRA: el modelo sirve como caso de estudio reproducible de entrenamiento con mezcla de etiqueta dorada y distribución del padre (0,7/0,3) y de escalado WiSE-FT del delta de LoRA a 0,75.
- Análisis de deriva tras fine-tune: al conservar embeddings, normas, visión y readout del padre byte a byte, permite aislar el efecto del fine-tune LoRA sobre las capas de atención y MLP en experimentos controlados.
- Evaluación multimodal de decisiones: al heredar el stack de visión, puede usarse en tareas donde la pregunta y las opciones se acompañan de una imagen, en el formato de bloque del padre.
- Base para fine-tunes posteriores: al ser un fine-tune fusionado con licencia Apache-2.0, puede servir como punto de partida para nuevos ajustes sobre la misma tarea de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,3 mil millones de parámetros en bf16, los pesos ocupan aproximadamente 62,6 GB, por lo que se necesitan al menos 64 GB de VRAM para cargar el modelo sin cuantizar.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 80 GB o más para bf16 completo. Una RTX 4090 (24 GB) no puede alojar el modelo sin cuantización.
- Cabe en consumer GPU: no en bf16. No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que no hay una ruta de despliegue en consumer confirmada.
- Opciones de despliegue: al usar la librería transformers y el setup `karpo` del modelo padre, el despliegue debe seguir la configuración del padre; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX-G2-K75 | 31,3 B | No disponible | Elección múltiple (text-classification) | Apache-2.0 | Hugging Face |
| MachinePulseAI/karpo-decision-31B (padre) | 31,3 B (heredado) | No disponible | Elección múltiple | No disponible en esta ficha | Hugging Face |
| Alternativas de clasificación de 30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier caso de uso que requiera generación libre, razonamiento en cadena o respuestas abiertas queda fuera de su alcance.
- Sesgos conocidos: no disponibles; el autor no documenta análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la distribución de decisión puede estar mal calibrada en dominios alejados de los datos de entrenamiento.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento fuera del inglés o de contextos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben conservar `LICENSE` y `NOTICE` del modelo padre.
- Dependencia del modelo padre: el modelo requiere el setup `karpo`, el tokenizador, la configuración y el formato de lectura del padre; no es autónomo.
- Procedencia de datos: parte del entrenamiento usa autodestilación del padre y datos generados por código propio, lo que puede amplificar sesgos del modelo base.
- Sin cuantizaciones oficiales: no hay pesos GGUF, AWQ ni GPTQ publicados, lo que limita el despliegue en hardware de consumo.
- Popularidad muy baja: 6 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wonderland21127/REAX-G2-K75
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Referencia WiSE-FT (Wortsman et al., 2022): no disponible en la información proporcionada
- Fichero `reax-lineage.json`: incluido en el repositorio del modelo
- Fichero `decision_config.json`: incluido en el repositorio del modelo
- Fichero `readout.safetensors`: incluido en el repositorio del modelo
