# voicort/sn92-generalist-r2-j

## Resumen

sn92-generalist-r2-j es un modelo de decisión de 31.273.088.876 parámetros (31,27 mil millones) desarrollado por voicort como entrada para la ronda 2 del track generalista de REAX SN92, dentro de la familia karpo-decision-31B. No es un modelo generativo de propósito general: es un clasificador de decisiones que, dada una situación y un conjunto de opciones en el formato de cable de REAX, selecciona la respuesta preferida mediante una lectura de 255 códigos. Se construye sobre la arquitectura Gemma 4 de Google, a través del modelo base karpo-decision-31B de MachinePulse, y se sirve exactamente con el mismo diseño que este último: bloques `karpo-blocks-v1`, atención bidireccional en las capas globales y una readout de 255 códigos.

El modelo parte de la entrada previa del mismo autor, voicort/sn92-generalist-r2-i, que a su vez es una fusión por aritmética de tareas de tres entradas públicas de la ronda 2 (reax-g2-soup2, sn92-gen-r2-k6 y gemma4-31b-choice-ft), todas ellas fine-tunes de karpo-decision-31B. Sobre ese punto de partida se aplica una ronda de autodestilación LoRA fusionada en los pesos del modelo de lenguaje, con el objetivo de refinar la distribución de respuestas sin tocar la readout.

