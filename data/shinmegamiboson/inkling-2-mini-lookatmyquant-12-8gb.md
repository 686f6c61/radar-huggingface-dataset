# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-12.8GB es una version cuantizada del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `shinmegamiboson` bajo el metodo LookAtMyQuant v4. El modelo original es un transformer MoE de 26.4B parametros totales con 5.4B activos repartidos en 48 visitas logicas de capa (24 capas fisicas con un bucle recurrente de tres pasadas en las capas 6-17). Esta version compila los 18.89 GB de pesos de texto en BF16 a 12.739 GB (3.91 bits por parametro de texto), manteniendo intacta la torre de vision de 636.6 MB en BF16, para un total de 13.375 GB en disco.

El modelo resuelve el problema de desplegar un MoE multimodal de 26.4B parametros en hardware con VRAM limitada (GPU de consumo o Apple Silicon) con una perdida de fidelidad medida y documentada. La relevancia tecnica esta en la metodologia de cuantizacion: Rate-Constrained Optimization (RCO) de un solo paso con passthrough nativo NVFP4 en los buckets de expertos mas sensibles, calibrado sobre secuencias verificadas de prosa en ingles, codigo, 13 idiomas y trazas de razonamiento on-policy. Frente a la build v5 anterior con el mismo limite de bytes, reduce la divergencia KL en 13 idiomas un 24% (de 0.0209 a 0.0159 nats/token) y elimina por completo el adaptador de steering de 121.8 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente (24 capas fisicas, 48 visitas logicas; bucle de tres pasadas en capas 6-17) y torre de vision BF16 |
| Parametros totales | 26.4B |
| Parametros activos | 5.4B (repartidos en 48 visitas logicas de capa) |
| Longitud de contexto | no disponible (la evaluacion menciona pruebas de recall multi-needle a 16K) |
| Tipos de cuantizacion | LookAtMyQuant v4 con RCO de un solo paso y passthrough NVFP4; 3.91 bits por parametro de texto; torre de vision en BF16 sin cuantizar |
| Idiomas soportados | ingles y multilingue (calibracion sobre 13 idiomas) |
| Licencia | no disponible |
| Formato de pesos | Pesos nativos del runtime LookAtMyQuant (libreria `trellis`); no se indica GGUF ni safetensors estandar |
| Tamano en disco | 13.375 GB totales (12.739 GB texto + 636.6 MB vision) |
| Drafter especulativo | DSpark 4-bit, 179 MB (opcional) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de 26.4B parametros con 5.4B activos. Su rasgo distintivo es un bucle recurrente: dispone de 24 capas fisicas que se visitan 48 veces logicamente, con un ciclo de tres pasadas en las capas 6-17. Ademas incluye una torre de vision separada en BF16 (636.6 MB) que no se cuantiza en ninguna de las builds.

El proceso de cuantizacion (LookAtMyQuant v4) compila el modelo desde una biblioteca candidata compartida de 24 capas y 48 visitas, calibrada sobre secuencias verificadas de prosa en ingles, codigo, 13 idiomas y trazas de razonamiento on-policy. En el bucle recurrente de tres pasadas, cada capa fisica acumula curvatura de Hessian a traves de las tres visitas en lugar de aproximarla solo desde la pasada cero. La RCO multi-visita reparte anchuras de bits de forma conjunta entre embeddings, proyecciones de atencion, cabeza de salida y buckets de expertos bajo un limite exacto de bytes de texto. En los tiers de 8.9, 11.2 y 12.8 GB, la RCO de un solo paso con passthrough NVFP4 supera a las builds v5 previas entre un 21% y un 24% en divergencia KL en 13 idiomas. No se dispone de informacion sobre el dataset de preentrenamiento del modelo original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y multilingue.
- Razonamiento de cadena larga con modo de pensamiento de alto esfuerzo (techo de 8.192 tokens en la evaluacion).
- Capacidades de codigo y matematicas (evaluadas en MATH-500, AIME, GPQA y MMLU-Pro).
- Vision: respuesta a preguntas visuales mediante la torre BF16 intacta (4/4 en la evaluacion del autor).
- Tool calling y function calling (clase `tools` evaluada con KL de 0.1036 nats/token).
- Comportamiento agentico y razonamiento multi-paso (clase `agentic` evaluada).
- Recuerdo de contexto largo (prueba multi-needle a 16K con 16/16 aciertos).
- Decodificacion especulativa exacta y sin perdida mediante el drafter DSpark 4-bit de 179 MB.
- Ejecucion en Apple Silicon (MLX) y NVIDIA CUDA (Triton).

