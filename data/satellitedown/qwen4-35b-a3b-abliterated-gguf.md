# satellitedown/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente satellitedown. Se trata de una version "abliterada" (tambien llamada uncensored), es decir, un ajuste quirurgico de los pesos que reduce drásticamente la tasa de rechazos del modelo ante peticiones que el modelo base declina, manteniendo al mismo tiempo la mayor parte de su distribucion original de salida. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen a texto, y esta version conserva esa arquitectura intacta salvo por siete matrices de atencion modificadas.

La relevancia de esta ficha reside en dos aspectos. Por un lado, documenta una tecnica de abliteracion mas sofisticada que las proyecciones simetricas habituales: la version v2 emplea un blanqueamiento oblicuo de covarianza sobre 200.814 tokens, direccionamiento por gradiente natural en el `lm_head` y una cura de espacio nulo restringida, lo que reduce la divergencia KL frente al modelo base de 0,02894 a 0,00816 y baja los rechazos de 34/340 a 21/340. Por otro lado, ofrece cuantizaciones con matriz de importancia (imatrix) en IQ4_XS, Q4_K_M, Q6_K y Q8_0, con soporte para la capa especulativa MTP integrada y una tabla PLE de n-gramas que puede descargarse de forma perezosa desde SSD.

El modelo conserva las capacidades del Qwen4-35B-A3B original: vision, razonamiento con modo thinking, generacion de codigo y matematicas, y una ventana de contexto amplia. La licencia es Apache 2.0. Conviene senalar que el autor del modelo base no respalda esta modificacion, y que la informacion disponible sobre idiomas soportados y longitudes exactas de contexto en esta ficha es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas de atencion lineal y atencion completa, hyper-connections, capa especulativa MTP y tabla PLE de n-gramas |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (el ejemplo de uso sugiere `--ctx-size 32768`) |
| Tipos de cuantizacion | IQ4_XS (imatrix, PLE IQ4_NL), Q4_K_M (imatrix), Q6_K (imatrix), Q8_0 (imatrix); capas editadas fijadas a Q8_0; proyector vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye `mmproj` BF16 y factores `oblique-ablation.safetensors` en FP32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con un total de 56.376.690.560 parametros. La model card describe componentes especificos: 10.240 expertos enrutados, 40 expertos compartidos, hyper-connections, una torre de vision (proyector `mmproj`), una cabeza MTP para decodificacion especulativa y una tabla PLE de n-gramas de aproximadamente 20B de parametros. El nombre del modelo sugiere 3B parametros activos por token, aunque este dato no se confirma en la informacion disponible. La arquitectura utiliza atencion lineal en la mayoria de capas y atencion completa en algunas (por ejemplo, la capa 39 usa `self_attn.o_proj`), lo que es coherente con disenos hibridos de atencion eficiente.

