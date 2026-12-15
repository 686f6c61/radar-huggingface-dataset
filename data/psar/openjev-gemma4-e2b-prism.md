# psar/openjev-gemma4-e2b-prism

## Resumen

openjev-gemma4-e2b-prism es un modelo derivado de google/gemma-4-E2B-it, publicado por el usuario psar, que convierte el decodificador de texto de Gemma 4 en un motor de toma de decisiones con probabilidades calibradas en un único forward pass. En lugar de generar texto libre, responde preguntas estructuradas de tipo `noul` (verdadero/falso), `choice` (elección entre 2 y 255 opciones) y `score` (escala ordinal de 2 o más niveles) sobre un estado dado, devolviendo distribuciones de probabilidad y una medida de confianza derivada de la fórmula `(n * p_max - 1) / (n - 1)`.

El modelo tiene 4.628.655.140 parámetros totales, de los cuales 2,35 mil millones corresponden a la tabla de embeddings por capa de Gemma 4 (una simple búsqueda), lo que deja un núcleo efectivo de aproximadamente 2,3 mil millones de parámetros. Los pesos en bf16 ocupan 9,3 GB y el repositorio completo 21,9 GB. La innovación técnica principal es una máscara de atención estilo Prism (inspirada en Sarvam Prism): el bloque de estado y pregunta se lee de forma bidireccional, cada opción ve ese bloque y a sí misma pero nunca a las demás, todas las opciones arrancan en la misma posición y el token `<|flag|>` tras cada opción actúa como token de respuesta. Una cabeza lineal sobre esos flags produce un logit por opción y un softmax da las probabilidades.

Es relevante ahora porque ofrece una alternativa determinista y calibrada a los agentes basados en generación de texto para tareas de enrutamiento de herramientas, clasificación de intenciones y decisión multi-paso, con un coste de inferencia de un solo paso y sin dependencias de peft ni de código externo: el adaptador LoRA está fusionado en los pesos de Gemma 4 y el código del modelo (`modeling_openjev.py`, `configuration_openjev.py`) vive en el propio repositorio. La licencia es de solo investigación y uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con máscara de atención Prism y cabeza lineal de flags |
| Parametros totales | 4.628.655.140 (2,35B en tabla de embeddings por capa; ~2,3B efectivos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor menciona fp16 para T4 y fp32 para CPU) |
| Idiomas soportados | no disponible |
| Licencia | other (solo investigación y uso no comercial) |
| Formato de pesos | safetensors (con código custom en el repo: `modeling_openjev.py`, `configuration_openjev.py`) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un decoder de texto de Gemma 4, y le añade una máscara de atención de tipo Prism (inspirada en Sarvam Prism) que estructura la lectura de la petición: el bloque compuesto por el estado y la pregunta se procesa de forma bidireccional; cada opción candidata atiende a ese bloque y a sí misma, pero nunca a las opciones hermanas; todas las opciones se sitúan en la misma posición posicional; y el token `<|flag|>` que sigue a cada opción funciona como token de respuesta, viendo además los flags hermanos de su propia pregunta. Sobre esos flags se aplica una cabeza lineal que emite un logit por opción, y un softmax sobre los flags de una pregunta produce sus probabilidades. La confianza se calcula como `(n * p_max - 1) / (n - 1)`, siguiendo la convención de Jev.

