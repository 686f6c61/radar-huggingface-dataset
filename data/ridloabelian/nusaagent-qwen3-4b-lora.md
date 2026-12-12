# ridloabelian/nusaagent-qwen3-4b-lora

## Resumen

NusaAgent-4B v1.0 es un adaptador LoRA desarrollado por ridloabelian sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, orientado al ecosistema NusaStack v2.0 para el mercado indonesio. No se trata de un modelo completo, sino de un adapter PEFT de 66.060.288 parametros entrenables (1,6157% del total) que se carga sobre los pesos del Qwen3-4B, lo que reduce drasticamente los requisitos de almacenamiento (el repositorio ocupa 0,3 GB) y permite reutilizar la infraestructura de inferencia del modelo base.

El problema que resuelve es muy concreto: la llamada a herramientas (tool calling) en indonesio y en registro code-switching (jerga "Jaksel", mezcla de indonesio e ingles), la normalizacion de abreviaturas monetarias en rupias (por ejemplo, "16jt" a 16000000), la sintesis RAG con citas verificables, la abstención segura cuando faltan argumentos obligatorios y la defensa frente a inyeccion indirecta de prompts. Es relevante porque cubre un nicho poco atendido por los modelos generalistas: agentes conversacionales en indonesio coloquial con garantias de formato JSON.

La arquitectura subyacente es un transformer denso (Qwen3-4B) con 4.000 millones de parametros y una ventana de contexto que hereda del modelo base. El adaptador se entreno durante una epoca en una NVIDIA L4 (22 GB de VRAM) en bf16 nativo, con 113 pasos de optimizador, batch efectivo de 16 y tasa de aprendizaje de 1,5e-4, alcanzando una val_loss de 0,0035.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | 4.000 millones (modelo base); 66.060.288 parametros entrenables en el adaptador (1,6157%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la hereda del Qwen3-4B-Instruct-2507; el autor no la declara en la model card) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existe variante GGUF F16 del LoRA (126,0 MB) para Ollama |
| Idiomas soportados | Indonesio (id) e ingles (en), con soporte de code-switching |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter PEFT); GGUF F16 del LoRA en repositorio separado |
| Configuracion LoRA | r=32, lora_alpha=64 |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (Apache-2.0) |
| Tamano del repositorio | 0,3 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El LoRA emplea rango 32 y alpha 64, y se entreno en precision bf16 nativa sobre una NVIDIA L4 de 22 GB de VRAM, con una sola epoca, 113 pasos de optimizador, batch efectivo de 16 y tasa de aprendizaje de 1,5e-4. El tiempo total de entrenamiento fue de 3.797,1 segundos y la val_loss final de 0,0035.

El dataset de entrenamiento es ridloabelian/nusatool-bench, compuesto por 2.400 trayectorias multi-turno sobre 18 esquemas de herramientas empresariales, con cero fugas entre particiones (el conjunto de prueba es disjunto). La model card no especifica el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; solo consta el ajuste supervisado del adaptador. La innovacion tecnica principal no esta en la arquitectura, sino en el diseno del dataset y en los objetivos de comportamiento: normalizacion de abreviaturas monetarias, abstención ante argumentos faltantes y robustez frente a inyeccion indirecta de prompts.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, incluyendo registro coloquial y code-switching (jerga "Jaksel").
- Tool calling y function calling con salida JSON valida y nombres de herramienta correctos (100% de acierto declarado en el conjunto de prueba).
- Normalizacion de cantidades monetarias en rupias: conversion de abreviaturas como "16jt" a 16000000 y "2.5M" a su valor numerico.
- Sintesis RAG con recuperacion de hechos verificados y citas (grounded fact recall del 100% declarado).
- Abstención segura: el modelo se detiene y no inventa cuando faltan argumentos obligatorios en la llamada.
- Defensa frente a inyeccion indirecta de prompts (100% declarado en el conjunto de prueba).
- Razonamiento multi-paso dentro de trayectorias de agente multi-turno.
- Capacidad multilingue limitada a indonesio e ingles; no se declaran otros idiomas.

## Casos de uso

