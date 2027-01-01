# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 es la version cuantizada en NVFP4 del modelo Dory2.0-4B de NVIDIA, un modelo de lenguaje de 4.000 millones de parametros construido sobre una arquitectura hibrida de Gated DeltaProduct (GDP) y atencion, con recurrencia latente elastica. En lugar de aumentar el numero de parametros, Dory2.0 escala el computo de inferencia aplicando repetidamente un bloque compartido de capas (de 1 a 4 bucles, seleccionables por peticion), lo que permite ajustar el equilibrio entre precision y coste computacional con un unico checkpoint.

El modelo esta disenado para razonamiento de proposito general con una huella reducida: soporta hasta 256.000 tokens de contexto, esta entrenado para ingles y se distribuye en precision mixta NVFP4/MXFP8 con activaciones en BF16. Entre sus innovaciones destacan el cacheo de clave-valor solo en el ultimo bucle (que mantiene la memoria de atencion en el tamano de un unico bucle), la decodificacion autoespeculativa (borrador a un bucle, verificacion a un numero mayor) y la eficiencia en tokens generados, ya que parte del razonamiento ocurre en espacio latente.

Su relevancia actual radica en que, con cuatro bucles, el modelo compite con modelos sustancialmente mayores en benchmarks de razonamiento y agentes, y se publica en formatos BF16, NVFP4 y GGUF con licencia OpenMDW 1.1 que permite uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de Gated DeltaProduct (GDP) y atencion, con bloque recurrente compartido (14 capas de entrada + 24 capas compartidas en bucle k veces + 14 capas de salida) |
| Parametros totales | 4B (3.055.869.248 en los pesos publicados) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 256.000 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP8 en pesos (mixto por matriz), activaciones BF16; disponible tambien en BF16 y GGUF |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW License Agreement, version 1.1 (uso comercial y no comercial) |
| Formato de pesos | Safetensors (transformers); tambien GGUF y BF16 en otras versiones |

## Arquitectura y entrenamiento

Dory2.0 emplea una arquitectura hibrida compuesta por embeddings de tokens, un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k entre 1 y 4, elegido por peticion), un bloque de salida de 14 capas y la cabeza LM. En cada bucle se reinyecta la salida del bloque de entrada (h_in) y se recibe una condicion de bucle que codifica su posicion y el presupuesto de bucles. El mecanismo de Gated DeltaProduct convive con capas de atencion, y el entrenamiento con "Elastic Latent Recurrence" permite que un mismo checkpoint funcione con distintos presupuestos de computo sin reentrenar.

Los datos de entrenamiento provienen de los conjuntos de NVIDIA `nemotron-pre-training-datasets` y `nemotron-post-training-v3`. La model card publica las fechas de corte como "TODO" (no disponibles), por lo que no se conocen el numero de tokens de entrenamiento ni la composicion exacta del dataset. Tampoco se detallan en la informacion disponible las tecnicas de alineacion (RLHF/DPO) mas alla de la referencia al conjunto de post-entrenamiento. Destacan dos innovaciones: el cacheo KV solo en el ultimo bucle (la memoria de atencion no crece con k) y la decodificacion autoespeculativa, en la que el mismo checkpoint genera borradores a un bucle y los verifica a un bucle mayor.

## Capacidades

- Generacion de texto en ingles y razonamiento de proposito general, incluyendo matematicas (AIME, Olimpiada) y problemas de investigacion.
- Razonamiento sobre tareas de ingenieria de software (SWE-bench Verified).
- Tareas de agentes y uso de herramientas, evaluado en tau-cubed-Banking y AA-LCR (analisis de documentos de contexto largo).
- Computo de inferencia elastico por peticion (1 a 4 bucles) para ajustar precision frente a coste.
- Razonamiento eficiente en tokens: el computo extra se invierte en espacio latente en lugar de alargar la salida.
- Decodificacion autoespeculativa sin modelo borrador separado.
- Gestion de contexto largo: hasta 256.000 tokens con memoria KV acotada al ultimo bucle.
- No se mencionan capacidades multimodales (vision, audio) ni soporte multilingue fuera del ingles.
- La model card no detalla de forma explicita el tool calling o function calling como funcion, aunque el modelo se evalua en tareas de agentes.

## Casos de uso

- **Atencion al cliente automatizada en ingles:** el modelo gestiona conversaciones multi-turno con hasta 256.000 tokens de contexto y mantiene la memoria KV acotada gracias al cacheo del ultimo bucle, lo que reduce el coste en sesiones largas.
- **Generacion de codigo y parches en produccion:** su rendimiento en SWE-bench Verified (65,5 a k=4) permite integrarlo como agente de edicion de repositorios, y el computo elastico ajusta la calidad segun la criticidad de la tarea.
- **Agentes de banca y flujos transaccionales:** su resultado en tau-cubed-Banking lo hace apto para agentes que encadenan pasos y herramientas en entornos financieros simulados.
- **Razonamiento matematico asistido:** las puntuaciones en AIME25/AIME26 (74,8 a 94,6 entre 1 y 4 bucles) permiten usarlo como tutor o verificador de problemas, con menor gasto de tokens al pensar en espacio latente.
- **Analisis de documentos extensos (AA-LCR):** informes legales o tecnicos de cientos de miles de tokens pueden procesarse con contexto de 256K y coste de memoria reducido.
- **Despliegue en GPU de gama media y edge:** la cuantizacion NVFP4 (calculado sobre 3,5 GB de repo) y las versiones GGUF permiten ejecutar inferencia en hardware con menos memoria, sirviendo como modelo local de razonamiento.
- **Pipeline de inferencia con presupuesto variable:** servicios que enrutan consultas simples a k=1 y consultas complejas a k=2-4 sin cambiar de modelo, optimizando el coste por tarea resuelta.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa (comprimida en detalle; se muestran los datos disponibles). Los valores de Dory2.0-4B se reportan para k=1 y k=4 (puntos destacados en el texto de la model card):