El entrenamiento corresponde a la ejecución `sft-d2-02` (mejor checkpoint, paso 1800 de 3000), que parte de `sft-d2-01` y aplica SFT sobre datos v2 más la mezcla de tool-calls d2-02, con LoRA de rango 16 y entrenamiento distribuido DDP en 2xT4. La mezcla por peso de muestreo es 60% conjuntos de tool-call (When2Call, ToolACE, pares contrafactuales de When2Call y los conjuntos de function-calling) y 40% replay (datos v2 y filas de entrenamiento de DecisionBench de 4 tareas débiles). El adaptador LoRA está fusionado en los pesos de Gemma 4, de modo que el modelo se carga de forma autónoma sin checkout de OpenJev ni peft. El autor reporta equivalencia con el checkpoint de entrenamiento: en CPU con fp32 reproduce las probabilidades de `tools/eval_v2.py` con el mismo argmax en 40 filas, con diferencia máxima absoluta de 0,0055 (When2Call) y 0,0044 (DecisionBench), atribuida al redondeo de los pesos LoRA fusionados a bf16. Barajar las opciones cambia las probabilidades como máximo en 3e-7.

## Capacidades

- Decisión estructurada en un solo forward pass con tres tipos de pregunta: `noul` (verdadero/falso), `choice` (2 a 255 opciones) y `score` (escala ordinal de 2 o más niveles).
- Probabilidades calibradas por opción y medida de confianza derivada de `(n * p_max - 1) / (n - 1)`.
- Respuesta a varias preguntas dentro de una misma petición de forma conjunta.
- Invarianza al orden de las opciones (máscara Prism; variación máxima de 3e-7 al barajar).
- Soporte de procesamiento por lotes: `m.ask([r1, r2, ...])` responde un lote de peticiones.
- Enrutamiento de herramientas y function calling: distingue entre llamar a una herramienta, pedir información que falta, responder directamente o indicar que no se puede responder.
- Razonamiento multi-paso implícito en la formulación de estado y pregunta, sin generación de texto libre.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Enrutamiento de tool calling en agentes: dado un estado con las herramientas disponibles y el último mensaje del usuario, el modelo decide en un solo paso entre `call_tool`, `ask_for_missing_info`, `answer_directly` o `cannot_answer`, devolviendo probabilidades calibradas que permiten fijar umbrales de confianza antes de ejecutar la herramienta.
- Clasificación de intenciones en atención al cliente: con un estado que contiene el historial reciente y una pregunta de tipo `choice` sobre las categorías de la cola, el modelo asigna probabilidades a cada categoría en un único forward pass, lo que reduce la latencia frente a un LLM generativo.
- Evaluación de calidad con escala ordinal: usando preguntas de tipo `score` con leyendas del tipo `level0`, `level1`, etc., se puede puntuar la calidad de una respuesta, la relevancia de un documento o la severidad de un incidente con una distribución calibrada en lugar de un entero arbitrario.
- Filtrado y triaje de tickets de soporte: con preguntas `noul` binarias encadenadas (por ejemplo, "¿requiere intervención humana?", "¿es urgente?") el modelo produce probabilidades por criterio que se pueden combinar en una política de triaje determinista.
- Calibración de umbrales en pipelines de decisión: al devolver `confidence` y `probabilities`, el modelo permite implementar abstención selectiva cuando la confianza cae por debajo de un umbral, derivando a revisión humana en lugar de forzar una decisión.
- Enrutamiento de consultas en sistemas RAG: dado un estado con el contexto recuperado y la pregunta del usuario, el modelo puede elegir entre responder con el contexto, pedir más información o invocar una herramienta de búsqueda adicional.
- Evaluación de políticas de agente en entornos simulados: la invarianza al orden de opciones y las probabilidades calibradas facilitan comparar políticas y detectar sesgos posicionales en la selección de acciones.

## Benchmarks y rendimiento

| Evaluación (checkpoint original, `tools/eval_v2.py`) | sft-d2-02 | sft-d2-01 |
|---|---|---|
| DecisionBench held-out (7.172 filas, 43 tareas; in-family: se usó el split de entrenamiento de DecisionBench) | acc 0,771 | acc 0,764 |
| When2Call test (MCQ) | acc 0,590 | acc 0,568 |
| val-mix de la mezcla de entrenamiento de la ejecución | acc 0,853, nll 0,355 (mezcla d2-02) | acc 0,804, nll 0,487 (datos v2) |

