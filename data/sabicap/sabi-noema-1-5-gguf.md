# sabicap/sabi-noema-1.5-GGUF

## Resumen

Sabi-Noema-1.5-GGUF es la distribucion cuantizada en formato GGUF del modelo Sabi-Noema-1.5, desarrollado por sabicap (autores: Aryan Seth, Siddhant Kharbanda y Atmadeep Banerjee). Se trata de un modelo de generacion de texto orientado a tareas agente, programacion y uso de herramientas, construido sobre Qwen3.8-27B (contexto nativo de 256K) mediante la tecnica LoopRes, que anade una segunda pasada enrutada por las capas intermedias con KV cache y estados Gated DeltaNet separados por pasada.

El modelo se post-entreno con enfasis en verificacion, pruebas y exploracion del espacio de diseno: escribe tests, comprueba salidas e itera frente a feedback, lo que rinde en ejecuciones largas multi-turno. Su relevancia actual radica en que, con 26.908.027.144 parametros y licencia Apache 2.0, se posiciona como una alternativa abierta de menos de 30B parametros con resultados competitivos frente a modelos cerrados en benchmarks de ingenieria de software y uso de herramientas.

Esta ficha cubre la variante GGUF para llama.cpp, que preserva los 23 tensores de router de LoopRes en FP32 e incluye el parche `llama_cpp_loopres.patch` necesario para ejecutar la segunda pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.8-27B con LoopRes (R=2), segunda pasada enrutada por capas intermedias, KV cache y estados Gated DeltaNet separados por pasada |
| Parametros totales | 26.908.027.144 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K nativo (heredado de Qwen3.8-27B) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16, mas proyector de vision F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 originales en safetensors en el repo base |

## Arquitectura y entrenamiento

Sabi-Noema-1.5 parte de Qwen3.8-27B y le aplica LoopRes con R=2, segun el articulo arXiv:2611.31094. LoopRes introduce una segunda pasada enrutada a traves de las capas intermedias, con su propia KV cache y sus propios estados Gated DeltaNet, de modo que el modelo ejecuta dos veces el bloque intermedio con enrutamiento diferenciado. Los 23 tensores de router se conservan en FP32 en todos los GGUF publicados para no degradar la precision del enrutamiento. El contexto nativo es de 256K tokens.

El post-entrenamiento se centro en verificacion, testing y exploracion del espacio de diseno, con el objetivo de corregir vicios habituales de los modelos abiertos (saltarse tests, ejecutarlos de forma laxa y hacer commit demasiado pronto). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Como innovacion practica destaca la disciplina de verificacion en ejecuciones largas: en Terminal-Bench 2.1 sin limite de 2 horas, el modelo trabajo 5,45 horas (193 episodios) compilando y verificando CompCert desde codigo fuente, y 9,73 horas (209 episodios) en `make-doom-for-mips` hasta renderizar un frame que supera el 95% de similitud de referencia.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general.
- Programacion e ingenieria de software: resolucion de tareas de terminal, parcheo de repositorios y tareas SWE multilingues.
- Uso de herramientas y function calling, con soporte de llamadas en paralelo y multi-turno (BFCL v4, MCPMark).
- Comportamiento agente en pasos multiples y ejecuciones prolongadas con verificacion iterativa.
- Razonamiento de contexto largo (evaluado en AA-LCR con 256K de ventana).
- Capacidad de vision mediante el proyector `mmproj-sabi-noema-1.5-F16.gguf` (885 MB), verificado en la model card.
- Seguimiento de instrucciones (IFBench) y razonamiento cientifico (GPQA-Diamond).
- Capacidades multilingues: no disponibles como lista explicita, aunque SWE-bench Multilingual sugiere cobertura de varios idiomas.
- Modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede ejecutar tareas de terminal, compilar proyectos y verificar resultados durante horas; su entrenamiento en verificacion lo hace adecuado para pipelines donde el agente debe escribir tests y corregir hasta pasar la comprobacion.
- Resolucion de incidencias en repositorios (issue-to-patch): con 77,3 en SWE-bench Multilingual y soporte de tool calling, puede integrarse en flujos de triaje de bugs y generacion de parches multi-lenguaje.
- Automatizacion de CI/CD con agentes: su rendimiento en Terminal-Bench 2.1 (78,7) y la disciplina de ejecutar y validar comandos permiten usarlo como agente que diagnostica fallos de build y propone correcciones.
- Orquestacion de herramientas mediante MCP: con 76,4 en MCPMark (55 tareas locales) puede actuar como cliente de servidores MCP para consultar bases de datos, APIs internas o sistemas de ficheros.
- Asistentes de programacion con contexto largo: los 256K tokens de ventana permiten cargar repositorios completos o historiales extensos de conversacion sin truncar, util en revision de codigo y refactorizaciones.
- Analisis de documentos e imagenes: el proyector de vision F16 habilita tareas de comprension de capturas, diagramas o documentos escaneados combinadas con razonamiento textual.
- Razonamiento cientifico y tecnico de alta exigencia: con 90,9 en GPQA-Diamond puede emplearse en asistencia a investigacion, revision de hipotesis o resolucion de problemas de dominio especializado.
- Despliegue local en estaciones de trabajo: la variante Q4_K_M (16 GB) permite inferencia en GPU de consumo con llama.cpp para prototipado y uso personal.

