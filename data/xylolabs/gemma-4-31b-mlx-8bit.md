# Xylolabs/gemma-4-31B-MLX-8bit

## Resumen

gemma-4-31B MLX 8-bit es una cuantización de 8 bits de los pesos de texto del modelo google/gemma-4-31B, publicada por Xylolabs para su uso con la librería mlx-lm en hardware Apple Silicon. El paquete contiene únicamente la torre de texto: la torre de visión del modelo original se ha omitido deliberadamente, de modo que el resultado es un modelo de generación de texto puro optimizado para el ecosistema MLX.

El modelo cuenta con 30.697.345.280 parámetros reales según los safetensors del repositorio, lo que ocupa 32,6 GB en disco en formato de 8 bits. La cuantización mantiene una divergencia muy baja respecto a los pesos BF16 originales: un KL medio de 0,002411 en WikiText-2 con un 98,206 % de coincidencia top-1, y valores similares en chat crudo y texto reservado. Es, por tanto, una opción pensada para quien necesita ejecutar localmente un modelo de ~31B en un Mac con memoria unificada suficiente sin renunciar apenas a fidelidad.

La relevancia de esta ficha es doble: por un lado documenta una cuantización MLX de un modelo Gemma de cuarta generación, una familia que en el momento de publicación no cuenta con documentación oficial en castellano; por otro, sirve como referencia práctica de despliegue en Apple Silicon, con guía de memoria por hardware incluida en la model card. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); pesos de texto cuantizados en MLX a 8 bits |
| Parámetros totales | 30.697.345.280 (30,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantización | 8 bits (este repositorio); existe una variante de 4 bits del mismo autor (17,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-lm |
| Modelo base | google/gemma-4-31B |
| Tamaño del repositorio | 32,6 GB |
| Torre de visión | omitida (solo pesos de texto) |
| Versión de mlx-lm recomendada | 0.32.2 |
| Descargas / likes | 120 / 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base google/gemma-4-31B más allá de su pertenencia a la familia Gemma 4 y de su naturaleza transformer. No se especifican en la model card el número de capas, la dimensión oculta, el tipo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: Xylolabs ha convertido los pesos de texto del modelo base a 8 bits en formato MLX, omitiendo la torre de visión, y ha medido la fidelidad frente a los pesos BF16 de referencia mediante divergencia KL y coincidencia top-1 sobre tres conjuntos (WikiText-2, chat crudo y texto reservado). Los resultados, reproducidos en la sección de benchmarks, indican una degradación mínima. El autor mantiene además un repositorio de herramientas (tensix-bfp-gptq) del que procede la metodología de cuantización.

## Capacidades

- Generación de texto autoregresiva en el ecosistema MLX, ejecutable con mlx-lm.
- Conversación multi-turno: la model card evalúa el modelo sobre "raw chat", lo que confirma soporte de formato conversacional.
- Procesamiento de contextos de hasta 32K tokens según la guía de hardware del autor.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas no se listan).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión: no soportada en este paquete, ya que la torre de visión se ha omitido explícitamente.

## Casos de uso

- Asistente conversacional local en Mac: con 32K de contexto y pesos de 8 bits que caben en 64 GB de memoria unificada, el modelo puede mantener conversaciones largas en local sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generación de texto y redacción asistida en el escritorio: integrable mediante mlx-lm en herramientas de línea de comandos o aplicaciones nativas de macOS para resumir, reescribir o redactar documentos.
- Prototipado de aplicaciones de IA en Apple Silicon: sirve como modelo de referencia de ~31B para validar pipelines de inferencia MLX antes de pasar a producción, con una fidelidad del 98 % respecto a BF16.
- Investigación y evaluación de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a BF16, lo que lo convierte en un punto de comparación útil para estudiar el impacto de la cuantización a 8 bits en modelos de esta escala.
- Procesamiento por lotes de documentos de longitud media: con 32K de contexto puede resumir o extraer información de informes, contratos o artículos sin trocear en exceso.
- Desarrollo de chatbots especializados en dominio: al ser Apache 2.0, permite ajuste fino posterior y despliegue comercial en productos de nicho ejecutados en hardware Apple.
- Sustituto local de APIs de terceros para tareas de texto no críticas: reduce costes y latencia de red en flujos de trabajo internos de equipos que ya trabajan en macOS.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a los pesos MLX BF16 del mismo modelo, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.), que no están disponibles en la información proporcionada.

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,002411 | 98,206 % |
| Chat crudo | 0,002388 | 98,451 % |
| Texto reservado | 0,002419 | 98,157 % |

