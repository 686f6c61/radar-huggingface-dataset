# perplexity-ai/hydra-1-flash

## Resumen

Perplexity Hydra 1 Flash es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) de 321.323 millones de parametros totales, con 288 expertos por capa y 8 activos por token. Ha sido desarrollado por Perplexity AI mediante post-entrenamiento con aprendizaje por refuerzo (RL) puro a gran escala sobre el modelo base zai-org/GLM-5.3-Flash. Su proposito principal es la investigacion web autonoma, tanto en modo de un solo agente como en configuraciones multi-agente donde varios peers comparten los mismos pesos de politica, ejecutan busquedas web y codigo en un sandbox de JavaScript y se coordinan de forma asincrona mediante un tablon de mensajes compartido.

El modelo esta disenado especificamente para tareas de deep research y flujos agenticos de varios pasos, con entrenamiento que abarca aproximadamente 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 dias. Se distribuye en formato FP8-GPTQ fusionado bajo licencia MIT, lo que facilita su uso comercial y su despliegue en motores de inferencia compatibles con OpenAI. Su relevancia actual radica en que combina escala MoE de 321B con un esquema de RL asincrono para coordinacion multi-agente sin supervision sobre los mensajes entre agentes, un enfoque poco comun en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 288 expertos por capa, 8 activos por token |
| Parametros totales | 321.323.031.390 (321,3B) |
| Parametros activos | 8 de 288 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8-GPTQ (pesos fusionados); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8-GPTQ) |
| Modelo base | zai-org/GLM-5.3-Flash |
| Tamano del repositorio | 328,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Hydra 1 Flash parte de GLM-5.3-Flash, un transformer MoE de 321B parametros con 288 expertos por capa y 8 activos por token. El post-entrenamiento se realizo mediante RL puro con LoRA de rango 32, utilizando CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta critica junto con el coste de herramientas. No se empleo supervision sobre los mensajes intercambiados entre agentes, de modo que la coordinacion multi-agente emerge del propio proceso de RL. El entrenamiento abarco unos 212.000 millones de tokens distribuidos en 12.000 sandboxes ejecutados sobre 1.000 GPU NVIDIA GB300 durante aproximadamente 5 dias.

El diseno multi-agente permite que varios peers con los mismos pesos de politica ejecuten busquedas web y codigo en un sandbox de JavaScript, coordinados de forma asincrona a traves de un tablon de mensajes compartido. El modelo se distribuye con pesos FP8-GPTQ fusionados, lo que reduce el requisito de memoria frente a precision completa y permite servirlo con motores de inferencia compatibles con OpenAI como vLLM o SGLang. El harness y la CLI asociados (perplexityai/hydra, escritos en Rust) aportan el modo de codigo JavaScript, el tablon de mensajes y la inferencia compatible con Chat Completions.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso orientado a investigacion.
- Ejecucion de busquedas web y de codigo en un sandbox de JavaScript.
- Coordinacion multi-agente asincrona mediante un tablon de mensajes compartido, con escalado de equipo de K=1 a K=4, K=8 y K=16 peers en zero-shot.
- Modos de esfuerzo de razonamiento configurables: low, high y max.
- Capacidades de deep research y resolucion de tareas agenticas de varios pasos.
- Soporte de tool calling mediante el harness y la CLI de Perplexity (compatible con OpenAI Chat Completions).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion legal automatizada: el modelo obtiene un 55,77% en Legal Research Bench v2 de Vals AI a un coste de 0,09 USD, por encima del 47,60% a 0,23 USD del modelo base, lo que lo hace adecuado para pipelines de analisis documental y jurisprudencia con restricciones de coste.
- Analisis financiero agentico: en Finance Agent v2.1 alcanza un 63,52% a 0,06 USD frente al 60,59% a 0,07 USD del base, siendo util para extraccion y sintesis de datos financieros con multiples fuentes.
- Deep research multi-agente: con K=4 peers en esfuerzo high el reward medio sube de 65,5% a 80,6% y la latencia modelada baja de 97 a 69,3 minutos, lo que lo hace apropiado para informes de investigacion que requieren paralelizacion.
- Automatizacion de busquedas web con ejecucion de codigo: el sandbox de JavaScript permite validar y transformar datos recuperados antes de responder, util en tareas de scraping estructurado y verificacion de hechos.
- Asistentes de investigacion en produccion: al ser compatible con motores OpenAI (vLLM, SGLang) y con la CLI hydra, se puede integrar en backends existentes sin reescribir la capa de inferencia.
- Evaluacion comparativa de coste por tarea: su posicion en la frontera de Pareto coste-precision de Vals AI lo hace adecuado para entornos donde el coste por consulta es critico.
- Orquestacion de equipos de agentes en zero-shot: la generalizacion a K=8 y K=16 peers sin reentrenamiento permite desplegar equipos grandes de agentes para tareas de cobertura amplia.

