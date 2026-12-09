# sartajbhuvaji/bonsai-distilled-depth0-experts64-500-warmup75-lr1e4-fixedloss-best

## Resumen

Bonsai depth0/experts64 es un modelo de lenguaje derivado de Qwen3-30B-A3B-Base mediante un proceso de poda estructurada y destilación de conocimiento (receta Minitron) aplicado específicamente a la dimensión de expertos de una arquitectura Mixture-of-Experts. Lo desarrolla el autor independiente sartajbhuvaji como parte del proyecto bonsai, orientado a completado de código en TypeScript. El resultado conserva las 48 capas del modelo original pero reduce los expertos enrutados de 128 a 64 por capa, pasando de unos 30,5B a 16,03B parámetros totales (52,6 % del original).

La motivación es práctica: reducir el coste de servicio de un MoE grande manteniendo una fracción alta de su precisión en una tarea concreta. Según la model card, el modelo retiene el 80,7 % del pass@1 del profesor en HumanEval-TS y, de forma notable, supera el throughput del modelo sin podar medido en vLLM y SGLang sobre una B300, lo que lo convierte en un candidato razonable para despliegues de autocompletado con restricciones de tamaño y latencia.

Se publica bajo licencia Apache 2.0, en formato safetensors y compatible con la librería transformers y con endpoints. Es un checkpoint de investigación con muy poca tracción (34 descargas, 0 likes) y una model card breve, por lo que muchos datos de entrenamiento y evaluación no están documentados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_moe), podado y destilado |
| Parámetros totales | 16.030.316.544 (~16,03B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Base, un transformer MoE con 48 capas y 128 expertos enrutados por capa. La poda aplicada es de tipo estructurado y afecta únicamente al eje de expertos: se eliminan 64 de los 128 expertos enrutados en cada capa y se conservan las 48 capas completas (profundidad 0 de 48 eliminada). Esto reduce el cómputo y la memoria del modelo a aproximadamente el 52,6 % del baseline. La model card señala explícitamente que este eje de poda (expertos en un MoE) no está cubierto por los trabajos Minitron originales, que se centran en profundidad y anchura de transformers densos.

El entrenamiento de recuperación consiste en una destilación de conocimiento contra el profesor sin corregir, con un schedule corto de 500 pasos, 75 pasos de warmup y un learning rate máximo de 1e-4, usando una pérdida fija (fixed-loss). El checkpoint publicado es el de mejor validación, correspondiente al paso 39. No se documentan el volumen de tokens de destilación, la composición del dataset ni si hubo fases de RLHF o DPO; el foco declarado del proyecto es el completado de código en TypeScript.

## Capacidades

- Generación de texto y completado de código, con especialización declarada en TypeScript.
- Razonamiento y generación de código en el marco de la familia Qwen3, aunque no se documentan evaluaciones fuera de TypeScript.
- Conversación multi-turno (tag `conversational` en Hugging Face).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite desplegarlo tras una API compatible con el formato de Hugging Face.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Autocompletado de código en TypeScript en el IDE: el modelo está destilado específicamente para esta tarea y ofrece un pass@1 de 0,579 en HumanEval-TS, suficiente para sugerencias de línea y bloque en editores con latencia baja.
- Servicio de generación de código a escala con vLLM o SGLang: al ser un MoE podado, ofrece mayor throughput que el baseline sin podar (2985,7 tok/s en vLLM frente a 2545,6) sobre una B300, lo que reduce el coste por token en un servicio de completado.
- Generación de tests unitarios en TypeScript: se puede usar para producir casos de prueba a partir de firmas de funciones o descripciones, aprovechando su entrenamiento orientado a código.
- Migración y refactorización de código: dado su origen en Qwen3 y su ajuste a TypeScript, puede emplearse en pipelines que transforman fragmentos de código entre versiones o APIs, siempre con validación posterior.
- Asistente conversacional para desarrolladores: el tag `conversational` permite integrarlo en un chat técnico que resuelva dudas de código y explique fragmentos, con la ventaja de un modelo de 16B que cabe en infraestructura modesta comparado con el baseline de 30B.
- Prototipado e investigación sobre poda de MoE: al ser un checkpoint de un barrido experimental, sirve como referencia reproducible para estudiar la retención de precisión al podar expertos en modelos Qwen3.
- Despliegue en entornos con restricciones de memoria: con 16B parámetros totales, es viable en GPUs de una sola tarjeta de gama alta con cuantización, algo que el baseline de 30B dificulta más.

## Benchmarks y rendimiento

Resultados publicados en la model card para HumanEval-TS (suite completa de 159 problemas, temperatura 0,2, top-p 0,95):

| Modelo | pass@1 |
|---|---|
| Qwen3-30B-A3B-Base (sin podar) | 0,717 (114/159) |
| Bonsai depth0/experts64 | 0,579 (92/159) |

Throughput de servicio medido con vLLM y SGLang (159 prompts de HumanEval-TS, 512 tokens de salida fijos por petición, concurrencia 16, 1x B300):

| Modelo | vLLM (tok/s) | SGLang (tok/s) |
|---|---|---|
| Qwen3-30B-A3B-Base (sin podar) | 2545,6 | 2690,0 |
| Bonsai depth0/experts64 | 2985,7 | 3253,6 |

No se han publicado resultados de otros benchmarks (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 32 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPU de 48 GB o más (A100 80GB, H100, B300).
- Con cuantización de 8 bits: unos 16 GB de pesos, viable en RTX 4090 (24 GB) con margen limitado para contexto largo.
- Con cuantización de 4 bits: unos 8-9 GB de pesos, cabe en GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080) si se generan pesos GGUF, aunque el autor no publica variantes cuantizadas.
- Despliegue recomendado: vLLM y SGLang, ambos medidos por el autor con resultados de throughput superiores al baseline; también es compatible con transformers.
- Throughput medido: 2985,7 tok/s en vLLM y 3253,6 tok/s en SGLang sobre una B300 con concurrencia 16 y 512 tokens de salida por petición.
- Latencia por petición: no disponible de forma desagregada en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval-TS pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai depth0/experts64 | 16,03B | no disponible | 0,579 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Base | ~30,5B | no disponible | 0,717 | Apache 2.0 | Hugging Face |
| Qwen3-Coder-30B-A3B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación más directa es con su propio profesor, Qwen3-30B-A3B-Base, del que retiene el 80,7 % de la precisión con el 52,6 % de los parámetros. Frente a alternativas de tamaño similar no se dispone de datos de benchmarks en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con otros modelos de 16B.

## Limitaciones y advertencias

- Pérdida de precisión respecto al profesor: 0,579 frente a 0,717 en HumanEval-TS, una caída de aproximadamente 14 puntos porcentuales en pass@1.
- Especialización estrecha: el entrenamiento se orienta a TypeScript y el autor no documenta rendimiento en otros lenguajes de programación ni en tareas generales de texto.
- Modelo de investigación con escasa validación externa: 34 descargas y 0 likes en Hugging Face, y una model card breve que omite datos clave de entrenamiento.
- Riesgo de alucinación en código: como cualquier modelo generativo, puede producir APIs inexistentes o código que compila pero es semánticamente incorrecto; requiere tests automáticos en producción.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: no documentados; no se puede asumir un rendimiento multilingüe equiparable al de Qwen3.
- Contexto: la longitud de contexto no está indicada, por lo que no se debe asumir la ventana nativa de Qwen3 sin verificarla.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio de código del proyecto figura como privado.
- Compatibilidad de cuantización: no se publican pesos GGUF ni cuantizados, por lo que el despliegue en consumer GPU requiere convertirlos por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sartajbhuvaji/bonsai-distilled-depth0-experts64-500-warmup75-lr1e4-fixedloss-best
- Colección bonsai: https://huggingface.co/collections/sartajbhuvaji/bonsai-6adaa6c9472b58d28f07d796
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Repositorio del proyecto (privado): github.com/SartajBhuvaji/bonsai
- Referencia Minitron (Muralidharan et al. 2024): no disponible en la información proporcionada
- Referencia Sreenivas et al. 2024: no disponible en la información proporcionada