El tamaño del archivo es de 32,617 GB. El autor indica que la comparación completa con otros archivos y rivales está en el archivo BENCHMARKS.md del repositorio, no incluido en la información disponible.

## Requisitos de hardware

- Memoria: el archivo de 8 bits ocupa 32,6 GB, por lo que se recomienda al menos 48-64 GB de memoria unificada para dejar margen al contexto y a la caché KV.
- Guía del autor por hardware:
  - Mac Studio M5 Max, GPU de 32 núcleos, 36 GB unificados: usar la variante de 4 bits (17,7 GB), contexto 32K.
  - Mac Studio M5 Max, GPU de 40 núcleos, 48 GB unificados: variante de 4 bits (17,7 GB), contexto 32K.
  - Mac Studio M5 Max, GPU de 40 núcleos, 64 GB unificados: esta variante de 8 bits (32,6 GB), contexto 32K.
  - Mac Studio M5 Ultra, 96 GB unificados: 8 bits, contexto 32K.
  - Mac Studio M5 Max, GPU de 40 núcleos, 128 GB unificados: 8 bits, contexto 32K.
  - Mac Studio M5 Ultra, 256 GB unificados: 8 bits, contexto 32K.
  - Mac Studio M5 Ultra, GPU de 80 núcleos, 512 GB unificados: 8 bits, contexto 32K.
- GPU dedicadas (NVIDIA, AMD): no soportadas por este paquete, que depende de MLX y por tanto de Apple Silicon.
- Cabe en GPU de consumo: solo en equipos Apple con memoria unificada suficiente; no en tarjetas gráficas discretas convencionales con 24 GB o menos.
- Opciones de despliegue: mlx-lm 0.32.2 (comando mlx_lm.generate). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/gemma-4-31B-MLX-8bit | 30,7B | 32K | 8 bits MLX (32,6 GB) | Apache 2.0 | Hugging Face, 120 descargas |
| Xylolabs/gemma-4-31B-MLX-4bit | 30,7B (base) | 32K | 4 bits MLX (17,7 GB) | Apache 2.0 | Hugging Face, mismo autor |
| google/gemma-4-31B | 30,7B (base) | no disponible | BF16 original | Apache 2.0 (según este repo) | Hugging Face, modelo base |

La comparación se limita a las variantes del mismo modelo base porque la información disponible no incluye datos de benchmarks de capacidad que permitan contrastarlo con modelos de otras familias del mismo tamaño. No se dispone de cifras de rendimiento de google/gemma-4-31B en la documentación consultada.

## Limitaciones y advertencias

- Solo texto: la torre de visión ha sido eliminada, por lo que el modelo no puede procesar imágenes aunque el modelo base sí pudiera.
- Exclusivo de Apple Silicon: depende de MLX y mlx-lm; no es ejecutable en GPU NVIDIA, AMD ni en CPU de forma práctica con este paquete.
- Idiomas no documentados: la model card no especifica la cobertura lingüística, lo que impide garantizar un comportamiento adecuado en castellano sin evaluación previa.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala; no se han publicado evaluaciones de veracidad en la información disponible.
- Sesgos: no se documentan análisis de sesgo en la model card; deben asumirse los sesgos del corpus de entrenamiento del modelo base, no detallado.
- Sin benchmarks de capacidad: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede comparar su calidad de razonamiento o código con alternativas.
- Fidelidad medida solo frente a BF16: las métricas de KL y top-1 indican parecido con la referencia, no calidad absoluta del modelo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por las modificaciones declaradas por el autor.
- Repositorio con poca tracción: 120 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad amplia que valide el paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Variante de 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio): https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería de inferencia: https://github.com/ml-explore/mlx-lm
