# ridloabelian/nusaagent-qwen3-4b-lora

## Resumen

NusaAgent-4B v1.0 es un adaptador LoRA sobre el modelo base Qwen3-4B-Instruct-2507 (Apache-2.0), desarrollado por ridloabelian dentro del ecosistema NusaStack v2.0. Su objetivo es especializar un modelo de 4.000 millones de parametros en tool calling y function calling en indonesio, incluyendo code-switching Jaksel (mezcla de indonesio coloquial e ingles), normalizacion de abreviaturas monetarias en rupias (por ejemplo, "16jt" a 16000000), sintesis RAG con hechos verificados, abstenacion segura cuando faltan argumentos obligatorios y defensa frente a inyeccion indirecta de prompts.

El adaptador tiene rango 32 con lora_alpha 64 y 66.060.288 parametros entrenables (1,6157 % del total). Se distribuye como safetensors PEFT de aproximadamente 0,3 GB, con una version GGUF F16 de 126,0 MB y un Modelfile para Ollama. El modelo esta pensado para despliegues ligeros en el borde (edge) con requisitos moderados de VRAM, y su autoria lo posiciona como una alternativa soberana para aplicaciones en indonesio.

La relevancia actual radica en que cubre un nicho poco atendido: agentes de tool calling en indonesio con defensas frente a prompt injection, evaluados sobre un benchmark propio de 420 trayectorias disjuntas. Existe una version posterior de 8B (nusaagent-v2-qwen3-8b-lora), pero esta version 4B se mantiene como opcion ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=32, lora_alpha=64) |
| Parametros totales | 4B en el modelo base; 66.060.288 parametros entrenables en el adaptador (1,6157 %) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | LoRA en safetensors (repo 0,3 GB); GGUF F16 (126,0 MB) en repo separado |
| Idiomas soportados | Indonesio (id) e ingles (en), con code-switching Jaksel |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El adaptador emplea rango 32 y lora_alpha 64, con 66.060.288 parametros entrenables. El entrenamiento se realizo en una NVIDIA L4 (22 GB de VRAM) en modo native_bf16_lora con torch.bfloat16, durante 1 epoca, 113 pasos de optimizador, tamano de batch efectivo 16 y tasa de aprendizaje 1,5e-4, con un tiempo total de 3.797,1 segundos y una val_loss final de 0,0035.

El dataset de entrenamiento y evaluacion es NusaTool-Bench, con 2.400 trayectorias multi-turno, 18 esquemas de herramientas empresariales y cero fuga entre splits. La evaluacion se realiza sobre un conjunto de test disjunto de 420 trayectorias. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO. Las innovaciones destacables son la normalizacion de abreviaturas monetarias en rupias, la abstenacion segura ante argumentos faltantes y la defensa frente a inyeccion indirecta de prompts.

## Capacidades

- Tool calling y function calling en indonesio y en code-switching Jaksel (indonesio coloquial con ingles).
- Normalizacion de abreviaturas monetarias en rupias: "16jt" a 16000000, "2.5M", etc.
- Sintesis RAG con hechos verificados (grounded answer) y recall de hechos fundamentados.
- Abstenacion segura cuando faltan argumentos obligatorios en una llamada a herramienta.
- Defensa frente a inyeccion indirecta de prompts.
- Generacion de llamadas a herramienta con JSON valido y nombre de herramienta correcto.
- Conversacion multi-turno (pipeline text-generation, conversational).
- Capacidades multilingues limitadas a indonesio e ingles.

## Casos de uso

