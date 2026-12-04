# Xylolabs/phi-4-MLX-4bit

## Resumen

phi-4-MLX-4bit es una cuantización de 4 bits del modelo microsoft/phi-4 (commit `2db69c1c`), publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería MLX. El modelo base phi-4 es un transformer decoder-only de aproximadamente 14.700 millones de parámetros desarrollado por Microsoft Research, orientado a razonamiento, matemáticas y generación de código con una ventana de contexto de 16K tokens. Esta versión reduce el peso del repositorio a 8,6 GB frente a los 15,58 GB de la variante de 8 bits del mismo autor, lo que permite ejecutarlo en equipos con memoria unificada desde 16 GB.

La relevancia de esta ficha reside en que el autor documenta métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa retenida), algo poco habitual en cuantizaciones comunitarias. Con un KL medio de 0,022090 en WikiText-2 y un acuerdo top-1 del 92,37%, la pérdida de calidad es medible y acotada, lo que permite decidir con datos si la compresión de 4 bits es aceptable para un caso de uso concreto.

El modelo se distribuye con licencia MIT, lo que facilita su uso comercial, y se integra en el ecosistema MLX mediante `mlx_lm.generate`. No obstante, la model card no incluye información sobre idiomas soportados, datos de entrenamiento del modelo base ni resultados de benchmarks de tareas (MMLU, GSM8K, HumanEval), que se indican como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia phi-3 en MLX, base microsoft/phi-4) |
| Parametros totales | 14.659.507.200 (14,66 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens en equipos con 24 GB o más de memoria unificada; 8K en equipos de 16 GB (según la model card) |
| Tipos de cuantizacion | 4 bits con calibración Hessian OBS y esquema mixto 4/6/8 bits, affine con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base microsoft/phi-4 es un transformer decoder-only de 14,66 mil millones de parámetros. La model card de esta cuantización no detalla la composición del dataset de entrenamiento del modelo original, el número de tokens utilizados, ni si hubo fases de RLHF o DPO; esa información corresponde a la documentación de Microsoft y no se reproduce aquí. La arquitectura interna se mantiene intacta respecto al modelo base: la intervención de Xylolabs se limita al proceso de cuantización.

La innovación técnica de esta publicación es el método de cuantización: se aplica calibración Hessian OBS (Optimal Brain Surgeon) con asignación mixta de precisión (4, 6 y 8 bits según la sensibilidad de cada capa), manteniendo normas, escalas y sesgos en BF16. El autor reporta la fidelidad frente a la referencia BF16 medida como divergencia KL media y acuerdo top-1, lo que permite comparar directamente con la variante de 8 bits publicada en paralelo. No se mencionan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional y de formato largo, heredada del modelo base phi-4.
- Razonamiento matemático y resolución de problemas de varios pasos, capacidad central del modelo original.
- Generación y explicación de código, según el perfil del modelo base.
- Soporte de conversaciones multi-turno con ventana de contexto amplia (hasta 32K tokens en hardware adecuado).
- Capacidades multilingües: no documentadas en esta model card; deben verificarse contra la documentación de microsoft/phi-4.
- Tool calling y function calling: no documentado en esta model card.
- Modo thinking explícito, visión o audio: no documentado en esta model card.

## Casos de uso

- Asistente local de razonamiento en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook con 24 GB o más de memoria unificada para resolver problemas matemáticos y de lógica sin conexión a la nube, aprovechando que toda la inferencia ocurre en el dispositivo.
- Prototipado de aplicaciones MLX: usar esta cuantización como modelo de referencia para validar pipelines de generación en Apple Silicon antes de escalar a la variante de 8 bits, comparando la fidelidad documentada (KL 0,022 frente a 0,000678).
- Generación de código en entornos de desarrollo locales: integrar el modelo en editores o scripts de CLI mediante MLX para autocompletado y explicación de fragmentos, con la ventaja de que los datos no salen del equipo.
- Análisis de documentos largos: con 32K tokens de contexto en equipos de 24 GB o más, resumir o extraer información de informes y contratos en una sola pasada, sin trocear el texto.
- Evaluación comparativa de cuantizaciones: emplear las métricas de KL y acuerdo top-1 publicadas por el autor para decidir entre la variante de 4 bits (8,57 GB) y la de 8 bits (15,58 GB) según la tolerancia a la pérdida de calidad en cada tarea.
- Educación e investigación en eficiencia de modelos: usar el par 4-bit/8-bit como caso de estudio reproducible de cuantización con calibración OBS en hardware de consumo, comparando la degradación medida en WikiText-2 y prosa retenida.
- Despliegue en equipos con 16 GB: ejecutar la variante de 4 bits con contexto de 8K en MacBook Air o Mac mini, un escenario inviable para el modelo en BF16 o en 8 bits.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas.

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 15,58 GB | 8,57 GB |
| WikiText-2 KL | 0,000678 | 0,022090 |
| WikiText-2 top-1 | 97,91% | 92,37% |
| Held-out KL | 0,000487 | 0,011095 |
| Held-out top-1 | 98,37% | 95,12% |

No se han publicado resultados de benchmarks de tareas (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 16 GB para la variante de 4 bits con contexto de 8K (MacBook Air, Mac mini).
- 24 GB o más: contexto de 32K en MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra (hasta 256 GB).
- Tamaño en disco: 8,6 GB de repositorio; 8,57 GB de pesos según la tabla del autor.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX para Apple Silicon; para CUDA sería necesario otro formato de pesos.
- Despliegue: `mlx_lm.generate --model Xylolabs/phi-4-MLX-4bit --prompt "Hello"`; ecosistema MLX (no vLLM, llama.cpp, Ollama ni TGI de forma nativa).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/phi-4-MLX-4bit | 14,66 mil M | 32K (24 GB+) / 8K (16 GB) | 4 bits mixto OBS | MIT | Hugging Face, MLX |
| Xylolabs/phi-4-MLX-8bit | 14,66 mil M | No disponible | 8 bits affine g=64 | MIT | Hugging Face, MLX |
| microsoft/phi-4 (BF16) | 14,66 mil M | 16K (modelo base) | BF16 | MIT | Hugging Face |

La comparación con alternativas de otros formatos (GGUF, AWQ, GPTQ) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de fidelidad medible: el acuerdo top-1 cae al 92,37% en WikiText-2 y al 95,12% en prosa retenida frente a la referencia BF16; en tareas sensibles a tokens exactos (código, matemáticas) conviene validar antes de producción.
- Idiomas soportados no documentados en esta model card; el comportamiento fuera del inglés debe comprobarse contra la documentación de microsoft/phi-4.
- Riesgo de alucinación inherente al modelo base; la cuantización puede amplificarlo en contextos largos o dominios especializados.
- Sesgos conocidos del modelo base no documentados en esta ficha; deben consultarse en la model card de microsoft/phi-4.
- Restricción de plataforma: los pesos en formato MLX no son directamente utilizables en CUDA ni en CPU convencional; requieren Apple Silicon y la librería MLX.
- Contexto reducido a 8K en equipos de 16 GB de memoria unificada, lo que limita casos de uso con documentos largos en ese hardware.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Variante de 8 bits del mismo autor: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
