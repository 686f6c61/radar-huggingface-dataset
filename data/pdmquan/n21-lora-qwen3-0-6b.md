# pdmquan/n21-lora-qwen3-0.6b

## Resumen

n21-lora-qwen3-0.6b es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen3-0.6B de Alibaba. Lo desarrolla el usuario pdmquan en el contexto de "LAB 21", un experimento que compara el ajuste fino supervisado con LoRA frente al mejor prompting posible sobre el modelo base. El adaptador está especializado en una única tarea: emitir llamadas a herramientas (tool calls) en formato JSON para seis operaciones de una empresa ficticia llamada LogiX-VN, con todos los datos de entrenamiento sintéticos.

El problema que aborda es concreto: un modelo pequeño de 0,6 mil millones de parámetros, sin ajuste, apenas resuelve tareas de tool calling multi-paso (pass^3 de 0,27 con few-shot). Tras el ajuste LoRA, el mismo modelo alcanza un pass^3 de 0,88 en zero-shot, reduciendo además el consumo de tokens por tarea resuelta de 13.283 a 3.600. Es relevante porque demuestra que un adaptador de bajo rango, entrenado con recursos mínimos (una GPU T4 de Kaggle, una época, 1.040 filas de decisión), puede transformar el comportamiento de un modelo muy pequeño en un dominio acotado.