Punto débil conocido: en When2Call test, el recall de `call_tool` es 0,171 (frente a 0,894 de `ask` y 0,761 de `cannot`). El modelo tiende a pedir un detalle cuando podría llamar directamente a la herramienta.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan 9,3 GB; en fp16 caben en una T4 (dtype de entrenamiento); en fp32 se necesitan aproximadamente 19 GB de RAM en CPU.
- GPU recomendadas: T4 con `dtype=torch.float16`; Ampere o posterior con `torch.bfloat16` y `device_map="cuda"`.
- Cabe en GPU de consumo: sí en tarjetas con al menos 10-12 GB de VRAM en bf16/fp16 (por ejemplo, RTX 3080/3090/4070 Ti/4080/4090); en tarjetas de 8 GB no cabe en bf16 sin cuantización adicional, que no está documentada.
- Opciones de despliegue: carga con `transformers>=5.17` (probado con 5.17.0) y `trust_remote_code=True`, con `torch` como única dependencia adicional. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El modelo responde en un único forward pass por pregunta, lo que reduce el coste frente a decodificación autoregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openjev-gemma4-e2b-prism | 4,63B (2,35B en embeddings; ~2,3B efectivos) | no disponible | Decisión estructurada con probabilidades calibradas en un forward pass | other (solo investigación y uso no comercial) | Hugging Face, revisiones `sft-d2-01` y `sft-d2-02` |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | Generación de texto instructiva | Apache-2.0 según su card | Hugging Face |
| Sarvam Prism | no disponible | no disponible | Máscara de atención bidireccional por opciones (referencia arquitectónica) | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: solo investigación y uso no comercial. Los datos de entrenamiento incluyen una fuente CC-BY-NC-4.0 (tickets de soporte al cliente) y filas de DecisionBench con licencias por fila, lo que impide el uso comercial del modelo aunque el modelo base Gemma 4 sea Apache-2.0.
- Sesgo de acción: en When2Call test el recall de `call_tool` es de solo 0,171, muy por debajo de `ask` (0,894) y `cannot` (0,761); el modelo pide información cuando podría invocar la herramienta.
- Evaluación in-family en DecisionBench: se usó el split de entrenamiento de DecisionBench, por lo que la accuracy de 0,771 en held-out puede estar inflada respecto a una evaluación completamente fuera de dominio.
- Riesgo de calibración degradada fuera de la distribución de entrenamiento: las probabilidades están calibradas sobre la mezcla de entrenamiento (nll 0,355 en val-mix) y no hay datos de calibración en dominios nuevos.
- Dependencia de código custom: requiere `trust_remote_code=True` y `transformers>=5.17`; el código del modelo (`modeling_openjev.py`, `configuration_openjev.py`) se ejecuta desde el repositorio, lo que implica revisión de seguridad antes de producción.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que limita el dimensionamiento de estados largos en producción.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe más allá de la del modelo base.
- La revisión por defecto (`main`) sirve `sft-d2-01`; para usar la última versión hay que cargar explícitamente `revision="sft-d2-02"`.
- Diferencia de probabilidades de hasta 0,0055 respecto al checkpoint de entrenamiento por el redondeo de los pesos LoRA fusionados a bf16; en aplicaciones sensibles a umbrales conviene validar la calibración en el entorno de destino.

## Enlaces

- Hugging Face: https://huggingface.co/psar/openjev-gemma4-e2b-prism
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Notebook en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/psar/openjev-gemma4-e2b-prism/blob/sft-d2-02/notebook.ipynb
- Notebook en Kaggle: https://kaggle.com/kernels/welcome?src=https://huggingface.co/psar/openjev-gemma4-e2b-prism/blob/sft-d2-02/notebook.ipynb
- Referencias citadas en los tags del repositorio (arXiv): 2409.00920, 2003.04807, 2505.11475, 2209.00840, 2607.02770, 2305.20050, 2501.08328
