# netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit

## Resumen

Qwen3.8-27B-hermes-adapted-MLX-3bit es una cuantizacion en 3 bits para Apple Silicon (formato MLX) del modelo Qwen3.8-27B ajustado por harness-hub mediante un adaptador LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO) para funcionar como motor de Hermes Agent en tareas de ingenieria de software y terminal. El modelo base es Qwen3.8-27B, un transformer multimodal de aproximadamente 28.500 millones de parametros con codificador de vision y una capa MTP (multi-token prediction) integrada. Esta build concreta, publicada por netprojects, pesa 13,8 GB y esta pensada para Macs con 24 GB de memoria unificada.

El interes de esta variante es doble. Por un lado, el adaptador de harness-hub mejora de forma sustancial el rendimiento agentico del modelo base: segun sus resultados publicados, SWE-bench Pro (hard 51) pasa de 29,4% a 43,1% y Terminal-Bench 2.1 de 44,7% a 58,8%, con menos del 40% de turnos y aproximadamente la mitad de tokens generados en las tareas que ambos resuelven. Por otro, la cuantizacion de netprojects mantiene el 91,7% de coincidencia en el siguiente token respecto a bf16 y una divergencia KL de 0,0824, lo que permite ejecutar un modelo de 27B en hardware de consumo Apple.

La relevancia practica es clara: ofrece un agente de codigo y terminal de 27B con vision, desplegable localmente en un Mac de 24 GB mediante mlx-lm o LM Studio, con licencia Apache 2.0 y un servidor compatible con la API de OpenAI. La model card advierte de que existe una build mas nueva (LayerFit-MLX-3bit) con asignacion de bits por capa, aunque esta se mantiene publicada para instalaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con codificador de vision y capa MTP; adaptador LoRA fusionado |
| Parametros totales | 28.489.216.752 (~28,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits mayoritario (afin, grupo 64) con capas sensibles en 4 bits; ~3,91 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B (revision `3756181`), un transformer denso de unos 28,5B parametros que incluye un codificador de vision para entrada image-text-to-text y una capa de multi-token prediction (MTP) propia de Qwen. Sobre el se fusiona el adaptador de harness-hub (revision `09fb741`), entrenado con AsyncGRPO en TRL con LoRA de rango 32 y alpha 64, en el checkpoint del paso 160 de los 1000 planificados. El objetivo del entrenamiento por refuerzo era optimizar el comportamiento del modelo como agente de Hermes Agent en tareas de ingenieria de software y terminal, no tanto mejorar capacidades genericas.

La conversion a MLX la realiza netprojects con mlx-vlm, preservando el codificador de vision y la capa MTP. La estrategia de cuantizacion es mixta: la mayoria de capas lineales usan 3 bits con cuantizacion afin y grupo de 64, mientras que el embedding de tokens, la capa de salida y las proyecciones mas sensibles (v_proj y down_proj de las primeras y ultimas ocho capas, y de cada tercera capa intermedia) se mantienen en 4 bits. El resultado son aproximadamente 3,91 bits por peso y un tamano de 13,8 GB. No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion del dataset del RL.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el codificador de vision se conserva en la conversion MLX.
- Ejecucion de tareas agenticas de ingenieria de software: el adaptador se entreno especificamente para Hermes Agent con resultados medidos en SWE-bench Pro y Terminal-Bench 2.1.
- Uso en terminal y entornos de linea de comandos, con reduccion de turnos y de tokens generados frente al modelo base.
- Modo de razonamiento configurable mediante plantilla de chat (parametro `enable_thinking`); el adaptador se entreno y evaluo con thinking desactivado, por lo que se recomienda mantenerlo apagado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion disponible, aunque el uso previsto como agente de Hermes Agent implica interaccion con herramientas.

## Casos de uso

- Agente de codigo en local para Mac: servir el modelo con `mlx_lm.server` y conectarlo a Hermes Agent permite resolver tareas de reparacion de bugs y modificacion de repositorios sin enviar codigo a la nube, con 13,8 GB de peso y ajuste en 24 GB de memoria unificada.
- Automatizacion de terminal: el adaptador reduce turnos y tokens en tareas de Terminal-Bench 2.1, lo que lo hace adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en bucles acotados.
- Asistente de desarrollo integrado en el IDE o en LM Studio: al exponer una API compatible con OpenAI, puede conectarse a clientes existentes para autocompletado, explicacion de codigo y generacion de parches en un flujo de trabajo local.
- Analisis de capturas y diagramas: gracias al codificador de vision, puede recibir imagenes junto al texto, por ejemplo capturas de errores de compilacion o diagramas de arquitectura, y razonar sobre ellas en el contexto de una tarea de codigo.
- Prototipado de agentes multi-paso en investigacion: su tamano y licencia Apache 2.0 permiten experimentar con bucles de razonamiento y herramientas en una sola maquina, sin coste de API y con control total sobre los pesos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en Apple Silicon, encaja en escenarios donde el codigo o los datos no pueden salir del dispositivo, como auditorias internas o desarrollo en sectores regulados.
- Evaluacion comparativa de cuantizaciones: la propia model card ofrece metricas de fidelidad (coincidencia del siguiente token, KL, GSM8K) entre builds de 2,5 a 8 bits, lo que lo convierte en un caso util para estudiar el impacto de la cuantizacion en tareas agenticas.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador (con Hermes Agent, thinking desactivado), frente al modelo base:

| Benchmark | Modelo base | Con adaptador hermes |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4% | 43,1% |
| Terminal-Bench 2.1 | 44,7% | 58,8% |

Metricas de fidelidad de la cuantizacion de esta build (3 bits) frente a bf16, segun netprojects:

| Metrica | Valor |
|---|---|
| Mismo siguiente token que bf16 | 91,7% |
| KL frente a bf16 | 0,0824 |
| GSM8K (50 preguntas) | 45/50 |
| Memoria pico con prompt de 8K tokens | 14,6 GB |
| Memoria de Mac sugerida | 24 GB+ |

Comparativa interna entre builds del mismo autor (mismas metricas):

| Build | Tamano | Mismo siguiente token | KL vs bf16 | GSM8K |
|---|---|---|---|---|
| 6-bit (recomendada) | 23,1 GB | 98,5% | 0,0015 | 46/50 |
| 8-bit | 30,0 GB | 99,2% | 0,0004 | 45/50 |
| 4-bit | 16,3 GB | 96,1% | 0,0192 | 43/50 |
| 3-bit (esta) | 13,8 GB | 91,7% | 0,0824 | 45/50 |
| 2,5-bit | 11,8 GB | 85,4% | 0,2461 | 44/50 |
| bf16 | 55,6 GB | referencia | referencia | 45/50 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks estandar para esta build.

## Requisitos de hardware

- VRAM/memoria unificada: 14,6 GB de pico con un prompt de 8K tokens; el autor recomienda un Mac con 24 GB o mas.
- GPU: disenado exclusivamente para Apple Silicon (MLX). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en Macs de 24 GB; para 16 GB el autor sugiere la build de 2,5 bits o la version GGUF IQ2_M como opcion de estiramiento, cerrando aplicaciones y limitando el prompt a unos miles de tokens.
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI, `mlx_lm.server`), mlx-vlm, LM Studio en modo MLX y el ecosistema mlx-lm para scripts.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted-MLX-3bit (esta build) | ~28,5B | no disponible | Agente de codigo/terminal, vision, MLX 3 bits | Apache 2.0 | Hugging Face, 13,8 GB |
| Qwen3.8-27B-hermes-adapted-MLX-6bit | ~28,5B | no disponible | Misma familia, mayor fidelidad | Apache 2.0 | Hugging Face, 23,1 GB |
| Qwen3.8-27B-hermes-adapted-GGUF (Q3_K_M) | ~28,5B | no disponible | Misma familia, formato llama.cpp/Ollama | Apache 2.0 | Hugging Face, 13,8 GB |
| Qwen3.8-27B (base) | ~28,5B | no disponible | Modelo generalista multimodal | no disponible en la informacion | Hugging Face |