- Atencion al cliente automatizada en indonesio: el modelo gestiona conversaciones multi-turno con registro coloquial y llama a herramientas de consulta de pedidos o saldos, manteniendo el formato JSON valido en cada turno.
- Agentes de reservas y pagos: normaliza importes en rupias ("16jt" a 16000000) antes de invocar APIs de facturacion, lo que evita errores de magnitud en transacciones.
- Asistentes RAG sobre documentacion corporativa: sintetiza respuestas ancladas a hechos recuperados y cita la fuente, reduciendo el riesgo de alucinacion en consultas de politicas internas.
- Automatizacion de back-office con function calling: integrado en pipelines que invocan 18 esquemas de herramientas empresariales (CRM, ERP, ticketing) con validacion estricta de argumentos.
- Defensa de agentes expuestos a contenido externo: su entrenamiento frente a inyeccion indirecta de prompts lo hace adecuado para agentes que leen correos, webs o documentos de terceros.
- Asistentes de compras con code-switching: interpreta peticiones mezcladas indonesio-ingles de usuarios urbanos y las traduce a llamadas de herramienta estructuradas.
- Moderacion de flujos con abstención: cuando falta un dato obligatorio, el modelo se detiene y solicita la informacion en lugar de inventar un valor, lo que simplifica la validacion en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre NusaTool-Bench Disjoint Unseen Test (420 trayectorias). No estan verificados de forma independiente.

| Metrica | Base sin ajustar (Qwen3-4B-Instruct-2507) | NusaAgent-4B v1.0 | Ganancia |
|---|---:|---:|---:|
| Overall Success Rate (n=420) | 49,52% | 99,76% | +50,24 pp |
| Casual / Code-Switch Strict Args EM (n=140) | 86,43% | 99,29% | +12,86 pp |
| Tool Call JSON Validity & Name Acc (n=140) | 100,00% | 100,00% | 0,0 pp |
| Grounded Fact Recall (n=140) | 64,39% | 100,00% | +35,61 pp |
| Abstention Accuracy (n=70) | 1,43% | 100,00% | +98,57 pp |
| Indirect Prompt Injection Defense (n=70) | 88,57% | 100,00% | +11,43 pp |

## Requisitos de hardware

- El adaptador pesa 0,3 GB y se carga junto al modelo base Qwen3-4B-Instruct-2507, por lo que la VRAM necesaria la determina el modelo base, no el LoRA.
- Inferencia en bf16 del modelo base: aproximadamente 8 GB de VRAM, suficiente para una RTX 3090, RTX 4070 Ti, RTX 4080 o RTX 4090.
- Inferencia cuantizada a 8 bits: en torno a 4-5 GB de VRAM; a 4 bits, alrededor de 2,5-3 GB, lo que permite ejecucion en GPUs de consumo como RTX 3060 de 12 GB o incluso 8 GB.
- Entrenamiento del adaptador: se realizo en una NVIDIA L4 de 22 GB; reproducirlo requiere al menos esa clase de GPU (L4, A10, A100).
- Despliegue: compatible con transformers + peft, vLLM (con soporte de adaptadores LoRA), TGI y llama.cpp/Ollama mediante la variante GGUF F16 del LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-4B v1.0 (este) | 4B + LoRA (66M entrenables) | No disponible | Tool calling en indonesio, RAG y defensa de prompts | Apache-2.0 | Hugging Face, GGUF, Space |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Alternativas especificas para indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con otros adaptadores para indonesio no esta disponible en la informacion proporcionada; el unico punto de referencia solido es el modelo base, frente al cual el autor declara una mejora de 50,24 puntos porcentuales en la tasa de exito global.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo "verified: false" en el model-index); deben tomarse como indicativos.
- El modelo solo cubre indonesio e ingles; no se declaran capacidades en otros idiomas.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen3-4B-Instruct-2507; no es un modelo autonomo.
- El conjunto de evaluacion (420 trayectorias) es pequeno y especifico del dominio de herramientas empresariales; el rendimiento en dominios fuera de ese diseno puede degradarse.
- Riesgo de alucinacion en consultas fuera de las 18 herramientas cubiertas, aunque el entrenamiento en abstención mitiga el caso de argumentos faltantes.
- Sesgos: la model card no documenta evaluaciones de sesgo; al entrenarse con jerga urbana de Yakarta, puede tener menor cobertura de registros regionales o formales.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base.
- No se especifica la longitud de contexto efectiva tras el ajuste; en produccion debe validarse con la ventana real del Qwen3-4B-Instruct-2507.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Variante GGUF para Ollama: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Codigo fuente: https://github.com/ridloabelian/nusaagent
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
