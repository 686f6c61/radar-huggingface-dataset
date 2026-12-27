# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantización de 4 bits por peso (4bpw) del modelo Qwen4-35B-A3B, publicada por Xylolabs mediante su formato propietario STQ (Sushi Tensor Quantization) y orientada a inferencia local en Apple Silicon. El paquete incluye el tronco lingüístico, la torre de visión, el drafter MTP y los embeddings n-gram, con un objetivo declarado de 32 GB o más de memoria unificada en Apple Silicon.

El modelo base, Qwen/Qwen4-35B-A3B, es un modelo de la serie Qwen4 con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones de parámetros activos. Qwen4 se caracteriza por un diseño híbrido de atención lineal y atención dispersa, ventana de contexto nativa de 1.000.000 de tokens, embeddings n-gram y capacidades mejoradas para tareas agénticas de largo horizonte.

La relevancia de esta versión cuantizada radica en que reduce el peso en GPU de 18,671 GiB (frente al BF16 original) manteniendo una divergencia KL media de 0,044292 y una tasa de coincidencia top-1 del 90,27 % en WikiText-2. Se publica bajo licencia Apache 2.0 y el repositorio ocupa 22,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con atención híbrida (atención lineal y atención dispersa) y embeddings n-gram; incluye torre de visión y drafter MTP |
| Parametros totales | 35B (según el identificador del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según el identificador del modelo base; recuento sin verificar) |
| Longitud de contexto | 1.000.000 de tokens (ventana nativa según la model card del modelo base) |
| Tipos de cuantizacion | STQ 4bpw (4 bits por peso); formatos alternativos del mismo autor: 3bpw y 2,25bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Sushi STQ; requiere el runtime Sushi para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B de parámetros totales y 3B activos por token, combinando atención lineal y atención dispersa con embeddings n-gram para reducir el tamaño del KV cache y mejorar el rendimiento en secuencias largas. Según la model card del modelo base, esta combinación permite una ventana de contexto nativa de 1.000.000 de tokens con inferencia más rápida y una huella de caché reducida. El modelo está post-entrenado y los artefactos del base original son compatibles con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.

La versión de Xylolabs es una conversión y cuantización de esos pesos con el formato Sushi STQ, que incluye el tronco lingüístico, la torre de visión, el drafter MTP (multi-token prediction) y los embeddings de n-gram. Los shards n-gram (ngram-00010 y rango ngram-00000 a ngram-00009) se obtienen por separado desde el repositorio upstream Qwen/Qwen4-35B-A3B (revisión e45bb9529f2e), y se verifican con el fichero ngram-upstream.sha256. La cuantización se ha validado midiendo la divergencia KL frente a BF16 en WikiText-2, datos de chat y texto retenido. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento conversacional en modelos de tipo chat.
- Comprensión de imagen y texto: el pipeline declarado es image-text-to-text, con torre de visión incluida en el paquete.
- Codificación y desarrollo de software, con especial rendimiento declarado por el modelo base en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: el modelo base está orientado a tareas sostenidas y de varios pasos.
- Inferencia del tipo "thinking": la model card del base menciona un modo de razonamiento con etiquetas think y señala una mejora de eficiencia de tokens.
- Embeddings n-gram integrados, que mejoran la calidad sin coste adicional de cómputo ni memoria.
- Soporte nativo para 1.000.000 de tokens de contexto.
- Capacidades multilingües: no disponible (no se detallan idiomas).

## Casos de uso

