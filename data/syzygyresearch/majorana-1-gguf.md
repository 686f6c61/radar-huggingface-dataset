# SyzygyResearch/Majorana-1-GGUF

## Resumen

Majorana-1-GGUF es la distribucion cuantizada en formato GGUF del modelo Majorana 1, publicado por SyzygyResearch. Se trata de una compresion extrema del modelo base Inkling-2-Mini (de Thinking Machines), que pasa de 18,89 GB en pesos originales a 5,59 GB de pesos de texto empaquetados, es decir, 1,716 bits por peso. El repositorio ocupa 5,7 GB en total y contiene un unico archivo `Majorana-1.gguf` de 5,32 GiB en disco.

El modelo base declara 2.810.117.459 parametros totales segun los safetensors, y las etiquetas del repositorio lo identifican como mixture-of-experts con arquitectura Inkling. La relevancia de esta publicacion radica en la agresividad de la cuantizacion: mantiene una retencion media del 99,9% frente al modelo original en 14 benchmarks, con una media del 102,6% en las tres suites agenticas. Esto sugiere que la compresion no solo preserva el rendimiento, sino que en tareas de agente y codigo llega a superar ligeramente al original.

La limitacion practica mas importante es que el GGUF no carga en llama.cpp estandar: requiere el fork Mach de SyzygyResearch, que implementa operaciones de decodificacion y payloads de tensores comprimidos propios. El modelo esta bajo licencia Apache 2.0 y el repositorio acumula 5458 descargas y 24 likes desde su creacion el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (familia Inkling-2-Mini) |
| Parametros totales | 2.810.117.459 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en los ejemplos de uso del autor; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | 1,716 bits por peso (formato comprimido propietario del fork Mach); no se listan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo `Majorana-1.gguf`, 5,32 GiB); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini, una arquitectura mixture-of-experts de la familia Inkling. El repositorio no detalla el numero de expertos, la dimension oculta ni la distribucion de parametros activos por token, por lo que esos datos no estan disponibles. La model card tampoco especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el codec de compresion: Majorana 1 almacena los tensores de texto en payloads comprimidos a 1,716 bits por peso y los decodifica mediante operaciones implementadas exclusivamente en el fork llama.cpp-mach. El autor indica que la ruta rapida de decodificacion es CUDA, optimizada para Ampere, Hopper y Blackwell; otros backends ejecutan las operaciones del codec en CPU. El GGUF incluye la plantilla de chat y solo contiene el modelo de texto: la torre de vision no esta incluida. Para decodificacion especulativa se puede usar el drafter oficial DSpark de Inkling-2-Mini (`mtp.safetensors`), exportado con el conversor del fork.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat embebida en el GGUF.
- Razonamiento matematico de competicion: AIME 2025 con 95,83 y MATH-500 con 98,20.
- Generacion de codigo: HumanEval+ con 94,51 y MBPP+ con 96,56.
- Razonamiento agentico en terminal y automatizacion: Terminal-Bench 2.1 con 76,11 y AutomationBench 1.0.6 con 55,67.
- Uso de herramientas y function calling: BFCL v3 con 67,01 sobre 4441 tareas.
- Seguimiento de instrucciones: IFEval con 91,13 e IFBench con 71,67.
- Ingenieria de software agentica: DeepSWE v1.1 con 46,73 usando Claude Code como agente.
- Decodificacion especulativa mediante el drafter DSpark del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida en este GGUF.

## Casos de uso

- Despliegue en GPU de consumo: con 5,32 GiB en disco, el modelo cabe en tarjetas de 8 GB o superiores con margen para la cache KV, lo que permite ejecutar un MoE de 2,8 mil millones de parametros en hardware de gama media.
- Agentes de terminal automatizados: el rendimiento de 76,11 en Terminal-Bench 2.1 lo hace adecuado para tareas de shell multi-paso, instalacion de dependencias y depuracion de entornos, con hasta 4 horas por tarea segun el harness del autor.
- Automatizacion de flujos de trabajo: AutomationBench 1.0.6 evalua 600 tareas en 6 dominios con hasta 50 pasos, un escenario representativo de orquestacion de herramientas y APIs.
- Asistencia de codigo en local: HumanEval+ de 94,51 y MBPP+ de 96,56 permiten integrarlo en editores o pipelines de CI/CD como generador de parches y tests, sin depender de servicios en la nube.
- Razonamiento matematico y tutoria: las puntuaciones en AIME 2025 y MATH-500 lo habilitan para resolver problemas de competicion y explicar el razonamiento paso a paso.
- Prototipado de agentes con function calling: BFCL v3 mide la seleccion y ejecucion de llamadas a funciones, util para construir asistentes que consultan APIs externas.
- Investigacion sobre cuantizacion extrema: sirve como referencia para estudiar la degradacion de un MoE comprimido a 1,716 bits por peso frente a su version en BF16.

## Benchmarks y rendimiento

Resultados publicados en la model card. La columna "Original" corresponde a Inkling-2-Mini tal como se publico, ejecutado con el mismo harness, ajustes y tareas.