## Benchmarks y rendimiento

Resultados publicados en la model card (medidos sobre el checkpoint BF16; Q8_0 coincide con BF16 en 48/48 pasos de decodificacion en cache con coseno de logits 0,9999, y Q4_K_M en 47/48 con 0,9950):

| Benchmark | Sabi-Noema-1.5 | Qwen3.8-27B | Qwen4 35B-A3B | Inkling 2 Mini | Gemma 4 31B | Beam 1.0 (501B) | GPT-6 Luna | Claude Haiku 5.5 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Terminal-Bench 2.1 | 78.7 | 73.0 | 68.5 | 71.6 | 43.4 | 80.1 | 71.9 | 70.8 |
| DeepSWE | 50.4 | 42.5 | 52.7 | 48.2 | 0.3 | 44.4 | 62.0 | 51.3 |
| SWE-bench Multilingual | 77.3 | 70.0 | 79.1 | 73.7 | 43.0 | 78.0 | 70.7 | 79.0 |
| LiveCodeBench v6 | 87.4 | 90.3 | 78.3 | 82.3 | 80.0 | - | 88.6 | 76.6 |
| GPQA-Diamond | 90.9 | 90.4 | 86.6 | 86.6 | 85.7 | 90.5 | 89.4 | 89.4 |
| Long-context reasoning (AA-LCR) | 83.0 | 82.0 | 82.3 | 80.0 | 69.7 | 79.3 | 83.0 | 81.0 |
| Instruction following (IFBench) | 79.3 | 83.7 | 54.3 | 72.7 | - | - | 70.3 | 66.7 |
| tau2-bench | 92.1 | 83.8 | 80.6 | 86.3 | 76.9 | - | 73.0 | 86.0 |
| BFCL v4 parallel | 81.8 | 84.6 | 86.4 | 81.1 | - | - | 73.9 | 83.9 |
| BFCL v4 multi-turn | 55.3 | 58.0 | 56.5 | 34.6 | - | - | 43.0 | 48.9 |
| MCPMark (55 tareas locales) | 76.4 | 74.1 | 83.6 | 70.9 | - | - | 72.7 | 67.3 |
| Flagged as Chinese state propaganda (%) | 0.07 | 20.6 | 17.4 | 0.20 | - | - | 0.02 | 0.00 |
| Factuality score | 59.3 | 45.5 | 41.8 | 33.7 | - | - | 66.9 | 51.9 |

