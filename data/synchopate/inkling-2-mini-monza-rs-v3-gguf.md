# Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF

## Resumen

Inkling-2-Mini Monza-RS v3 es una cuantización GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Synchopate. El modelo base es un transformer con arquitectura MoE y mecanismo de bucle recurrente (looped transformer) que ejecuta 48 capas lógicas en 3 pasadas recurrentes, con 26.070.385.152 parámetros físicos. La versión Monza-RS v3 comprime el checkpoint original de 48,64 GiB (BF16) a 14,34 GiB (15,40 GB) mediante cuantización estándar GGUF y una intervención conductual ligera con protección anti-olvido.

El objetivo declarado del autor es resolver un problema operativo concreto: bajo presupuestos de generación realistas (4.096 tokens), el modelo base entra en bucles de razonamiento interno excesivos (media de 1.111 tokens de pensamiento en tareas complejas) y trunca la respuesta final en un 18,5% de los casos en su suite Enterprise. Monza-RS v3 reduce la longitud media de pensamiento un 57,5% (de 1.111 a 472 tokens) y disminuye los truncamientos entre un 41% y un 84% según el benchmark.

La relevancia práctica es que el artefacto es un GGUF estándar (sin formatos de tensor propietarios) ejecutable en llama.cpp stock sobre CPU, CUDA, Metal y Vulkan, lo que permite inferencia sin GPU con 14,34 GiB de memoria. El modelo está publicado bajo licencia Apache 2.0 y soporta inglés e italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE (48 capas lógicas en 3 pasadas recurrentes) |
| Parametros totales | 26.070.385.152 (26,07B físicos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, Q8_0, IQ4_NL, MXFP4 (tensores estándar GGUF) |
| Idiomas soportados | en, it |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (artefacto principal: Inkling-2-Mini-Monza-RS-v3-Ultimate.gguf, 15.398.405.888 bytes / 14,34 GiB) |

## Arquitectura y entrenamiento

El modelo base es un looped transformer con capas MoE que ejecuta 48 capas lógicas mediante 3 pasadas recurrentes sobre el mismo bloque de pesos. Esta arquitectura reduce el número de parámetros físicos respecto a un transformer convencional de profundidad equivalente, a costa de un mayor coste computacional por token debido a las pasadas recurrentes.

El proceso de creación de Monza-RS v3 no incluye reentrenamiento completo. El autor probó primero cinco intervenciones de pesos sin entrenamiento (weight surgery) contra placebos de norma emparejada; las cinco fallaron el control de placebo y se descartaron. A continuación aplicó una "cirugía conductual protegida" mediante un piloto ligero en GPU con protección anti-olvido, y comprimió el modelo en una sola pasada a GGUF estándar. El autor reporta que la protección anti-olvido reduce la deriva KLD de la cirugía un 53,4% respecto a la versión sin protección (0,03818 a 0,01160 de componente quirúrgico). El KLD total frente al BF16 es 0,02490 (0,01330 por cuantización + 0,01160 por cirugía).

El autor declara explícitamente que no hay "inflación de inteligencia": en completaciones sin límite de tokens, Monza-RS v3 iguala al BF16 original (96,27% = 96,27% en Enterprise, 96,64% = 96,64% en HumanEval+). Las ganancias operativas provienen de eliminar truncamientos por bucles de pensamiento bajo presupuestos de tokens prácticos.

## Capacidades

- Generación de texto conversacional en inglés e italiano.
- Razonamiento con modo de pensamiento interno (etiquetas think), con longitud de pensamiento reducida respecto al modelo base.
- Generación de código, evaluada con HumanEval+ en sandbox (90,24% con límite de 4.096 tokens).
- Seguimiento de instrucciones, evaluado con IFEval Strict (79,67%).
- Tool calling / function calling, evaluado con BFCL-v3 (83,39% con límite de 2.048 tokens).
- Razonamiento multi-paso y uso en agentes, implícito en el soporte de tool calling y el modo de pensamiento.
- Capacidades multilingües limitadas a inglés e italiano según los metadatos del modelo.
- Inferencia en CPU sin GPU mediante llama.cpp estándar.
- Compatible con endpoints de inferencia (tag endpoints_compatible).

## Casos de uso

- Atención al cliente automatizada en inglés o italiano: el modelo gestiona conversaciones multi-turno con modo de pensamiento, y la reducción de bucles internos evita truncamientos en respuestas largas bajo límites de tokens ajustados.
- Generación de código en producción: el soporte de tool calling (83,39% en BFCL-v3) permite integrarlo en pipelines que invocan funciones externas, y el formato GGUF estándar facilita el despliegue en llama.cpp.
- Despliegue en servidores sin GPU: el artefacto de 14,34 GiB se ejecuta en CPU con llama.cpp stock (b12604+), lo que permite servir el modelo en infraestructura sin aceleradores.
- Evaluación de agentes con presupuesto de tokens acotado: la reducción del 57,5% en tokens de pensamiento y del 63% en truncamientos de BFCL-v3 a 2.048 tokens lo hace adecuado para entornos donde el coste por token es crítico.
- Procesamiento de instrucciones estructuradas: el 79,67% en IFEval Strict lo sitúa como opción para tareas de seguimiento de formatos y restricciones en inglés.
- Inferencia en equipos de desarrollo con GPU de consumo: el tamaño de 14,34 GiB permite cargar el modelo en GPUs con 16 GB o más de VRAM mediante llama.cpp con backend CUDA, Metal o Vulkan.
- Aplicaciones en italiano: es uno de los pocos modelos MoE cuantizados con soporte declarado de italiano, útil para tareas conversacionales en ese idioma.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, con puntuación determinista (sin LLM-as-a-Judge), T = 0,0, seed = 42, max_tokens = 4.096 para IFEval y HumanEval+, y 2.048 para BFCL-v3.

| Benchmark | BF16 original (48,64 GiB) | Solo cuantización (14,34 GiB) | Monza-RS v3 (14,34 GiB) | Veredicto vs. BF16 |
|---|---|---|---|---|
| Tamano del checkpoint | 48,64 GiB | 14,34 GiB | 14,34 GiB | -70,5% (3,39x menor) |
| KLD (102k tokens vs. BF16) | 0,00000 | 0,01330 | 0,02490 | 0,01330 cuant + 0,01160 cirugía |
| IFEval Strict (n = 541) | 74,86% (93 trunc) | 76,34% | 79,67% (55 trunc) | +4,81 pp (p = 0,0049; p_HB = 0,0243) |
| BFCL-v3 Clean (n = 1.240, 2K) | 81,69% (27 trunc) | 83,71% | 83,39% (10 trunc) | +1,69 pp (p = 0,059, paridad) |
| HumanEval+ (n = 164, sandbox) | 87,80% (15 trunc) | 87,19% (15 trunc) | 90,24% (5 trunc) | +2,44 pp (p = 0,289, paridad) |
| IT-1500 General MCQA (n = 1.500) | 77,73% | 77,27% | 77,60% | -0,13 pp (p = 0,906, paridad exacta) |
| Chinese Control (n = 200) | 68,50% | 68,50% | 69,00% | +0,50 pp (p = 1,0, sin olvido) |

El autor advierte que las ganancias en IFEval (p_HB = 0,0243 dentro de la suite de 6 pruebas conductuales) y la evaluación opcional LoopCD (p = 0,0271 nominal) podrían no sobrevivir a una corrección de Bonferroni estricta si se agrupan todas las suites. En completaciones sin límite de tokens, Monza-RS v3 iguala al BF16: 96,27% en Enterprise, 96,64% en HumanEval+, -0,92 pp no significativo en IFEval, -0,13 pp en IT-1500 y +0,50 pp en el control en chino.

Existe una evaluación de runtime separada de los pesos: LoopCD (Loop Contrastive Decoding), un flag opcional de inferencia en llama-modchip v3.2.2 que contrasta logits entre pasadas recurrentes tempranas y finales, con +3,37 pp micro sobre n = 563 en opción múltiple ciega.

## Requisitos de hardware

- VRAM estimada: 14,34 GiB para el artefacto GGUF completo (15,40 GB), más overhead de contexto y KV cache. El modelo puede ejecutarse íntegramente en CPU sin GPU.
- GPU recomendadas: no disponibles en la información proporcionada. El autor indica compatibilidad con backends CUDA, Metal y Vulkan de llama.cpp.
- GPU de consumo: el tamaño de 14,34 GiB permite cargarlo en GPUs con 16 GB o más de VRAM (por ejemplo, RTX 4080/4090 de 16/24 GB) usando llama.cpp. No hay datos específicos de rendimiento por GPU en la información disponible.
- Opciones de despliegue: llama.cpp stock (b12604+ / 46eb1742d+), compilado desde fuente o desde release estándar. Acelerador CPU opcional llama-modchip v4.1.1 (Apache 2.0). Compatible con endpoints de inferencia.
- Latencia y throughput: el autor reporta una mejora de 2,4x en prefill en CPU con el acelerador llama-modchip, pero no se proporcionan cifras absolutas de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Monza-RS v3 (GGUF) | 26,07B físicos (MoE, looped) | no disponible | IFEval 79,67%, HumanEval+ 90,24%, BFCL-v3 83,39% | Apache 2.0 | GGUF 14,34 GiB |
| Inkling-2-Mini BF16 (original) | 26,07B físicos (MoE, looped) | no disponible | IFEval 74,86%, HumanEval+ 87,80%, BFCL-v3 81,69% | Apache 2.0 | BF16 48,64 GiB |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar Monza-RS v3 con su modelo base BF16. No se dispone de datos de otros modelos comparables de la misma categoría (MoE cuantizado con soporte de CPU) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible. El modo de pensamiento puede consumir presupuesto de tokens si no se controla; el autor reduce este riesgo pero no lo elimina.
- Limitaciones de idioma: solo inglés e italiano declarados. El control en chino muestra 69,00% (frente a 68,50% del BF16), pero el chino no está listado como idioma soportado oficialmente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. El modelo base también es Apache 2.0.
- Caveats para producción: las ganancias estadísticas en IFEval y LoopCD podrían no sobrevivir a correcciones de comparaciones múltiples estrictas (Bonferroni). El autor recomienda tratar las mejoras como eliminación de truncamientos, no como aumento de capacidad. La cirugía conductual introduce un KLD de 0,01160 adicional frente a la cuantización pura (0,01330), aunque la protección anti-olvido lo reduce un 53,4% respecto a la versión sin protección.
- El modelo está etiquetado como conversacional y compatible con endpoints, pero no se especifica la longitud de contexto soportada, lo que limita su planificación en producción.
- El autor declara que cinco intervenciones de pesos sin entrenamiento fallaron el control de placebo y se descartaron; el método final combina piloto en GPU con protección anti-olvido, sin reentrenamiento completo. No hay validación independiente de estos resultados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Acelerador CPU llama-modchip: https://github.com/synchopate/llama-modchip
- Hub de investigación y benchmarks del autor: https://synchopate.github.io/
