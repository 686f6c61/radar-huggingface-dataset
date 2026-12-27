# Xylolabs/Nanbeige4.3-33B-MLX-8bit

## Resumen

Nanbeige4.3-33B-MLX-8bit es una cuantización en 8 bits para Apple Silicon (framework MLX) del modelo base Nanbeige/Nanbeige4.3-33B, publicada por Xylolabs. El modelo original tiene 33.000 millones de parámetros y está orientado a generación de texto y conversación; esta variante reduce el peso a 35,19 GB mediante cuantización afín de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 33B en Macs con memoria unificada de 64 GB o superior, algo inviable con los pesos BF16 originales (que rondarían los 66 GB). La model card reporta una divergencia KL media de 0,008497 frente a la referencia BF16 en WikiText-2 y una coincidencia top-1 del 96,64 %, lo que sitúa la pérdida de calidad en un rango bajo para una cuantización de 8 bits.

Se distribuye con licencia Apache 2.0 y está pensada para su uso con `mlx-lm`, la biblioteca de inferencia de Apple para MLX. El contexto máximo documentado en la model card es de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`), cuantizada en MLX |
| Parametros totales | 33B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (según la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 35,19 GB en repo de 35,2 GB |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B emplea una arquitectura transformer de tipo Llama, según la etiqueta de arquitectura del repositorio. La variante publicada por Xylolabs no reentrena el modelo: aplica una cuantización afín de 8 bits con tamaño de grupo 64 sobre los pesos, dejando las normas, escalas y sesgos en BF16 para preservar precisión en las capas sensibles. El proceso se realizó con las herramientas de MLX para Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card únicamente detalla la metodología de cuantización y las métricas de fidelidad respecto a la referencia BF16.

## Capacidades

- Generación de texto y conversación multi-turno (tags `text-generation` y `conversational`).
- Razonamiento y resolución de tareas de lenguaje natural, sujeto a las capacidades del modelo base (no documentadas en detalle).
- Ejecución local en Apple Silicon mediante MLX y `mlx-lm`.
- Compatibilidad con el ecosistema MLX, incluyendo integración con agentes de código que sigan las instrucciones de la model card.
- Capacidades multilingües: no disponible (el repositorio no declara idiomas soportados).
- Tool calling, function calling, visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en MacBook Pro o Mac Studio con 64 GB de memoria unificada: el modelo cabe en 35,19 GB y deja margen para el contexto de 32K, lo que permite ejecutar un 33B sin GPU dedicada.
- Prototipado y evaluación de modelos de 33B en desarrollo: útil para comparar el comportamiento del modelo base frente a versiones cuantizadas sin depender de servidores remotos.
- Generación de texto y asistentes conversacionales en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo.
- Investigación en cuantización: la model card aporta métricas de KL y coincidencia top-1 frente a BF16, útiles como referencia para estudiar el impacto de la cuantización de 8 bits.
- Automatización de tareas de redacción y resumen con contexto largo (hasta 32K tokens), aprovechando la ventana de contexto documentada.
- Integración en flujos de agentes mediante `mlx-lm`: la model card incluye un prompt de arranque rápido para agents de código, lo que facilita la puesta en marcha en pipelines de desarrollo.
- Comparación con la variante de 4 bits (19,13 GB) para elegir el equilibrio entre calidad y memoria según el hardware disponible.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí métricas de fidelidad de la cuantización frente a la referencia BF16 en WikiText-2 y en prosa reservada:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 35,19 GB | 0,008497 | 96,64 % | 0,005817 | 97,31 % |
| Xylolabs MLX 4-bit (OBS) | 19,13 GB | 0,081926 | 88,49 % | 0,060831 | 90,56 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,19 GB de pesos; con contexto de 32K se recomienda al menos 64 GB de memoria unificada.
- Hardware validado en la model card:
  - MacBook Pro / Mac Studio con 64 GB: cabe con contexto de 32K.
  - Mac Studio con 128 GB: cabe con contexto de 32K.
  - Mac Studio Ultra con 256 GB: cabe con contexto de 32K.
- GPU NVIDIA/AMD: no aplica; esta variante está pensada para MLX en Apple Silicon. Para GPUs convencionales sería necesario usar el modelo base o convertirlo a otro formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Nanbeige4.3-33B-MLX-8bit --prompt "Hello"`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-33B-MLX-8bit | 33B | 32K | MLX 8-bit (35,19 GB) | apache-2.0 | Hugging Face, 366 descargas |
| Xylolabs/Nanbeige4.3-33B-MLX-4bit | 33B | no disponible | MLX 4-bit (19,13 GB) | apache-2.0 (heredada del base) | Hugging Face |
| Nanbeige/Nanbeige4.3-33B (base) | 33B | no disponible | BF16 (safetensors) | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye otros modelos de 33B comparables en MLX. Frente a la versión 4-bit, la 8-bit duplica aproximadamente el tamaño (35,19 GB frente a 19,13 GB) pero reduce la KL de 0,0819 a 0,0085 y eleva la coincidencia top-1 de 88,49 % a 96,64 % en WikiText-2.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan análisis de sesgo del modelo base ni de la cuantización.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan evaluaciones específicas de factualidad.
- Idiomas soportados: no declarados en el repositorio; no se puede garantizar un rendimiento multilingüe concreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Nanbeige/Nanbeige4.3-33B antes de producción.
- Plataforma: esta variante está restringida a Apple Silicon con MLX; no es directamente utilizable en servidores con GPU NVIDIA o AMD sin conversión.
- Memoria: 35,19 GB de pesos exigen al menos 64 GB de memoria unificada para trabajar con contexto de 32K; en equipos de 32 GB no cabe.
- Recuento de parámetros no verificado: el tamaño de 33B proviene del nombre del modelo; no se ha validado el recuento real de parámetros.
- Trazabilidad de la cuantización: la model card indica el commit del modelo base (`df919e1e`) y el método (8-bit affine, grupo 64, BF16 en normas/escalas/sesgos), pero no detalla el pipeline completo de conversión.
- Adopción limitada: 366 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso extendido en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Variante 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-mlx-8bit/
- Biblioteca mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
