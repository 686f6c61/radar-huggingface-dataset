# qualcomm-ai-hub-community/Qwen3.5-4B-NPU-fraQtl

## Resumen

Qwen3.5-4B-NPU-fraQtl es una cuantización Q4_0 en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el contribuidor fraQtl a través de la organización qualcomm-ai-hub-community. El objetivo del artefacto no es mejorar el modelo base, sino producir una cuantización de 4 bits que mantenga una fidelidad superior al modelo original en bf16 y que sea ejecutable íntegramente en la NPU Hexagon de los SoC Snapdragon (Qualcomm), un escenario de despliegue en el dispositivo (edge/on-device) donde el tipo de dato y el tamaño de cada tensor condicionan si una operación cae o no en la NPU.

El modelo base Qwen3.5-4B es un transformer denso de aproximadamente 4.205.751.296 parámetros (4,2 mil millones), orientado a generación de texto, razonamiento, código y uso de herramientas. Esta variante se distribuye como un único archivo GGUF de 2.583.180.384 bytes (unos 2,58 GB) en cuantización Q4_0, con un tamaño de repositorio de 7,8 GB repartido entre versiones del archivo. La licencia del artefacto es Apache 2.0, heredada del modelo base.

La relevancia actual del artefacto es metodológica: el autor publica métricas de fidelidad (divergencia KL frente a bf16), de comportamiento en tool calling (BFCL v4 live) y de exactitud (MMLU-Pro, GSM8K, IFEval, EvalPlus) comparando su cuantización contra la de unsloth y contra el original. Es, por tanto, una ficha útil para quien necesite desplegar un modelo de 4B en un terminal Snapdragon y quiera elegir el archivo GGUF con menor degradación medible en llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-4B; detalles internos de capas y atención no disponibles en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (archivo principal y variante "decline"); el repositorio incluye versiones v1, v2 y decline |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del archivo principal 2.583.180.384 bytes |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un reentrenamiento. El modelo base Qwen/Qwen3.5-4B se convierte a GGUF en tipo Q4_0, un esquema de cuantizacion por bloques de 4 bits ampliamente soportado por llama.cpp y por el backend Hexagon de Qualcomm. El autor indica que todos los tipos de dato empleados estan soportados por Hexagon y que la inferencia se ejecuta con "cada operacion en la NPU" del Snapdragon 8 Elite Gen 5, lo que implica que la eleccion de tipos no es solo una cuestion de tamano sino de compatibilidad con el acelerador.

El trabajo tecnico diferencial es la calibracion de la cuantizacion. La model card menciona el uso de una matriz de importancia (tag "imatrix") y una correccion de escala aplicada a la version v1 para generar el archivo "decline". El autor reporta que su Q4_0 queda un 37,8 % mas cerca del bf16 en texto de tarea (instrucciones y tool calling) y un 28,4 % mas cerca en texto general que el Q4_0 estandar de unsloth, con 41.024 bytes menos de tamano. Frente a AutoRound Q4_0 de Intel, mejora un 20,5 % en tarea y un 3,4 % en general. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, etapas de RLHF/DPO), por lo que deben consultarse en la model card de Qwen/Qwen3.5-4B.

## Capacidades

- Generacion de texto conversacional y de instrucciones, con pipeline declarado text-generation.
- Razonamiento y conocimiento general, medido con MMLU-Pro (45,55 en la cuantizacion, 46,82 en el original bf16).
- Matematicas de nivel escolar, medido con GSM8K (93,10 en la cuantizacion, 92,95 en el original).
- Generacion de codigo, medido con HumanEval+ (75,61) y MBPP+ (62,91).
- Seguimiento de instrucciones con formato estricto, medido con IFEval prompt strict (80,96).
- Tool calling / function calling: evaluado con la suite oficial BFCL v4 live (2.251 prompts), incluyendo llamadas simples, multiples, paralelas y paralelas multiples, ademas de los subconjuntos de irrelevancia (saber cuando no llamar) y relevancia.
- Modo "thinking" desactivable: todas las evaluaciones reportadas se hicieron con thinking off, lo que confirma que el modelo base expone un modo de razonamiento explicito controlable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y otras modalidades: no disponibles; el pipeline declarado es exclusivamente de texto.

## Casos de uso

- Asistentes de voz y texto en el propio terminal: el archivo de 2,58 GB en Q4_0 esta pensado para ejecutarse integramente en la NPU Hexagon de un Snapdragon 8 Elite Gen 5, lo que permite un asistente conversacional local sin enviar datos a la nube y con consumo energetico bajo frente a ejecucion en CPU/GPU.
- Agentes con llamadas a herramientas en aplicaciones moviles: el modelo conserva 1.063 llamadas correctas en BFCL v4 live (frente a 1.048 del bf16) y mejora en 48 respuestas la capacidad de saber cuando no invocar una herramienta respecto al Q4_0 de unsloth, lo que reduce acciones erroneas en flujos de automatizacion.
- Automatizacion de tareas ofimaticas en el dispositivo: con GSM8K en 93,10 y buen seguimiento de instrucciones (IFEval 80,96), es adecuado para extraer datos, rellenar formularios o resumir documentos localmente sin conexion.
- Asistencia a la programacion en entornos con recursos limitados: HumanEval+ 75,61 y MBPP+ 62,91 permiten autocompletado y generacion de fragmentos de codigo en portatiles ARM o dispositivos empotrados donde no cabe un modelo mayor.
- Clasificacion y enrutado de consultas en pipelines de atencion al cliente: la ventana de contexto no esta documentada, pero el modelo puede gestionar turnos conversacionales y decidir entre responder o derivar a otra herramienta, funcion evaluada en el subconjunto de irrelevancia de BFCL.
- Prototipado de agentes multi-paso en investigacion: al ser Apache 2.0 y estar en GGUF, se puede desplegar con llama.cpp en cualquier maquina para validar flujos de razonamiento y tool calling antes de pasar a un modelo mayor.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica divergencias KL, resultados de BFCL y de exactitud por archivo, lo que lo convierte en un material de referencia para estudiar el impacto de Q4_0, IQ4_NL y Q4_K_S en modelos de 4B.

## Benchmarks y rendimiento

Tool calling, BFCL v4 live completo (2.251 prompts), greedy, thinking off:

| Archivo | Bytes | Total | Llamadas correctas | Sabe cuando no llamar | Respuestas del original rotas |
|---|---|---|---|---|---|
| Original bf16 (Qwen/Qwen3.5-4B) | no disponible | 1.751 | 1.048 | 691 | no aplica |
| unsloth Q4_0 | 2.583.221.408 | 1.681 | 1.063 | 606 | 148 |
| fraQtl Q4_0 v2 (este repo) | 2.583.180.384 | 1.729 | 1.063 | 654 | 89 |
| fraQtl Q4_0 decline | 2.583.180.384 | 1.753 | 1.054 | 687 | no disponible |

Exactitud (greedy, thinking off), medidas sobre el archivo v1 con correccion de escala:

| Benchmark | fraQtl Q4_0 | unsloth Q4_0 | Original bf16 |
|---|---|---|---|
| MMLU-Pro (12.032) | 45,55 | 45,23 | 46,82 |
| GSM8K (1.319) | 93,10 | 92,95 | 92,95 |
| IFEval prompt strict (541) | 80,96 | 80,59 | 83,18 |
| HumanEval+ (164) | 75,61 | 73,78 | 78,66 |
| MBPP+ (399) | 62,91 | 60,65 | 61,90 |

Fidelidad frente a bf16 (divergencia KL sobre 144 ventanas, menor es mejor):

| Archivo | Bytes | KL tarea | KL general |
|---|---|---|---|
| unsloth Q4_0 | 2.583.221.408 | 0,04641 | 0,02874 |
| AutoRound 0.16.1 Q4_0 (Intel) | 2.611.782.976 | 0,03634 | 0,02130 |
| fraQtl Q4_0 v1 | 2.583.180.384 | 0,02888 | 0,02058 |
| unsloth IQ4_NL | 2.579.944.608 | 0,03276 | 0,01908 |
| unsloth Q4_K_S | 2.590.430.368 | 0,02842 | 0,01729 |

