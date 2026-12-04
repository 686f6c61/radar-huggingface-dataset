# netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit

## Resumen

Qwen3.8-27B-hermes-adapted-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX del modelo Qwen3.8-27B, adaptado mediante LoRA por harness-hub para funcionar como motor de Hermes Agent en tareas de ingenieria de software y terminal. Lo publica el usuario netprojects y esta pensado exclusivamente para Apple Silicon (M-series), donde permite ejecutar un modelo de 27.745 millones de parametros en Macs de 16-24 GB de memoria unificada ocupando 11,8 GB en disco. La arquitectura subyacente es un transformer Qwen3.5 hibrido con capas de atencion lineal Gated DeltaNet, y la adaptacion LoRA se entreno con RL (AsyncGRPO en TRL, rango 32) sobre el checkpoint del paso 160 de 1000.

El interes de esta build concreta es que comprime un modelo de 27B a un tamano que cabe en un Mac de 16 GB (en modo "stretch") manteniendo, segun el autor, el 85,4% de coincidencia en el siguiente token respecto a bf16 y un KL de 0,2461. Es una build de texto: se elimina el encoder de vision. La cuantizacion es mixta: proyecciones gate/up del MLP a 2 bits, down a 3 bits, atencion y Gated DeltaNet a 4 bits, y embeddings y capa de salida a 4 bits (afin, grupo 64), resultando en ~3,65 bits por peso de media.

Conviene senalar que el propio autor la marca como "superseded": existe una build posterior (LayerFit-MLX-2.5bit) que elige los bits por capa. Esta build se mantiene por compatibilidad con instalaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 hibrido con atencion lineal Gated DeltaNet y capa MTP; adaptacion LoRA (rango 32, alpha 64) |
| Parametros totales | 27.745.371.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona prompts de 8K tokens en las mediciones de memoria) |
| Tipos de cuantizacion | MLX 2,5 bits mixta: gate/up 2-bit, down 3-bit, atencion y Gated DeltaNet 4-bit, embeddings y salida 4-bit (afin, grupo 64); ~3,65 bits/peso de media |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La base es Qwen3.8-27B (revision 3756181) fusionada con el adaptador LoRA de harness-hub/Qwen3.8-27B-hermes-adapted (revision 09fb741) y convertida a MLX con mlx-vlm, incluyendo la capa MTP de Qwen. La arquitectura combina atencion estandar con atencion lineal Gated DeltaNet, lo que explica que la cuantizacion trate de forma diferenciada estas proyecciones (4 bits) frente a las del MLP. Esta build elimina el encoder de vision: es solo texto.

El adaptador original se entreno con aprendizaje por refuerzo (AsyncGRPO en TRL, LoRA rango 32, alpha 64) hasta el paso 160 de los 1000 planificados, con el objetivo de servir como modelo de Hermes Agent en tareas de ingenieria de software y terminal. La cuantizacion se realizo con mlx-vlm y usa cuantizacion afin con grupo de 64. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del adaptador.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento orientado a agentes: la adaptacion busca mejorar el comportamiento en tareas de varios pasos con uso de herramientas.
- Codigo y tareas de ingenieria de software (SWE-bench Pro, Terminal-Bench 2.1 segun el autor).
- Ejecucion de comandos de terminal dentro de un bucle de agente.
- Integracion con Hermes Agent mediante servidor compatible con OpenAI de mlx-lm.
- Modo thinking: el adaptador se entreno y evaluo con thinking desactivado; se recomienda mantenerlo apagado (se pasa `enable_thinking: false` como argumento de plantilla de chat).
- Capacidades de vision: eliminadas en esta build (solo texto).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codificacion en local sobre Mac: servir el modelo con `mlx_lm.server` y conectarlo a Hermes Agent para tareas de edicion de repositorios, ejecucion de tests y correccion de errores, aprovechando que el adaptador se entreno especificamente para ese harness.
- Automatizacion de terminal en portatiles Apple Silicon: un Mac de 16-24 GB puede ejecutar un modelo de 27B cuantizado (11,8 GB) para tareas de shell, scripting y diagnostico de sistemas sin depender de la nube.
- Asistente de refactorizacion en editor: integracion via API compatible con OpenAI en LM Studio o mlx-lm para sugerencias de codigo y cambios multi-archivo en proyectos medianos.
- Prototipado de agentes con tool calling: el modelo puede orquestar llamadas a funciones en un bucle de razonamiento, util para validar disenos de agentes antes de desplegar en infraestructura mayor.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local, permite procesar codigo propietario sin enviarlo a APIs externas.
- Evaluacion de cuantizaciones agresivas: util como referencia para medir la degradacion de un 27B a 2,5 bits (85,4% de coincidencia de siguiente token frente a bf16) en tareas de codigo y agentes.
- Educacion e investigacion: permite estudiar el comportamiento de modelos grandes en hardware de consumo con un coste de memoria de 13,8 GB en prompt de 8K tokens.

