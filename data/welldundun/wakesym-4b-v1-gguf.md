# WellDunDun/wakesym-4b-v1-GGUF

## Resumen

WakeSym-4B v1 es un modelo de decisión especializado en enrutamiento de activación (wake routing) para sistemas multiagente, construido como un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-4B. Lo desarrolla el autor independiente WellDunDun y su función es decidir, dado un conjunto de candidatos y un turno de conversación, qué candidato debe "despertar" o activarse. El repositorio aquí descrito contiene únicamente los pesos cuantizados en formato Q4_K_M GGUF más un Modelfile de Ollama, listos para ejecución local.

El modelo aborda un problema concreto de los pipelines multiagente: la selección determinista y estable de qué agente o componente debe responder en cada turno, evitando que el orden de presentación de los candidatos altere la decisión. Según la model card, el ajuste consigue invariancia de orden bit a bit (0/616 cambios de decisión en permutaciones) y buen rendimiento en detección de correos de confirmación reales con K=3 candidatos.

Con 4.205.751.296 parámetros totales y un peso de 2,523 GiB en Q4_K_M, está pensado para despliegue en hardware de consumo, incluyendo Apple Silicon vía MLX y servidores llama.cpp/Ollama. La licencia es Apache 2.0 y el modelo base es Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B) con adaptador LoRA fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); existe variante 4-bit MLX en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (426 tensores, SHA-256 a9e6ceba41b51409...); también LoRA PEFT y MLX 4-bit en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante un adaptador LoRA PEFT (123,8 MiB) orientado a una tarea de clasificación/decisión: dado un turno y un conjunto de K candidatos, asignar una probabilidad de activación a cada uno. El repositorio GGUF contiene los pesos ya fusionados y cuantizados a Q4_K_M (2,523 GiB, 426 tensores), por lo que no requiere cargar el adaptador por separado.

La model card describe el entrenamiento con K=2 candidatos y evaluación zero-shot con K=3, con énfasis en la invariancia de orden: las permutaciones de los candidatos no alteran la decisión (0/616 flips, max |Δp| = 0.0000). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La innovación destacada es el diseño "candidate-centric" que hace la decisión independiente del orden de presentación, algo poco habitual en clasificadores basados en LLM.

## Capacidades

- Decisión de enrutamiento: selecciona qué candidato debe activarse entre un conjunto K dado.
- Invariancia de orden: la decisión no depende del orden de los candidatos presentados.
- Salida probabilística por candidato, útil para umbrales configurables.
- Evaluación zero-shot con K mayor que el visto en entrenamiento (K=3 frente a K=2).
- Soporte de despliegue conversacional vía llama.cpp y Ollama.
- Compatible con endpoints (tag endpoints_compatible).
- No se documentan capacidades generales de generación, código, matemáticas, visión, tool calling ni multilingüismo más allá de la tarea de routing.

## Casos de uso

