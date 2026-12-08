# Safasfly/Swiftfly-2.0-Qwen4-35B-A3B

## Resumen

Swiftfly 2.0 (Qwen4-35B-A3B) es un ajuste fino por post-entrenamiento del modelo Qwen4-35B-A3B, desarrollado por Safasfly bajo licencia Apache 2.0. El objetivo del modelo es conservar la profundidad de razonamiento del modelo base mientras se reduce el número de tokens de pensamiento consumidos en tareas de matemáticas y código, eliminando las divagaciones y la "doble comprobación" que agotan el presupuesto de contexto en problemas difíciles.

La versión 2.0 corrige los problemas de la v1.0, que había recortado un 37% los tokens de razonamiento pero perdía 10 puntos en AIME 2025 y sufría un descenso de 12,7 puntos en modo de razonamiento sin límite de 32k. Para ello se generaron 3.840 rollouts on-policy calificados de forma determinista sobre 672 prompts de matemáticas, ciencia y código, y se entrenó un LoRA iterativo sobre el tronco denso a escala nativa 1.00×.

El modelo se distribuye principalmente en cuantizaciones GGUF dinámicas (UD-Q4_K_XL, UD-IQ4_XS, UD-IQ3_S, UD-IQ2_XS) con un shard PLE separado de 11,52 GB, además del LoRA PEFT y un drafter especulativo opcional DFlash2. Está pensado para despliegue local con llama.cpp y ofrece tres niveles de esfuerzo de razonamiento (low, high, xhigh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tronco denso y PLE (parametric layer expansion) |
| Parametros totales | 56.376.690.560 (~56,4 B) |
| Parametros activos | ~35 B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (evaluado con caps de 8k y 32k) |
| Tipos de cuantizacion | UD-Q4_K_XL, UD-IQ4_XS, UD-IQ3_S, UD-IQ2_XS (GGUF dinámicas); LoRA PEFT r=16 en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA, DFlash2), GGUF (modelo principal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con aproximadamente 56,4 mil millones de parámetros totales y unos 35 mil millones activos. Swiftfly 2.0 no modifica los expertos enrutados del MoE ni el shard PLE de 11,52 GB: solo se actualizan los 250 tensores del tronco denso mediante un LoRA de rango 16 a escala nativa 1.00×, sin multiplicador posterior. El resto de pesos permanece idéntico al modelo base, lo que permite el "splicing" directo sobre las cuantizaciones dinámicas de Unsloth.

El entrenamiento partió de 3.840 rollouts on-policy calificados de forma determinista sobre 672 prompts sin fuga de datos de matemáticas, ciencia y código. Se extrajeron pares contrastivos del mismo prompt (victoria frente a error, ruptura de límite, corto frente a largo) y se aplicó un pipeline iterativo con GRPO, RPO-DPO online iterativo y ajuste por preferencias offline. La innovación principal es la reducción controlada de tokens de pensamiento sin sacrificar precisión, con tres niveles de esfuerzo (low, high, xhigh) y un drafter especulativo opcional DFlash2 de 395 M parámetros basado en difusión por bloques.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con modo de pensamiento (etiquetas think) y niveles de esfuerzo low, high y xhigh.
- Razonamiento matemático de competición: AIME 2024 y 2025, MATH-500.
- Razonamiento científico de nivel experto: GPQA-Diamond.
- Generación de código y resolución de problemas algorítmicos: LiveCodeBench v6.
- Tool calling y function calling: 96,0% en IFEval+Tools en modo off (sin tokens de pensamiento).
- Seguimiento de instrucciones en modo sin razonamiento (off-mode) con cero tokens de pensamiento.
- Capacidades conversacionales multi-turno.
- Decodificación especulativa opcional mediante el drafter DFlash2.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático en producción: el modelo resuelve problemas de competición (AIME, MATH-500) con un 13,2% menos de tokens que el modelo base en AIME 2025, lo que reduce coste y latencia en pipelines de corrección automática o tutoría matemática.
- Generación de código asistida: con un 36,0% en LiveCodeBench v6 y un 11,2% menos de tokens, es adecuado para integrarse en asistentes de programación que necesitan respuestas rápidas sin agotar el contexto.
- Atención al cliente automatizada: el modo off con 96,0% en IFEval+Tools y cero tokens de pensamiento permite conversaciones multi-turno ágiles con tool calling para consultas de estado, reservas o soporte técnico.
- Agentes autónomos con tool calling: el soporte de function calling y los niveles de esfuerzo configurables permiten ajustar el presupuesto de razonamiento según la complejidad de cada paso del agente.
- Evaluación científica asistida: el 78,8% en GPQA-Diamond con un 26,3% menos de tokens que el modelo base lo hace útil para responder preguntas de nivel doctorado en dominios STEM.
- Despliegue local en estaciones de trabajo: la cuantización UD-IQ3_S (29,81 GB totales, con 16 GB de GPU más offload del PLE) permite ejecutar el modelo en hardware de consumo alto o en servidores con una sola GPU de 24 GB.
- Investigación en razonamiento eficiente: el LoRA y los scripts de fusión permiten reproducir el ajuste y aplicarlo a otras cuantizaciones del modelo base para estudiar la compresión de tokens de pensamiento.

## Benchmarks y rendimiento

Resultados medidos sobre la cuantización UD-IQ3_S con llama-server y graders deterministas, sin solapamiento con prompts de entrenamiento.

| Benchmark | Stock UD-IQ3_S | Swiftfly v1.0 | Swiftfly 2.0 | vs. Stock |
|---|---:|---:|---:|---|
| GPQA-Diamond (198) | 73,2% (2.636 t) | 78,8% (1.452 t) | 78,8% (1.943 t) | +5,6 pts, −26,3% tok |
| MATH-500 (100) | 90,0% (415 t) | 92,0% (265 t) | 90,0% (332 t) | 0,0 pts, −19,9% tok |
| AIME 2024 (30) | 76,7% (3.129 t) | 80,0% (2.515 t) | 80,0% (3.156 t) | +3,3 pts |
| AIME 2025 (30) | 66,7% (4.130 t) | 56,7% (3.095 t) | 70,0% (3.584 t) | +3,3 pts, −13,2% tok |
| LiveCodeBench v6 (50) | 22,0% (6.070 t) | 34,0% (3.948 t) | 36,0% (5.389 t) | +14,0 pts, −11,2% tok |
| ALL-408 high oficial | 70,8% (2.659 t) | 75,0% (1.666 t) | 75,7% (2.180 t) | +4,9 pts, −18,0% tok |
| off-mode IFEval+Tools (50) | 94,0% (0 t) | 94,0% (0 t) | 96,0% (0 t) | +2,0 pts |

Escalado emparejado por esfuerzo (150 prompts × low/high/xhigh = 450 evaluaciones): Swiftfly 2.0 obtiene 69,8% frente a 65,8% de Stock y 68,0% de v1.0, con un 20,4% menos de tokens. El nivel high (74,0%, 2.497 t) supera al xhigh de Stock (72,7%, 4.966 t) con la mitad de tokens (−49,7%). En modo sin límite de 32k sobre 110 prompts, Swiftfly 2.0 alcanza 64,5% frente a 71,8% de Stock y 59,1% de v1.0, aunque supera a Stock en AIME 2024 sin cap (90,0% frente a 86,7%) y recorta un 22,2% los tokens en LiveCodeBench.

## Requisitos de hardware

- VRAM estimada según cuantización: UD-Q4_K_XL requiere 24 GB o más de VRAM (o offload híbrido); UD-IQ4_XS unos 20,5 GB para el modelo más 11,52 GB del shard PLE; UD-IQ3_S unos 18,3 GB más PLE (referencia de benchmarks con 16 GB de GPU y offload del PLE); UD-IQ2_XS unos 13 GB más PLE.
- El shard PLE de 11,52 GB puede mantenerse en RAM del sistema si la VRAM es limitada.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB) para la cuantización Q4_K_XL; RTX 4080/3090 (16-24 GB) para IQ3_S con offload del PLE.
- Cabe en GPU de consumo: sí, con UD-IQ3_S o UD-IQ2_XS y offload del PLE a RAM.
- Opciones de despliegue: llama.cpp / llama-server (referencia de benchmarks), con soporte de decodificación especulativa mediante el drafter DFlash2; otras opciones (vLLM, TGI, Ollama) no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles de forma directa; la reducción de tokens de pensamiento (hasta −26,3% en GPQA) implica menor tiempo de generación a igualdad de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swiftfly 2.0 (Qwen4-35B-A3B) | 56,4 B totales, ~35 B activos | no disponible | GPQA 78,8%, AIME 2025 70,0%, LCB v6 36,0% | Apache 2.0 | GGUF, LoRA, safetensors |
| Qwen4-35B-A3B (Stock) | 56,4 B totales, ~35 B activos | no disponible | GPQA 73,2%, AIME 2025 66,7%, LCB v6 22,0% | Apache 2.0 | GGUF, safetensors |
| Swiftfly v1.0 (Qwen4-35B-A3B) | 56,4 B totales, ~35 B activos | no disponible | GPQA 78,8%, AIME 2025 56,7%, LCB v6 34,0% | Apache 2.0 | GGUF, LoRA |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- En modo sin límite de 32k, el modelo base Stock sigue siendo superior en precisión global (71,8% frente a 64,5%), por lo que Swiftfly 2.0 no es la mejor opción para razonamiento de muy larga duración sin cap.
- El modelo está ajustado sobre el tronco denso; los expertos MoE y el PLE no se han modificado, por lo que las mejoras se limitan al comportamiento del tronco.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el ajuste se realizó sobre prompts en inglés presumiblemente, sin confirmación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- El despliegue requiere gestionar el shard PLE de 11,52 GB, lo que complica configuraciones con VRAM ajustada.
- El drafter DFlash2 es opcional y su integración depende de herramientas específicas (Strata, formato .pack).
- No hay resultados de benchmarks publicados por terceros; todas las cifras provienen del autor del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Safasfly/Swiftfly-2.0-Qwen4-35B-A3B
- Swiftfly v1.0: https://huggingface.co/Safasfly/Swiftfly-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Documentación de entrenamiento: docs/TRAINING.md (en el repositorio)
- Documentación de evaluación: docs/EVALUATION.md (en el repositorio)
