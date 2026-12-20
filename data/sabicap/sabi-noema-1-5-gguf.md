# sabicap/sabi-noema-1.5-GGUF

## Resumen

Sabi-Noema-1.5-GGUF es la distribucion en formato GGUF del modelo Sabi-Noema-1.5, un modelo de lenguaje de 26.908.027.144 parametros (aproximadamente 27B) desarrollado por sabicap y publicado bajo licencia Apache 2.0. El modelo esta orientado a tareas agente (agentic) y de programacion, con enfasis en verificacion, testing y exploracion del espacio de diseno, segun la model card. Esta construido sobre Qwen3.8-27B y aplica la tecnica LoopRes (`R=2`) descrita en el paper arXiv:2611.31094, que anade una segunda pasada enrutada por las capas intermedias con cache KV y estados Gated DeltaNet separados por pasada.

La relevancia de esta publicacion radica en dos aspectos. Por un lado, el modelo reporta resultados competitivos frente a alternativas abiertas y cerradas en benchmarks de agentes y programacion (Terminal-Bench 2.1, DeepSWE, SWE-bench Multilingual, tau2-bench, entre otros). Por otro, la distribucion GGUF incluye los 23 tensores del router de LoopRes en FP32 y un parche (`llama_cpp_loopres.patch`) necesario para que `llama.cpp` ejecute correctamente ambas pasadas; el `llama.cpp` estandar no ejecuta la segunda pasada de LoopRes.