| Benchmark | Tareas | Majorana 1 | Original | Retencion |
|---|---:|---:|---:|---:|
| DeepSWE v1.1 | 107 | 46,73 | 40,19 | 116,3% |
| Terminal-Bench 2.1 | 60 x 3 | 76,11 | 78,33 | 97,2% |
| AutomationBench 1.0.6 | 600 | 55,67 | 58,92 | 94,5% |
| AIME 2025 | 30 x 8 | 95,83 | 94,58 | 101,3% |
| HumanEval+ | 164 | 94,51 | 93,90 | 100,6% |
| GSM8K | 1319 | 95,68 | 95,22 | 100,5% |
| MATH-500 | 500 | 98,20 | 98,20 | 100,0% |
| MBPP+ | 378 | 96,56 | 96,56 | 100,0% |
| BFCL v3 | 4441 | 67,01 | 67,01 | 100,0% |
| AIME 2026 | 30 x 8 | 95,00 | 96,25 | 98,7% |
| MMLU-Redux | 5700 | 89,44 | 90,93 | 98,4% |
| IFEval | 541 | 91,13 | 92,98 | 98,0% |
| IFBench | 300 | 71,67 | 73,67 | 97,3% |
| MuSR | 756 | 64,95 | 67,99 | 95,5% |
| Media core (11 EvalScope) | | | | 99,1% |
| Media agentica (3 suites) | | | | 102,6% |
| Media global (14 benchmarks) | | | | 99,9% |

Condiciones declaradas: todas las pruebas se ejecutaron sobre `vllm/vllm-openai:inkling-2-mini` sin decodificacion especulativa y con temperatura 1,0. Terminal-Bench 2.1 uso Terminus 2 con 3 intentos por tarea y 4 horas por tarea; DeepSWE v1.1 uso Claude Code como agente con contexto KV BF16 de 512K y hasta 90 minutos por tarea; AutomationBench 1.0.6 cubre las 600 tareas con hasta 50 pasos y puntuacion segun la regla de Artificial Analysis. El autor advierte que las dos columnas deben compararse entre si y no con puntuaciones publicadas bajo otros agentes o limites de contexto.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 5,32 GiB; con cache KV a 32K tokens y overhead del runtime, se recomienda un minimo de 8 GB de VRAM.
- GPU recomendadas: la ruta rapida CUDA esta optimizada para Ampere, Hopper y Blackwell, es decir, A100, H100 y RTX 4090 entre otras. En otros backends las operaciones del codec se ejecutan en CPU y el rendimiento cae.
- GPU de consumo: cabe en tarjetas de 8 GB o mas, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores, siempre que se use el fork Mach con CUDA.
- Despliegue: exclusivamente mediante el fork `SyzygyResearch/llama.cpp-mach`. Se puede usar `llama-cli` directamente desde Hugging Face o `llama-server` con API compatible con OpenAI (`--jinja`). No carga en llama.cpp estandar ni, por tanto, en distribuciones que dependan de el.
- Decodificacion especulativa: opcional con el drafter DSpark (`mtp.safetensors` del modelo base), exportado a GGUF con el conversor del fork y activado con `--spec-type draft-dspark --spec-draft-n-max 3`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Majorana-1-GGUF | 2,81 B (MoE) | 32K en ejemplos | GGUF, 5,32 GiB, 1,716 bpw | Apache 2.0 | Requiere fork Mach de llama.cpp |
| Inkling-2-Mini (original) | 2,81 B (MoE) | no disponible | Safetensors, 18,89 GB | no disponible | Referencia de rendimiento; sirve como drafter DSpark |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

La comparacion cuantitativa relevante es interna: Majorana 1 conserva el 99,9% de la media global de Inkling-2-Mini reduciendo el peso de 18,89 GB a 5,59 GB de pesos de texto, una compresion de aproximadamente 3,4 veces.

## Limitaciones y advertencias

- Dependencia de un fork: el GGUF no carga en llama.cpp mainline. Cualquier pipeline de produccion debe compilar y mantener `SyzygyResearch/llama.cpp-mach`, lo que anade riesgo de mantenimiento y de compatibilidad futura.
- Rendimiento dependiente del backend: solo la ruta CUDA (Ampere, Hopper, Blackwell) es rapida; en otros backends el codec se ejecuta en CPU.
- Sin vision: la torre de vision no esta incluida en este GGUF.
- Idiomas soportados no documentados: no hay lista oficial de lenguas, lo que dificulta evaluar su idoneidad multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.
- Sesgos: no documentados por el autor.
- Caida en tareas de agente: AutomationBench 1.0.6 baja al 94,5% de retencion y Terminal-Bench 2.1 al 97,2%, por lo que en flujos agenticos largos la compresion si tiene coste.
- Contexto: los ejemplos usan 32K tokens; el contexto nativo del modelo base no se especifica, y el harness de DeepSWE uso 512K KV en BF16 sobre el modelo sin cuantizar, no sobre este GGUF.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Inkling-2-Mini, que no se detalla en la informacion proporcionada.
- Fecha de publicacion futura (diciembre de 2026): conviene contrastar la vigencia de los enlaces y del fork antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF
- Modelo base: https://huggingface.co/SyzygyResearch/Majorana-1
- Fork de llama.cpp requerido: https://github.com/SyzygyResearch/llama.cpp-mach
- Modelo original Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Grafico de densidad de inteligencia: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/assets/majorana1_intelligence_density.png
- Grafico de puntuacion media frente a memoria GPU: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/assets/size_vs_performance.png
- Grafico de retencion por benchmark: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/assets/benchmark_retention.png