## Benchmarks y rendimiento

| Benchmark | Hydra 1 Flash | GLM-5.3-Flash (base) | Otros |
|---|---|---|---|
| WANDR (reward medio, K=1, esfuerzo emparejado) | +35 puntos porcentuales sobre el base | referencia | supera a Claude Sonnet 5.5; iguala a Claude Opus 5.5 a menor coste por tarea |
| WANDR (K=4, esfuerzo high) | 80,6% reward medio; latencia modelada 69,3 min | no disponible | K=1 high: 65,5% reward, 97 min |
| Legal Research Bench v2 (Vals AI) | 55,77% a 0,09 USD | 47,60% a 0,23 USD | #1 modelo open-weight a 16 de diciembre de 2026 |
| Finance Agent v2.1 (Vals AI) | 63,52% a 0,06 USD | 60,59% a 0,07 USD | cerca de la frontera de Pareto |

Los datos de WANDR corresponden a esfuerzo low, high y max (low, medium y high para modelos Claude). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks clasicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 321,3B parametros en FP8-GPTQ el peso ronda los 321 GB, por lo que se requiere hardware de clase servidor con memoria agregada superior a ese umbral.
- GPU recomendadas: el entrenamiento se realizo sobre NVIDIA GB300; para inferencia se espera hardware de clase H100/H200/B200/GB300 con memoria suficiente para los pesos FP8.
- GPU de consumo: no cabe en GPU consumer (RTX 4090, 24 GB) por el tamano de los pesos FP8.
- Opciones de despliegue: vLLM y SGLang con soporte OpenAI-compatible; CLI y harness de Perplexity (perplexityai/hydra, instalable con `cargo install --locked --git https://github.com/perplexityai/hydra.git hydra-harness`); Ollama y llama.cpp no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles de forma directa; la latencia modelada en WANDR es de 97 minutos (K=1, high) y 69,3 minutos (K=4, high) por tarea de investigacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Perplexity Hydra 1 Flash | 321,3B MoE (8/288 activos) | no disponible | #1 open-weight en Legal Research Bench v2; 80,6% WANDR K=4 | MIT | Hugging Face (perplexity-ai/hydra-1-flash) |
| zai-org/GLM-5.3-Flash | 321B MoE (modelo base) | no disponible | 47,60% Legal Research Bench v2; 60,59% Finance Agent v2.1 | no disponible | Hugging Face (zai-org/GLM-5.3-Flash) |
| Claude Sonnet 5.5 | no disponible | no disponible | superado por Hydra en WANDR a esfuerzo emparejado | propietaria | API de Anthropic |
| Claude Opus 5.5 | no disponible | no disponible | igualado por Hydra en WANDR a menor coste por tarea | propietaria | API de Anthropic |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; en tareas de investigacion web el modelo depende de las herramientas de busqueda y del sandbox para fundamentar las respuestas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, por lo que no se puede garantizar cobertura multilingue ni ventanas largas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; debe conservarse el aviso de copyright y la atribucion correspondiente.
- Caveats para produccion: el modelo esta disenado para ejecutarse con el harness de Perplexity (sandbox JavaScript, tablon de mensajes); usarlo fuera de ese harness puede degradar el comportamiento multi-agente. El tamano de 328,4 GB en FP8-GPTQ exige infraestructura de servidor. No se han publicado datos de contexto, idiomas ni benchmarks clasicos.
- El modelo base es GLM-5.3-Flash; las limitaciones heredadas de dicho base no estan documentadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio del harness y CLI: https://github.com/perplexityai/hydra
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.35149
- Benchmark Legal Research Bench v2 (Vals AI): https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1 (Vals AI): https://www.vals.ai/benchmarks/fabv2-1
