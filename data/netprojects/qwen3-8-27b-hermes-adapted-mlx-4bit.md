# netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit

## Resumen

Qwen3.8-27B-hermes-adapted-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen3.8-27B, adaptado mediante LoRA por harness-hub para funcionar como motor de Hermes Agent en tareas de ingeniería de software y operación de terminal. La conversión la publica el usuario netprojects y está pensada exclusivamente para Apple Silicon, con el codificador de visión y la capa MTP de Qwen incluidos en el paquete. El resultado es un modelo multimodal (image-text-to-text) de 27.781 millones de parámetros que ocupa 16,3 GB en disco.

El interés de esta build concreta es que reduce un modelo de 27B a un tamaño manejable en Macs de 32 GB de memoria unificada, manteniendo el 96,1% de coincidencia en el siguiente token respecto a bf16 y una divergencia KL de 0,0192. El adaptador original se entrenó con aprendizaje por refuerzo (AsyncGRPO en TRL, LoRA de rango 32 y alpha 64) y reporta mejoras sustanciales en SWE-bench Pro y Terminal-Bench 2.1 frente al modelo base.

Conviene señalar que el autor ya ha publicado una build posterior (LayerFit-MLX-4bit) que sustituye a esta, aunque esta sigue disponible para configuraciones existentes. La licencia es Apache 2.0, lo que facilita el uso comercial, y el pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad de entrada de imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`), con codificador de visión y capa MTP (multi-token prediction) |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín, grupo 64, solo capas lineales; existen builds 2.5, 3, 6, 8 bits y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`, conversión con mlx-vlm) |

## Arquitectura y entrenamiento

La base es Qwen3.8-27B (revisión `3756181`), un transformer de la familia Qwen3.5 con codificador de visión y una capa MTP que permite decodificación multi-token. Sobre ese modelo, harness-hub aplicó un LoRA (rango 32, alpha 64) entrenado con AsyncGRPO en TRL, con checkpoint en el paso 160 de los 1000 planificados, orientado a que el modelo opere como backend de Hermes Agent en tareas de software y terminal. La conversión a MLX la realiza netprojects con mlx-vlm, fusionando el adaptador y cuantizando las capas lineales a 4 bits con cuantización afín de grupo 64.

El entrenamiento se hizo y evaluó con el modo de razonamiento desactivado (thinking off), y el autor recomienda mantenerlo así en producción. Los resultados publicados por harness-hub indican que el adaptador mejora SWE-bench Pro (hard 51) del 29,4% al 43,1% y Terminal-Bench 2.1 del 44,7% al 58,8% frente al modelo base, usando menos del 40% de los turnos del base en las tareas que ambos resuelven y aproximadamente la mitad de tokens generados. Con thinking off iguala al base con thinking en esfuerzo máximo (xhigh) consumiendo entre 3,5 y 4,4 veces menos tokens.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.8-27B.
- Entrada de imágenes (pipeline image-text-to-text), con codificador de visión incluido en la conversión MLX.
- Ejecución de tareas de ingeniería de software: parcheo de repositorios, lectura de código y resolución de issues, según la evaluación en SWE-bench Pro.
- Operación de terminal y shell: comandos multi-paso, según Terminal-Bench 2.1.
- Comportamiento de agente con uso eficiente de turnos y tokens, optimizado para el bucle de Hermes Agent.
- Modo de razonamiento (thinking) disponible pero no recomendado para esta build; el adaptador se entrenó con thinking off.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte explícito de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Agente de codificación en local sobre Mac: servir el modelo con `mlx_lm.server` y conectarlo a Hermes Agent permite resolver issues y generar parches sin enviar código a la nube, algo relevante para repositorios con licencias restrictivas. Los 16,3 GB encajan en un Mac de 32 GB.
- Automatización de terminal y DevOps: el adaptador está entrenado para tareas de shell multi-paso, por lo que puede encadenar comandos de diagnóstico, despliegue o limpieza en un entorno controlado, con menos turnos que el modelo base.
- Revisión de código asistida con capturas: al aceptar entrada de imagen, puede analizar capturas de errores, diagramas o interfaces junto con el código pegado en texto.
- Asistente de desarrollo en LM Studio: la build es compatible con LM Studio en modo MLX, lo que permite a un desarrollador individual tener un agente de 27B en su portátil sin GPU dedicada.
- Prototipado de agentes en investigación: la licencia Apache 2.0 y el formato MLX facilitan experimentar con bucles de agente, evaluación de trayectorias y ajuste de prompts sin coste de API.
- Servidor OpenAI-compatible interno: `mlx_lm.server` expone un endpoint `/v1` que se puede integrar en herramientas que ya hablan el protocolo de OpenAI, útil para pruebas de integración en CI o en un equipo pequeño.