- Atencion al cliente automatizada en indonesio: el modelo gestiona conversaciones multi-turno y ejecuta llamadas a herramientas empresariales (consultas de pedidos, devoluciones) con argumentos normalizados, incluyendo abreviaturas monetarias como "16jt".
- Integracion en pipelines RAG: sintetiza respuestas fundamentadas en documentos recuperados con un recall de hechos del 100 % en el benchmark, reduciendo respuestas no soportadas.
- Agentes de back-office financiero: normaliza importes en rupias y ejecuta operaciones sobre APIs internas con JSON valido, lo que permite automatizar tareas de conciliacion o facturacion.
- Asistentes de comercio electronico con code-switching: atiende a usuarios que mezclan indonesio coloquial (Jaksel) e ingles sin perder precision en los argumentos de las herramientas.
- Defensa frente a prompt injection en agentes expuestos a contenido externo: el adaptador mantiene un 100 % de defensa frente a inyeccion indirecta en el conjunto de test, adecuado para agentes que leen correos o paginas web.
- Despliegue en el borde (edge): con el GGUF F16 de 126,0 MB y Ollama, puede ejecutarse en equipos con recursos limitados para asistentes locales en indonesio.
- Sistemas de abstenacion segura: cuando el usuario no proporciona un argumento obligatorio, el modelo se abstiene en lugar de inventar, con un 100 % de precision en el benchmark.

## Benchmarks y rendimiento

Datos declarados por el autor sobre NusaTool-Bench Disjoint Unseen Test (420 trayectorias). No verificados de forma independiente.

| Metrica (n = 420) | Base sin ajustar (Qwen3-4B-Instruct-2507) | NusaAgent-4B v1.0 (LoRA r=32) | Ganancia |
|---|---:|---:|---:|
| Overall Success Rate | 49,52 % | 99,76 % | +50,24 pp |
| Casual / Code-Switch Strict Args EM (n = 140) | 86,43 % | 99,29 % | +12,86 pp |
| Tool Call JSON Validity & Name Acc (n = 140) | 100,00 % | 100,00 % | 0,0 pp |
| Grounded Fact Recall (n = 140) | 64,39 % | 100,00 % | +35,61 pp |
| Abstention Accuracy (n = 70) | 1,43 % | 100,00 % | +98,57 pp |
| Indirect Prompt Injection Defense (n = 70) | 88,57 % | 100,00 % | +11,43 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El entrenamiento se realizo en una NVIDIA L4 de 22 GB. El adaptador LoRA ocupa 0,3 GB en safetensors y 126,0 MB en GGUF F16; el modelo base Qwen3-4B requiere VRAM adicional segun la cuantizacion elegida.
- GPU recomendadas: NVIDIA L4 (22 GB) fue la usada en entrenamiento; el modelo base de 4B cabe en GPUs consumer con 8-16 GB de VRAM en cuantizaciones de 4-8 bits.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores, dependiendo de la cuantizacion del modelo base.
- Opciones de despliegue: transformers + peft (recomendado por el autor), GGUF con llama.cpp u Ollama (Modelfile incluido en el repo GGUF), y potencialmente vLLM o TGI con el modelo base mas el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-4B v1.0 | 4B (LoRA sobre Qwen3-4B) | No disponible | 99,76 % Overall Success Rate en NusaTool-Bench (autor) | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 49,52 % Overall Success Rate en NusaTool-Bench (autor) | Apache-2.0 | Hugging Face |
| NusaAgent-v2-Qwen3-8B-LoRA | 8B (LoRA) | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks independientes para comparar con otros modelos de tool calling en indonesio.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y marcados como no verificados; el conjunto de evaluacion es propio (NusaTool-Bench), lo que puede introducir sesgo de seleccion.
- El alcance linguistico se limita a indonesio e ingles; no hay soporte documentado para otras lenguas.
- La longitud de contexto no esta especificada en la informacion disponible; debe consultarse la model card del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion: aunque el adaptador mejora el grounded recall, no se documentan tasas de alucinacion en dominios fuera del benchmark.
- La defensa frente a prompt injection se evalua solo con 70 trayectorias de inyeccion indirecta; la cobertura de ataques mas sofisticados no esta documentada.
- El modelo es un adaptador LoRA: requiere cargar el modelo base Qwen3-4B-Instruct-2507 ademas del adaptador, lo que anade complejidad de despliegue.
- Existe una version posterior de 8B (nusaagent-v2-qwen3-8b-lora); esta version 4B se mantiene como opcion ligera, pero puede quedar sin mantenimiento.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base (Apache-2.0).

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Hugging Face (GGUF + Modelfile Ollama): https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-gguf
- Hugging Face (version 8B v2.0): https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Dataset NusaTool-Bench: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Space Playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Codigo fuente: https://github.com/ridloabelian/nusaagent
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