Su relevancia es doble. Por un lado, documenta con un nivel de transparencia poco habitual los problemas de linaje y solapamiento con conjuntos de test de los datos de entrenamiento: el propio autor reconoce 1.562 filas traducidas por modelos cerrados, 18 filas con consultas de test de ToolRet literales y 558 filas con descripciones de funciones de BFCL. Por otro, es un ejemplo de modelo de decisión especializado en tool calling y elección entre opciones, una categoría distinta de los LLM conversacionales habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con layout `karpo-blocks-v1`, atención bidireccional en capas globales y readout de 255 códigos |
| Parametros totales | 31.273.088.876 (31,27 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 62,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de karpo-decision-31B, construida sobre Gemma 4 de Google: un transformer con el layout `karpo-blocks-v1`, atención bidireccional en las capas globales y una cabeza de lectura (readout) de 255 códigos que produce una distribución sobre las opciones de respuesta. La readout está congelada y no se modifica durante el entrenamiento; `config.json`, el tokenizer, la plantilla de chat, `decision_config.json` y `readout.safetensors` son idénticos a los del modelo de partida.

El entrenamiento consiste en cuatro ejecuciones LoRA independientes con semillas distintas, cada una sobre un subconjunto bagged de los datos (unas 15.900 filas y 11 millones de tokens por ejecución, texto de prompt incluido). Los LoRA tienen rango 64, alpha 128, se aplican sobre las 410 proyecciones lineales del decodificador, con tasa de aprendizaje 2e-5 y una época. La función de pérdida sobre la distribución de respuestas de la readout combina 0,7 de divergencia KL respecto a la distribución de salida del modelo de partida (autodestilación del padre, sin salidas de otros modelos) y 0,3 de entropía cruzada sobre la opción correcta. La fusión final es W = W(inicio) + 2 × (media de los cuatro deltas LoRA), de modo que cada delta se suma a 0,5, con acumulación en fp32 y redondeo estocástico a bf16 con semilla 92.

Los datos de entrenamiento suman unas 63.500 preguntas de decisión en el formato de cable de REAX, repartidas en cuatro bolsas: el conjunto oficial generalista de REAX (16.000 preguntas de elección y sí/no, CC-BY-4.0), el split de entrenamiento de NVIDIA When2Call (8.998 filas, CC-BY-4.0) y una mezcla auditada de licencias de conjuntos públicos y generadores propios (38.474 filas). El texto escrito por LLM de pesos abiertos para los generadores propios (Qwen3.5-397B-A17B, DeepSeek-V4-Flash, Gemma-4-31B) representa aproximadamente el 1,5 % de esa mezcla y el 0,7 % de todos los datos en tokens.

## Capacidades

- Clasificación de decisiones: dada una situación y un conjunto de opciones en el formato de cable de REAX, selecciona la opción preferida mediante la readout de 255 códigos.
- Preguntas de elección múltiple y de sí/no, incluidas las del conjunto oficial generalista de REAX.
- Tool calling y selección de funciones: entrenado explícitamente con el split de When2Call y con descripciones de funciones y parámetros de BFCL.
- Razonamiento multi-paso en el contexto de decisión de herramientas (qué herramienta llamar y con qué argumentos).
- Capacidad de procesamiento de imagen y texto según el pipeline declarado `image-text-to-text` en los tags del repositorio, aunque la model card no detalla el uso multimodal.
- No se documentan capacidades de generación de texto libre, código, matemáticas, agentes autónomos ni modo de razonamiento extendido; el modelo está especializado en la tarea de decisión.
- Idiomas soportados no disponibles.

## Casos de uso

- Enrutamiento de tool calling en producción: el modelo recibe la consulta del usuario y el catálogo de herramientas disponibles en el formato de cable de REAX y devuelve la función relevante y sus argumentos, gracias al entrenamiento con When2Call y a la readout de 255 códigos.
- Selección de respuesta en asistentes conversacionales: dado un turno de usuario y varias respuestas candidatas generadas por otro modelo, el clasificador elige la preferida, lo que permite usarlo como reranker de decisiones en un pipeline de dos etapas.
- Evaluación automática de sistemas de decisión: sirve como juez de opción múltiple sobre preguntas de elección y sí/no, con la ventaja de que su salida es una distribución sobre opciones y no texto libre.
- Filtrado de llamadas a herramientas en agentes: antes de ejecutar una acción costosa, el modelo verifica si la herramienta propuesta es la adecuada para la situación descrita, reduciendo llamadas erróneas.
- Investigación sobre linaje y contaminación de datos: el repositorio documenta con detalle las fuentes, licencias y solapamientos con conjuntos de test, lo que lo convierte en un caso de estudio útil para metodología de evaluación.
- Clasificación de decisiones en dominios con opciones acotadas: cualquier flujo donde la respuesta deba elegirse de un conjunto finito predefinido (sí/no, elección entre alternativas, selección de función) encaja directamente con su interfaz de 255 códigos.
- Reproducción de experimentos de fusión de modelos: el método de aritmética de tareas más autodestilación LoRA está descrito con suficiente detalle (rangos, semillas, pesos de mezcla) para replicarlo sobre otros modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,27 mil millones de parámetros en bf16, los pesos ocupan aproximadamente 62,6 GB (el tamaño del repo), por lo que se necesita al menos una GPU de 80 GB (A100 80 GB, H100 80 GB) para inferencia en precisión completa.
- Cuantización: no se documentan tipos de cuantización soportados; al ser un modelo con readout congelada y layout propio, la conversión a GGUF o a formatos de 4 bits no está garantizada y requeriría validación de la readout.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en bf16; solo sería viable con cuantizaciones agresivas no documentadas.
- Opciones de despliegue: transformers (librería declarada), con endpoints compatibles según los tags; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voicort/sn92-generalist-r2-j | 31,27 mil millones | no disponible | Clasificación de decisiones | Apache-2.0 | Hugging Face |
| MachinePulseAI/karpo-decision-31B | 31 mil millones (aproximado) | no disponible | Clasificación de decisiones | Apache-2.0 | Hugging Face |
| danyloooah/reax-g2-soup2 | no disponible | no disponible | Clasificación de decisiones | Apache-2.0 | Hugging Face |
| whynotBeTop/gemma4-31b-choice-ft | 31 mil millones (aproximado) | no disponible | Elección múltiple | Apache-2.0 | Hugging Face |

Los tres modelos comparables son entradas de la misma ronda de REAX SN92 y comparten el modelo base karpo-decision-31B, por lo que la comparación se limita al método de ajuste y a la puntuación oficial de la ronda, que no se proporciona en la información disponible.

## Limitaciones y advertencias

- Contaminación de datos reconocida por el autor: 18 de las 63.472 filas de entrenamiento contienen consultas de test de ToolRet literales (15 consultas distintas), 7 filas contienen descripciones de herramientas de ToolRet y 558 contienen descripciones de funciones o parámetros de BFCL. El filtro previo al entrenamiento fue demasiado estrecho.
- Traducciones por modelos cerrados: 1.562 filas del conjunto oficial de REAX fueron traducidas por Claude (1.133) y GPT-6 Luna (429); la nota de linaje afirmaba que todas las filas procedían de código, generadores programáticos o modelos de pesos abiertos, lo que no es exacto.
- Cifras erróneas en la documentación: la nota de entrenamiento indica 7,6 millones de tokens por ejecución y menos del 1 % de texto generado por modelos, cuando las cifras correctas son aproximadamente 11 millones de tokens y un 1,5 % respectivamente.
- El autor no puede detectar paráfrasis ni cubrir conjuntos de test privados o restringidos, por lo que el alcance real de la contaminación podría ser mayor.
- Modelo especializado en decisión: no es adecuado para generación de texto libre, código o matemáticas; su salida es una distribución sobre 255 códigos, no texto.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento ante entradas fuera de distribución.
- Riesgo de alucinación en el sentido de seleccionar una opción incorrecta cuando la situación no encaja con el formato de entrenamiento; no hay datos de calibración publicados.
- Licencia Apache-2.0 para los pesos, pero los conjuntos de datos de entrenamiento conservan sus propias licencias (CC-BY-4.0 en REAX y When2Call), lo que debe revisarse para uso comercial.
- Sin descargas ni likes significativos (32 descargas, 0 likes) y sin resultados de benchmarks publicados, lo que limita la confianza en su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voicort/sn92-generalist-r2-j
- Modelo de partida: https://huggingface.co/voicort/sn92-generalist-r2-i
- Modelo base de la familia: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Entrada de la ronda 2 (soup2): https://huggingface.co/danyloooah/reax-g2-soup2
- Entrada de la ronda 2 (k6): https://huggingface.co/draven123/sn92-gen-r2-k6
- Entrada de la ronda 2 (choice-ft): https://huggingface.co/whynotBeTop/gemma4-31b-choice-ft
- Conjunto de entrenamiento generalista de REAX: https://huggingface.co/datasets/decisionmodels/sn92-generalist-train-v1