- Enrutamiento en sistemas multiagente: el modelo decide qué agente de un pool debe responder en cada turno, con independencia del orden en que se listen los agentes, lo que simplifica el diseño del orquestador.
- Detección de correos de confirmación: según la model card, identifica correos de confirmación reales con K=3 candidatos (16/32 en held-out), adecuado para triaje de bandeja de entrada.
- Clasificación de mensajes de Slack/email: los pares mínimos de cuatro vías (50/50 email y Slack) muestran 35-36/48 de recall sin falsos positivos, útil para separar mensajes accionables de ruido.
- Wake word lógico en asistentes: activar un subagente solo cuando el turno lo justifica, reduciendo coste frente a invocar siempre al modelo grande.
- Despliegue local en Apple Silicon: con 3,83-4,78 GiB de VRAM Metal y 401,6 ms por candidato, permite routing en local sin coste de API.
- Sustitución de clasificadores zero-shot de gran tamaño: la model card reporta 2,5 veces más recall que Qwen3.5-397B-A17B e Inkling-2-Small a 3,3 veces menor coste en la tarea de pares mínimos.
- Filtrado previo en pipelines RAG o de agentes: decidir si un turno requiere recuperación o invocación de herramienta antes de gastar tokens en un modelo mayor.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| Invariancia de orden | 0/616 flips, max |Δp| = 0.0000 | 616 turnos permutados, 4 suites |
| Correos de confirmación reales K=3 | 16/32 detectados, 3/76 falsos wakes (MLX 4-bit); 4/76 falsos wakes (BF16 hosted) | 120 held-out, 32 positivos reales, zero-shot desde K=2 |
| Pares mínimos 4 vías | 35-36/48 recall con 0 falsos wakes | 96 turnos held-out, 50/50 email y Slack |
| Paridad MLX 4-bit vs BF16 hosted | 94,93% paridad binaria@0.5, deriva mediana 3,05 pp | 216 turnos, 552 evaluaciones |
| Latencia local | 401,6 ms/candidato, 805,7 ms/turno para K=2 | MLX 4-bit en Apple Silicon, 3,83-4,78 GiB VRAM Metal |
| Baseline zero-shot | 0/14 en Slot 2 para todos los flat-prompt baselines | Comparación de la model card |

## Requisitos de hardware

- VRAM estimada: 2,523 GiB para el GGUF Q4_K_M; 3,83-4,78 GiB de pico en Metal para la variante MLX 4-bit.
- GPU recomendadas: cualquier GPU con al menos 4-6 GiB de VRAM libre para Q4_K_M; Apple Silicon con Metal para la variante MLX.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GiB o más (RTX 3060, RTX 4060, etc.) y en Mac con memoria unificada.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (Modelfile incluido), MLX para Apple Silicon.
- Latencia y throughput: 401,6 ms por candidato y 805,7 ms por turno con K=2 en MLX 4-bit local; coste de API 0 USD por 1k.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WakeSym-4B v1 | 4,2B | LLM ajustado (LoRA) | Routing de candidatos | Apache 2.0 | GGUF, MLX, PEFT en HF |
| Qwen3.5-397B-A17B | 397B (17B activos) | MoE | Propósito general | no disponible | HF |
| Inkling-2-Small | 594B | no disponible | Propósito general | no disponible | HF |

La model card compara el rendimiento de WakeSym en la tarea específica de pares mínimos frente a Qwen3.5-397B-A17B e Inkling-2-Small, reportando mayor recall a menor coste. No se dispone de datos de benchmarks generales para una comparación más amplia.

## Limitaciones y advertencias

- Modelo altamente especializado: no está pensado como LLM de propósito general; su uso fuera del routing de candidatos no está validado.
- Sin datos de sesgos: la información disponible no documenta evaluación de sesgos.
- Riesgo de alucinación: al ser un clasificador probabilístico, puede producir falsos wakes (3/76 en MLX 4-bit, 4/76 en BF16) en producción.
- Contexto e idiomas no documentados: se desconoce la longitud de contexto efectiva y los idiomas soportados más allá de los datos de evaluación (correos y Slack en inglés presumiblemente).
- Rendimiento dependiente de K: el entrenamiento se hizo con K=2 y la evaluación con K=3; no se documenta el comportamiento con K mayor.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria independiente.
- Deriva de cuantización: 3,05 pp de deriva mediana entre MLX 4-bit y BF16 hosted; en producción conviene fijar el umbral con datos propios.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/WellDunDun/wakesym-4b-v1-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/WellDunDun/wakesym-4b-v1
- MLX 4-bit Apple Silicon: https://huggingface.co/WellDunDun/wakesym-4b-v1-4bit-mlx
- Repositorio GitHub y CLI: https://github.com/WellDunDun/wakesym
- Blog del autor: https://danielpetro.dev/blog/wakesym-order-invariant-wake-routing/
- Preprint PDF: https://danielpetro.dev/assets/blog/wakesym/wakesym_paper.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
