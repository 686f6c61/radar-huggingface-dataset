# wluna2j/lightdecision-1-4b-onnx-q8

## Resumen
LightDecision-1 4B ONNX Q8 es una conversión no oficial del modelo LightDecision-1 4B (originalmente de shenjunhao, con Qwen/Qwen3.5-4B como base) a un grafo ONNX con pesos cuantizados a 8 bits. Lo desarrolla el usuario wluna2j y se publica bajo licencia MIT. Su propósito es resolver tareas de toma de decisiones y ranking de texto: puntúa un conjunto de opciones en lenguaje natural frente a un estado y una pregunta, devolviendo una probabilidad por opción, en una sola pasada.

La arquitectura subyacente es un transformer de aproximadamente 4.000 millones de parámetros, con una cabeza de decisión independiente denominada set-attention (8 cabezas, FFN 2048, proyecciones a 512 dimensiones). Es relevante porque permite ejecutar un modelo de este tamaño únicamente con ONNX Runtime, NumPy, `tokenizers` y `safetensors`, sin PyTorch ni Transformers, lo que simplifica el despliegue en entornos ligeros. El modelo es solo de texto: la torre de visión del original no está incluida en este grafo.

El repositorio ocupa 4,66 GB y emplea cuantización de solo pesos a 8 bits simétrica con bloque de 32. La versión cuantizada conserva la cabeza de decisión en float32 y la temperatura de calibración sin ajustar, por lo que las probabilidades deben interpretarse como ranking más que como probabilidades calibradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5-4B + cabeza de decisión set-attention (8 cabezas, FFN 2048) |
| Parametros totales | Aproximadamente 4.000 millones (modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX Q8: solo pesos, 8 bits, simétrica, bloque de 32 |
| Idiomas soportados | No disponibles |
| Licencia | MIT (pesos fuente); modelo base Qwen3.5-4B bajo Apache-2.0 |
| Formato de pesos | ONNX (opset 21) con datos externos `backbone_q8.data-00/-01/-02`, más `decision_head.safetensors` (float32) y `tokenizer.json` |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura transformer de Qwen3.5-4B, con dimensión oculta de 2560 (deducible de la forma de salida `[branches, 2560]`). Sobre esta base se añade una cabeza de decisión denominada set-attention que opera sobre las características de la pregunta y de las opciones. La pregunta se obtiene como la media de `question_features` entre todas las ramas; las opciones usan `option_features`. La cabeza proyecta ambas a 512 dimensiones, suma la pregunta a cada opción y aplica dos bloques de set-attention con pre-norm, 8 cabezas y FFN de 2048. Finalmente, puntúa cada opción con un producto bilineal de dos proyecciones de compatibilidad dividido por la raíz cuadrada de 512, y aplica softmax con temperatura 1.0. La cabeza es independiente del orden de las opciones.

El proceso de serialización (`serializer-v1`, sin token BOS) construye, para cada opción, una rama de identificadores de token con la estructura `<STATE>{state}</STATE>\n<QUESTION>{instructions}</QUESTION>\n<OPTION><NAME>{name}</NAME><CRITERIA>{description}</CRITERIA></OPTION>`, segmentando cada parte sin tokens especiales. El grafo recibe `input_ids` con padding a la derecha mediante `<|endoftext|>` (id 248044), junto con los índices `question_end` y `option_end`. Cada rama recalcula el prefijo compartido, sin estado compartido entre ramas. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades
- Puntuación de opciones en lenguaje natural: devuelve una probabilidad por opción dado un estado y una pregunta.
- Tres tipos de petición: `choice` (elegir una opción), `noul` (sí/no con opciones False y True) y `score` (niveles de 0 a n-1 leídos como una expectativa).
- Ranking de texto independiente del orden de las opciones gracias a la cabeza set-attention.
- Procesamiento en una sola pasada de todos los candidatos.
- Ejecución con ONNX Runtime, NumPy, `tokenizers` y `safetensors` sin dependencias de PyTorch ni Transformers.
- Capacidades multilingües: no disponibles.
- Capacidades de visión: no soportadas (la torre de visión no forma parte de este grafo).
- Tool calling y razonamiento agéntico: no disponibles / no documentados.

## Casos de uso
- Selección de siguiente acción en agentes robóticos: el modelo evalúa opciones como "colocar la taza bajo el grifo" frente a "abrir la nevera" dado el estado y el objetivo, y devuelve la opción más probable, tal como se muestra en el ejemplo de la model card.
- Sistemas de recomendación con ranking de candidatos: ordenar un conjunto de respuestas o productos escribiendo cada uno como opción con nombre y descripción; la cabeza set-attention produce puntuaciones consistentes sin depender del orden.
- Toma de decisiones binarias automatizadas: uso del tipo `noul` para validar o rechazar acciones en flujos de trabajo, obteniendo la probabilidad de True.
- Evaluación de calidad con escala gradual: uso del tipo `score` para asignar niveles 0 a n-1 y leer la expectativa como puntuación continua en tareas de moderación o filtering.
- Despliegue en entornos sin PyTorch: integrar el modelo en servicios que solo pueden instalar ONNX Runtime y NumPy, reduciendo el peso de dependencias.
- Arbitraje de salidas entre modelos: puntuar múltiples respuestas generadas por otros modelos frente a un mismo estado y pregunta para seleccionar la más adecuada.
- Sistemas de decisión offline o en el borde: los ficheros de pesos externos están divididos para no superar 2 GiB cada uno, lo que facilita la distribución y el almacenamiento.

## Benchmarks y rendimiento
Los únicos datos publicados en la model card provienen del modelo original (no de esta conversión, que conserva cabeza y temperatura sin cambios) sobre el benchmark MMDM:

| Métrica | LightDecision-1 4B | Alternativa de tamaño similar |
|---|---|---|
| Soft Brier score (menor es mejor) | 0,3442 | 0,1564 |
| Precisión single-select | 60,72 | No disponible |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni similares en la información disponible para esta conversión.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 4,66 GB; en inferencia se necesita cargar los pesos cuantizados Q8 (alrededor de 4,4 GB) más la cabeza float32 (~38 MB) y el tokenizador (~20 MB), además de memoria para activaciones. Se estima un consumo de VRAM en torno a 5-6 GB, aunque no se proporcional una cifra oficial.
- GPU recomendadas: no disponibles en la documentación; por tamaño encaja en tarjetas con 8 GB o más de VRAM.
- GPU de consumo: cabe previsiblemente en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; encajar en GPUs de 6 GB dependerá de la longitud de las ramas.
- Opciones de despliegue: ONNX Runtime (>=1.20) con NumPy, `tokenizers` y `safetensors`; se incluye `lightdecision_runner.py` como runner de referencia. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles. Cada rama recalcula el prefijo compartido, lo que incrementa el coste con el número de opciones.

## Comparativa con modelos similares
No se dispone de información suficiente para construir una comparativa detallada con alternativas concretas. La única referencia disponible en la model card es una "alternativa de tamaño similar" con Soft Brier 0,1564 frente a 0,3442, sin identificar el modelo. Alternativas genéricas de ranking de texto como cross-encoders de 4B podrían valorarse, pero no hay datos en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LightDecision-1 4B ONNX Q8 | ~4B | No disponible | MIT (Apache-2.0 base) | ONNX, Hugging Face |
| Alternativa de tamaño similar (sin identificar) | Similar | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Las probabilidades están mal calibradas: el Brier score suave de 0,3442 frente a 0,1564 de una alternativa es peor; además se incluye una temperatura de calibración sin ajustar (`"fitted": false`, temperatura 1.0). Deben usarse como ranking, no como probabilidad calibrada.
- Precisión single-select de 60,72 en MMDM, lo que indica errores frecuentes en la selección de la opción correcta.
- Modelo solo de texto: no admite imágenes; una petición que requiera imagen no puede responderse con esta compilación.
- Licencia de los pesos fuente: el repositorio original declara MIT en los metadatos pero no incluye fichero LICENSE; el texto MIT usado procede del repositorio de código de los autores (commit 0068f0b), con copyright 2026 LightDecision. El modelo base Qwen3.5-4B es Apache-2.0. Conviene revisar el NOTICE y ambas licencias antes de uso comercial.
- No es una conversión oficial ni cuenta con respaldo de los autores de LightDecision-1 ni de Qwen.
- Se debe mantener los ficheros `backbone_q8.data-00/-01/-02` en el mismo directorio que `backbone_q8.onnx`, ya que el grafo los referencia por nombre relativo.
- Cada rama recalcula el prefijo compartido, lo que puede penalizar el rendimiento con muchas opciones.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingüe consistente.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero al tratarse de un modelo de ranking, las salidas reflejan los sesgos del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/wluna2j/lightdecision-1-4b-onnx-q8
- Modelo fuente: https://huggingface.co/shenjunhao/lightdecision-1-4b
- Repositorio de código: https://github.com/LightDecision/lightdecision-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
