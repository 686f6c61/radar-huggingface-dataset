# perplexity-ai/hydra-1-flash

## Resumen

Perplexity Hydra 1 Flash es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 321.000 millones de parametros totales, desarrollado por Perplexity AI y post-entrenado a partir de GLM-5.3-Flash (zai-org) mediante aprendizaje por refuerzo asincrono a gran escala. Esta especializado en investigacion web tanto en modo agente unico como en configuraciones multi-agente: varios peers que comparten los mismos pesos de politica, ejecutan busquedas web y codigo en un sandbox de JavaScript y se coordinan de forma asincrona mediante un tablon de mensajes compartido.

El modelo se publica con pesos FP8-GPTQ fusionados, licencia MIT y un harness propio en Rust (perplexityai/hydra) que expone un modo de codigo JavaScript y una API compatible con OpenAI Chat Completions. Con 288 expertos por capa y 8 activos por token, el modelo esta pensado para cargas de trabajo de deep research y agentes autonomos donde el coste por tarea y la latencia critica importan tanto como la precision.

Su relevancia actual radica en que demuestra que el RL puro sobre un modelo base abierto puede superar a modelos propietarios de referencia en tareas de investigacion legal y financiera, y que escalar el numero de peers (de K=1 a K=4, con generalizacion zero-shot hasta K=16) mejora el reward medio y reduce la latencia modelada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 288 expertos por capa, 8 activos por token |
| Parametros totales | 321.323.031.390 (321B) |
| Parametros activos | no disponible (8 de 288 expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8-GPTQ (pesos fusionados); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8-GPTQ fusionado) |

## Arquitectura y entrenamiento

Hydra 1 Flash parte de GLM-5.3-Flash, un transformer MoE de 321B parametros con 288 expertos por capa y 8 activos por token. El post-entrenamiento es RL puro: LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto (niveles low, high y max de razonamiento) y modelado de latencia de ruta critica mas coste de herramientas. No hay supervision sobre los mensajes entre agentes, lo que obliga al modelo a aprender la coordinacion de forma emergente.

El entrenamiento se realizo sobre aproximadamente 212.000 millones de tokens en 12.000 sandboxes, con 1.000 GPU NVIDIA GB300 durante unos 5 dias. Los peers comparten pesos de politica, ejecutan busquedas web y codigo JavaScript en sandbox y se comunican por un tablon de mensajes compartido. El harness y la CLI se distribuyen por separado en Rust, con modo de codigo JavaScript y compatibilidad con motores de inferencia OpenAI-compatible como vLLM o SGLang.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Investigacion web autonoma con ejecucion de busquedas y codigo en sandbox JavaScript.
- Coordinacion multi-agente asincrona mediante tablon de mensajes compartido, con escalado de peers K=1 a K=4 y generalizacion zero-shot a K=8 y K=16.
- Modo de codigo JavaScript (JavaScript Code Mode) en el harness.
- Soporte de agentes y razonamiento multi-paso para tareas de deep research.
- Compatibilidad con API OpenAI Chat Completions para integracion en pipelines existentes.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion legal automatizada: el modelo obtiene un 55,77% en Legal Research Bench v2 de Vals AI a 0,09 USD por tarea, frente al 47,60% a 0,23 USD del modelo base, lo que lo hace adecuado para analisis documental y busqueda de jurisprudencia con restricciones de coste.
- Agentes financieros: en Finance Agent v2.1 alcanza un 63,52% a 0,06 USD por tarea (frente al 60,59% a 0,07 USD del base), util para extraccion de datos de mercados y sintesis de informes.
- Deep research multi-agente: desplegando K=4 peers en esfuerzo alto se eleva el reward medio de 65,5% a 80,6% y se reduce la latencia modelada de 97 a 69,3 minutos, adecuado para informes de investigacion extensos.
- Pipelines de CI/CD con ejecucion de codigo: el sandbox JavaScript y el modo de codigo permiten ejecutar pruebas y scripts dentro del flujo del agente.
- Atencion al cliente con busqueda web: el modelo puede combinar conversacion multi-turno con recuperacion web en tiempo real, aunque la longitud de contexto no esta documentada.
- Automatizacion de tareas de back-office: coordinacion de varios peers sobre un tablon compartido para tareas con subtareas paralelizables (revision de contratos, conciliacion de datos).
- Evaluacion comparativa de agentes: su harness abierto en Rust y la CLI permiten reproducir experimentos de escalado K=1 a K=16 para investigacion en RL multi-agente.

## Benchmarks y rendimiento

| Benchmark | Hydra (K=1) | GLM-5.3-Flash (base) | Notas |
|---|---|---|---|
| WANDR (reward medio, esfuerzo alto) | 65,5% (K=1) / 80,6% (K=4) | mas de 35 puntos porcentuales por debajo a esfuerzo equivalente | Supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea |
| Legal Research Bench v2 (Vals AI) | 55,77% a 0,09 USD | 47,60% a 0,23 USD | #1 modelo open-weight a 16 de diciembre de 2026 |
| Finance Agent v2.1 (Vals AI) | 63,52% a 0,06 USD | 60,59% a 0,07 USD | Cerca de la frontera coste-precision publica |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks clasicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 328,4 GB en FP8-GPTQ; se requiere un nodo multi-GPU con al menos 350-400 GB de VRAM agregada para cargar los pesos completos.
- GPU recomendadas: NVIDIA GB300 (usadas en entrenamiento), H100 o A100 de 80 GB en configuracion multi-GPU; no cabe en una unica GPU consumer.
- GPU consumer: no es viable en RTX 4090 ni similares por el tamano de los pesos.
- Opciones de despliegue: vLLM o SGLang con soporte OpenAI-compatible, apuntando la CLI de Hydra (perplexityai/hydra) al endpoint; el harness se instala con `cargo install --locked --git https://github.com/perplexityai/hydra.git hydra-harness`.
- Latencia y throughput: no disponible; el informe menciona latencia modelada de 97 a 69,3 minutos al escalar de K=1 a K=4 en esfuerzo alto, pero no throughput por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Legal Research Bench v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Perplexity Hydra 1 Flash | 321B MoE (8/288 activos) | no disponible | 55,77% a 0,09 USD | MIT | Hugging Face + CLI Rust |
| GLM-5.3-Flash | 321B MoE (8/288 activos) | no disponible | 47,60% a 0,23 USD | no disponible | Hugging Face (zai-org) |
| Claude Sonnet 5.5 | no disponible | no disponible | superado por Hydra en WANDR | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | empatado por Hydra en WANDR a menor coste | propietaria | API |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion; al ser un modelo orientado a investigacion web, la calidad depende de las herramientas de recuperacion conectadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones adicionales conocidas.
- Caveats para produccion: el despliegue exige un nodo multi-GPU (328,4 GB de pesos FP8-GPTQ); el harness de referencia esta en Rust y la integracion con vLLM o SGLang requiere configuracion adicional; el entrenamiento multi-agente asume un tablon de mensajes compartido y un sandbox JavaScript, por lo que el comportamiento fuera de ese harness puede diferir del evaluado.
- Los resultados de Vals AI se obtuvieron con harnesses y herramientas de recuperacion externos, no con el harness propio, lo que debe tenerse en cuenta al reproducir.

## Enlaces

- Hugging Face: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio y CLI: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Vals AI Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