## Casos de uso

- Razonamiento matematico asistido en local: con modo de pensamiento de alto esfuerzo y 8.192 tokens de techo, el modelo resuelve problemas de competicion (48.3% en AIME, 77.5% en MATH-500) en una unica GPU de consumo, util para tutoria o generacion de soluciones paso a paso sin depender de la nube.
- Agente de codigo en pipelines de CI/CD: la clase `code` obtiene la KL mas baja del modelo (0.0344 nats/token), lo que indica que la cuantizacion degrada menos la generacion de codigo; puede integrarse como generador de parches o revisiones con tool calling.
- Asistente de atencion al cliente multilingue: el modelo soporta 13 idiomas con KL de 0.0159 nats/token y mantiene conversaciones multi-turno, adecuado para despliegues on-premise con requisitos de privacidad.
- Analisis de documentos con imagenes: la torre de vision BF16 intacta permite responder preguntas sobre capturas, diagramas o formularios escaneados sin degradacion por cuantizacion.
- Recuperacion y sintesis sobre contextos largos: los 16/16 aciertos en recall multi-needle a 16K lo hacen apto para resumir o responder sobre documentos extensos.
- Despliegue en Apple Silicon para desarrollo: el runtime `lamq` con backend MLX y el drafter DSpark permiten ejecutar el modelo en un Mac con memoria unificada, util para prototipado y evaluacion offline.
- Servicio de inferencia en GPU NVIDIA con VRAM limitada: los 12.739 GB de pesos de texto caben en GPUs de 16 GB, habilitando inferencia local de un MoE de 26.4B donde el BF16 (18.89 GB) no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos aportados son de divergencia KL frente al profesor BF16 y de una suite de evaluacion propia del autor.

Divergencia KL (nats/token) frente al profesor BF16 sin modificar:

| Build | Tamano texto (GB) | Bits/param | KL ingles general | KL 13 idiomas | KL 6 clases | KL thinking held-out |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18.89 | 5.80 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| Este archivo (12.8 GB) | 12.739 | 3.91 | 0.0106 | 0.0159 | 0.0597 | 0.0101 |
| LookAtMyQuant 11.2 GB | 11.159 | 3.42 | 0.0166 | 0.0243 | 0.0741 | 0.0151 |
| LookAtMyQuant 8.9 GB | 8.849 | 2.72 | 0.0348 | 0.0497 | 0.0930 | 0.0296 |
| LookAtMyQuant 5.4 GB | 5.378 | 1.65 | 0.1169 | 0.1657 | 0.1591 | 0.1107 |
| LookAtMyQuant 4.7 GB | 4.716 | 1.45 | 0.1735 | 0.2518 | 0.1987 | 0.1506 |
| LookAtMyQuant 3.9 GB | 3.846 | 1.18 | 0.2590 | 0.3935 | 0.2467 | 0.2469 |

KL por clase de la build de 12.8 GB:

| Clase | KL (nats/token) |
|---|---:|
| Media 6 clases | 0.0597 |
| Razonamiento | 0.0372 |
| Multilingue | 0.0582 |
| Prosa | 0.0425 |
| Agentico | 0.0822 |
| Codigo | 0.0344 |
| Tool calling | 0.1036 |

