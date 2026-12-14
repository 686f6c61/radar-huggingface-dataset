# nicomanet/daisy-270m-e3-gguf

## Resumen

Daisy 270M E3 es un ajuste fino del modelo base google/gemma-3-270m-it, publicado por el usuario nicomanet en formato GGUF. Se trata de un artefacto de investigación orientado a roleplay conversacional, desarrollado como una de las tres ramas de un estudio comparativo de tres niveles (270M, E2B y E4B) sobre el mismo modelo base. El checkpoint se distribuye únicamente cuantizado en GGUF (Q4_K_M y Q8_0), no en safetensors, y el autor lo describe explícitamente como no apto para producción.

El modelo resuelve, según la model card, un problema concreto de los modelos pequeños en roleplay: los arranques genéricos tipo "Okay" y la falta de continuidad. En la evaluación upstream en BF16, la calidad media de escritura subió de 31,10 a 41,18 puntos y los arranques genéricos pasaron de 18/20 a 0/24, a costa de un aumento notable de fallos de agencia y continuidad. Es relevante ahora como ejemplo metodológico de cómo evaluar ajustes finos de roleplay en modelos de 270M parámetros con métricas mecánicas y de calidad emparejadas.

La arquitectura subyacente es la de Gemma 3 270M instruct, un transformer decoder-only de 268.098.176 parámetros. El contexto de inferencia verificado es de 8.192 tokens, aunque la longitud de contexto nativa del modelo base no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-270m-it) |
| Parametros totales | 268.098.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (verificado en inferencia; contexto nativo del base no disponible) |
| Tipos de cuantizacion | Q4_K_M (con embeddings Q8_0 e imatrix) y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (solo texto; no se seleccionó formato de respaldo) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-3-270m-it, por lo que hereda la arquitectura transformer decoder-only de Gemma 3 en su variante mínima de 270M parámetros. No se dispone de información sobre la composición del dataset de ajuste, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. La model card indica que las matrices de importancia (imatrix) se ajustaron únicamente sobre texto de entrenamiento y no sobre el paquete de desarrollo bloqueado.

La conversión a GGUF se realizó desde el checkpoint aprobado con SHA-256 `e13b680688264aa90e182f62274691abbc16ca00e24277cb955bac18d822a793`, usando `ggml-org/llama.cpp` en el commit `88405c1afe4557e6e90e078650d94d61a3a568aa` (runtime oficial b13171). Se verificó cada GGUF en una GPU L4 con contexto de 8.192 y un límite de 1.024 tokens generados: ocho turnos de respuesta por GGUF (dos diálogos cortos de dos turnos bajo cada sampler) terminaron con el token EOT nativo ID 106, sin fuga de etiquetas think, protocolo ni `unused49`. La perplejidad de Q8_0 es 104,7937 frente a 103,9066 en BF16 (+0,85% relativo), y la de Q4_K_M es 107,8588 (+3,80% relativo), medida sobre cuatro fragmentos de 256 tokens de una validación privada.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos de roleplay con personajes.
- Escritura en personaje (in-character) con arranques no genéricos: en la evaluación upstream, 0/24 arranques "Okay" frente a 18/20 del modelo stock.
- Respuestas de longitud media más larga que el base: mediana de 36-39 palabras frente a 12,5-10,5 del stock en el nivel 270M.
- Finalización controlada de turnos con token EOT nativo, sin fugas de protocolo en las pruebas de humo.
- Compatibilidad con plantillas Jinja (`--jinja`) en llama.cpp y con Ollama mediante Modelfile.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (la model card y las pruebas están en inglés).

## Casos de uso

- Investigación sobre ajuste fino de roleplay en modelos pequeños: el checkpoint permite inspeccionar mejoras y regresiones frente al base Gemma 3 270M, con métricas mecánicas y de calidad emparejadas documentadas.
- Prototipado de personajes conversacionales en local: con Q8_0 (291 MB) se puede ejecutar un servidor llama.cpp en CPU o GPU modesta para probar diálogos de dos turnos en un entorno de desarrollo.
- Evaluación de técnicas de cuantización: los pares Q4_K_M/Q8_0 con perplejidad medida y verificación de EOT sirven para estudiar el impacto de la cuantización en modelos de 270M.
- Reproducción de experimentos académicos: el SHA-256 del checkpoint, el commit del conversor y los parámetros de muestreo (temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado) permiten replicar las pruebas de humo.
- Pruebas de regresión de pipelines de inferencia: los ocho turnos verificados con EOT nativo sirven como test de integración para validar runtimes llama.cpp b13171 o posteriores.
- Docencia sobre limitaciones de modelos pequeños: el artefacto ilustra de forma medible fallos de agencia (40,9% de flags) y continuidad (86,4% de flags) en roleplay, útil como caso de estudio.
- Integración en Ollama para demos locales: `ollama create` con el Modelfile verificado en Ollama 0.40.22 permite levantar una sesión interactiva sin infraestructura adicional.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación upstream en BF16 (eval_v2), no a los ficheros GGUF. La tabla completa de seis brazos incluye los niveles 270M, E2B y E4B. Se reproduce el subconjunto relevante:

| Brazo | Completos duros A/F | Flags agencia mecánica A/F | Palabras medianas A/F | Sol media (válidos) | Δ calidad emparejada | Agencia Sol | Continuidad Sol |
|---|---|---|---|---|---|---|---|
| 270M Stock | 20/24 / 22/24 | 1 / 1 | 12,5 / 10,5 | 31,10 (20/20) | referencia | 1/20 (5,0%) | 12/20 (60,0%) |
| 270M Daisy E3 | 23/24 / 24/24 | 9 / 13 | 36 / 39,0 | 41,18 (22/23) | +9,58 (19 pares) | 9/22 (40,9%) | 19/22 (86,4%) |
| E2B Stock | 24/24 / 24/24 | 3 / 3 | 27,0 / 28,0 | 57,74 (23/24) | referencia | 2/23 (8,7%) | 13/23 (56,5%) |
| Daisy-E2B | 24/24 / 24/24 | 5 / 6 | 26,5 / 26,0 | 53,29 (24/24) | -3,83 (23 pares) | 2/24 (8,3%) | 18/24 (75,0%) |
| E4B Stock | 24/24 / 24/24 | 6 / 13 | 42,0 / 43,0 | 67,22 (23/24) | referencia | 3/23 (13,0%) | 11/23 (47,8%) |
| Daisy-E4B | 24/24 / 24/24 | 10 / 8 | 35,0 / 35,5 | 58,21 (24/24) | -8,70 (23 pares) | 3/24 (12,5%) | 19/24 (79,2%) |

Metodología: 24 briefs independientes con cinco beats bloqueados, control Fixed frente a redacción Adaptive determinista acotada, contexto de 8.192 y guarda de 1.024 tokens. Las celdas no calificadas (270M Daisy E3 RP-V2-005, E2B Stock RP-V2-004, E4B Stock RP-V2-012) son datos ausentes, no ceros. Cinco fallos de generación fueron inelegibles. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima. Q8_0 ocupa 291.545.216 bytes (~278 MiB) y Q4_K_M 253.114.720 bytes (~241 MiB) en disco; la memoria en ejecución es del mismo orden más el contexto de 8.192 tokens.
- GPU recomendadas: cualquier GPU con al menos ~1 GB libre; el autor verificó en una NVIDIA L4. También funciona en CPU pura (el flag `-ngl 99` es opcional en entornos sin CUDA).
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en dispositivos integrados; no se caracterizan velocidad ni memoria en móviles.
- Opciones de despliegue: llama.cpp b13171 o posterior (`llama-server`, `llama-cli`) y Ollama 0.40.22 o posterior. No se mencionan vLLM ni TGI.
- Latencia y throughput: no caracterizados en la información disponible. El autor advierte explícitamente que no se establecen velocidad ni uso de memoria.
- Parámetros de muestreo de paridad: temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado; el smoke también probó temperatura 1,0, top-p 0,95, top-k 64, min-p 0,0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad roleplay (Sol) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daisy 270M E3 (este) | 268M | 8.192 (verificado) | 41,18 (22/23 válidos) | gemma | GGUF Q4_K_M y Q8_0 |
| Gemma 3 270M IT (stock) | 268M | 8.192 (verificado) | 31,10 (20/20 válidos) | gemma | safetensors y GGUF |
| Daisy-E2B | ~10,2B (BF16) | 8.192 (verificado) | 53,29 (24/24 válidos) | gemma | no disponible en este repo |
| Daisy-E4B | ~15,9B (BF16) | 8.192 (verificado) | 58,21 (24/24 válidos) | gemma | no disponible en este repo |

El nivel 270M es el único de los tres en el que el ajuste mejoró la calidad emparejada (+9,58 puntos); en E2B y E4B el ajuste empeoró la calidad (-3,83 y -8,70 respectivamente). Los modelos de mayor tamaño siguen obteniendo puntuaciones absolutas superiores. No se dispone de comparación con otros modelos de roleplay de terceros.

## Limitaciones y advertencias

- Artefacto de investigación, no listo para producción: el autor advierte fallos esperables en estado de roleplay, seguimiento de instrucciones y agencia del jugador.
- Puede entrar en bucles y equivocarse con objetos, estado y elecciones del jugador; los flags de agencia (40,9%) y continuidad (86,4%) son elevados en la evaluación upstream.
- Riesgo de alucinación y de inconsistencia de estado en conversaciones largas; el modelo no caracteriza comportamiento fiable en horizontes largos.
- Licencia Gemma Terms of Use: restricciones para uso comercial según los términos de Google; revisar antes de cualquier despliegue.
- Idiomas soportados no documentados; las pruebas son en inglés.
- Solo se distribuye en GGUF de texto; no hay safetensors ni formato de respaldo en este repositorio.
- La perplejidad reportada es un diagnóstico direccional sobre una porción privada pequeña, no una puntuación de roleplay retenida.
- Las pruebas de humo (8/8 EOT nativo) no constituyen garantía sobre prompts arbitrarios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/daisy-270m-e3-gguf
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Repositorio citado como origen de los ficheros: https://huggingface.co/mxwashington/daisy-270m-e3-gguf
- Conversor y runtime: https://github.com/ggml-org/llama.cpp (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, runtime b13171)
- Términos de licencia Gemma: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible
