# ridloabelian/nusaagent-qwen3-4b-lora

## Resumen

NusaAgent-4B v1.0 es un adaptador LoRA publicado por el usuario ridloabelian sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 (Apache-2.0). Su objetivo es especializar un modelo de 4.000 millones de parametros en el ecosistema NusaStack v2.0: llamadas a herramientas (tool calling) en indonesio y code-switching, normalizacion de abreviaturas monetarias en rupias, sintesis de RAG con hechos verificados, abstención segura cuando faltan argumentos obligatorios y defensa frente a inyeccion indirecta de prompts. El adaptador tiene un rango LoRA de 32 y alpha 64, con 66.060.288 parametros entrenables (1,6157 % del total del modelo base).

El modelo es relevante porque cubre un nicho poco atendido: agentes conversacionales para mercados de habla indonesia con requisitos estrictos de formato JSON en tool calling, tolerancia a mezcla de idiomas (indonesio e ingles coloquial) y comportamiento seguro ante entradas maliciosas. El adaptador se distribuye como pesos PEFT en safetensors y existe una version GGUF (126 MB en F16) para despliegue en entornos con recursos limitados. Su entrenamiento se realizo en una NVIDIA L4 de 22 GB de VRAM durante una epoca (113 pasos de optimizador, batch efectivo 16, learning rate 1,5e-4, 3.797,1 segundos, val_loss 0,0035).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, lora_alpha=64) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | 66.060.288 parametros entrenables en el adaptador (1,6157 % del modelo base de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; existe version GGUF F16 de 126,0 MB |
| Idiomas soportados | Indonesio (id), ingles (en), con soporte de code-switching |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); version GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 montado sobre Qwen/Qwen3-4B-Instruct-2507, un transformer autoregresivo de 4.000 millones de parametros. El adaptador entrena 66.060.288 parametros (1,6157 % del total) y el entrenamiento se realizo en precision bf16 nativa (`native_bf16_lora`, `torch.bfloat16`) sobre una NVIDIA L4 de 22 GB de VRAM, durante una epoca y 113 pasos de optimizador con batch efectivo de 16 y learning rate de 1,5e-4, alcanzando un val_loss de 0,0035 en 3.797,1 segundos.

El dataset de entrenamiento y evaluacion es NusaTool-Bench, compuesto por 2.400 trayectorias multi-turno con 18 esquemas de herramientas enterprise y sin fuga entre particiones (0 kebocoran lintas split). No se documenta en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion adicionales, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con tolerancia a code-switching (indonesio coloquial y mezcla con ingles).
- Tool calling y function calling con validacion estricta de esquemas JSON (nombres de herramienta y argumentos).
- Normalizacion de abreviaturas monetarias en rupias indonesias (por ejemplo, `16jt` a `16000000`, `2.5M`).
- Sintesis de RAG con recuperacion de hechos verificados y respuesta anclada al contexto.
- Abstención segura cuando faltan argumentos obligatorios en una llamada a herramienta.
- Defensa frente a inyeccion indirecta de prompts.
- Razonamiento multi-turno orientado a agentes.
- Capacidad de generar respuestas estructuradas en JSON para integracion con pipelines.

## Casos de uso

- Atencion al cliente automatizada en indonesio: el modelo gestiona conversaciones multi-turno con mezcla de idiomas y puede invocar herramientas de consulta de pedidos o cuentas manteniendo validez JSON en cada llamada.
- Automatizacion de operaciones financieras: la normalizacion de abreviaturas monetarias (16jt, 2.5M) permite convertir importes informales en valores numericos exactos antes de ejecutar transferencias o registros contables.
- Asistentes RAG empresariales: el modelo sintetiza respuestas ancladas a documentos recuperados, con una tasa declarada del 100 % en recuperacion de hechos verificados sobre el conjunto de evaluacion.
- Agentes de back-office con tool calling: integrable en pipelines que requieren invocar 18 esquemas de herramientas enterprise distintos, con validacion de argumentos estricta.
- Defensa frente a inyeccion de prompts en entornos hostiles: adecuado para asistentes que procesan contenido de terceros (correos, paginas web) y deben resistir instrucciones maliciosas incrustadas.
- Despliegue en edge o entornos con recursos limitados: la version GGUF F16 (126 MB) permite ejecutar el adaptador sobre el modelo base cuantizado en GPUs de consumo.
- Evaluacion de sistemas agenticos en indonesio: el modelo sirve como referencia para medir calidad de tool calling y abstención en benchmarks locales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre NusaTool-Bench Disjoint Unseen Test (420 trayectorias). No verificados de forma independiente.

| Metrica (n=420) | Base sin ajustar (Qwen3-4B-Instruct-2507) | NusaAgent-4B v1.0 (LoRA r=32) | Ganancia |
|---|---:|---:|---:|
| Overall Success Rate | 49,52 % | 99,76 % | +50,24 pp |
| Casual / Code-Switch Strict Args EM (n=140) | 86,43 % | 99,29 % | +12,86 pp |
| Tool Call JSON Validity & Name Acc (n=140) | 100,00 % | 100,00 % | 0,0 pp |
| Grounded Fact Recall (n=140) | 64,39 % | 100,00 % | +35,61 pp |
| Abstention Accuracy (n=70) | 1,43 % | 100,00 % | +98,57 pp |
| Indirect Prompt Injection Defense (n=70) | 88,57 % | 100,00 % | +11,43 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 0,3 GB en el repositorio PEFT y 126,0 MB en GGUF F16; el modelo base Qwen3-4B requiere VRAM adicional segun cuantizacion.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA L4 de 22 GB.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la existencia de una version GGUF sugiere despliegue en entornos con recursos limitados.
- Opciones de despliegue: transformers + peft (segun el ejemplo de inferencia del autor), GGUF con Ollama (se menciona un Modelfile en el repo GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-4B v1.0 (este) | 66,06 M entrenables sobre base 4B | No disponible | 99,76 % success rate en NusaTool-Bench | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 49,52 % success rate en NusaTool-Bench | Apache-2.0 | Hugging Face |
| NusaAgent v2.0 (8B) | Adaptador sobre base 8B | No disponible | No disponible | No disponible | Hugging Face (ridloabelian/nusaagent-v2-qwen3-8b-lora) |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false`).
- El adaptador esta especializado en indonesio e ingles; su rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe revisarse.
- El conjunto de evaluacion es propio del autor (NusaTool-Bench), por lo que los resultados pueden no generalizar a otros dominios o esquemas de herramientas.
- El modelo esta orientado a tool calling y RAG; su comportamiento en tareas generales de razonamiento o generacion abierta no se ha evaluado.
- Existe una version posterior (v2.0 sobre base 8B) que el autor recomienda como alternativa; la version 4B v1.0 se mantiene como opcion ligera.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Version GGUF: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-gguf
- Dataset NusaTool-Bench: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Codigo fuente: https://github.com/ridloabelian/nusaagent
- Version v2.0 (8B): https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