Evaluacion de 1.206 items con pensamiento de alto esfuerzo (techo 8.192 tokens, temp 1.0) para la build de 5.4 GB v4 frente a v5: 938/1.206 resueltos (77.8%) frente a 766/1.206 (63.5%), con 211 items ganados y 39 perdidos (p = 9.6e-30). Desglose v5 a v4: AIME 10.0% a 48.3%, GPQA 18.7% a 46.0%, MATH-500 62.0% a 77.5%, MMLU-Pro 58.0% a 74.5%, recall multi-needle 16K de 14/16 a 16/16. Vision: 4/4 en pregunta-respuesta visual. Estos datos corresponden a la build de 5.4 GB; no se reportan resultados de la suite para la build de 12.8 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: 12.739 GB de pesos de texto mas 636.6 MB de torre de vision; con cache KV y overhead del runtime, el consumo real supera los 13.4 GB. No se indica la VRAM exacta necesaria.
- GPU recomendadas: no se especifican modelos concretos; el runtime soporta NVIDIA CUDA via Triton y Apple Silicon via MLX.
- GPU de consumo: los pesos de texto caben en GPUs de 16 GB o mas (por ejemplo RTX 4080/4090 con 16-24 GB), aunque el margen para cache KV es reducido con 16 GB. No se confirma compatibilidad con GPUs de 12 GB.
- Opciones de despliegue: runtime `lookatmyquant` (comandos `lamq generate` y `lamq chat`), con backend MLX en Apple Silicon y CUDA en NVIDIA; requiere LookAtMyQuant 0.8.7 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: drafter DSpark 4-bit de 179 MB, opcional, con verificacion exacta de propuestas.
- Latencia y throughput: no disponibles. El runtime selecciona el formato de cache KV segun la memoria GPU disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LookAtMyQuant 12.8 GB (este) | 26.4B totales / 5.4B activos | no disponible (pruebas a 16K) | KL 13 idiomas 0.0159 nats/token | no disponible | Hugging Face, runtime `lamq` |
| Inkling-2-Mini-LookAtMyQuant 11.2 GB | 26.4B / 5.4B | no disponible | KL 13 idiomas 0.0243 nats/token | no disponible | Hugging Face |
| Inkling-2-Mini-LookAtMyQuant 8.9 GB | 26.4B / 5.4B | no disponible | KL 13 idiomas 0.0497 nats/token | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini (BF16) | 26.4B / 5.4B | no disponible | Profesor de referencia (KL 0) | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada; no se puede confirmar el uso comercial sin consultar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`.
- La cuantizacion introduce divergencia respecto al profesor BF16: KL de 0.0106 en ingles general y 0.0159 en 13 idiomas. La clase mas afectada es tool calling (0.1036 nats/token), seguida de agentic (0.0822), por lo que los pipelines de function calling son el escenario con mayor riesgo de degradacion.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; la divergencia KL no mide directamente la factualidad.
- La longitud de contexto no esta documentada; las pruebas de recall llegan a 16K, pero no se confirma el maximo soportado.
- Los benchmarks de la suite de 1.206 items corresponden a la build de 5.4 GB, no a esta build de 12.8 GB; no hay resultados directos de la suite para 12.8 GB.
- Los pesos requieren el runtime `lookatmyquant` (libreria `trellis`); no hay formatos estandar como GGUF o safetensors, lo que limita la portabilidad a otros motores de inferencia.
- El modelo base es de noviembre de 2026 y la cuantizacion de diciembre de 2026; el ecosistema de herramientas compatible es joven y puede cambiar.
- El aviso de la model card sobre la cuantizacion menciona "zero steering-adapter overhead", pero no se detalla el impacto de eliminar el adaptador en tareas especificas mas alla de las metricas KL.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su composicion de datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build de 11.2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 8.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5.4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 4.7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build de 3.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