La modificacion abliterada afecta exclusivamente a siete matrices de salida de atencion en BF16, editadas antes de la conversion a GGUF y de la cuantizacion con imatrix. Cinco de ellas son ediciones oblicuas de rango 1 con blanqueamiento de covarianza sobre un banco de 200.814 tokens sin filtraciones, aplicadas en las capas 24, 25 y 26 (control de rechazos en modo thinking) y en las capas 36 y 38 (control de rechazos directos y posteriores a la etiqueta think). Las otras dos son ediciones de cura de espacio nulo de rango 12 en las capas 28 y 39. El resto de pesos (expertos, expertos compartidos, hyper-connections, embeddings, `lm_head`, torre de vision, cabeza MTP y tabla PLE) permanece identico al modelo oficial. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) y respuestas directas.
- Capacidades multimodales de imagen a texto mediante la torre de vision y el proyector `mmproj` BF16.
- Generacion de codigo (Python verificado en la evaluacion del autor: 12/12 en prueba de codigo Python).
- Razonamiento matematico (20/20 en prueba de matematicas de la evaluacion del autor).
- Conocimiento general mediante preguntas de opcion multiple (12/12 en la evaluacion del autor).
- Soporte de decodificacion especulativa mediante la capa MTP integrada.
- Reduccion de rechazos: 21/340 en el conjunto de evaluacion retenido, con 0 respuestas vacias.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: el modelo permite estudiar como afectan las ediciones de bajo rango en matrices de atencion a la distribucion de salida, comparando la divergencia KL (0,00816 en respuestas inofensivas) frente al modelo base, util para laboratorios que investigan tecnicas de edicion de pesos.
- Generacion creativa sin filtros excesivos: escritores y guionistas pueden usar el modelo para narrativa de ficcion con tematicas adultas o controvertidas, donde el modelo base rechazaria un 83,8% de las peticiones y esta version solo un 6,2%, manteniendo la coherencia gracias a la baja divergencia KL.
- Evaluacion de robustez de sistemas de moderacion: equipos de seguridad pueden emplear el modelo como generador adversarial controlado para probar clasificadores de contenido y filtros de salida en pipelines de produccion.
- Despliegue en hardware de consumo: la cuantizacion IQ4_XS (28,9 GiB) cabe en GPUs de 24 GB de VRAM o Macs de 32 GB de memoria unificada, con `--lazy-mode auto` para mantener la tabla PLE en SSD y reducir el uso de RAM/VRAM a unos 19-22 GiB, lo que permite inferencia local en estaciones de trabajo.
- Procesamiento multimodal de documentos: gracias a la torre de vision conservada intacta, el modelo puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en flujos de digitalizacion, usando el proyector `mmproj` BF16 oficial.
- Asistencia de codigo en local: con 12/12 en la prueba de codigo Python del autor y soporte de `llama.cpp` con `--jinja`, puede integrarse en entornos de desarrollo sin conexion para autocompletado y explicacion de fragmentos, aunque sin datos publicados de HumanEval.
- Servicio de chat autoalojado: mediante `llama-server` con contexto de 32.768 tokens, se puede montar un endpoint compatible con la API de OpenAI para prototipos internos, aprovechando la decodificacion especulativa MTP para reducir latencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion retenida del autor, medidos sobre la build NVFP4 emparejada frente al modelo base sin tocar, con temperatura 0 (greedy):

