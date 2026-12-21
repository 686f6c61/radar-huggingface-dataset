# Xylolabs/Llama-3.2-3B-MLX-4bit

## Resumen

Llama-3.2-3B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo base meta-llama/Llama-3.2-3B, publicada por Xylolabs. Está pensada para ejecutarse en Apple Silicon mediante la librería ml-explore/mlx-lm, con el objetivo de reducir el peso en memoria del modelo (1,85 GB frente a los 3,41 GB de la variante de 8 bits del mismo autor) manteniendo una fidelidad razonable respecto a la referencia en BF16.

La cuantización emplea calibración OBS basada en Hessiano con precisión mixta (4/6/8 bits, affine con grupo de 64 y normas/escalas/sesgos en BF16), una aproximación más cuidadosa que una cuantización uniforme ingenua. Según la model card, la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,035929 con un 90,18 % de acuerdo top-1, y de 0,036630 con un 88,92 % en prosa reservada.

Su relevancia práctica es acotada pero clara: permite ejecutar un modelo de 3B con ventana de 32K en portátiles Apple con 16 GB de memoria unificada, algo útil para prototipado local, pruebas offline y despliegues en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado en MLX |
| Parametros totales | 3B (modelo base meta-llama/Llama-3.2-3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (segun la model card) |
| Tipos de cuantizacion | 4 bits con precision mixta 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License (incluye USE_POLICY.md) |
| Formato de pesos | safetensors (formato MLX), repositorio de 1,9 GB |
| Libreria | mlx (ml-explore/mlx-lm) |
| Tamano de pesos | 1,85 GB (segun la tabla de accuracy de la model card) |

## Arquitectura y entrenamiento

El modelo es una cuantización del transformer decoder-only Llama-3.2-3B de Meta, con atención por grupos (GQA) y ventana nativa de 32K tokens. No se ha reentrenado: los pesos originales en BF16 se han convertido a MLX y se han cuantizado con calibración OBS (Optimal Brain Surgeon) basada en Hessiano, usando precisión mixta (capas asignadas a 4, 6 u 8 bits segun sensibilidad), cuantización affine con grupo de 64 y normas, escalas y sesgos mantenidos en BF16.

La model card reporta la fidelidad frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2 y un conjunto de prosa reservado. No se proporcionan detalles sobre el dataset de calibración, el número de tokens empleados en ella ni el proceso de entrenamiento original del modelo base (tokens, composición del corpus, RLHF/DPO), por lo que esos datos quedan como no disponibles en esta ficha.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas del modelo base (los idiomas concretos no están listados en la ficha).
- Razonamiento y respuesta a instrucciones heredados de Llama-3.2-3B (el modelo base es una variante instruct, aunque la model card no lo detalla).
- Generación de código y matemáticas básicas, limitadas por el tamaño de 3B parámetros.
- Ventana de contexto de 32K tokens, útil para documentos medianos y conversaciones multi-turno largas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB de memoria unificada para probar prompts y flujos de generación sin depender de la nube ni de GPU dedicadas.
- Asistentes de texto offline: integrar el modelo en aplicaciones de escritorio para macOS que necesiten resúmenes, reescritura o clasificación de texto sin conexión, aprovechando el peso reducido de 1,85 GB.
- Procesamiento de documentos de hasta 32K tokens: analizar informes, contratos o artículos largos en local para extracción de información y preguntas y respuestas, dentro de los límites de contexto del modelo.
- Generación de código asistida en el editor: completar fragmentos y explicar código en un plugin local para macOS, aceptando la menor calidad frente a modelos de mayor tamaño a cambio de privacidad y latencia baja.
- Evaluación comparativa de cuantizaciones: usar este checkpoint junto con Xylolabs/Llama-3.2-3B-MLX-8bit para medir en propio hardware el equilibrio entre tamaño (1,85 GB frente a 3,41 GB) y fidelidad (KL de 0,036 frente a 0,001).
- Chatbot de soporte interno de bajo coste: desplegar en estaciones de trabajo Apple un asistente para consultas frecuentes sobre documentación interna, con la ventaja de que los datos no salen del dispositivo.
- Filtrado y etiquetado de datos: clasificar y anotar lotes de textos en pipelines de preparación de datasets ejecutados en Mac, aprovechando la ventana de 32K para entradas largas.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks de tarea como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 1,85 GB | 0,035929 | 90,18 % | 0,036630 | 88,92 % |
| Xylolabs MLX 8-bit | 3,41 GB | 0,0010348658259431806 | 97,68137254901961 % | 0,0010924227811729015 | 97,63725490196077 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 1,85 GB en disco; en inferencia se necesita además espacio para el contexto de hasta 32K tokens y el runtime de MLX. La model card indica que cabe con contexto de 32K desde 16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra), según la tabla de la model card (16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada).
- GPU dedicadas (NVIDIA/AMD): no soportadas por este formato; MLX está diseñado para Apple Silicon.
- Opciones de despliegue: ml-explore/mlx-lm (comando `mlx_lm.generate`), con guía de ejecución en modelzoo.xylolabs.com. No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI con estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3B (cuantizado 4 bits) | 32K | MLX safetensors, 1,85 GB | Llama 3.2 Community | KL 0,0359 / top-1 90,18 % (WikiText-2) |
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3B (cuantizado 8 bits) | 32K | MLX safetensors, 3,41 GB | Llama 3.2 Community | KL 0,00103 / top-1 97,68 % (WikiText-2) |
| meta-llama/Llama-3.2-3B (referencia BF16) | 3B | 32K (modelo base) | safetensors (formato original) | Llama 3.2 Community | Referencia de fidelidad |

No se dispone de datos de benchmarks de tarea de este checkpoint ni de otras alternativas cuantizadas (GGUF, AWQ, GPTQ) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce una pérdida medible de fidelidad: un 90,18 % de acuerdo top-1 en WikiText-2 frente al 97,68 % de la variante de 8 bits; en tareas sensibles a la precisión puede degradarse más que en la métrica agregada.
- El modelo base de 3B parámetros tiene capacidad limitada para razonamiento complejo, matemáticas avanzadas y código extenso; no es adecuado para tareas de alta exigencia.
- Riesgo de alucinación inherente a los modelos de 3B; en producción conviene añadir verificación y grounding.
- Formato exclusivo para Apple Silicon (MLX): no se puede cargar directamente en GPUs NVIDIA ni en entornos Linux con CUDA sin reconvertir los pesos.
- No se han publicado datos de sesgos ni de evaluación de seguridad específicos para esta cuantización.
- Licencia Llama 3.2 Community: el uso comercial está permitido con condiciones (atribución, política de uso aceptable en USE_POLICY.md, umbral de usuarios activos mensuales y restricciones de reventa); revisar antes de desplegar.
- La model card no documenta el dataset de calibración ni la composición de idiomas del modelo base.
- El recuento de parámetros del repositorio no está verificado según la información de Hugging Face; el tamaño de 3B se toma del modelo base declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto Tensix/Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