El autor indica que las diferencias de exactitud frente a unsloth Q4_0 no son estadisticamente significativas (los intervalos de confianza del 95 % cruzan cero en MMLU-Pro, GSM8K, IFEval, HumanEval+ y MBPP+). La mejora significativa se concentra en tool calling: +48 puntos totales en BFCL v4 live con limite inferior unilateral del 95 % de +25,3, y +48 en el subconjunto de saber cuando no llamar con limite inferior de +31,8.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q4_0 ocupa 2,58 GB, por lo que necesita al menos unos 3 GB de memoria libre para pesos mas buffers de contexto; el modelo base en bf16 requeriria aproximadamente 8,4 GB solo en pesos.
- Acelerador objetivo: NPU Hexagon del Snapdragon 8 Elite Gen 5, con todas las operaciones ejecutandose en la NPU segun el autor. El rendimiento reportado es "la misma velocidad" que el Q4_0 de unsloth en ese SoC.
- GPU de escritorio: al ser GGUF, puede ejecutarse en llama.cpp sobre GPU consumer; un modelo de 4B en Q4_0 cabe holgadamente en una RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores. Para el bf16 harian falta 16 GB o mas (RTX 4080/4090, A100, H100).
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) en el caso general; en el dispositivo, el runtime de Qualcomm AI Hub con backend Hexagon. vLLM y TGI no soportan GGUF Q4_0 de forma nativa, por lo que no son la via recomendada para este archivo.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo afirma paridad de velocidad con unsloth Q4_0 en la NPU del Snapdragon 8 Elite Gen 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | BFCL v4 live (total) | Licencia |
|---|---|---|---|---|---|
| fraQtl Qwen3.5-4B Q4_0 (este repo) | 4,2 mil millones | no disponible | GGUF Q4_0, 2,58 GB | 1.729 (v2) / 1.753 (decline) | Apache 2.0 |
| Qwen/Qwen3.5-4B (original) | 4,2 mil millones | no disponible | safetensors bf16 | 1.751 | Apache 2.0 |
| unsloth/Qwen3.5-4B-GGUF Q4_0 | 4,2 mil millones | no disponible | GGUF Q4_0, 2,58 GB | 1.681 | Apache 2.0 |
| AutoRound 0.16.1 Q4_0 (Intel) | 4,2 mil millones | no disponible | GGUF Q4_0, 2,61 GB | no disponible | Apache 2.0 |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes con el mismo tamano. Frente a las alternativas de cuantizacion, el archivo de fraQtl es el que mas se acerca al bf16 en tool calling entre las versiones Q4_0, mientras que unsloth Q4_K_S e IQ4_NL logran menor divergencia KL en texto general a costa de un tamano ligeramente distinto y, en el caso de IQ4_NL, de un peor resultado en texto de tarea.

## Limitaciones y advertencias

- La model card declara `inference: false` en los metadatos, lo que indica que el autor no garantiza el funcionamiento en todos los entornos; la validacion se circumscribe al Snapdragon 8 Elite Gen 5 con backend Hexagon.
- Las mejoras de exactitud frente a unsloth Q4_0 no son estadisticamente significativas; solo la mejora en tool calling (especialmente en saber cuando no llamar) supera el umbral de significacion reportado.
- Existen tres archivos con comportamiento distinto (v1, v2 y decline). El archivo decline obtiene mejor total en BFCL (1.753 frente a 1.729) pero hace menos llamadas correctas; elegir uno u otro altera el comportamiento del agente.
- La longitud de contexto, los idiomas soportados y la composicion del entrenamiento del modelo base no estan disponibles en la informacion proporcionada; no deben asumirse valores.
- Riesgo de alucinacion inherente a un modelo de 4,2 mil millones de parametros: MMLU-Pro en 45,55 frente a 46,82 del bf16 indica una perdida moderada de conocimiento factual tras la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener terminos adicionales que deben verificarse en su propia model card antes de desplegar en produccion.
- El rendimiento en NPU depende de que todos los tipos de dato esten soportados por Hexagon; cambiar de SoC o de version del runtime puede degradar la velocidad o forzar caidas a CPU.
- No se han publicado datos de latencia, throughput ni consumo energetico, por lo que las estimaciones de produccion deben medirse en el dispositivo concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Qwen3.5-4B-NPU-fraQtl
- Repositorio canonico del contribuidor: https://huggingface.co/fraQtl/Qwen3.5-4B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizacion de referencia (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Qualcomm AI Hub: https://aihub.qualcomm.com
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
