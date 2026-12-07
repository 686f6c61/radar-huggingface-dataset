# Xylolabs/Arete-27B-MLX-4bit

## Resumen

Arete-27B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo NousResearch/Arete-27B, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo base pertenece a la familia Qwen 3.5 (según la etiqueta `qwen3_5` del repositorio) y cuenta con 26.895.993.856 parámetros totales, empaquetados en un repositorio de 15,5 GB tras la cuantización. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El interés de esta ficha reside en que ofrece el modelo completo en un tamaño manejable para equipos de sobremesa con memoria unificada: desde 24 GB en un Mac mini hasta 256 GB en un Mac Studio Ultra. La cuantización emplea una mezcla de precisión 4/6/8 bits con calibración OBS (Hessian-based), manteniendo normas, escalas y sesgos en BF16, y conserva un 93,39 % de acuerdo top-1 con la referencia BF16 en WikiText-2.

Es relevante para desarrolladores que trabajan en entornos macOS y necesitan desplegar un modelo conversacional de ~27B sin GPU dedicada, con una pérdida de calidad medida y documentada frente al original. La ventana de contexto práctica queda limitada a 32K tokens según la tabla de hardware del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, según etiqueta `qwen3_5`) |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (8K en configuraciones de 24 GB) |
| Tipos de cuantizacion | MLX 4-bit mixta (4/6/8 bits, affine g=64, OBS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un transformer de ~26,9B parámetros, identificado en el repositorio con la etiqueta `qwen3_5`, lo que sugiere que deriva de la familia Qwen 3.5. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original, ya que la model card de esta cuantización no los detalla.

La contribución técnica de esta publicación es la cuantización: Xylolabs aplica una mezcla de precisión 4/6/8 bits con calibración OBS (Optimal Brain Surgeon, basada en la matriz Hessiana) y mantiene normas, escalas y sesgos en BF16. El resultado es un peso de 15,49 GB que conserva un 93,39 % de acuerdo top-1 y una divergencia KL media de 0,019636 frente a la referencia BF16 en WikiText-2. Existe también una variante de 8 bits (28,58 GB) con 98,30 % de acuerdo top-1.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Arete-27B.
- Razonamiento multi-turno con contexto de hasta 32K tokens (8K en configuraciones de memoria reducida).
- Soporte de tool calling y function calling: no confirmado en la información disponible; depende de las capacidades del modelo base, no documentadas aquí.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx_lm.generate` en un MacBook Pro o Mac mini con 24 GB de memoria unificada, gestionando conversaciones multi-turno con hasta 8K tokens de contexto sin conexión a servicios externos.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que necesitan validar prompts y flujos conversacionales en local antes de desplegar en infraestructura GPU, usando la variante de 4 bits por su menor huella de memoria.
- Generación de texto y redacción asistida en entornos de oficina: con 32K de contexto en equipos de 36 GB o más, el modelo puede procesar documentos largos y mantener coherencia en tareas de resumen y reescritura.
- Evaluación comparativa de cuantizaciones: investigadores que quieran medir el impacto de la cuantización 4-bit OBS frente a la 8-bit y a la BF16 usando las métricas KL y top-1 publicadas, con el modelo como caso de estudio reproducible.
- Despliegue en estaciones de trabajo Mac Studio para pipelines internos: con 64-128 GB de memoria unificada se puede servir el modelo con 32K de contexto para tareas batch de generación de texto sin GPU dedicada.
- Educación y experimentación: al ser Apache 2.0 y ejecutable en hardware de consumo Apple, sirve para cursos y talleres sobre cuantización, inferencia local y evaluación de modelos sin coste de infraestructura cloud.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a la referencia BF16 (publicadas por el autor):

| Variante | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (esta ficha) | 15,49 GB | 0,019636 | 93,39 % | 0,034444 | 93,48 % |
| MLX 8-bit | 28,58 GB | 0,001099 | 98,30 % | 0,001382 | 98,72 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,49 GB de pesos en 4 bits; con overhead de inferencia, se recomienda un mínimo de 24 GB de memoria unificada.
- Equipos compatibles según el autor:
  - MacBook Pro / Mac mini con 24 GB: contexto de 8K.
  - MacBook Pro con 36 GB: contexto de 32K.
  - MacBook Pro / Mac mini con 48 GB: contexto de 32K.
  - MacBook Pro / Mac Studio con 64 GB: contexto de 32K.
  - Mac Studio con 128 GB: contexto de 32K.
  - Mac Studio Ultra con 256 GB: contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX está diseñado para Apple Silicon. Para GPU NVIDIA habría que usar el modelo base en otro formato.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), y el ecosistema MLX para Apple Silicon. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-MLX-4bit (esta ficha) | ~26,9B | 32K (8K en 24 GB) | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, 65 descargas |
| Arete-27B-MLX-8bit | ~26,9B | 32K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| NousResearch/Arete-27B (BF16) | ~26,9B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tarea para comparar el rendimiento absoluto con modelos de otros autores de tamaño similar. La comparación se limita a las variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- Pérdida de calidad medible: el 93,39 % de acuerdo top-1 en WikiText-2 implica que aproximadamente 6,6 de cada 100 tokens predichos difieren de la referencia BF16; en tareas sensibles a la precisión (código, matemáticas) el impacto puede ser mayor.
- Sesgos: no documentados en la información disponible; dependen del modelo base Arete-27B.
- Riesgo de alucinación: no cuantificado en la información disponible; es inherente a los modelos generativos de esta escala.
- Limitaciones de contexto: la ventana práctica se reduce a 8K en equipos de 24 GB, y el autor no documenta soporte más allá de 32K.
- Idiomas: no se declaran idiomas soportados; el rendimiento multilingüe es desconocido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir a Xylolabs y NousResearch.
- Compatibilidad: el formato MLX solo funciona en Apple Silicon; no es portable a CUDA ni a CPU x86 sin conversión.
- Madurez: el repositorio tiene 65 descargas y 0 likes, con creación en diciembre de 2026; es un artefacto reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit/blob/main/BENCHMARKS.md