## Benchmarks y rendimiento

Datos publicados en la model card para esta build y sus variantes:

| Build | Tamaño | Coincidencia siguiente token vs bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 98,5% | 0,0015 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,2% | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| MLX-4bit (esta build) | 16,3 GB | 96,1% | 0,0192 | 43/50 | 17,1 GB | 32 GB+ |
| MLX-3bit | 13,8 GB | 91,7% | 0,0824 | 45/50 | 14,6 GB | 24 GB+ |
| MLX-2.5bit | 11,8 GB | 85,4% | 0,2461 | 44/50 | 13,8 GB | 24 GB+ |
| MLX-bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

Resultados del adaptador frente al modelo base, publicados por harness-hub (thinking off):

| Benchmark | Base | Adaptado |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4% | 43,1% |
| Terminal-Bench 2.1 | 44,7% | 58,8% |

## Requisitos de hardware

- Memoria: 17,1 GB de pico con un prompt de 8K tokens; el autor recomienda un Mac con 32 GB o más para esta build.
- GPU: exclusivamente Apple Silicon (MLX). No está pensada para CUDA ni ROCm.
- Cabe en Macs de 32 GB; para 24 GB hay builds de 3 y 2,5 bits, y para 16 GB la de 2,5 bits en modo ajustado.
- Despliegue: `mlx-lm` (versión 0.32.2 o superior) con `mlx_lm.server`, `mlx-vlm` y LM Studio en modo MLX. No es compatible con vLLM, TGI ni llama.cpp; para llama.cpp u Ollama existe la variante GGUF del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted-MLX-4bit (esta build) | 27,8B | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face, Apple Silicon |
| Qwen3.8-27B-hermes-adapted-MLX-6bit | 27,8B | no disponible | 6 bits MLX | Apache 2.0 | Hugging Face, Apple Silicon |
| Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit | 27,8B | no disponible | 4 bits por capa (LayerFit) | Apache 2.0 | Hugging Face, Apple Silicon; build sucesora |
| Qwen3.8-27B (base) | 27,8B | no disponible | bf16 y otras | no disponible | Hugging Face |

No se dispone de datos de benchmarks cruzados con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Build sustituida: el autor indica que LayerFit-MLX-4bit es la versión más nueva al mismo tamaño; esta se mantiene solo por compatibilidad.
- Cuantización agresiva: la coincidencia del siguiente token baja al 96,1% y la KL sube a 0,0192 frente a bf16; en tareas de código de precisión puede degradar frente a la build de 6 bits.
- Modo thinking: el adaptador se entrenó y evaluó con thinking off; activarlo puede producir comportamiento no validado. El autor recomienda desactivarlo en el servidor.
- Checkpoint intermedio: el LoRA se entrenó solo hasta el paso 160 de 1000, por lo que el adaptador no está completamente convergido.
- Idiomas: no se documenta qué idiomas soporta; no se debe asumir un rendimiento multilingüe sin evaluarlo.
- Alucinación: no hay datos publicados sobre tasas de alucinación en esta build; en tareas de agente conviene validar los comandos antes de ejecutarlos.
- Plataforma: solo Apple Silicon; no hay ruta de despliegue en GPU NVIDIA con estos pesos.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas de trabajo con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- Build sucesora LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Variante GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Perfil del autor: https://huggingface.co/netprojects