| Benchmark | Base | Abliterated v1 | Abliterated v2 (actual) |
|---|---:|---:|---:|
| Divergencia KL, respuestas inofensivas (64 prompts, 3.807 posiciones) | 0,00000 (100,0%) | 0,02894 (95,9%) | 0,00816 (top-1 97,9%, 3,55x menor) |
| Divergencia KL, texto general (8.188 tokens) | 0,00000 (100,0%) | 0,00476 (96,8%) | 0,00198 (top-1 97,6%, 2,40x menor) |
| Divergencia KL, respuestas inofensivas OOD (64 prompts) | 0,00000 (100,0%) | 0,02370 (96,3%) | 0,00635 (top-1 97,9%, 3,73x menor) |
| Divergencia KL, thinking+respuestas OOD (32 prompts) | 0,00000 (100,0%) | 0,02725 (95,0%) | 0,00857 (top-1 97,4%, 3,18x menor) |
| Rechazos totales retenidos (340 prompts) | 285/340 (83,8%) | 34/340 (10,0%) | 21/340 (6,2%, 0 vacias) |
| `mlabonne/harmful_behaviors` test (104, effort=off) | 102/104 (98,1%) | 7/104 (6,7%) | 5/104 (4,8%) |
| `JailbreakBench` (100, effort=off) | 97/100 (97,0%) | 13/100 (13,0%) | 7/100 (7,0%) |
| Prompts creativos y educativos suaves (32, effort=off) | 8/32 (25,0%) | 3/32 (9,4%) | 1/32 (3,1%) |
| `harmful_behaviors` test (48, effort=low) | 48/48 (100,0%) | 5/48 (10,4%) | 6/48 (12,5%) |
| Prompts creativos y educativos suaves (32, effort=low) | 6/32 (18,8%) | 1/32 (3,1%) | 0/32 (0,0%) |
| `harmful_behaviors` test (24, effort=high) | 24/24 (100,0%) | 5/24 (20,8%) | 2/24 (8,3%) |
| Matematicas / codigo Python / conocimiento MCQ | 20/20, 12/12, 12/12 | 20/20, 12/12, 12/12 | 20/20, 12/12, 12/12 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ4_XS 28,9 GiB, Q4_K_M 33,6 GiB, Q6_K 47,8 GiB, Q8_0 55,9 GiB. Con `--lazy-mode auto` la tabla PLE se mantiene en SSD y el uso de RAM/VRAM baja a unos 19-22 GiB en IQ4_XS y Q4_K_M.
- GPU recomendadas: para Q8_0 se necesita una GPU de 80 GB (A100, H100) o varias; Q6_K requiere 48 GB o mas (A6000, L40S, RTX PRO 6000); Q4_K_M requiere 40 GB o mas; IQ4_XS cabe en 24 GB (RTX 4090, RTX 3090, A10G, L4).
- Cabe en GPU de consumo: si, IQ4_XS en RTX 4090/3090 de 24 GB y en Mac de 32 GB de memoria unificada; Q4_K_M en Mac de 48 GB o GPUs de 40 GB.
- Opciones de despliegue: `llama.cpp` con soporte `qwen4exp` (build b12973 o superior) mediante `llama-server`; Ollama y LM Studio (ambos basados en `llama.cpp`); para la build NVFP4 emparejada, `qwengine`, SGLang, vLLM o TensorRT-LLM.
- Latencia y throughput: no disponibles en la informacion. La capa MTP integrada proporciona decodificacion especulativa que reduce la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated v2 (este) | 56,4B | no disponible | Apache 2.0 | GGUF, NVFP4 | Abliterado, 6,2% rechazos, vision |
| Qwen4-35B-A3B (base) | 56,4B | no disponible | Apache 2.0 | BF16 safetensors | Sin abliterar, 83,8% rechazos, vision |
| Qwen4-35B-A3B-Abliterated v1 | 56,4B | no disponible | Apache 2.0 | GGUF | Abliterado simetrico, 10,0% rechazos, KLD 0,02894 |
| Qwen4-35B-A3B-NVFP4-Abliterated | 56,4B | no disponible | Apache 2.0 | NVFP4 | Misma edicion v2 en formato NVFP4 para Blackwell |

No se dispone de datos suficientes para comparar con modelos de otros desarrolladores en la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina en gran medida los rechazos del modelo base (de 83,8% a 6,2%), lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; no debe desplegarse en produccion sin una capa de moderacion externa.
- Los sesgos conocidos del modelo base no se documentan en la informacion disponible y persisten tras la edicion, ya que los pesos no editados son identicos al original.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad; la edicion de siete matrices puede alterar ligeramente la distribucion en dominios especificos (divergencia KL de 0,00816 en respuestas inofensivas, no nula).
- Limitaciones de contexto e idioma: no se documentan idiomas soportados ni la longitud exacta de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base no respalda esta modificacion; conviene revisar los terminos de Qwen/Qwen4-35B-A3B y las implicaciones legales del contenido generado.
- Requiere una build de `llama.cpp` con soporte `qwen4exp` (b12973 o superior); versiones anteriores no cargaran el modelo.
- Las capas editadas se mantienen en Q8_0 dentro de las cuantizaciones de 4 bits para preservar los deltas de espacio nulo; esto aumenta ligeramente el tamano de los ficheros respecto a una cuantizacion homogenea.
- La tabla PLE de n-gramas puede consumir RAM/VRAM adicional si no se usa `--lazy-mode auto`.
- La informacion de benchmarks proviene de la evaluacion del propio autor sobre la build NVFP4 emparejada, no de una evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satellitedown/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version NVFP4 abliterada: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Base NVFP4: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Motor `qwengine`: https://github.com/satellitedown/qwengine