- Asistente de programación local en Mac: ejecuta el modelo en Apple Silicon con memoria unificada a partir de 32 GB mediante sushi serve, usando 18,671 GiB de pesos en formato 4bpw, sin depender de servicios en la nube.
- Desarrollo frontend integrado en el editor: el modelo base declara mejoras específicas en proyectos visuales y creativos como frontend, 3D y videojuegos, por lo que esta cuantización sirve para copilots de código con soporte de herramientas.
- Análisis de documentos largos: con 1.000.000 de tokens de contexto y atención lineal híbrida, es adecuado para procesar repositorios completos, expedientes extensos o transcripciones largas en una sola pasada.
- Procesamiento de imágenes con texto: al incluir torre de visión, permite describir, extraer información o responder preguntas sobre capturas de pantalla, diagramas y fotografías en local.
- Flujos agénticos de varios pasos: el modelo base está optimizado para tareas de largo horizonte, lo que permite encadenar acciones de planificación, búsqueda y ejecución de herramientas con un número menor de rondas de interacción.
- Prototipado y evaluación offline: útil para investigadores que necesitan estudiar el comportamiento de Qwen4-35B-A3B en cuantización agresiva (4bpw) sin disponer de GPU de datacenter, midiendo la degradación con las métricas KL y top-1 facilitadas por el autor.
- Despliegue de recursos restringidos: el propio autor ofrece variantes de 3bpw (14,919 GiB) y 2,25bpw (12,106 GiB) para equipos con menos memoria, útiles en demos y pruebas de concepto.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Pesos en GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Texto retenido KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27 % | 0,025427 / 92,50 % | 0,053775 / 88,80 % |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72 % | 0,042563 / 90,48 % | 0,083656 / 86,00 % |
| Xylolabs 2,25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91 % | 0,084552 / 87,54 % | 0,146374 / 80,66 % |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria objetivo declarada por el autor: 32 GB o más de memoria unificada en Apple Silicon.
- Pesos en GPU para la versión 4bpw: 18,671 GiB. El repositorio ocupa 22,6 GB en disco junto con los shards n-gram o la estructura del paquete.
- Variantes alternativas: 3bpw con 14,919 GiB y 2,25bpw con 12,106 GiB para configuraciones con menos memoria.
- GPU compatibles: Apple Silicon con memoria unificada (requisito del runtime sushi, beamivalice/sushi, soporte Qwen4 STQ PAIR1/SPEC1). El modelo base también soporta Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero no se detalla si esta cuantización STQ es ejecutable fuera del runtime Sushi.
- Opciones de despliegue: el flujo documentado es descargar el paquete y los shards n-gram upstream, verificar con shasum y ejecutar `sushi serve "$PWD"`. También existe una guía en el Model Zoo de Xylolabs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B Sushi STQ 4bpw | 35B totales, 3B activos | 1.000.000 tokens | KL media 0,044292; top-1 90,27 % en WikiText-2 (vs BF16) | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B Sushi STQ 3bpw | 35B totales, 3B activos | 1.000.000 tokens | KL media 0,072025; top-1 87,72 % | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B Sushi STQ 2,25bpw | 35B totales, 3B activos | 1.000.000 tokens | KL media 0,130726; top-1 83,91 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | 1.000.000 tokens | Referencia de cuantización | Apache 2.0 | Hugging Face |

No hay otros modelos comparables detallados en la información disponible; el modelo base en BF16 y las variantes del mismo autor son las únicas referencias.

## Limitaciones y advertencias

- Es una cuantización de 4bpw: se documenta una pérdida de fidelidad frente a BF16 (KL media de 0,044292 y coincidencia top-1 del 88,80 % en texto retenido), por lo que la calidad puede degradarse en tareas sensibles a la precisión numérica.
- El autor advierte que los formatos por debajo de 4,5 bpw están destinados a configuraciones con memoria limitada.
- El formato STQ requiere el runtime Sushi y está orientado a Apple Silicon; la compatibilidad con vLLM, SGLang o Transformers no está confirmada para esta cuantización.
- Hace falta descargar manualmente diez shards n-gram adicionales desde el repositorio upstream Qwen/Qwen4-35B-A3B, con la revisión fijada e45bb9529f2e, y verificarlos con shasum; sin ellos el despliegue no es completo.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación; debe asumirse el riesgo habitual de los modelos generativos y de los modelos cuantizados.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible en la información proporcionada.
- La model card del base referencia razonamiento con etiquetas think; su rendimiento bajo cuantización de 4bpw no está medido de forma específica.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir VRAM a partir de él más allá de las cifras publicadas (18,671 GiB de pesos en GPU).
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar las noticias y términos del modelo base Qwen/Qwen4-35B-A3B, ya que la cuantización se deriva de él.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Guía en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-4bpw/
- Repositorio del runtime Sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Información del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