El adaptador mantiene la licencia Apache 2.0 del modelo base Qwen3-0.6B y se distribuye tanto en formato PEFT (safetensors) como en un GGUF fusionado y cuantizado a Q4_K_M para su uso con llama.cpp. El repositorio ocupa 0,4 GB y los pesos del adaptador suman 596.049.920 parámetros según el recuento de safetensors del modelo base asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA de bajo rango |
| Parametros totales | 596.049.920 (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | GGUF Q4_K_M (396,7 MB) y f16; adaptador PEFT en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (modelo fusionado) |

Configuracion del adaptador LoRA: r=16, alpha=32, dropout 0,05, aplicado a todas las capas lineales (all-linear).

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. La técnica es LoRA con rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales. El entrenamiento se realizó durante una época con learning rate 2e-4 y scheduler coseno, batch efectivo de 8, en precisión fp16 sobre una GPU T4 de Kaggle.

Los datos de entrenamiento son 1.040 filas de decisión de trayectorias sintéticas de LogiX-VN (empresa ficticia, datos 100% sintéticos). La pérdida se calcula únicamente sobre el bloque final de tool call de cada fila, aproximadamente el 3% de los tokens, lo que concentra el aprendizaje en el formato de salida deseado. La partición train/dev se hizo por task_id para evitar filtración entre tareas. El contrato A del experimento exige invocar seis herramientas de operaciones en formato JSON. Los detalles completos de entrenamiento están en `train_meta.json` del repositorio.

## Capacidades

- Generación de tool calls en formato JSON para seis operaciones del contrato LogiX-VN, con etiquetas tool_call y delimitadores de fin de turno.
- Ejecución de tareas multi-paso de decisión: el modelo decide qué herramienta invocar en cada paso de una trayectoria.
- Funcionamiento en zero-shot para el contrato entrenado, sin necesidad de ejemplos few-shot en el prompt.
- Formato conversacional con plantilla de chat incluida en el GGUF.
- Capacidades generales de generación de texto y razonamiento heredadas del modelo base Qwen3-0.6B (no evaluadas específicamente en esta ficha).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo thinking específicas en la información disponible.

## Casos de uso

- Automatización de flujos de operaciones internos: el adaptador puede gestionar la selección y emisión de llamadas a las seis herramientas del contrato LogiX-VN en un pipeline de backoffice, sustituyendo reglas heurísticas por un modelo que decide la herramienta y sus argumentos en JSON.
- Enrutamiento de peticiones a APIs: dado un mensaje de usuario, el modelo genera la llamada JSON a la operación correspondiente, apto para integrarse como capa de decisión entre un chatbot y un conjunto acotado de endpoints.
- Prototipado rápido de agentes en entornos con recursos limitados: al caber en una GPU de consumo y en GGUF Q4_K_M de 396,7 MB, permite desplegar un agente de tool calling en local para demos y pruebas de concepto.
- Evaluación de técnicas de ajuste: sirve como caso de referencia reproducible (configuración LoRA, datos sintéticos, métrica pass^3) para comparar SFT con LoRA frente a prompting sobre modelos pequeños.
- Despliegue en el borde o en entornos sin GPU dedicada: la versión GGUF con llama.cpp permite ejecutar el modelo en CPU o en GPUs modestas con latencia aceptable para tareas de decisión acotadas.
- Generación de datos sintéticos de tool calling: el adaptador puede utilizarse para producir trayectorias etiquetadas que alimenten el entrenamiento o la evaluación de modelos mayores en el mismo dominio.
- Sustitución de prompts few-shot largos: al resolver el contrato en zero-shot, reduce el coste por consulta y el consumo de tokens (3.600 frente a 13.283 tokens por tarea resuelta), útil en sistemas con límites de contexto o de coste.

## Benchmarks y rendimiento

Resultados publicados en la model card (60 tareas de dev, k=3, temperatura 0,7):

| Modelo / configuración | Estrategia | pass^3 | Tokens por tarea resuelta |
|---|---|---|---|
| Qwen3-0.6B base | few-shot (mejor prompt) | 0,27 | 13.283 |
| + adaptador n21 | zero-shot | 0,88 | 3.600 |
| Regresión SQL (contrato no entrenado) | few-shot | 0,17 → 0,28 | no disponible |

Resultados de la exportación GGUF (30 tareas de dev, k=3, vía `llama-server --jinja`):

| Formato | pass^3 |
|---|---|
| HF antes de exportar | 0,90 |
| GGUF f16 | 0,87 |
| GGUF Q8_0 | 0,87 |
| GGUF Q4_K_M | 0,83 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,6B en fp16 ocupa aproximadamente 1,2 GB de pesos; el adaptador LoRA añade una fracción mínima. En GGUF Q4_K_M el fichero pesa 396,7 MB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para fp16; una T4 (16 GB) fue suficiente para el entrenamiento. Para producción a baja escala, una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: transformers + peft (adaptador), llama.cpp / llama-server con `--jinja` para el GGUF, y potencialmente Ollama importando el GGUF. vLLM y TGI son compatibles con el modelo base, aunque no se documentan pruebas con el adaptador en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El ahorro de tokens por tarea (de 13.283 a 3.600) reduce el coste computacional por tarea resuelta en aproximadamente un 73%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | pass^3 tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| n21-lora-qwen3-0.6b (este) | 0,6B (+LoRA r=16) | no disponible | 0,88 (zero-shot, dominio LogiX-VN) | apache-2.0 | Hugging Face |
| Qwen3-0.6B base | 0,6B | no disponible | 0,27 (few-shot, dominio LogiX-VN) | apache-2.0 | Hugging Face |
| Qwen3-1.7B base | 1,7B | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |

La comparación directa con otros adaptadores de tool calling para modelos de 0,6B no está disponible en la información proporcionada. El dato más relevante es la mejora interna frente al modelo base con el mejor prompting few-shot (0,27 → 0,88 pass^3).

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado para un único contrato (seis herramientas de LogiX-VN) con datos sintéticos; su rendimiento fuera de ese dominio no está garantizado.
- La regresión SQL muestra una mejora marginal en un contrato no entrenado (0,17 → 0,28), lo que indica transferencia limitada a otras tareas de tool calling.
- Riesgo de alucinación en la selección de herramientas y argumentos fuera de la distribución de entrenamiento; no se han publicado evaluaciones de robustez ante entradas adversarias.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del modelo base Qwen3-0.6B, hereda los sesgos de sus datos de preentrenamiento, no documentados aquí.
- Idiomas soportados no especificados; el entrenamiento se realizó sobre datos sintéticos presumiblemente en un único idioma no declarado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo base Qwen3-0.6B tiene sus propios términos que deben respetarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- La pérdida se calculó solo sobre el bloque de tool call (~3% de los tokens), lo que puede degradar capacidades generales del modelo base en texto libre; no se documenta una evaluación de olvido catastrófico.
- El GGUF Q4_K_M pierde algo de precisión frente a f16 (pass^3 0,83 frente a 0,87), a considerar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pdmquan/n21-lora-qwen3-0.6b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio PEFT: https://github.com/huggingface/peft
- llama.cpp (conversión y cuantización GGUF): https://github.com/ggml-org/llama.cpp
