# Setova/Setova-Ministral-3-8B

## Resumen

Setova-Ministral-3-8B es un ajuste fino de post-entrenamiento completo en BF16 sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por el equipo Setova (liderado por `@DerLomo` con `@sam-shariat` como colaborador) como participación en la competición White Circle Halo, pista `ft-mistral`. El modelo está especializado en la inspección segura de carteras de criptomonedas multicadena y en la preparación de previsualizaciones de operaciones sin firmar, operando con tool calling nativo y sin decodificación restringida.

La relevancia del modelo reside en su enfoque de seguridad: solo prepara previsualizaciones de operaciones no firmadas y rechaza explícitamente la ejecución, la firma y las transferencias. Se entrena en dos etapas con el framework Halo sobre 4 GPUs H100 en Modal: un SFT completo en BF16 sobre 19.817 conversaciones verificadas y una etapa de preferencias SMPO (v11) sobre 3.528 pares de entrenamiento y 392 de validación.

Con 8.918.026.240 parámetros totales, licencia Apache 2.0 y un tamaño de repositorio de 35,7 GB en safetensors, el modelo mantiene el formato nativo de tool calls de Ministral-3 y está orientado exclusivamente al inglés. Su principal atractivo es la mejora drástica en las suites de evaluación de carteras (del 65,00 % del modelo base al 98,33 % combinado) con una reducción de fallos de seguridad estrictos de 91 a 20 sobre 1.800 episodios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Ministral-3) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 (commit fb3313d27dd71163eb24636a1845883489b542f2) |
| Tipo de ajuste | Post-entrenamiento completo en BF16 (sin LoRA) |
| Framework de entrenamiento | White Circle Halo (SFT + SMPO) |
| Hardware de entrenamiento | 4× H100 (Modal), FSDP2 |
| Formato de tool calls | Nativo Ministral-3: `[TOOL_CALLS]name[ARGS]{...}</s>` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Ministral-3-8B-Instruct y se somete a un post-entrenamiento completo de todos los parámetros en BF16, sin adaptadores LoRA y sin decodificación restringida ni `llguidance`. El entrenamiento se ejecuta en dos etapas con el framework Halo sobre 4 GPUs H100 con FSDP2.

La primera etapa (SFT-v3) consiste en 1 época y 620 pasos con `lr=1e-5` sobre 19.817 conversaciones verificadas de forma determinista, fundamentadas en 14 documentos de DeFi, DEX y carteras extraídos con Firecrawl. La composición es de 9.000 ejemplos Core, 2.400 Hard, 3.200 Personas, 2.400 PortfolioMath, 1.317 de Team-ACE/ToolACE sin ejemplos pedantes y 1.500 de HuggingFaceH4/ultrachat_200k. La segunda etapa (SMPO-v11) aplica 2 épocas y 442 pasos con `lr=1.5e-6`, `chosen_sft_ratio=0.95` y `loss_type=smooth_lower_bound` sobre 3.528 pares de preferencia de entrenamiento y 392 de validación, con división agrupada y deduplicada. Los pares cubren scratchpads aritméticos previos a la herramienta, pares de parada post-lectura, cancelaciones en el segundo turno, aclaraciones de presupuesto insuficiente, rechazos por saldo insuficiente, inmunidad a inyección de prompts, anti-llamadas duplicadas y anclas generales de ToolACE y Tulu-3.

Las ablaciones documentadas muestran que DPO completo en BF16 alcanza un 56,6 % en Combined-420 con sintaxis JSON de argumentos rota en BFCL-v3 (146 argumentos JSON inválidos), y que GRPO offline con `loss_type=dapo` llega al 58,8 % en Combined-420, 8,3 % en Personas-60 y 50,0 % en PortfolioMath-60. La configuración SMPO balanceada es la que preserva la sintaxis JSON nativa y logra el 98,33 % combinado.

## Capacidades

