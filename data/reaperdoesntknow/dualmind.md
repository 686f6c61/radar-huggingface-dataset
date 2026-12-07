# reaperdoesntknow/DualMind

## Resumen

DualMind es un modelo de lenguaje de 1,7B parámetros efectivos (2,03B totales en pesos) desarrollado por Convergent Intelligence LLC a partir de una cadena de destilación sobre Qwen3-1.7B. Su propuesta central es el "razonamiento de doble modalidad mental": un único conjunto de pesos que genera tres fases encadenadas mediante tokens de rol, `<explore>` (razonamiento libre), `<examine>` (autocrítica adversarial de la propia derivación) y `<response>` (síntesis final limpia). La idea es reproducir dentro de un solo modelo la dinámica de los "arrays de colisión multi-modelo" del autor, donde arquitecturas distintas se corrigen mutuamente.

El modelo se ha afinado con SFT (TRL) sobre el dataset KK04/LogicInference_OA, reformateado para que cada solución de cadena de pensamiento se divida en los tres bloques mediante detección de disparadores lingüísticos ("check", "verify", "however", "but wait") y un fallback posicional 70/30. El entrenamiento se realizó en una H100 de Colab en BF16, 512 pasos y learning rate 5e-6. La longitud de contexto declarada es de 40.960 tokens, con arquitectura Qwen3ForCausalLM (28 capas, hidden size 2048, GQA con 16 cabezas Q y 8 KV).

Es relevante ahora porque ejemplifica una tendencia de 2026: modelos pequeños de borde que incorporan estructuras de auto-verificación explícitas en lugar de depender de prompting externo, con licencia Apache 2.0 y pesos safetensors compatibles con transformers y TGI. No obstante, se trata de un experimento de investigación con validación empírica limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parámetros totales | 2.031.739.904 (~2,03B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16; compatible con GGUF/AWQ vía herramientas externas, no confirmado por el autor) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el prompt de ejemplo está en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos técnicos declarados: hidden size 2048, 28 capas, 16 cabezas de atención Q y 8 KV (GQA), precisión de entrenamiento BF16, tamaño del repositorio 4,1 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia Qwen3, con atención de consultas agrupadas (GQA) y 28 capas. La innovación no está en el bloque de atención sino en el esquema de condicionamiento por rol: los tokens `<explore>`, `<examine>` y `<response>` actúan como marcadores que modulan el modo de generación sobre los mismos pesos. El modelo completa el bucle de forma autónoma una vez se le induce el bloque `<explore>`, produciendo después `<examine>` y `<response>`.

El entrenamiento parte de reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored (a su vez derivado de Qwen3-1.7B mediante SFT sin censura y refinamiento DISC). Se aplicó SFT con TRL sobre el dataset KK04/LogicInference_OA, transformando cada solución CoT en el formato de tres bloques: las frases de derivación van a `<explore>`, las de verificación a `<examine>` y la respuesta final a `<response>`. La segmentación se hizo a nivel de frase con detección de disparadores y un fallback posicional 70/30. Se ejecutaron 512 pasos con lr 5e-6 en una H100 en BF16. El autor indica que una siguiente iteración se entrena sobre Crownelius/Opus-4.6-Reasoning-3300x (2.160 muestras con columnas `thinking`/`solution` pre-separadas), lo que elimina la heurística de segmentación. La model card incluye además una fundamentación teórica en "Discrepancy Calculus" (DISC) que no aporta métricas empíricas verificables.

## Capacidades

- Generación de texto y razonamiento estructurado en tres fases encadenadas (`<explore>` → `<examine>` → `<response>`).
- Razonamiento lógico y matemático básico, orientado por el dataset de inferencia lógica usado en el entrenamiento.
- Autocrítica y auto-verificación: el bloque `<examine>` está entrenado para detectar errores y huecos en la derivación previa.
- Cadena de pensamiento explícita con separación entre razonamiento interno y respuesta final limpia.
- Generación conversacional (tag `conversational` en los metadatos).
- Compatibilidad con text-generation-inference y endpoints compatibles (tags de Hugging Face).
- No se declaran capacidades de tool calling, function calling, uso de agentes multi-paso, visión, audio ni modo thinking separado más allá del bucle de tres fases.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas y los ejemplos están en inglés.

## Casos de uso

