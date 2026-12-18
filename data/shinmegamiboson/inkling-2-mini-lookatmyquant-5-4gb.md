# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-5.4GB es una cuantizacion agresiva del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario shinmegamiboson dentro del proyecto LookAtMyQuant v4. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 26.400 millones de parametros totales y 5.400 millones activos, que en su version nativa BF16 ocupa 18,89 GB de pesos de texto. Esta build comprime esos pesos de texto hasta 5,377 GB (5,01 GiB), lo que equivale a 1,65 bits por parametro de texto, manteniendo intacta la torre de vision en BF16 (636,6 MB), para un total en disco de 6,014 GB.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un MoE de 26B en hardware de consumo (Apple Silicon o GPUs NVIDIA con CUDA) con una perdida de calidad medible pero acotada. Frente a la release anterior v5 en el mismo limite de bytes, esta version reduce la divergencia KL en 13 idiomas un 44% (de 0,2662 a 0,1504 nats/token), reduce la KL en trazas de razonamiento held-out un 47% (de 0,1837 a 0,0973 nats/token) y eleva la precision en la evaluacion completa de 1.206 items del 63,5% al 78,1%.

El modelo esta pensado para despliegue local con la libreria trellis y el runtime lookatmyquant, con soporte de decodificacion especulativa mediante un drafter opcional en Apple Silicon. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con bucle recurrente de tres pasadas en capas 6-17 (48 visitas logicas sobre 24 capas) |
| Parametros totales | 26.400 millones (base); pesos de texto comprimidos a 5,377 GB |
| Parametros activos | 5.400 millones |
| Longitud de contexto | No disponible (evaluado con recall multi-aguja a 16K tokens) |
| Tipos de cuantizacion | LookAtMyQuant v4 con RCO (budget-shifted) y QAT nativo; 1,65 bits por parametro de texto; torre de vision en BF16 sin modificar |
| Idiomas soportados | Ingles y multilingue (evaluado en 13 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos empaquetados del runtime lookatmyquant (libreria trellis), no safetensors ni GGUF estandar |
| Tamano en disco | 6,014 GB total (5,377 GB texto + 636,6 MB vision) |
| Torre de vision | 636,6 MB en BF16, sin modificar respecto al modelo base |
| Runtime | lookatmyquant 0.8.7 o superior; soporte Apple Silicon (MLX) y NVIDIA CUDA (Triton) |
| Drafter opcional | shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter (decodificacion especulativa) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 24 capas fisicas y 48 visitas logicas: las capas 6 a 17 se ejecutan en un bucle recurrente de tres pasadas, de modo que cada capa fisica acumula curvatura Hessiana a lo largo de sus tres visitas. Esta estructura recurrente es la que explica la diferencia entre parametros totales (26,4B) y activos (5,4B) y condiciona el proceso de cuantizacion.

LookAtMyQuant v4 construye una libreria de candidatos compartida de 24 capas y 48 visitas, calibrada con secuencias libres de fuga (leak-checked) de prosa en ingles, codigo, 13 idiomas y trazas de razonamiento on-policy extraidas del modelo base. La cuantizacion combina RCO (rate-constrained optimization) con desplazamiento de presupuesto (budget-shifted) y QAT nativo, alcanzando 1,65 bits por parametro de texto. No se menciona en la informacion disponible si el modelo base fue entrenado con RLHF o DPO; la model card solo describe el proceso de cuantizacion, no el entrenamiento original del modelo base.

Como innovacion tecnica destacable, la build incluye soporte de decodificacion especulativa en Apple Silicon mediante un drafter opcional que propone varios tokens a la vez y el modelo los verifica antes de devolverlos. En NVIDIA CUDA el runtime selecciona el formato de cache de clave y valor segun la memoria de GPU disponible.

## Capacidades

- Generacion de texto conversacional y de proposito general, con modo de razonamiento (thinking) activable y esfuerzo de razonamiento configurable (se menciona "high reasoning effort").
- Razonamiento matematico avanzado: evaluado en AIME, MATH-500 y GSM8K.
- Generacion de codigo: evaluado en HumanEval con y sin modo thinking.
- Razonamiento cientifico y conocimiento general: evaluado en GPQA Diamond y MMLU-Pro.
- Capacidades de agente y tool calling: la evaluacion por clases incluye categorias especificas de "agentic" y "tools", con KL de 0,1337 y 0,1793 nats/token respectivamente.
- Capacidades multilingues: evaluado en 13 idiomas.
- Capacidades de vision: incluye torre de vision BF16 sin modificar y evaluacion de Visual Question Answering (4 items, 100% de acierto).
- Recuperacion de contexto largo: 100% en prueba de multi-needle recall a 16K tokens.
- Decodificacion especulativa con drafter opcional en Apple Silicon.
- Soporte de chat multi-turno (pipeline text-generation, conversacional).

## Casos de uso

- Razonamiento matematico local en portatil: con 5,4 GB de pesos de texto, el modelo cabe en un Mac con Apple Silicon y puede resolver problemas de nivel AIME (50% en high effort) y MATH-500 (76,5%) sin conexion a la nube, usando el drafter para reducir latencia.
- Asistente de codigo en estacion de trabajo: HumanEval del 91,5% en modo thinking y 95,7% sin thinking permiten integrarlo en editores o pipelines locales de generacion de codigo, con la ventaja de que la licencia Apache-2.0 no restringe el uso comercial.
- Agente con tool calling en produccion: la evaluacion por clase incluye categorias agentic y tools, y el modelo soporta conversaciones multi-turno; puede usarse como planificador en pipelines de automatizacion donde el coste de inferencia en GPU de consumo sea critico.
- Analisis de documentos con vision: la torre de vision BF16 permite procesar imagenes y responder preguntas visuales (VQA) junto con texto, util para extraccion de informacion de capturas o diagramas en entornos locales.
- Procesamiento multilingue en 13 idiomas: la KL de 0,1504 nats/token en 13 idiomas indica que la cuantizacion preserva razonablemente el comportamiento multilingue, adecuado para traduccion o atencion al cliente en varios idiomas.
- Recuperacion sobre contextos largos: el 100% en multi-needle recall a 16K tokens lo hace apto para tareas de question answering sobre documentos extensos o RAG local con ventanas de hasta 16K.
- Investigacion en cuantizacion extrema: el modelo sirve como referencia reproducible para estudiar el compromiso entre bits por parametro (1,65 bpp) y divergencia KL, con una escalera de builds publicadas de 12,8 GB a 3,9 GB.

## Benchmarks y rendimiento

Evaluacion completa de 1.206 items con limite de generacion de 8.192 tokens, temperatura 1.0 en suites de razonamiento high effort y decodificacion greedy en suites sin thinking:

| Suite (items) | BF16 original (18,89 GB) | LookAtMyQuant v4 (5,377 GB) | LookAtMyQuant v5 anterior (5,378 GB) |
|---|---:|---:|---:|
| AIME (60, high effort) | 53,3% (32/60) | 50,0% (30/60) | 10,0% (6/60) |
| MATH-500 (200, high effort) | 77,0% (154/200) | 76,5% (153/200) | 62,0% (124/200) |
| GPQA Diamond (198, high effort) | 57,6% (114/198) | 48,5% (96/198) | 18,7% (37/198) |
| HumanEval (164, high effort) | 97,6% (160/164) | 91,5% (150/164) | 83,5% (137/164) |
| MMLU-Pro (200, high effort) | 75,5% (151/200) | 73,5% (147/200) | 58,0% (116/200) |
| GSM8K (200, high effort) | 96,0% (192/200) | 94,5% (189/200) | 93,5% (187/200) |
| HumanEval (164, sin thinking) | 97,0% (159/164) | 95,7% (157/164) | 86,0% (141/164) |
| 16K Multi-Needle Recall (16) | 100,0% (16/16) | 100,0% (16/16) | 87,5% (14/16) |
| Visual Question Answering (4) | 100,0% (4/4) | 100,0% (4/4) | 100,0% (4/4) |
| Total resuelto (1.206) | 81,4% (982/1.206) | 78,1% (942/1.206) | 63,5% (766/1.206) |

Divergencia KL held-out respecto al BF16 original (nats/token):

| Build | Tamano texto (GB) | Bits/param | KL ingles general | KL 13 idiomas | KL 6 clases | KL thinking held-out |
|---|---:|---:|---:|---:|---:|---:|
| BF16 original | 18,89 | 5,80 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| LookAtMyQuant 12,8 GB | 12,739 | 3,91 | 0,0106 | 0,0159 | 0,0597 | 0,0101 |
| LookAtMyQuant 11,2 GB | 11,159 | 3,42 | 0,0166 | 0,0243 | 0,0741 | 0,0151 |
| LookAtMyQuant 8,9 GB | 8,849 | 2,72 | 0,0348 | 0,0497 | 0,0930 | 0,0296 |
| Este archivo (5,4 GB) | 5,377 | 1,65 | 0,1062 | 0,1504 | 0,1313 | 0,0973 |
| LookAtMyQuant 4,7 GB | 4,716 | 1,45 | 0,1735 | 0,2518 | 0,1987 | 0,1506 |
| LookAtMyQuant 3,9 GB | 3,846 | 1,18 | 0,2590 | 0,3935 | 0,2467 | 0,2469 |

KL por clase en la build de 5,4 GB (media de 6 clases: 0,1313 nats/token): reasoning 0,0676; prose 0,1130; multilingual 0,1203; agentic 0,1337; code 0,1738; tools 0,1793. Las clases con mayor degradacion son code y tools, lo que sugiere cautela en esos dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de texto ocupan 5,377 GB y la torre de vision 636,6 MB (6,014 GB en disco); a ello hay que sumar la cache KV, cuyo formato el runtime ajusta segun la memoria disponible. No se especifica la VRAM minima exacta en la informacion proporcionada.
- GPU recomendadas: NVIDIA con CUDA y Triton (el runtime lookatmyquant[cuda] selecciona formato de cache KV segun la memoria de GPU); Apple Silicon via MLX. No se indican modelos concretos de GPU en la model card.
- Cabe en GPU de consumo: si, el objetivo del proyecto es ejecucion local; con 6 GB de pesos es compatible con GPUs de 8-12 GB de VRAM, aunque el margen para cache KV a 16K de contexto no esta cuantificado en la informacion disponible.
- Opciones de despliegue: libreria trellis con el runtime lookatmyquant (version 0.8.7 o superior), con subcomandos `lamq generate` y `lamq chat`; soporte de drafter opcional para decodificacion especulativa en Apple Silicon. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado cifras de latencia o throughput en la informacion disponible; la decodificacion especulativa con drafter se ofrece como mecanismo de aceleracion en Apple Silicon.

## Comparativa con modelos similares

La comparativa mas directa es con las otras builds del mismo proyecto LookAtMyQuant y con el modelo base sin cuantizar:

| Modelo | Parametros | Tamano texto | Contexto | Rendimiento (1.206 items) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Inkling-2-Mini BF16 original | 26,4B totales / 5,4B activos | 18,89 GB | No disponible | 81,4% | Apache-2.0 | Hugging Face |
| LookAtMyQuant 12,8 GB | 26,4B / 5,4B activos | 12,739 GB | No disponible | No publicado en la informacion disponible | Apache-2.0 | Hugging Face |
| LookAtMyQuant 8,9 GB | 26,4B / 5,4B activos | 8,849 GB | No disponible | No publicado en la informacion disponible | Apache-2.0 | Hugging Face |
| Este modelo (5,4 GB) | 26,4B / 5,4B activos | 5,377 GB | No disponible | 78,1% | Apache-2.0 | Hugging Face |
| LookAtMyQuant v5 anterior (5,4 GB) | 26,4B / 5,4B activos | 5,378 GB | No disponible | 63,5% | Apache-2.0 | Hugging Face |
| LookAtMyQuant 3,9 GB | 26,4B / 5,4B activos | 3,846 GB | No disponible | No publicado en la informacion disponible | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, otros MoE de tamano similar); por tanto, la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Degradacion medible frente al BF16 original: la precision total baja del 81,4% al 78,1%, con caidas notables en GPQA Diamond (57,6% a 48,5%) y HumanEval high effort (97,6% a 91,5%).
- Mayor degradacion en codigo y tool calling: las clases code (KL 0,1738) y tools (KL 0,1793) son las peor preservadas, por lo que no es recomendable para tareas criticas de generacion de codigo o llamadas a herramientas sin validacion adicional.
- Riesgo de alucinacion: al ser una cuantizacion de 1,65 bits por parametro, la fidelidad al modelo original es limitada; en tareas de razonamiento abierto o factual conviene aplicar verificacion.
- Contexto: la evaluacion de recall multi-aguja a 16K tokens es positiva (100%), pero la longitud maxima de contexto del modelo no esta documentada en la informacion disponible.
- Idiomas: la model card evalua 13 idiomas, pero la ficha de Hugging Face declara solo "en" como idioma; el soporte multilingue real no esta cuantificado por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el runtime y la libreria trellis/lookatmyquant son proyectos independientes cuya licencia no se detalla en la informacion disponible.
- Dependencia de un runtime especifico: los pesos no estan en safetensors ni GGUF, sino en formato empaquetado del runtime lookatmyquant (libreria trellis, version 0.8.7 o superior), lo que limita la portabilidad a vLLM, llama.cpp u otros motores.
- Repo de 32,5 GB: aunque los pesos de esta build ocupan 6,014 GB, el repositorio completo pesa 32,5 GB, lo que puede complicar la descarga y el almacenamiento.
- Madurez: el proyecto es de un autor individual (shinmegamiboson) y la build se actualizo por ultima vez en diciembre de 2026; conviene validar el comportamiento en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter para decodificacion especulativa: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build de 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Repositorio del runtime lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