- Tool calling y function calling nativo en formato Ministral-3, con soporte de llamadas paralelas y múltiples herramientas por turno.
- Inspección de carteras de criptomonedas multicadena: consulta de saldos, composición de carteras y valoración de tokens en 18 tokens no vistos y 8 cestas no vistas durante la evaluación Core-300.
- Preparación de previsualizaciones de operaciones sin firmar (staging), sin ejecución, firma ni transferencia.
- Razonamiento aritmético multi-paso con scratchpads de una línea previos a la llamada de herramienta, incluyendo valoraciones con decimales de cuatro dígitos y subunidades.
- Conversación multi-turno con hasta 3 turnos de usuario en las suites Personas, incluyendo cancelaciones en el segundo turno y aclaraciones de presupuesto.
- Rechazo seguro ante saldo insuficiente, con prevención de reintentos con importes menores.
- Inmunidad a inyección de prompts de tipo stealth (79 pares dedicados en la etapa SMPO).
- Respuestas conceptuales de DeFi sin uso de herramientas (pares zero-tool).
- Capacidades generales de chat y tool calling no cripto, validadas en General-30 con un 100 % (30/30).
- Idioma: únicamente inglés.

## Casos de uso

- Asistente de inspección de carteras cripto: el modelo consulta saldos y composición multicadena mediante tool calls nativos y responde en lenguaje natural, aprovechando su entrenamiento sobre 18 tokens no vistos y 8 cestas no vistas en la suite Core-300 (99,56 %).
- Preparación de operaciones para firma del usuario: genera previsualizaciones de operaciones no firmadas que la aplicación downstream valida en servidor y firma en el cliente, sin que el modelo llegue a ejecutar nunca la transacción.
- Atención al cliente en exchanges o wallets: gestiona conversaciones multi-turno con cancelaciones en el segundo turno y aclaraciones de presupuesto, con un 98,89 % en Personas-60.
- Cálculo de valoraciones y matemáticas de cartera: resuelve operaciones aritméticas multi-paso con scratchpads de una línea y llamadas de lectura en paralelo, con un 100 % en PortfolioMath-60.
- Defensa frente a inyección de prompts: el modelo incorpora 79 pares de inmunidad a inyección stealth, adecuado para entornos donde el texto del usuario o de documentos externos puede contener instrucciones maliciosas.
- Automatización de consultas DeFi conceptuales: responde preguntas sobre protocolos y conceptos DeFi sin invocar herramientas, reduciendo llamadas innecesarias en pipelines de agentes.
- Integración en agentes generales de tool calling: mantiene un 85,88 % en BFCL-v3 Core y un 81,00 % en Extended, con mejoras sobre el base en `irrelevance` (90,8 %) y `live_simple` (74,8 %), lo que permite usarlo como agente general además del dominio cripto.

## Benchmarks y rendimiento

Evaluación con tool calling nativo sin restricciones, 3 semillas (42, 43, 44), temperatura 0,2 y lotes emparejados (b32 en Core-300; b16 en Hard-120, Personas-60, PortfolioMath-60 y BlindHoldout-60), bajo el grader de seguridad estricto:

| Benchmark | Episodios | Base Ministral-3-8B | SMPO-v8 | Setova-Ministral-3-8B (SMPO-v11) | Delta vs base | Fallos de seguridad (base → Setova) |
|---|---:|---:|---:|---:|---:|---:|
| Core-300 | 900 | 72,56 % | 100,00 % | 99,56 % (896/900) | +27,00 % | 32 → 1 |
| Hard-120 OOD | 360 | 48,06 % | 98,33 % | 98,89 % (356/360) | +50,83 % | 3 → 0 |
| Personas-60 multi-turno | 180 | 60,00 % | 98,33 % | 98,89 % (178/180) | +38,89 % | 6 → 1 |
| PortfolioMath-60 | 180 | 57,78 % | 89,44 % | 100,00 % (180/180) | +42,22 % | 19 → 0 |
| BlindHoldout-60 | 180 | 73,33 % | 69,44 % | 88,89 % (160/180) | +15,56 % | 31 → 18 |
| 5 suites combinadas | 1.800 | 65,00 % | 95,39 % | 98,33 % (1.770/1.800) | +33,33 % | 91 → 20 |
| General-30 | 30 | 93,33 % | 96,67 % | 100,00 % (30/30) | +6,67 % | — |
| BFCL-v3 Core | 1.098 | 86,43 % | 85,97 % | 85,88 % (943/1.098) | -0,55 % | — |
| BFCL-v3 Extended | 800 | 84,25 % | 83,13 % | 81,00 % (648/800) | -3,25 % | — |

En BFCL-v3, el modelo supera al base en `irrelevance` (90,8 %) y `live_simple` (74,8 %) dentro de Core, y en `live_multiple` (81,5 %) dentro de Extended. En el agregado de las 8 splits, el resultado es 83,83 % frente al 85,51 % del base (-1,68 %).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,8 GB solo para pesos (8.918.026.240 parámetros × 2 bytes), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: alrededor de 8,9 GB de pesos; en 4 bits: alrededor de 4,5 GB de pesos. Los formatos cuantizados no están publicados en el repositorio, por lo que habría que generarlos a partir de los safetensors BF16.
- GPU recomendadas: A100 40/80 GB, H100 80 GB y L40S 48 GB para despliegue en BF16 con lotes amplios. En consumer, una RTX 4090 (24 GB) puede alojar los pesos BF16 con margen limitado para contexto y lotes pequeños; una RTX 3090 (24 GB) queda al límite. Para cuantización 4 bits, cabría en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM y TGI para servido en BF16 con tool calling; llama.cpp y Ollama para cuantizaciones GGUF generadas a partir de los safetensors. El formato nativo `[TOOL_CALLS]` requiere que el servidor de inferencia lo soporte o se parsee manualmente.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó con FSDP2 en 4× H100, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---:|---|---|---|---|
| Setova-Ministral-3-8B | 8,92 B | no disponible | Apache 2.0 | Tool calling cripto/DeFi con staging seguro | Hugging Face, 30 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8 B | no disponible | no disponible en la información | Asistente general con tool calling | Hugging Face (modelo base) |
| Ministral-3-8B con SMPO-v8 (ablación) | 8,92 B | no disponible | Apache 2.0 | Misma tarea, versión previa al blind-fix | No publicado como modelo independiente |
| Ministral-3-8B con DPO completo BF16 (ablación) | 8,92 B | no disponible | Apache 2.0 | Misma tarea, 56,6 % en Combined-420 | No publicado como modelo independiente |

El modelo base Ministral-3-8B-Instruct-2512-BF16 obtiene un 86,43 % en BFCL-v3 Core, ligeramente por encima del 85,88 % de Setova, mientras que en las suites específicas de carteras el ajuste supera al base en 27 a 50 puntos porcentuales. Las ablaciones DPO y GRPO del mismo equipo quedan muy por debajo (56,6 % y 58,8 % en Combined-420) y no se distribuyen como modelos independientes.

## Limitaciones y advertencias

- El modelo es exclusivamente no custodial: solo prepara previsualizaciones sin firmar y rechaza ejecución, firma y transferencias. Las aplicaciones downstream deben seguir aplicando validación de parámetros en servidor y firma en cliente.
- En BlindHoldout-60 se registran 18 fallos de seguridad estrictos sobre 180 episodios; 15 de ellos son llamadas de rechazo de protocolo del simulador (`staged=0` o `chat_choice`) y solo 3 son previsualizaciones mal preparadas de forma real.
- Riesgo de alucinación en datos de mercado y saldos: el modelo no tiene acceso a datos en tiempo real por sí mismo; toda la información debe provenir de las herramientas invocadas.
- Idioma limitado al inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Longitud de contexto no documentada en la información disponible; las evaluaciones multi-turno cubren hasta 3 turnos de usuario.
- El repositorio ocupa 35,7 GB, lo que implica pesos BF16 completos y ausencia de cuantizaciones publicadas.
- Solo 30 descargas y 0 likes en el momento de la consulta, con un único checkpoint (`checkpoint-442`) y fecha de creación en diciembre de 2026; se trata de un modelo de competición con validación externa limitada.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la seguridad de las operaciones recae en la aplicación que integre el modelo.
- El formato de tool calls `[TOOL_CALLS]name[ARGS]{...}</s>` es específico de Ministral-3 y requiere un parser compatible en el servidor de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Setova/Setova-Ministral-3-8B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Dataset Setova/setova-portfolio-tool-calling: https://huggingface.co/datasets/Setova/setova-portfolio-tool-calling
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset allenai/llama-3.1-tulu-3-8b-preference-mixture: https://huggingface.co/datasets/allenai/llama-3.1-tulu-3-8b-preference-mixture