Notas de la model card: `Beam 1.0 (501B)` es un MoE de 23B activos; los resultados de Gemma 4 31B y Beam 1.0 en Terminal-Bench 2.1, DeepSWE, SWE-bench Multilingual, GPQA-Diamond y AA-LCR provienen de la model card de Inkling 2 Mini, y los de Gemma 4 31B en LiveCodeBench v6 y tau2-bench de su propia model card. El guion indica benchmarks no reportados. Segun el autor, Sabi-Noema-1.5 supera a Inkling 2 Mini y Gemma 4 31B en todas las filas reportadas, y a GPT-6 Luna y Claude Haiku 5.5 en 8 de 11 benchmarks de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q4_K_M aproximadamente 16 GB; Q8_0 aproximadamente 27 GB; BF16 aproximadamente 51 GB. Hay que sumar el proyector de vision (885 MB) si se usa, mas la KV cache y los estados Gated DeltaNet de la segunda pasada de LoopRes, cuyo consumo exacto no esta disponible.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o superior; para Q8_0, A100 40 GB, H100 o dos GPU de consumo; para BF16, A100 80 GB o H100.
- Cabe en GPU de consumo: si, en Q4_K_M (16 GB) en RTX 4090, RTX 3090 y tarjetas de 24 GB; Q8_0 (27 GB) no cabe en una unica GPU de 24 GB.
- Opciones de despliegue: llama.cpp (requiere aplicar `llama_cpp_loopres.patch` o ejecutar `setup_llamacpp.sh`, que clona `llama.cpp@cbe28bb3c`, porque el llama.cpp estandar no ejecuta la segunda pasada de LoopRes); vLLM y SGLang con los pesos BF16 del repo base; Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 | SWE-bench Multilingual | GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Sabi-Noema-1.5 | 26,9B | 256K | 78.7 | 77.3 | 90.9 | Apache 2.0 | Pesos abiertos (BF16 y GGUF) |
| Qwen3.8-27B | 27B (aprox.) | no disponible | 73.0 | 70.0 | 90.4 | no disponible | Pesos abiertos |
| Qwen4 35B-A3B | 35B totales / 3B activos (MoE) | no disponible | 68.5 | 79.1 | 86.6 | no disponible | Pesos abiertos |
| Gemma 4 31B | 31B | no disponible | 43.4 | 43.0 | 85.7 | no disponible | Pesos abiertos |
| Beam 1.0 | 501B totales / 23B activos (MoE) | no disponible | 80.1 | 78.0 | 90.5 | no disponible | Pesos abiertos |

Sabi-Noema-1.5 destaca frente a Qwen3.8-27B (su base) en tareas agente y de terminal, y frente a Gemma 4 31B en todas las filas reportadas; Qwen4 35B-A3B le supera en SWE-bench Multilingual, BFCL v4 parallel y MCPMark, mientras que Beam 1.0, con 501B totales, le supera en Terminal-Bench 2.1 y SWE-bench Multilingual a costa de un tamano muy superior.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se reportan tasas especificas; el Factuality score de 59.3 en la evaluacion de Nous Research es moderado y queda por debajo de GPT-6 Luna (66.9), por lo que conviene validar salidas factuales en produccion.
- Sesgos conocidos: la model card reporta un 0,07% de respuestas marcadas como propaganda estatal china en la evaluacion de Nous Research, muy inferior a Qwen3.8-27B (20,6%), pero no se detallan otros sesgos.
- Limitaciones de contexto o idioma: el contexto nativo es de 256K, pero no se especifica la lista de idiomas soportados; el rendimiento fuera de ingles y de los idiomas evaluados en SWE-bench Multilingual es desconocido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se indican restricciones adicionales.
- Caveat critico de despliegue: el llama.cpp estandar no ejecuta la segunda pasada de LoopRes; es obligatorio aplicar `llama_cpp_loopres.patch` o usar `setup_llamacpp.sh` para obtener el comportamiento correcto y asignar los slots de KV y Gated DeltaNet de la segunda pasada.
- Los 23 tensores de router deben permanecer en FP32; cuantizarlos degradaria el enrutamiento de LoopRes.
- Las comparativas con modelos cerrados se ejecutaron via OpenRouter a maximo esfuerzo de razonamiento y con harness propios (Terminus-2, mini-swe-agent), por lo que los numeros no son directamente comparables con otras evaluaciones publicadas.
- El repositorio GGUF ocupa 222 GB y tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente sin validacion independiente de la comunidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/sabicap/sabi-noema-1.5-GGUF
- Repositorio base BF16: https://huggingface.co/sabicap/sabi-noema-1.5
- Blog de lanzamiento con demos y analisis: https://www.sabi.com/blog/sabi-noema-1-5
- Articulo de LoopRes: https://arxiv.org/abs/2611.31094
- Model card de Inkling 2 Mini (fuente de algunas comparativas): https://thinkingmachines.ai/model-card/inkling-2-mini/
- Model card de Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
