# TheBi11iona1re/Qwen4-35B-A3B-OBLITERATED-Looped-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-Looped-Q4_K_M-GGUF es una cuantización GGUF de 4 bits (Q4_K_M) del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de 55.518.065.792 parámetros totales. El modelo es publicado por el usuario TheBi11iona1re y se construye sobre tres trabajos upstream: el modelo base Qwen/Qwen4-35B-A3B, una variante sin censura OBLITERATUS/Qwen4-35B-A3B-OBLITERATED y un adaptador de razonamiento con bucle (looped transformer) de sliderforthewin/Looped-Qwen4-35B-A3B.

El objetivo declarado de esta build es reducir drásticamente los tokens de "pensamiento" desperdiciados y los tiempos de generación en una única GPU de 16 GB (RTX 5070 Ti), manteniendo hasta 256K de contexto, mientras mejora la precisión en benchmarks. Incluye ajuste de pesos en las capas tardías (L28-38), inferencia en bucle de 3 pasadas y una caché compartida de expertos MoE en GPU con resultado bit-exacto que acelera la decodificación.

La relevancia actual radica en que demuestra que una cuantización de 4 bits ejecutada en hardware de consumo puede igualar o superar a un modelo en FP8 ejecutado en una H100 en la mayoría de benchmarks evaluados, con una eficiencia de tokens notablemente superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con adaptador de razonamiento en bucle (looped transformer) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | 35B-A3B (aproximadamente 3B activos segun la nomenclatura del modelo base; dato exacto no disponible) |
| Longitud de contexto | Hasta 262.144 tokens (256K) |
| Tipos de cuantizacion | Q4_K_M (GGUF de 4 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura Mixture of Experts con 55.518.065.792 parámetros totales. Sobre esa base se aplican tres modificaciones encadenadas: primero, la variante OBLITERATUS que elimina la censura del modelo (abliterated/obliterated); segundo, un adaptador de razonamiento en bucle (looped reasoning) de sliderforthewin que ejecuta pasadas repetidas sobre las capas de razonamiento; y tercero, un ajuste de pesos en las capas tardías (L28-38) que deja intactas las capas principales de razonamiento (L12-27) y que tiene como objetivo reducir el parloteo repetitivo.

La innovación técnica destacable es la portabilidad del razonamiento en bucle a llama.cpp en 4 bits, junto con una caché compartida de expertos MoE en GPU con resultado bit-exacto que aporta una aceleración del 32% en decodificación (hasta 94,1 tok/s). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en esta build.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo de pensamiento ("thinking") configurable en niveles low, medium, high y xhigh.
- Razonamiento en bucle (looped reasoning) con hasta 3 pasadas (T=3 por defecto, T=2 en modo rápido).
- Generación de código, con resultados destacados en HumanEval+ y HumanEvalFix.
- Matemáticas avanzadas (AIME 2024 y AIME 2025).
- Tool calling / function calling (evaluado en BFCL).
- Planificación agéntica de estados (agentic state planner).
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.
- Comportamiento sin censura (uncensored/abliterated) heredado de la base OBLITERATUS.
- Compatible con endpoints y con llama.cpp.

## Casos de uso

- Generación de código en producción: el modelo obtiene un 87,80% en HumanEval+ directo y un 98,17% en HumanEvalFix, por lo que es adecuado para tareas de corrección y generación de código con tool calling integrado en pipelines de CI/CD.
- Asistente de razonamiento matemático: con un 93,33% en AIME 2024 y AIME 2025, puede emplearse en entornos educativos o de resolución de problemas matemáticos complejos con modo xhigh.
- Agentes autónomos con planificación de estados: el 97,50% en agentic_state_planner lo hace apto para orquestación de tareas multi-paso en sistemas agénticos.
- Atención al cliente o chat conversacional multi-turno: su ventana de contexto de hasta 256K tokens permite gestionar conversaciones extensas con historial largo en una única GPU de 16 GB.
- Despliegue en hardware de consumo: al ejecutarse en 4 bits sobre una RTX 5070 Ti con 67-80 tok/s a contexto completo, es viable para prototipado y despliegue local en estaciones de trabajo con 16 GB de VRAM.
- Depuración de código multi-archivo: en pruebas de depuración de 6 tareas resolvió 6/6, lo que lo hace útil para asistentes de debugging en IDE.
- Generación de gráficos SVG y tareas creativas con control de tokens: el modo de eficiencia de tokens reduce entre un 21,6% y un 52% los tokens de pensamiento en prompts de generación SVG.

## Benchmarks y rendimiento

| Benchmark | Problemas | Qwen4 original (FP8 H100) | Looped upstream (FP8 H100) | Esta build (Q4_K_M, 16 GB 5070 Ti) | vs. original FP8 | vs. looped FP8 |
|---|---:|---:|---:|---:|---:|---:|
| humaneval_plus_direct (no-think) | 164 | 77,44% | 78,05% | 87,80% (144/164) | +10,36% | +9,75% |
| aime_2025 (xhigh) | 30 | 86,67% | 90,00% | 93,33% (28/30) | +6,66% | +3,33% |
| aime_2024 (xhigh) | 30 | 86,67% | 93,33% | 93,33% (28/30) | +6,66% | 0,00% (empate) |
| bfcl_tool_calling (medium) | 120 | 90,00% | 93,33% | 93,33% (112/120) | +3,33% | 0,00% (empate) |
| humanevalfix_think (xhigh) | 164 | 98,17% | 98,17% | 98,17% (161/164) | 0,00% | 0,00% (empate) |
| agentic_state_planner (xhigh) | 80 | 97,50% | 98,75% | 97,50% (78/80) | 0,00% | -1,25% |
| livecodebench_v6 (xhigh) | 60 | 48,33% | 66,67% | 60,00% (36/60) | +11,67% | -6,67% |
| Promedio 7 benchmarks | 648 | 83,54% | 88,33% | 89,07% (587/648) | +5,53% | +0,74% |

Eficiencia de tokens y tiempo de generación (RTX 5070 Ti 16 GB):

| Prueba | Original stock (T=1) | Esta build (Q4_K_M looped + capas tardías ajustadas) | Mejora |
|---|---:|---:|---|
| Prompt SVG low | 4.796 tokens | 3.762 tokens | 21,6% menos tokens |
| Prompt SVG high | 8.782 tokens | 5.975 tokens | 32,0% menos tokens |
| Prompt SVG xhigh (límite 60K) | 44.072 tokens (7,0 min) | 21.164 tokens (4,4 min) | 52,0% menos tokens, 1,6× más rápido |
| Depuración multi-archivo (6 tareas) | 5/6 | 6/6 (100%) | Mayor precisión, ~20% menos tokens de pensamiento |
| Programación de sistemas (6 tareas) | 0/6 | 2/6 | Resolvió cola MPMC lock-free + A* 3D + MVCC |

Velocidad en una RTX 5070 Ti de 16 GB:

| Modo | Contexto | Caché MoE GPU | Velocidad de decodificación |
|---|---:|---:|---:|
| Por defecto (T=3 looped) | 32K | 9.400 MiB | 94,1 tok/s (+32% con caché MoE compartida) |
| Contexto completo 256K (T=3 looped) | 262.144 | 6.000 MiB | 67-80 tok/s (15,6 / 16,3 GB VRAM) |
| Looped rápido (T=2) | 32K | 9.400 MiB | 109,0 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: la build está optimizada para una única GPU de 16 GB. En contexto de 256K usa entre 15,6 y 16,3 GB de VRAM con 6.000 MiB de caché MoE.
- GPU recomendadas: RTX 5070 Ti de 16 GB (hardware de referencia), con soporte de arquitectura Blackwell. GPUs de 16 GB o más de otras generaciones también son candidatas, aunque no se han publicado mediciones específicas.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB como la RTX 5070 Ti.
- Opciones de despliegue: llama.cpp (formato GGUF, con port de inferencia en bucle), compatible con endpoints. No se menciona soporte específico de vLLM, Ollama ni TGI.
- Latencia y throughput: 94,1 tok/s en 32K con T=3; 67-80 tok/s en 256K; 109,0 tok/s en modo rápido T=2 con 32K. El prompt xhigh de SVG pasó de 7,0 min a 4,4 min (1,6× más rápido).
- Tamaño del repo: 34,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Q4_K_M, 16 GB) | 55,5B totales | 256K | Apache-2.0 | 89,07% promedio en 7 benchmarks | GGUF en Hugging Face |
| Qwen4 original (FP8 H100) | 55,5B totales | no disponible | Apache-2.0 | 83,54% promedio en 7 benchmarks | FP8 en Hugging Face |
| Looped upstream (FP8 H100) | 55,5B totales | no disponible | Apache-2.0 | 88,33% promedio en 7 benchmarks | FP8 en Hugging Face |
| OBLITERATUS Qwen4-35B-A3B-OBLITERATED | 55,5B totales | no disponible | Apache-2.0 | no disponible | Hugging Face (con GGUF) |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información proporcionada. No se dispone de datos de modelos externos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo abliterated (sin censura), puede generar contenido que otros modelos rechazarían.
- Riesgo de alucinación: no se han publicado mediciones específicas de alucinación; como todo modelo de lenguaje, existe riesgo inherente.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés según los metadatos (language: en); el contexto máximo es de 256K tokens, aunque a ese contexto la velocidad baja a 67-80 tok/s y el uso de VRAM roza los 16 GB.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias upstream (Qwen, OBLITERATUS y sliderforthewin, todas Apache-2.0 según la model card).
- Caveats para producción: la inferencia en bucle (looped) requiere el port específico en llama.cpp; no se garantiza compatibilidad con otros runtimes. El rendimiento inferior en livecodebench_v6 (60,00% frente a 66,67% del looped FP8) y en agentic_state_planner (97,50% frente a 98,75%) indica que no supera al FP8 en todas las tareas. Los benchmarks se evaluaron con 648 problemas y 0 cutoffs, pero no se especifican seeds ni prompts completos fuera de los indicados.
- El modelo está marcado como "obliterated", lo que implica que las salvaguardas de seguridad han sido eliminadas; su uso en producción requiere controles de contenido externos.

## Enlaces

- Hugging Face: https://huggingface.co/TheBi11iona1re/Qwen4-35B-A3B-OBLITERATED-Looped-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base OBLITERATED: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- GGUF OBLITERATED: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF
- Looped adapter: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
