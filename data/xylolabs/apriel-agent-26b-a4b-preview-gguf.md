# Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF

## Resumen

Apriel-Agent-26B-A4B-Preview-GGUF es la version cuantizada en formato GGUF del modelo ServiceNow-AI/Apriel-Agent-26B-A4B-Preview, un modelo de agentes empresariales de pesos abiertos desarrollado por ServiceNow CoreAI mediante post-entrenamiento sobre Gemma 4 26B-A4B-it. Con una arquitectura de mezcla de expertos (MoE) de aproximadamente 26.000 millones de parametros totales y 4.000 millones activos por token, esta disenado para ejecutar flujos de trabajo entre aplicaciones, seguir politicas organizativas y resolver peticiones de clientes en infraestructura propia.

La version publicada por Xylolabs convierte el modelo base a GGUF con cuantizaciones de tipo imatrix y mantiene el codificador de vision en Q8_0, de modo que conserva la modalidad de imagen y texto del modelo original. Los archivos van desde Q4_K_M (17,72 GB) hasta Q8_0 (26,86 GB), lo que permite ejecutar un modelo empresarial de agentes con capacidad de vision en hardware consumer y en despliegues con llama.cpp.

Su relevancia actual radica en la combinacion de licencia MIT para los pesos, soporte de tool calling y razonamiento en multiples pasos orientado a software empresarial, y una evaluacion publicada en benchmarks agenticos de empresa (AutomationBench, EnterpriseOps Gym, τ³-Banking) que lo situa en competencia con modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) heredada de Gemma 4, con torre de vision |
| Parametros totales | 25.233.142.046 (aprox. 26B) |
| Parametros activos | 4B por token |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 32768) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M (imatrix); codificador de vision en Q8_0 |
| Idiomas soportados | no disponible (la evaluacion menciona ingles y coreano) |
| Licencia | MIT (modelo base Gemma 4 bajo Apache-2.0) |
| Formato de pesos | GGUF (safetensors en el modelo base ServiceNow-AI) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de mezcla de expertos de Gemma 4, con aproximadamente 26B de parametros totales y 4B activos por token, e incorpora el codificador de vision de Gemma 4, que en este repositorio GGUF se conserva en Q8_0. El modelo base es un post-entrenamiento de Gemma 4 26B-A4B-it realizado por ServiceNow CoreAI, orientado especificamente a ejecucion de flujos de trabajo, gobierno de politicas, atencion al cliente con base de conocimiento y analisis de hojas de calculo, apoyandose en las capacidades multilingues y de comprension de imagenes de Gemma 4.

El repositorio cuantizado aplica imatrix para la generacion de los archivos GGUF. Xylolabs publica una evaluacion de fidelidad frente al modelo BF16 basada en divergencia KL y acuerdo top-1 sobre las respuestas de chat del propio modelo (56 prompts retenidos: 44 generales, 6 en coreano y 6 de trabajo de oficina y codigo, la mitad en modo de razonamiento). El modelo recomienda modo de razonamiento con temperatura 1.0, top-p 0.95 y top-k 64, valores que estan almacenados en los propios archivos GGUF. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo think (etiquetas think soportadas), con la mitad de los prompts de evaluacion ejecutados en ese modo.
- Comprension de imagenes y texto (pipeline image-text-to-text), con el codificador de vision operativo en el servidor de llama.cpp.
- Tool calling y function calling orientado a flujos empresariales.
- Ejecucion de agentes multi-paso: planificacion y resolucion de tareas entre aplicaciones, con cumplimiento de politicas organizativas.
- Atencion al cliente con soporte sobre base de conocimiento.
- Analisis de hojas de calculo y tareas ofimaticas.
- Capacidades multilingues heredadas de Gemma 4 (ingles y coreano verificados en la evaluacion; el resto no disponible).
- Compatible con endpoints (tag endpoints_compatible del Hub).

## Casos de uso

- Atencion al cliente automatizada: el modelo esta entrenado para resolver peticiones de clientes respetando politicas organizativas y respondiendo con informacion apoyada en conocimiento. Su modo de razonamiento y su ventana de trabajo (el ejemplo de la model card usa 32.768 tokens) permiten conversaciones multi-turno con historial largo.
- Orquestacion de flujos de trabajo en software empresarial: con 4B de parametros activos por token, es viable en produccion para ejecutar cadenas de acciones con tool calling entre sistemas internos (CRM, ERP, ticketing).
- Agente de soporte a politicas internas: el modelo puede consultar documentos de politica y decidir acciones permitidas, un escenario coherente con los benchmarks EnterpriseOps Gym y AutomationBench citados por ServiceNow.
- Analisis de hojas de calculo y documentos ofimaticos: la evaluacion incluye prompts especificos de trabajo de oficina; el modelo puede extraer, resumir y razonar sobre datos tabulares.
- Procesamiento de documentos con imagenes: gracias a la torre de vision en Q8_0, puede inspeccionar capturas, formularios o facturas y combinarlos con razonamiento textual en un mismo flujo.
- Asistente de codigo integrado en agentes de desarrollo: la model card indica un flujo de arranque rapido pensado para agentes de codigo (prompt a un agente que ejecuta el modelo en llama.cpp), lo que sugiere uso como backend de agentes que operan herramientas y APIs.
- Despliegue on-premise de agentes con requisitos de soberania: licencia MIT y ejecucion con llama.cpp permiten alojar el modelo en infraestructura propia sin depender de APIs de terceros.