- Razonamiento matemático verificado en pipelines educativos: el modelo puede generar una derivación en `<explore>`, revisarla en `<examine>` y emitir una solución limpia en `<response>`, lo que facilita la revisión automática de ejercicios paso a paso con trazabilidad del error.
- Generación de explicaciones con auto-corrección para documentación técnica: útil cuando se necesita que el modelo detecte y corrija sus propias inconsistencias antes de publicar la respuesta final, aprovechando el bloque `<examine>`.
- Prototipado de asistentes de resolución de problemas lógicos en entornos de borde: con ~2B parámetros y pesos safetensors, puede desplegarse en GPUs de consumo y usarse para tareas de inferencia lógica acotadas.
- Investigación en técnicas de auto-verificación: sirve como banco de pruebas para estudiar si el condicionamiento por rol mejora la precisión frente a CoT estándar en modelos pequeños.
- Filtrado y anotación de datos de razonamiento: el formato de tres bloques permite extraer por separado derivaciones, críticas y respuestas finales para construir datasets de entrenamiento o evaluación.
- Evaluación comparativa de estrategias de decodificación: al exponer explícitamente las fases internas, permite medir la calidad de cada etapa (exploración, examen, síntesis) de forma independiente en experimentos controlados.
- Despliegue ligero en entornos con recursos limitados: con 4,1 GB de pesos en BF16 y contexto de 40.960 tokens, es viable en una RTX 4090 o incluso en GPUs de 16 GB con cuantización, para tareas de razonamiento de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,1 GB en BF16 (pesos completos); ~2,2 GB en cuantización de 8 bits; ~1,2 GB en 4 bits (estimaciones según el recuento de parámetros, no verificadas por el autor).
- GPU recomendadas: H100 o A100 para entrenamiento o inferencia en BF16 a máxima velocidad; RTX 4090, RTX 3090 o L40S para inferencia en BF16 sin problemas de memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en BF16 (RTX 3060 Ti, RTX 4060, RTX 4070 y superiores); con cuantización de 4 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag declarado), endpoints compatibles de Hugging Face; llama.cpp, Ollama y vLLM requerirían conversión a GGUF o configuración específica, no confirmada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind | ~2,03B | 40.960 | SFT con bucle explore/examine/response sobre Qwen3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | ~1,7B | 32.768 (típico en la familia) | Modelo base generalista con modo thinking | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | 32.768 (típico) | Destilación de razonamiento de R1 sobre Qwen2.5 | MIT | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 | Instruct generalista de borde | Apache 2.0 | Hugging Face |

Nota: los datos de contexto de los modelos comparados son los habitualmente publicados para esas familias; no se dispone de cifras de rendimiento comparativo verificadas para DualMind, por lo que no se incluyen resultados de benchmarks.

## Limitaciones y advertencias

- Modelo de investigación con validación empírica escasa: no hay benchmarks publicados ni evaluación independiente de la eficacia del bucle de tres fases.
- Riesgo de alucinación: como todo modelo de 1,7B, puede generar derivaciones plausibles pero incorrectas; el bloque `<examine>` no garantiza la detección de errores reales.
- El formato de tres bloques depende de que el prompt induzca correctamente `<explore>`; fuera de ese esquema el modelo puede degradarse.
- Idiomas no declarados: no hay garantía de calidad fuera del inglés, idioma de los ejemplos y probablemente dominante en el entrenamiento.
- Hereda las características del modelo base "uncensored" (DiStil-Qwen3-1.7B-uncensored), lo que implica menor alineación de seguridad y mayor probabilidad de contenido no filtrado; revisar antes de uso en producción.
- La segmentación heurística del dataset de entrenamiento (detección de disparadores con fallback 70/30) puede introducir ruido en las etiquetas de las fases.
- La fundamentación teórica en "Discrepancy Calculus" no constituye evidencia de mejora medible; tratarla como marco conceptual del autor, no como validación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base "uncensored" y la falta de evaluación de sesgos exigen auditoría propia antes de desplegarlo.
- Contexto de 40.960 tokens declarado, pero sin datos sobre degradación de calidad en ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo intermedio de la cadena: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/KK04/LogicInference_OA
- Dataset de la siguiente iteración: https://huggingface.co/datasets/Crownelius/Opus-4.6-Reasoning-3300x
- Perfil del autor (experimentos de colisión multi-arquitectura): https://huggingface.co/reaperdoesntknow
