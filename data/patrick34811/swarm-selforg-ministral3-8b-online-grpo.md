# Patrick34811/swarm-selforg-ministral3-8b-online-grpo

## Resumen

swarm-selforg-ministral3-8b-online-grpo es un ajuste fino del modelo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, desarrollado por el usuario Patrick34811 para la competicion WhiteCircle Halo (pista de post-entrenamiento ft-mistral). El modelo parte de una base instruct de 8.918 millones de parametros con licencia Apache-2.0 y se especializa en tareas de auto-organizacion de enjambres multi-agente, un dominio poco habitual que combina razonamiento multi-paso con coordinacion distribuida.

El entrenamiento combina un calentamiento Light-SFT de 80 pasos (0,16 epocas, lr=2e-5) seguido de un Online Multi-Turn Environmental GRPO de 45 pasos sobre 360 episodios de 60 ticks, con sincronizacion completa de pesos via NCCL y vLLM 0.32.0 colocado. La innovacion principal es el uso de GRPO en linea con entorno multi-turno, que segun la model card eleva la tasa de exito en tareas de enjambre de un 30,95% a un 81,46% en semillas no vistas, manteniendo e incluso mejorando capacidades generales como GSM8K y HumanEval.

El modelo es relevante ahora porque demuestra que el RL en linea con recompensas de entorno puede especializar un modelo de 8B en un dominio concreto sin sacrificar capacidades generales, y porque conserva intacto el torre de vision Pixtral del modelo base. Su publicacion es muy reciente (diciembre de 2026) y cuenta con cero descargas, por lo que su validacion por la comunidad esta pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, con torre de vision Pixtral preservada) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; el autor no documenta GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Ministral-3-8B-Instruct-2512-BF16, un transformer denso de Mistral AI con torre de vision Pixtral. El ajuste fino se realizo con Halo v1.3.0 (environmental.py, Online Multi-Turn Environmental GRPO) sobre 2 GPUs H100 en Modal. El proceso consta de dos fases: un Light-SFT quirurgico de 80 pasos (0,16 epocas, lr=2e-5, coste de 0,34 USD) y un Online Multi-Turn Env-GRPO de 45 pasos (360 episodios completos de 60 ticks, beta=0,05, lr=5e-6, coste de 7,90 USD) con vLLM 0.32.0 colocado y sincronizacion NCCL de pesos completos. El LoRA se aplico unicamente a la torre de lenguaje, preservando la torre de vision Pixtral bit a bit.

La innovacion tecnica destacable es el uso de GRPO en linea con un entorno multi-turno (denominado online_r2), en el que el modelo interactua con un simulador de enjambre durante episodios de 60 ticks y recibe recompensas por la calidad de la auto-organizacion resultante. La model card reporta un ablation de 4 etapas que muestra que un SFT pesado de 2 epocas degrada el rendimiento (21,29% frente al 30,95% base y -12,8 pp en HumanEval), mientras que el Light-SFT de 0,16 epocas combinado con GRPO en linea alcanza el 81,46%, lo que sugiere que el calentamiento ligero evita el olvido catastrofico y permite que el RL en linea haga el trabajo principal.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base instruct.
- Razonamiento matematico: GSM8K sube de 75,0% a 88,0% tras el ajuste, sin fugas de formato.
- Generacion de codigo: HumanEval pass@1 sube de 81,10% a 83,54%, sin fugas de formato.
- Auto-organizacion de enjambres multi-agente: coordinacion de agentes en episodios de 60 ticks, con tasas de exito del 81,46% en semillas no vistas.
- Sintesis de codigo en doble plano (SwarmCodeBench): 100% de DAG y 100% de tests unitarios en vivo en escalas de N=16 a N=1.024.
- Vision: la torre Pixtral del modelo base se conserva intacta, por lo que se mantienen las capacidades multimodales originales.
- Soporte de tool calling y function calling: no documentado explicitamente en la model card.
- Capacidades multilingues: no documentadas; los idiomas no estan listados.
- Modo thinking: no documentado; no se mencionan etiquetas think en la model card.

## Casos de uso

- Coordinacion de enjambres de agentes en simulacion: el modelo puede actuar como cerebro de un sistema multi-agente que debe auto-organizarse en tareas de formacion (diamond_mesh, etc.) durante episodios de 60 ticks, aprovechando su entrenamiento especifico en este dominio.
- Generacion de codigo para sistemas distribuidos: con un 100% de exito en SwarmCodeBench a escalas de hasta N=1.024, es adecuado para sintetizar modulos Python que coordinen muchos agentes o procesos concurrentes.
- Razonamiento matematico en produccion: la mejora en GSM8K (88,0%) lo hace util para pipelines de resolucion de problemas aritmeticos y de varios pasos donde se requiere fiabilidad sin fugas de formato.
- Asistencia de codigo en CI/CD: su HumanEval de 83,54% y su capacidad de generar codigo con tests unitarios en vivo permiten integrarlo en pipelines que validan automaticamente el codigo generado.
- Investigacion en RL con entornos multi-turno: sirve como referencia reproducible (codigo y recetas en GitHub) para estudiar como el GRPO en linea especializa modelos sin degradar capacidades generales.
- Tareas multimodales heredadas: al conservar la torre Pixtral, puede emplearse en escenarios que combinen texto e imagen, aunque el ajuste se centro en el dominio de enjambres.
- Evaluacion de estrategias de auto-organizacion: util para comparar politicas de backoff, central-greedy o presupuestadas frente a la politica aprendida por el modelo.

## Benchmarks y rendimiento

| Benchmark | Base | Ajustado (online_r2) | Delta |
|---|---|---|---|
| Enjambre, semillas no vistas N=64/256 | 30,95% | 81,46% | +50,51 pp (2,63x) |
| Enjambre, train_fam N=64 | 36,56% | 92,60% | +56,04 pp |
| Enjambre, train_fam N=256 | 25,34% | 70,31% | +44,97 pp |
| GSM8K (100 test) | 75,0% | 88,0% | +13,0 pp |
| HumanEval (164 Python pass@1) | 81,10% | 83,54% | +2,44 pp |
| SwarmCodeBench (N=16 a 1.024) | no disponible | 100% DAG / 100% tests | no disponible |

Ablation de 4 etapas reportada en la model card: Base 30,95% | SFT pesado 2 epocas 21,29% (HumanEval -12,8 pp) | GRPO en linea sin SFT 44,49% | Light-SFT + GRPO en linea 81,46%. La model card indica 0,000% de errores de parseo y 0,155% de violaciones de guarda en la evaluacion principal.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,9 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9 GB para pesos; en 4 bits, alrededor de 4,5 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: H100 (usadas en el entrenamiento), A100 80 GB para produccion, RTX 4090 24 GB para BF16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB en BF16 con contexto moderado, o en GPUs de 16 GB con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM (usado en el entrenamiento), llama.cpp, Ollama y TGI son compatibles con safetensors Mistral, aunque el autor no documenta recetas de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swarm-selforg-ministral3-8b-online-grpo | 8,918 B | no disponible | 81,46% enjambre, GSM8K 88,0%, HumanEval 83,54% | Apache-2.0 | Hugging Face (0 descargas) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,918 B | no disponible | Base: 30,95% enjambre, GSM8K 75,0%, HumanEval 81,10% | Apache-2.0 | Hugging Face |
| Mistral 7B Instruct | 7,3 B | 32.768 tokens (tipico) | Sin datos de enjambre; HumanEval y GSM8K inferiores en la mayoria de reportes publicos | Apache-2.0 | Hugging Face |

La comparativa con alternativas fuera de la familia Ministral no esta documentada en la informacion disponible; los datos de Mistral 7B Instruct son orientativos y no proceden de la model card.

## Limitaciones y advertencias

- El modelo tiene cero descargas y cero likes en Hugging Face; no ha sido validado por la comunidad y su robustez fuera del entorno de entrenamiento es desconocida.
- El ajuste se realizo sobre un dominio muy especifico (auto-organizacion de enjambres); fuera de ese dominio el comportamiento puede degradarse respecto al modelo base, aunque las metricas generales reportadas mejoran.
- La model card no documenta sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad multilingue.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente fuera del dominio de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de Mistral AI para Ministral-3-8B-Instruct-2512-BF16.
- El entrenamiento uso LoRA solo en la torre de lenguaje; la torre de vision se conserva intacta, por lo que las capacidades visuales son las del modelo base y no se han evaluado tras el ajuste.
- Los resultados de benchmarks provienen exclusivamente de la model card del autor; no hay evaluacion independiente.
- El formato de pesos es safetensors BF16 de 17,9 GB; no se ofrecen versiones cuantizadas GGUF ni AWQ en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Patrick34811/swarm-selforg-ministral3-8b-online-grpo
- Writeup e replay interactivo: https://huggingface.co/spaces/Patrick34811/swarm-selforg-ministral-halo
- Codigo y recetas (rama ft-mistral): https://github.com/PatrickEleeve/halo/tree/ft-mistral
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
