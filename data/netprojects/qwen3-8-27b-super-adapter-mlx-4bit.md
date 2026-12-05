# netprojects/Qwen3.8-27B-super-adapter-MLX-4bit

## Resumen

Qwen3.8-27B-super-adapter-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen3.8-27B (27.781.427.952 parametros reales segun los safetensors) con el super-adapter de harness-hub fusionado. El super-adapter es un LoRA que combina los especialistas de refuerzo de tres agentes de programacion (pi, Hermes Agent y OpenCode), fusionados a peso 1/2 cada uno sin entrenamiento adicional. El resultado es un modelo multimodal (image-text-to-text) orientado a tareas de agente de codigo, con el encoder de vision y la capa MTP de Qwen incluidas en la conversion.

El modelo resuelve el problema de adaptar un LLM generalista a flujos de agente de codigo con multiples harnesses sin necesidad de reentrenar. Segun los resultados publicados por harness-hub, con thinking activado el modelo mejora el pass@1 medio de 55,5% a 63,5% frente al modelo base en SWE-bench Pro (hard 51) y Terminal-Bench 2.1, con entre un 19% y un 48% menos de llamadas a herramientas por tarea. Con thinking desactivado, la mejora es de 39,5% a 49,0% con entre un 53% y un 73% menos de llamadas a herramientas.

Esta build concreta esta pensada para Macs con Apple Silicon de 32 GB o mas: ocupa 16,3 GB en disco y alcanza un pico de 17,1 GB con un prompt de 8K tokens. El autor la ha marcado como superseded por una build posterior (LayerFit-MLX-4bit) que elige los bits por capa, aunque esta sigue disponible para configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8) con capa MTP y encoder de vision; conversion MLX |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (capas lineales); builds hermanas en 2,5, 3, 6 y 8 bits, y GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existen builds GGUF del mismo autor |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B de Qwen, un transformer multimodal con encoder de vision y una capa MTP (multi-token prediction). Sobre el se aplica el super-adapter de harness-hub, un LoRA que fusiona tres especialistas de reinforcement learning entrenados sobre tres harnesses de agente distintos: pi y Hermes Agent en el paso 160, y OpenCode en el paso 150. La fusion se hace a peso 1/2 por especialista, sin entrenamiento adicional tras la mezcla. La conversion a MLX la realiza mlx-vlm, preservando el encoder de vision y la capa MTP, y cuantiza las capas lineales a 4 bits en formato affine con grupo de 64.

No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO en Qwen3.8-27B. La innovacion tecnica destacable de esta build es la fusion de especialistas por harness en un unico LoRA, que permite cubrir tres flujos de agente distintos con un solo adaptador, y la preservacion de vision y MTP en la cuantizacion. El autor reporta que esta build de 4 bits mantiene el mismo siguiente token que bf16 en el 96,2% de los casos, con una KL de 0,0194 frente a bf16, y acierta 45 de 50 preguntas de GSM8K, igual que la referencia bf16.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (activado por defecto en la plantilla de chat) y modo sin thinking.
- Codigo y tareas de agente de programacion: parcheo de repositorios, uso de terminal, resolucion de issues.
- Soporte multimodal image-text-to-text gracias al encoder de vision incluido en la conversion.
- Tool calling y uso de herramientas dentro de harnesses de agente (pi, Hermes Agent, OpenCode).
- Razonamiento multi-paso orientado a tareas de agente, con reduccion de llamadas a herramientas frente al modelo base.
- Decodificacion multi-token prediction (MTP) por la capa MTP preservada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local sobre Mac: servir el modelo con `mlx_lm.server` y conectarlo a pi, Hermes Agent u OpenCode para resolver tareas de repositorio sin salir del equipo, aprovechando que ocupa 16,3 GB y cabe en un Mac de 32 GB.
- Resolucion de issues y parcheo en SWE-bench Pro: el adaptador mejora el pass@1 de 47,1% a 66,7% bajo OpenCode y de 45,1% a 60,8% bajo Hermes Agent con thinking activado, lo que lo hace util para pipelines de evaluacion de agentes.
- Automatizacion de terminal en Terminal-Bench 2.1: el modelo reduce entre un 19% y un 48% las llamadas a herramientas por tarea con thinking, lo que abarata y acelera flujos de agente que ejecutan comandos.
- Asistente de programacion en LM Studio: la build es compatible con MLX en LM Studio, lo que permite montar un asistente de codigo conversacional con vision en un Mac de 32 GB sin infraestructura adicional.
- Revision de capturas y diagramas tecnicos: al conservar el encoder de vision, puede recibir imagenes junto a texto para tareas de image-text-to-text en entornos de documentacion tecnica.
- Prototipado de harnesses de agente: al fusionar tres especialistas en un solo adaptador, sirve para comparar el comportamiento de pi, Hermes Agent y OpenCode sobre un mismo checkpoint sin cambiar de pesos.
- Despliegue en portatiles con memoria limitada: con un pico de 17,1 GB para prompts de 8K tokens, permite ejecutar un modelo de 27,8B en un Mac de 32 GB, y las builds de 3 y 2,5 bits del mismo autor cubren Macs de 24 GB y 16 GB.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el super-adapter (thinking on y off) en SWE-bench Pro (hard 51) y Terminal-Bench 2.1, comparados con el modelo base al mismo esfuerzo:

| Metrica | Base | Super-adapter | Mejora |
|---|---|---|---|
| Pass@1 medio, thinking on | 55,5% | 63,5% | +8,0 pp |
| Pass@1 medio, thinking off | 39,5% | 49,0% | +9,5 pp |
| SWE-bench Pro, OpenCode, thinking on | 47,1% | 66,7% | +19,6 pp |
| SWE-bench Pro, Hermes Agent, thinking on | 45,1% | 60,8% | +15,7 pp |
| Llamadas a herramientas por tarea, thinking on | referencia | 19-48% menos | reduccion |
| Llamadas a herramientas por tarea, thinking off | referencia | 53-73% menos | reduccion |

Fidelidad de la cuantizacion frente a bf16 (datos del autor):

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Pico de memoria, prompt 8K | Mac sugerido |
|---|---|---|---|---|---|---|
| MLX-6bit | 23,1 GB | 99,5% | 0,0014 | 45/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,6% | 0,0005 | 45/50 | 29,7 GB | 48 GB+ |
| MLX-4bit (esta build) | 16,3 GB | 96,2% | 0,0194 | 45/50 | 17,1 GB | 32 GB+ |
| MLX-3bit | 13,8 GB | 92,2% | 0,0885 | 46/50 | 14,6 GB | 24 GB+ |
| MLX-2.5bit | 11,8 GB | 85,2% | 0,2433 | 41/50 | 13,8 GB | 24 GB+ |
| bf16 (referencia local) | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 17,1 GB de pico con prompt de 8K tokens; 16,3 GB de descarga. El autor recomienda un Mac de 32 GB o mas.
- GPU: exclusivamente Apple Silicon (MLX). No hay build para CUDA en esta ficha; el autor publica builds GGUF para llama.cpp, Ollama y LM Studio.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 32 GB o superior. Para Macs de 24 GB hay builds de 3 y 2,5 bits; para 16 GB, la build de 2,5 bits o el GGUF IQ2_M.
- Despliegue: `mlx_lm.server` (servidor compatible con OpenAI), mlx-lm (>= 0.32.2), mlx-vlm, LM Studio con MLX. Para GGUF, llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajuste de memoria en Macs de 16 GB: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` (hasta reiniciar) para ampliar el limite de memoria cableada de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-super-adapter-MLX-4bit | 27,8B | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, 198 descargas |
| netprojects/Qwen3.8-27B-super-adapter-MLX-6bit | 27,8B | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face (recomendada por el autor) |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit | 27,8B | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face (especialista pi) |
| netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit | 27,8B | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face (especialista Hermes) |
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit | 27,8B | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face (especialista OpenCode) |
| harness-hub/Qwen3.8-27B-super-adapter | 27,8B | no disponible | bf16 | Apache 2.0 | Hugging Face (modelo base del adaptador) |

Las alternativas comparables son las builds del mismo autor y del mismo modelo base; no se dispone de datos de otros modelos de 27B en la informacion proporcionada para una comparativa cruzada.

## Limitaciones y advertencias

- Build marcada como superseded por el propio autor: existe una build posterior (LayerFit-MLX-4bit) con bits elegidos por capa; esta se mantiene solo para configuraciones existentes.
- Cuantizacion agresiva: con 4 bits, solo el 96,2% de los siguientes tokens coinciden con bf16 y la KL es de 0,0194, muy superior a la de 6 y 8 bits; para maxima fidelidad el autor recomienda 6 u 8 bits.
- Exclusiva de Apple Silicon: no se puede ejecutar en GPU NVIDIA o AMD sin recurrir a las builds GGUF.
- Dependencia de harness: el adaptador esta entrenado y evaluado sobre pi, Hermes Agent y OpenCode; su ventaja puede no transferirse a otros harnesses. Con thinking off, el autor recomienda el especialista del harness concreto en lugar del super-adapter.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo general de los LLM en tareas de codigo y terminal.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue mas alla del ingles de los benchmarks.
- Longitud de contexto: no disponible; el autor evalua con hasta 32.768 tokens de salida por ejecucion y mide picos con prompts de 8K tokens, pero no declara la ventana maxima.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original de harness-hub.
- Macs de 16 GB: la build de 2,5 bits requiere cerrar aplicaciones y limitar prompts a unos miles de tokens; el rendimiento en ese escenario es marginal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build supersedora LayerFit-MLX-4bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit
- Build MLX-6bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build MLX-8bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Build MLX-3bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-3bit
- Build MLX-2.5bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Especialista pi: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Especialista Hermes Agent: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Especialista OpenCode: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Repositorio pi: https://github.com/earendil-works/pi
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai
- Perfil del autor: https://huggingface.co/netprojects