Dentro del ecosistema del propio autor, la build de 6 bits es la recomendada por equilibrio entre tamano y fidelidad (98,5% de coincidencia, KL 0,0015), mientras que esta de 3 bits prioriza el ajuste en 24 GB a costa de bajar al 91,7%. La version GGUF Q3_K_M ocupa el mismo espacio y sirve para usuarios de llama.cpp, Ollama o LM Studio en formato GGUF.

## Limitaciones y advertencias

- Cuantizacion agresiva: con 3 bits y ~3,91 bits por peso, la coincidencia del siguiente token cae al 91,7% y la KL sube a 0,0824, muy por encima de las builds de 4, 6 y 8 bits. Puede degradar tareas sensibles a la precision.
- El adaptador se entreno y evaluo con thinking desactivado; activar el modo de razonamiento puede alejar el comportamiento de los resultados publicados.
- Build superada: la model card indica que existe una version mas nueva (LayerFit-MLX-3bit) con bits elegidos por capa; esta se mantiene solo por compatibilidad.
- Entrenamiento parcial: el checkpoint del adaptador corresponde al paso 160 de 1000 planificados, por lo que el ajuste por refuerzo no esta completado.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Contexto maximo: no disponible, lo que impide planificar tareas con prompts muy largos.
- Dependencia de hardware: solo Apple Silicon; no hay pesos GGUF ni CUDA en esta build concreta (aunque el autor publica una variante GGUF aparte).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre el cumplimiento de las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build mas nueva recomendada por el autor: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit
- Build de 6 bits (recomendada por equilibrio): https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Variante GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Repositorio de Hermes Agent: https://github.com/NousResearch/hermes-agent
- Pagina del autor con builds por Mac: https://huggingface.co/netprojects