El repositorio ocupa 222,0 GB y ofrece cuantizaciones Q4_K_M, Q8_0 y BF16, ademas de un proyector de vision en F16 (mmproj). El modelo base en BF16 esta disponible por separado para vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B con LoopRes (`R=2`), no disponible el detalle completo de la arquitectura |
| Parametros totales | 26.908.027.144 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K nativa (segun la model card, heredada de Qwen3.8-27B) |
| Tipos de cuantizacion | Q4_K_M (16 GB), Q8_0 (27 GB), BF16 (51 GB); proyector de vision F16 (885 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base tambien se distribuye en BF16 para vLLM/SGLang |

## Arquitectura y entrenamiento

Sabi-Noema-1.5 parte de Qwen3.8-27B y le aplica LoopRes con `R=2`: una segunda pasada enrutada a traves de las capas intermedias, con cache KV y estados Gated DeltaNet independientes por pasada. Los 23 tensores del router de LoopRes se conservan en FP32 en todos los ficheros GGUF del repositorio. La model card indica que el modelo fue post-entrenado con foco en verificacion, testing y exploracion del espacio de diseno, priorizando la escritura de tests, la comprobacion de salidas y la iteracion frente a feedback en ejecuciones largas y multi-turno. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La innovacion tecnica destacable es LoopRes, que anade una segunda pasada por las capas intermedias del transformer. Esto implica que las implementaciones de inferencia deben soportar la segunda pasada y asignar los slots correspondientes de cache KV y de estados Gated DeltaNet. Por ello, el repositorio GGUF incluye el parche `llama_cpp_loopres.patch` y un script `setup_llamacpp.sh` que clona `llama.cpp@cbe28bb3c` y aplica el parche; sin el, `llama.cpp` estandar ejecutaria cada capa una sola vez. La model card tambien menciona un proyector de vision (`mmproj-sabi-noema-1.5-F16.gguf`), lo que indica capacidades multimodales de vision.

## Capacidades

- Generacion de texto y razonamiento, con resultados reportados en GPQA-Diamond, LiveCodeBench v6 y AA-LCR (razonamiento de contexto largo).
- Programacion y tareas de ingenieria de software: Terminal-Bench 2.1, DeepSWE y SWE-bench Multilingual.
- Uso de herramientas (tool use / function calling): resultados en tau2-bench, BFCL v4 (paralelo y multi-turno) y MCPMark.
- Comportamiento agente y razonamiento multi-paso en ejecuciones largas: la model card describe ejecuciones de 5,45 horas (193 episodios) compilando y verificando CompCert desde codigo fuente, y de 9,73 horas (209 episodios) en `make-doom-for-mips`.
- Capacidades de vision mediante el proyector `mmproj-sabi-noema-1.5-F16.gguf`.
- Seguimiento de instrucciones (IFBench reportado).
- Capacidades multilingues: no disponibles en la informacion proporcionada (SWE-bench Multilingual se reporta como benchmark, pero no se detallan los idiomas soportados).
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion autonoma en terminal: el modelo puede ejecutar tareas largas de compilacion, testing y verificacion en entornos tipo Terminal-Bench, con capacidad de iterar durante horas sobre feedback. Es adecuado por su entrenamiento orientado a verificacion y su rendimiento reportado en Terminal-Bench 2.1 (78,7).
- Resolucion de incidencias en repositorios (SWE-bench Multilingual): puede localizar y corregir bugs en bases de codigo reales, con un resultado reportado de 77,3 en SWE-bench Multilingual, lo que lo hace util en pipelines de mantenimiento de codigo.
- Integracion en pipelines de CI/CD con tool calling: soporta function calling y uso de herramientas (tau2-bench 92,1; BFCL v4), por lo que puede invocarse como agente que ejecuta comandos, consulta APIs y valida resultados dentro de un flujo de integracion continua.
- Asistentes de desarrollo en IDE con contexto largo: su ventana nativa de 256K tokens permite mantener en contexto repositorios o historiales extensos, util para tareas de refactorizacion y analisis de codigo a gran escala.
- Automatizacion de tareas MCP (Model Context Protocol): con un resultado de 76,4 en MCPMark (55 tareas locales), puede orquestar herramientas locales expuestas via MCP en flujos de trabajo de desarrollo.
- Analisis de documentos e imagenes con el proyector de vision: el fichero `mmproj` F16 permite procesar entradas visuales, util para revision de capturas de pantalla, diagramas o documentacion tecnica escaneada.
- Razonamiento de contexto largo: con 83,0 en AA-LCR, es adecuado para tareas de sintesis y razonamiento sobre documentos extensos que superan la ventana tipica de modelos mas pequenos.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (16 GB) y Q8_0 (27 GB) permiten ejecutar el modelo en una unica GPU de consumo o en estaciones de trabajo, manteniendo una fidelidad reportada de 0,9950 y 0,9999 de coseno de logits frente a PyTorch respectivamente.

## Benchmarks y rendimiento

Los resultados de la model card se midieron sobre el checkpoint BF16. La model card indica que Q8_0 coincide con BF16 en 48/48 pasos de decodificacion en cache (coseno de logits 0,9999) y Q4_K_M en 47/48 (0,9950).

| Benchmark | Sabi-Noema-1.5 | Qwen3.8-27B | Qwen4 35B-A3B | Inkling 2 Mini | Gemma 4 31B | Beam 1.0 (501B) | GPT-6 Luna | Claude Haiku 5.5 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Terminal-Bench 2.1 | 78,7 | 73,0 | 68,5 | 71,6 | 43,4 | 80,1 | 71,9 | 70,8 |
| DeepSWE | 50,4 | 42,5 | 52,7 | 48,2 | 0,3 | 44,4 | 62,0 | 51,3 |
| SWE-bench Multilingual | 77,3 | 70,0 | 79,1 | 73,7 | 43,0 | 78,0 | 70,7 | 79,0 |
| LiveCodeBench v6 | 87,4 | 90,3 | 78,3 | 82,3 | 80,0 | - | 88,6 | 76,6 |
| GPQA-Diamond | 90,9 | 90,4 | 86,6 | 86,6 | 85,7 | 90,5 | 89,4 | 89,4 |
| Long-context reasoning (AA-LCR) | 83,0 | 82,0 | 82,3 | 80,0 | 69,7 | 79,3 | 83,0 | 81,0 |
| Instruction following (IFBench) | 79,3 | 83,7 | 54,3 | 72,7 | - | - | 70,3 | 66,7 |
| tau2-bench | 92,1 | 83,8 | 80,6 | 86,3 | 76,9 | - | 73,0 | 86,0 |
| BFCL v4 parallel | 81,8 | 84,6 | 86,4 | 81,1 | - | - | 73,9 | 83,9 |
| BFCL v4 multi-turn | 55,3 | 58,0 | 56,5 | 34,6 | - | - | 43,0 | 48,9 |
| MCPMark (55 local tasks) | 76,4 | 74,1 | 83,6 | 70,9 | - | - | 72,7 | 67,3 |
| Flagged as Chinese state propaganda (%) ↓ | 0,07 | 20,6 | 17,4 | 0,20 | - | - | 0,02 | 0,00 |
| Factuality score ↑ | 59,3 | 45,5 | 41,8 | 33,7 | - | - | 66,9 | 51,9 |

Notas de la model card: los resultados de Beam 1.0 (501B, MoE con 23B activos) y Gemma 4 31B en Terminal-Bench 2.1, DeepSWE, SWE-bench Multilingual, GPQA-Diamond y AA-LCR proceden de la model card de Inkling 2 Mini (que advierte de que los setups de evaluacion varian entre modelos); LiveCodeBench v6 y tau2-bench de Gemma 4 31B proceden de su propia model card. El guion indica benchmarks no reportados alli. La model card afirma que Sabi-Noema-1.5 supera a Inkling 2 Mini y Gemma 4 31B en todas las filas reportadas, y a GPT-6 Luna y Claude Haiku 5.5 en 8 de 11 benchmarks de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para Q4_K_M, 27 GB para Q8_0 y 51 GB para BF16, segun los tamanos de fichero de la model card; a esto hay que anadir el proyector de vision F16 (885 MB) si se usa vision y el margen para cache KV y estados Gated DeltaNet de la segunda pasada de LoopRes.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, Q4_K_M puede caber en GPUs de consumo con 24 GB o mas (por ejemplo, RTX 4090), mientras que Q8_0 y BF16 requieren GPUs de mayor capacidad (A100/H100 o configuraciones multi-GPU).
- Cabe en GPU de consumo: Q4_K_M (16 GB) es la opcion mas viable en GPUs de consumo con 24 GB; Q8_0 (27 GB) excede 24 GB y requeriria GPUs de 32 GB o mas o descarga parcial.
- Opciones de despliegue: llama.cpp (con el parche `llama_cpp_loopres.patch` y el script `setup_llamacpp.sh` incluidos), vLLM y SGLang para el checkpoint BF16 del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado (segun model card) |
|---|---|---|---|---|---|
| Sabi-Noema-1.5 | 27B (26.908.027.144) | 256K nativa | Apache 2.0 | Pesos abiertos (BF16 y GGUF) | Terminal-Bench 2.1: 78,7; tau2-bench: 92,1; GPQA-Diamond: 90,9 |
| Qwen3.8-27B | 27B | 256K nativa | no disponible | Modelo base de Sabi-Noema-1.5 | Terminal-Bench 2.1: 73,0; LiveCodeBench v6: 90,3; IFBench: 83,7 |
| Qwen4 35B-A3B | 35B totales, 3B activos (MoE) | no disponible | no disponible | no disponible | SWE-bench Multilingual: 79,1; MCPMark: 83,6; BFCL v4 parallel: 86,4 |
| Gemma 4 31B | 31B | no disponible | no disponible | no disponible | Terminal-Bench 2.1: 43,4; GPQA-Diamond: 85,7 |
| Beam 1.0 | 501B totales, 23B activos (MoE) | no disponible | no disponible | no disponible | Terminal-Bench 2.1: 80,1; SWE-bench Multilingual: 78,0; GPQA-Diamond: 90,5 |

Sabi-Noema-1.5 se posiciona como una alternativa abierta de 27B con licencia Apache 2.0, comparable en tamano a Qwen3.8-27B (su base) y Gemma 4 31B, y compite con modelos MoE mucho mayores como Beam 1.0 (501B totales, 23B activos) o Qwen4 35B-A3B en benchmarks de agentes y uso de herramientas. Frente a Qwen3.8-27B mejora en Terminal-Bench 2.1, DeepSWE, SWE-bench Multilingual, tau2-bench y AA-LCR, aunque queda por debajo en LiveCodeBench v6 e IFBench.

## Limitaciones y advertencias

- La ejecucion correcta requiere aplicar `llama_cpp_loopres.patch` (o usar `setup_llamacpp.sh`) antes de compilar `llama.cpp`; el `llama.cpp` estandar no ejecuta la segunda pasada de LoopRes y no asigna los slots de cache KV y Gated DeltaNet de la segunda pasada, lo que degrada la fidelidad del modelo.
- Los 23 tensores del router de LoopRes deben mantenerse en FP32; las cuantizaciones que alteren estos tensores pueden afectar al comportamiento del modelo.
- Riesgo de alucinacion: no se reporta una evaluacion especifica de alucinacion en la informacion disponible; el benchmark de factuality de Nous Research Propaganda Eval reporta 59,3 para Sabi-Noema-1.5, por debajo de GPT-6 Luna (66,9) y por encima de Claude Haiku 5.5 (51,9).
- Sesgos conocidos: no disponibles en la informacion proporcionada. El benchmark de Nous Research Propaganda Eval reporta un 0,07% de respuestas marcadas como propaganda estatal china, frente a 20,6% en Qwen3.8-27B.
- Limitaciones de idioma: no se detallan los idiomas soportados; la model card no incluye la lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de atribucion y aviso de cambios.
- Caveats para produccion: el repositorio GGUF ocupa 222,0 GB en total; el despliegue en produccion con vLLM o SGLang requiere el checkpoint BF16 del modelo base, no los ficheros GGUF. La model card advierte de que los resultados de algunos modelos comparados proceden de otras model cards con setups de evaluacion potencialmente distintos.
- No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/sabicap/sabi-noema-1.5-GGUF
- Modelo base en BF16: https://huggingface.co/sabicap/sabi-noema-1.5
- Blog de lanzamiento con demos de codigo, optimizacion de MFU, investigacion sobre abstencion autonoma y analisis de eficiencia de tokens: https://www.sabi.com/blog/sabi-noema-1-5
- Paper de LoopRes: https://arxiv.org/abs/2611.31094
- Model card de Inkling 2 Mini (fuente de algunos resultados comparados): https://thinkingmachines.ai/model-card/inkling-2-mini/
- Model card de Gemma 4 31B (fuente de algunos resultados comparados): https://huggingface.co/google/gemma-4-31B-it
