# yasinyaman/toolrank-heads-qwen3-emb-8b

## Resumen

CallBus heads v0.1 para Qwen3-Embedding-8B es un adaptador ligero de recuperación de herramientas (tool retrieval) publicado por yasinyaman bajo el paraguas del proyecto CallBus. No es un modelo generativo: son dos cabezas MLP entrenadas que se montan sobre los embeddings de frase de Qwen3-Embedding-8B para puntuar la relevancia entre una petición de un agente y la documentación de una herramienta MCP u OpenAPI. El problema que resuelve es concreto: dado un catálogo de miles de herramientas, seleccionar la correcta para una solicitud en lenguaje natural antes de que el agente la invoque.

La arquitectura es un esquema de dos torres asimétricas: una cabeza de estado procesa la petición y una cabeza de acción procesa la herramienta; cada una calcula `x + MLP(x)` sobre el vector de 4096 dimensiones del backbone, normaliza en L2 y la puntuación final es el coseno entre ambos vectores. Las cabezas se inicializan como identidad, de modo que el entrenamiento solo añade una corrección sobre el modelo base congelado. El conjunto suma 29,9 millones de parámetros y se distribuye como fichero NumPy de 59,8 MB en float16, sin dependencia de PyTorch en inferencia.

Es relevante porque ataca un cuello de botella práctico de los agentes basados en MCP: la selección de herramientas a escala. Frente a Qwen3-Embedding-8B sin adaptar, las cabezas suben NDCG@10 en ToolRet de 51,11 a 54,03 y Recall@5 en LiveMCPBench de 50,82 a 53,03, con un coste de entrenamiento de minutos gracias a la caché de vectores del backbone congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos cabezas MLP skip (`x + MLP(x)`, 4096 → 1536 → 1536 → 4096, GELU, LayerNorm) sobre embeddings de Qwen3-Embedding-8B; puntuación por coseno |
| Parametros totales | 29,9 M (ambas cabezas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (`truncate_prompt_tokens`), heredada del backbone |
| Tipos de cuantizacion | Pesos exportados en float16; el backbone admite bf16 o FP8 (vLLM `--quantization fp8`) |
| Idiomas soportados | Inglés únicamente (peticiones y textos de herramientas) |
| Licencia | Apache-2.0 (los datos de entrenamiento no declaran licencia) |
| Formato de pesos | NumPy `.npz` (float16, `allow_pickle=False`); checkpoint origen en torch `.pt` |

## Arquitectura y entrenamiento

El adaptador no modifica el backbone: Qwen3-Embedding-8B permanece congelado y aporta un vector de 4096 dimensiones por texto mediante last-token pooling con normalización L2. Sobre ese vector actúan dos cabezas independientes con estructura residual: la de estado codifica la petición del agente y la de acción codifica la documentación de la herramienta (para herramientas MCP y OpenAPI ingeridas, el JSON con `server`, `name`, `description` e `inputSchema`). Al inicializarse como identidad, el ajuste fino solo aprende una corrección sobre la representación original.

El entrenamiento usa 206.000 pares petición-herramienta de `mangopy/ToolRet-Training-20w`, descartando los pares cuya petición coincide con alguna del benchmark ToolRet para evitar fuga de datos. El objetivo es InfoNCE con negativos in-batch exclusivamente; los negativos minados del dataset, que según el autor cuestan hasta 10 puntos, no se emplearon. La optimización usa lr 1e-5, batch 512 y 5 épocas, seleccionando la época 4 sobre pares retenidos. Como los vectores del backbone se leen de caché, el entrenamiento completo tarda minutos. La inferencia en NumPy reproduce el checkpoint torch con coseno de proyección ≥ 0,999999 y solapamiento top-10 ≥ 99,89 % en los tres conjuntos evaluados.

## Capacidades

- Recuperación de herramientas MCP y OpenAPI a partir de una petición en lenguaje natural.
- Puntuación por similitud coseno entre petición y documentación de herramienta, apta para ranking de catálogos grandes (hasta decenas de miles de herramientas).
- Integración con el formato de instrucción `Instruct: {instruction}\nQuery: {request}`; la instrucción por defecto es `Given an agent's request for a tool, retrieve the MCP tool that fulfills it.`
- Ejecución sin PyTorch mediante `callbus.adapters.heads_np.NumpyHeads`.
- Compatibilidad con backbone servido en bf16 o FP8 con degradación mínima (ToolRet 53,94 / 47,27, LiveMCPBench 53,48, MCP-Zero 79,51 en FP8).
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling directo ni modo thinking: es exclusivamente un componente de recuperación.

## Casos de uso

- Selección de herramientas en agentes MCP: antes de que el planificador decida qué invocar, las cabezas filtran un catálogo de miles de servidores MCP y devuelven el top-k relevante, reduciendo el número de herramientas que entran en el contexto del LLM.
- Enrutamiento en pasarelas de herramientas (tool gateways): un proxy que expone cientos de APIs OpenAPI puede usar las cabezas para mapear la intención del usuario a un endpoint concreto antes de construir la llamada.
- Construcción de pipelines RAG sobre documentación de APIs: indexar los esquemas `inputSchema` de cada herramienta y recuperar los candidatos más probables para un caso de uso dado.
- Evaluación y monitorización de catálogos: medir la calidad de las descripciones de herramientas detectando aquellas que no se recuperan para peticiones que deberían activarlas.
- Asistentes de desarrollo con MCP: un IDE o CLI que conecta varios servidores MCP puede usar el adaptador para decidir qué servidor consultar según la tarea del desarrollador.
- Sistemas multiagente con reparto de responsabilidades: asignar la petición al subagente o herramienta adecuada en función de la similitud semántica con su documentación, con latencia baja al ser solo una pasada por el backbone más dos MLP pequeñas.

## Benchmarks y rendimiento

| Modelo | ToolRet NDCG@10 (micro / cat-macro) | LiveMCPBench Recall@5 | MCP-Zero top-1 |
|---|---:|---:|---:|
| Qwen3-Embedding-8B | 51,11 / 46,54 | 50,82 | 78,19 |
| + cabezas (torch `.pt`) | 54,03 / 47,14 | 53,03 | 79,87 |
| + cabezas (`.npz` NumPy) | 54,03 / 47,13 | 53,03 | 79,87 |

Contexto de los conjuntos: ToolRet tiene 44.453 herramientas y 7.961 consultas; LiveMCPBench, 525 herramientas y 94 tareas; MCP-Zero, 2.792 herramientas con una petición escrita por LLM por herramienta. En los dos últimos el nombre del servidor aparece en el texto de la herramienta. Todas las cifras son con instrucción.

## Requisitos de hardware

- El adaptador en sí ocupa 59,8 MB en float16 y se ejecuta en CPU sin problema; el coste real está en el backbone Qwen3-Embedding-8B.
- Backbone en bf16: aproximadamente 16 GB de VRAM solo para pesos, más overhead de activaciones y caché KV; encaja en una RTX 4090 (24 GB) con margen ajustado y en A100/H100 sin problema.
- Backbone en FP8: reduce el requisito a unos 8-9 GB de VRAM, lo que permite ejecución en GPUs consumer de gama alta (RTX 4080/4090) y en L4/L40S.
- Despliegue recomendado: vLLM sirviendo el backbone como endpoint de embeddings (`--quantization fp8` opcional) y callbus en cliente, que carga las cabezas desde `.npz`.
- Alternativas: cualquier servidor compatible con la API de embeddings de OpenAI; las cabezas se aplican fuera del servidor, en el proceso de callbus.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se describe como de minutos gracias a la caché de vectores.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | ToolRet NDCG@10 | Licencia | Formato |
|---|---|---:|---|---:|---|---|
| CallBus heads + Qwen3-Embedding-8B | Adaptador de recuperación | 29,9 M (cabezas) + 8B (backbone) | 8192 | 54,03 / 47,13 | Apache-2.0 (datos sin licencia) | `.npz` |
| Qwen3-Embedding-8B | Modelo de embeddings | 8B | 8192 | 51,11 / 46,54 | Apache-2.0 | safetensors |
| CallBus heads sin adaptador (backbone por defecto `callbus-emb-v0.2`) | Modelo de embeddings de CallBus | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de otros adaptadores de tool retrieval comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con inglés: peticiones y textos de herramientas en otros idiomas no están cubiertos.
- Las cabezas solo encajan con los vectores de Qwen3-Embedding-8B; con otro backbone hay que entrenar cabezas nuevas, y callbus se detiene o avisa si se usa el backbone por defecto.
- La mejora es desigual: se concentra en las tareas grandes de ToolRet y es pequeña fuera de dominio (+2,2 Recall@5 en LiveMCPBench, +1,7 top-1 en MCP-Zero, +0,2 NDCG@10 en LiveMCPBench).
- No alcanza el umbral de calidad de ToolRet fijado por el proyecto (50 cat-macro).
- Los datos de entrenamiento (`mangopy/ToolRet-Training-20w`) no declaran licencia y derivan de benchmarks anteriores con sus propios términos; el autor publica las cabezas aceptando ese riesgo. Para procedencia limpia, recomienda usar Qwen3-Embedding-8B sin cabezas (1-3 puntos por debajo) o entrenar cabezas propias.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de recuperación errónea: una herramienta mal descrita puede quedar fuera del top-k o recuperarse de forma espuria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasinyaman/toolrank-heads-qwen3-emb-8b
- Fichero de pesos: https://huggingface.co/yasinyaman/callbus-heads-qwen3-emb-8b/resolve/v0.1/callbus-heads-qwen3-emb-8b-v0.1.npz
- Repositorio CallBus: https://github.com/yasinyaman/callbus
- Documentación y benchmarks: https://yaman.dev/callbus/ y https://yaman.dev/callbus/benchmarks/
- Paquete PyPI: https://pypi.org/project/callbus/
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/mangopy/ToolRet-Training-20w
- Repositorio del benchmark ToolRet: https://github.com/mangopy/tool-retrieval-benchmark