| Benchmark | Dory2.0-4B (k=1) | Dory2.0-4B (k=4) | Modelos comparados | Nota |
|---|---|---|---|---|
| AIME25 | 74,8 | 94,6 | Qwen3.5 4B/9B, Gemma4 12B/26B-A4B, Qwen3.6 35B-A3B | Dory2.0-4B gana en k=4 segun la card |
| SWE-bench Verified | 47,1 | 65,5 | mismos comparados | Dory2.0-4B gana en k=4 segun la card |
| tau-cubed-Banking | no disponible | no disponible | mismos comparados | Dory2.0-4B gana en k=4 segun la card |
| AIME26 | no disponible | no disponible | mismos comparados | Dory2.0-4B gana en k=4 segun la card |
| IMO-AnswerBench | no disponible | no disponible | mismos comparados | Dory2.0-4B gana en k=4 segun la card |
| AA-LCR | no disponible | no disponible | mismos comparados | Dory2.0-4B gana en k=4 segun la card |

El resto de celdas de la tabla comparativa no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- **VRAM estimada:** el repo NVFP4 ocupa 3,5 GB; con activaciones BF16 y cache KV (acotada al ultimo bucle) se puede ejecutar en GPU con aproximadamente 6-10 GB de VRAM para contexto moderado, y mas para contexto cercano a 256K.
- **GPU recomendadas:** GPU con soporte de FP4/MXFP8 (familia Blackwell, p. ej. B200/GB200) para aprovechar NVFP4 nativo; la version GGUF permite GPU Ampere/Ada (A100, RTX 3090/4090) mediante llama.cpp.
- **Consumer GPU:** cabe en consumer GPU con la cuantizacion NVFP4 o GGUF (RTX 4070/4080/4090 y similares) gracias a su tamano de 4B; para contexto muy largo se precisan GPUs con mas memoria o offloading.
- **Opciones de despliegue:** transformers (formato safetensors), llama.cpp/Ollama (GGUF); vLLM/TGI no confirmados en la informacion disponible.
- **Latencia y throughput:** no se publican cifras; la model card indica que el coste por tarea resuelta a k=2 mejora en la mayoria de benchmarks frente a k=1 y que la decodificacion autoespeculativa acelera la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 | 4B (hiperparam. publicado 3,06B) | 256K | Gana a los comparados en AIME25, AIME26, tau-cubed-Banking, IMO-AnswerBench y AA-LCR a k=4 | OpenMDW 1.1 (comercial y no comercial) | Hugging Face (NVFP4, BF16, GGUF) |
| Qwen3.5 4B | 4B | no disponible | Inferior a Dory2.0-4B a k=4 segun la card | no disponible | no disponible |
| Qwen3.5 9B | 9B | no disponible | Inferior a Dory2.0-4B a k=4 segun la card | no disponible | no disponible |
| Gemma4 12B | 12B | no disponible | Inferior a Dory2.0-4B a k=4 segun la card | no disponible | no disponible |
| Qwen3.6 35B-A3B | 35B (A3B) | no disponible | Inferior a Dory2.0-4B a k=4 segun la card | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado unicamente en ingles; no hay soporte declarado para otros idiomas.
- No se detallan sesgos conocidos ni alineacion en la informacion disponible.
- Riesgo de alucinacion propio de modelos de 4B; conviene verificar en tareas criticas, pese a sus buenos resultados en benchmarks.
- Las fechas de corte de entrenamiento estan marcadas como TODO; desconocemos el recorte temporal de conocimiento.
- El rendimiento y el coste dependen fuertemente de k: k=1 es mas barato pero considerablemente menos preciso.
- NVFP4 requiere hardware y toolchain compatibles; en GPUs sin soporte FP4 hay que usar la version BF16 o GGUF.
- El uso esta sujeto a OpenMDW 1.1: permite uso comercial y no comercial, pero revísese el texto de la licencia para obligaciones de redistribucion.
- Para produccion con contextos muy largos (cerca de 256K) debe planificarse la memoria y probarse el throughput real, ya que no hay cifras oficiales de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Version BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.47240
- Paper adicional referenciado: https://arxiv.org/abs/2610.12582
- Blog post de NVIDIA Research: https://research.nvidia.com/labs/nemotron/dory2.0/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Pagina de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