## Benchmarks y rendimiento

Metricas agenticas publicadas por ServiceNow para el modelo base:

| Benchmark | Resultado |
|---|---|
| AutomationBench (Public, strict pass rate) | 38,83% |
| EnterpriseOps Gym v1.1 | 58,63% |
| τ³-Banking | 40,55% |

Fidelidad de las cuantizaciones GGUF frente a BF16 (Xylolabs):

| Cuantizacion | Tamano | KL | Top-1 | Answers |
|---|---:|---:|---:|---:|
| Q8_0 | 26,86 GB | 0,0049 | 98,44% | 7/7 |
| Q6_K | 23,17 GB | 0,0058 | 98,41% | 7/7 |
| Q5_K_M | 19,88 GB | 0,0095 | 98,02% | 7/7 |
| Q4_K_M | 17,72 GB | 0,0179 | 97,06% | 7/7 |
| BF16 con otro tamano de batch | - | 0,0034 | 98,43% | - |

Con el codificador de vision en Q8_0, el modelo de texto BF16 describio 16 imagenes de prueba con la misma calidad que el modelo BF16 original. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 18 GB para Q4_K_M (archivo de 17,72 GB), 20 GB para Q5_K_M (19,88 GB), 24 GB para Q6_K (23,17 GB) y 27 GB para Q8_0 (26,86 GB), mas la overhead de contexto KV y del codificador de vision en Q8_0.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q4_K_M y Q5_K_M con margen amplio; Q6_K y Q8_0 encajan con RTX 5090 (32 GB) o GPUs profesionales como A6000, L40S y H100. GPUs de datacenter (A100, H100) permiten contexto largo y mayor concurrencia.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y similares de 24 GB con Q4_K_M; Q5_K_M queda muy justo con contexto extendido. Como alternativa, puede repartirse entre GPU y CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server, version b13599 o posterior), con descarga directa desde el Hub; Ollama y vLLM pueden servir GGUF en funcion de su soporte de la arquitectura, aunque el ejemplo oficial de la model card es llama-server. En produccion, LiteLLM o el propio servidor llama.cpp permiten exponer una API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apriel-Agent-26B-A4B-Preview (GGUF) | 26B | 4B | no disponible | MIT | Hugging Face |
| Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible | no disponible |
| Reflection Beam 1.0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| NVIDIA Nemotron 3.5 Super VL | no disponible | no disponible | no disponible | no disponible | no disponible |

La evaluacion de ServiceNow compara a Apriel Agent con Inkling 2 Mini (tamano similar) y con modelos mucho mayores como Beam 1.0 y Nemotron 3.5 Super VL, señalando que es competitivo o mejor en benchmarks agenticos de empresa (media de τ³-Banking, τ³-Telecom, AutomationBench Public y EnterpriseOps Gym v1.1). No se detallan las cifras concretas de los modelos comparados en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion en tareas empresariales: como modelo generativo, puede inventar pasos de flujo, referencias a politicas o contenido de documentos; se recomienda validar acciones con herramientas y sistemas de registro.
- Sesgos: no se publican analisis de sesgos especificos del modelo; hereda los del modelo base Gemma 4, por lo que conviene auditar comportamiento en dominios sensibles.
- Cobertura de idiomas: los idiomas soportados no estan declarados en la informacion disponible; la evaluacion de ServiceNow solo verifica ingles y coreano, de modo que el rendimiento en castellano no esta documentado.
- Evaluacion de cuantizaciones sesgada a lo propio: las metricas KL y top-1 se calculan sobre las respuestas del propio modelo en 56 prompts, no sobre benchmarks estandar; la model card advierte que las diferencias entre Q8_0 y Q6_K estan dentro del ruido del propio BF16.
- La cuantizacion es de terceros (Xylolabs), no de ServiceNow; evalue el impacto de la cuantizacion en su caso de uso concreto antes de desplegar en produccion.
- Restricciones de licencia: los pesos del modelo cuantizado estan bajo MIT, pero el modelo base Gemma 4 se distribuye bajo Apache-2.0 y el repositorio incluye un fichero NOTICE; conviene revisar las condiciones de atribucion al redistribuir.
- El modelo es una version preliminar ("Preview") y puede cambiar en futuras revisiones; fije el commit hash (744fa2d243) para reproducibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF
- Modelo base: https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview
- Modelo Gemma 4 26B-A4B-it: https://huggingface.co/google/gemma-4-26B-A4B-it
- Playground: https://huggingface.co/spaces/ServiceNow-AI/apriel-playground
- Anuncio: https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview
- Informe tecnico: https://huggingface.co/spaces/ServiceNow-AI/apriel-agent-preview/resolve/main/assets/Apriel-Agent-Technical-Report.pdf
- Benchmarks del repositorio GGUF: https://huggingface.co/Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF/blob/main/BENCHMARKS.md
- Licencias y avisos: https://huggingface.co/Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF/blob/main/LICENSE.md y https://huggingface.co/Xylolabs/Apriel-Agent-26B-A4B-Preview-GGUF/blob/main/NOTICE