## Benchmarks y rendimiento

Resultados publicados por el autor para el adaptador (bajo Hermes Agent, thinking off) frente al modelo base:

| Benchmark | Base | Adaptado |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4% | 43,1% |
| Terminal-Bench 2.1 | 44,7% | 58,8% |

El autor indica ademas que el adaptado usa menos del 40% de los turnos del base en las tareas que ambos resuelven y aproximadamente la mitad de tokens generados; con thinking off iguala al base con thinking en esfuerzo maximo (xhigh) usando 3,5-4,4 veces menos tokens.

Metricas de fidelidad de esta cuantizacion concreta frente a bf16:

| Metrica | Valor |
|---|---|
| Mismo siguiente token que bf16 | 85,4% |
| KL frente a bf16 | 0,2461 |
| GSM8K (50 preguntas) | 44/50 |
| Memoria pico con prompt de 8K tokens | 13,8 GB |

## Requisitos de hardware

- Memoria: 11,8 GB en disco; 13,8 GB de pico con prompt de 8K tokens; el autor sugiere un Mac de 24 GB o, en modo "stretch", de 16 GB.
- Plataforma: exclusivamente Apple Silicon (MLX); no es ejecutable en GPU NVIDIA ni CPU generica con esta build.
- Macs recomendados: 16 GB en modo stretch (cerrar apps, prompts de pocos miles de tokens, `sudo sysctl iogpu.wired_limit_mb=12800`), 24 GB con holgura.
- Despliegue: `mlx_lm.server` (mlx-lm >= 0.32.2), LM Studio con backend MLX, mlx-vlm.
- Alternativa para 16 GB fuera de MLX: la build GGUF IQ2_M (10,5 GB) para llama.cpp, Ollama o LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa dentro de la propia familia de builds del mismo modelo:

| Build | Tamano | Mismo siguiente token vs bf16 | KL vs bf16 | GSM8K (50) | Memoria pico 8K | Mac sugerido |
|---|---|---|---|---|---|---|
| MLX-bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |
| MLX-8bit | 30,0 GB | 99,2% | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| MLX-6bit (recomendada) | 23,1 GB | 98,5% | 0,0015 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-4bit | 16,3 GB | 96,1% | 0,0192 | 43/50 | 17,1 GB | 32 GB+ |
| MLX-3bit | 13,8 GB | 91,7% | 0,0824 | 45/50 | 14,6 GB | 24 GB+ |
| MLX-2.5bit (esta) | 11,8 GB | 85,4% | 0,2461 | 44/50 | 13,8 GB | 24 GB+ |

Frente a alternativas de otros modelos del mismo rango de tamano (por ejemplo, Llama 3.x 8B o Mistral 7B cuantizados a 4 bits), esta build ofrece 27,7B de parametros en un espacio de 11,8 GB, a costa de una fidelidad notablemente menor (85,4% de coincidencia de siguiente token). No se dispone de comparativas publicadas con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Build marcada como "superseded" por el propio autor: existe una version LayerFit-MLX-2.5bit posterior; esta se mantiene solo por compatibilidad.
- Degradacion significativa por cuantizacion: 85,4% de coincidencia de siguiente token y KL de 0,2461 frente a bf16, muy por encima de las builds de 4 bits o superiores. No recomendada para tareas que exijan alta fidelidad.
- Solo Apple Silicon: no portable a CUDA ni a CPU generica con esta build.
- Solo texto: el encoder de vision ha sido eliminado.
- Pensada para thinking off: usarla con thinking activado puede degradar el comportamiento respecto a lo evaluado.
- Modo stretch en 16 GB: requiere cerrar aplicaciones y limitar la longitud del prompt; riesgo de presion de memoria.
- Riesgo de alucinacion inherente a modelos de lenguaje; la cuantizacion agresiva puede amplificarlo en tareas de codigo.
- Sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue uniforme.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build sucesora recomendada: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Build de 6 bits (recomendada por el autor): https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
- Adaptador LoRA suelto: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Perfil del autor: https://huggingface.co/netprojects
