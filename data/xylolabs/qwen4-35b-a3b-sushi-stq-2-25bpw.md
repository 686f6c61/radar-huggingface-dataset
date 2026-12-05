# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-2.25bpw es una cuantizacion extrema del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs el 5 de diciembre de 2026. Se trata de un empaquetado en formato STQ (Sushi Tensor Quantization) a 2,25 bits por peso, disenado especificamente para ejecutar el modelo en equipos Apple Silicon con 16-24 GB de memoria unificada, un escenario en el que el modelo original en BF16 resultaria completamente inviable.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (mixture of experts) hibrida que combina atencion lineal con atencion dispersa, e incorpora una ventana de contexto nativa de 1.000.000 de tokens, un vision encoder y embeddings n-gram. La cuantizacion preserva el backbone de lenguaje completo, la torre de vision, el drafter MTP (multi-token prediction) y la tabla n-gram por capas en BF16 sin perdidas, sin omitir ningun modulo del modelo original.

La relevancia de esta ficha radica en que demuestra hasta donde llega la compresion agresiva de pesos manteniendo una fidelidad razonable: el pack reporta un KL medio de 0,130726 frente a las log-probabilidades exactas en BF16, con un 85,87% de coincidencia top-1 en prompts estandar. Es, por tanto, un artefacto para inferencia local en memoria limitada, no un sustituto del modelo completo para produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa) con vision encoder, drafter MTP y embeddings n-gram |
| Parametros totales | 27.413.622.163 (segun safetensors); el nombre del modelo indica 35B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun la model card del modelo base) |
| Tipos de cuantizacion | STQ 2,25 bpw: PAIR1 mixto K=1,5 a K=3,5 en expertos enrutados; SPEC1 K=6,0 en atencion densa, DeltaNet, expertos compartidos y proyecciones PLE; 8-bit group_size=64 affine en embeddings, LM head, router y proyecciones pequenas; BF16/FP32 en normas, conv1d y torre de vision; tabla n-gram en BF16 sin perdidas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-trunk, trunk-stq, layer-0..39, mtp-0, ngram-00000..00010) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo de lenguaje causal con vision encoder construido sobre la arquitectura Qwen4, que combina capas de atencion lineal con capas de atencion dispersa para reducir el coste computacional y el footprint de cache en secuencias largas. Esta hibridacion permite la ventana de contexto nativa de 1.000.000 de tokens. Ademas, incorpora embeddings n-gram que mejoran la calidad del modelo sin incrementar el coste de computo ni la memoria del acelerador, y un drafter MTP para decodificacion especulativa.

Sobre el proceso de entrenamiento del modelo base no se proporcionan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card menciona que Qwen4 se desarrollo con un enfoque profundo en flujos de trabajo de conocimiento y capacidades agenticas de largo horizonte, pero sin cifras concretas.

La cuantizacion de Xylolabs aplica tecnicas especificas: Full-Hessian LDLQ por experto con ventana de 16 (pair1), refit ponderado por Hessiana (svh) y alineacion de escala KL de extremo a extremo. Los expertos enrutados usan precision mixta PAIR1 resuelta mediante MCKP asimetrico global sobre 5-6 grupos, mientras que el tronco denso usa SPEC1 K=6,0. El objetivo declarado es mantener el modelo por debajo de 4,5 bits por peso para uso limitado por memoria.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida.
- Generacion de codigo, incluido codigo para entregables visuales y creativos (frontend, modelado 3D, desarrollo de juegos).
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas con multiples pasos e interacciones.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por ronda, con niveles de esfuerzo de razonamiento diferenciados.
- Contexto ultralargo de hasta 1.000.000 de tokens para documentos y conversaciones extensas.
- Decodificacion especulativa mediante el drafter MTP incluido en el pack.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque la model card del modelo base menciona herramientas integradas en el servicio Qwen Cloud.
- Capacidades multilingues: no disponibles en detalle; la evaluacion de la cuantizacion incluye chunks en coreano, lo que sugiere soporte de al menos ese idioma.

## Casos de uso

- Asistencia conversacional local en Mac: el pack esta pensado para 16-24 GB de memoria unificada en Apple Silicon, de modo que un desarrollador puede ejecutar un modelo de 27B+ parametros en un portatil o Mac mini sin GPU dedicada, usando `sushi serve`.
- Analisis de documentos muy largos: con contexto nativo de 1.000.000 de tokens, el modelo puede ingerir libros completos, bases de codigo o expedientes extensos en una sola pasada, y la atencion lineal reduce el coste de cache frente a un transformer clasico.
- Prototipado de aplicaciones multimodales: al incluir la torre de vision, permite construir demos de image-text-to-text (descripcion de imagenes, extraccion de datos de capturas, analisis de diagramas) en hardware de consumo.
- Desarrollo frontend y creativo asistido: la model card del base destaca mejoras en codigo para entregables visuales (frontend, 3D, juegos), por lo que encaja en flujos de generacion de UI y prototipos interactivos.
- Agentes de tareas de largo horizonte: las mejoras en capacidades agenticas y eficiencia de tokens permiten orquestar tareas de multiples pasos con menos rondas de interaccion, util para automatizacion de flujos de trabajo de conocimiento.
- Evaluacion e investigacion de cuantizacion: investigadores que estudien tecnicas STQ, LDLQ o compresion extrema de MoE pueden usar este pack como referencia reproducible con metricas KL publicadas frente a BF16.
- Inferencia offline y privada: al ejecutarse localmente con `sushi`, los datos no salen del equipo, adecuado para entornos con requisitos de privacidad donde no se puede usar una API en la nube.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a las log-probabilidades exactas en PyTorch BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica (frente a BF16) | Valor |
|---|---|
| KL medio (global) | 0,130726 |
| WikiText-2 KL / top-1 | 0,161252 / 83,91% |
| Chat KL / top-1 | 0,084552 / 87,54% |
| Held-out KL / top-1 | 0,146374 / 80,66% |
| Prompt estandar KL (standard-4) | 0,099739 (85,87% top-1) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria objetivo: 16-24 GB de Apple Silicon con memoria unificada.
- Pesos en GPU residentes: 12,106 GiB.
- Shards de expertos enrutados: 9,215 GB (streamed).
- Tabla n-gram: 40,6 GiB transmitida en streaming (BF16 sin perdidas).
- Tamano total del repositorio: 54,0 GB (50,25 GiB en disco).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el runtime indicado; el pack esta disenado exclusivamente para Apple Silicon con `sushi`.
- Software de despliegue: `sushi` (beamivalice/sushi) con soporte Qwen4 STQ PAIR1/SPEC1 en macOS Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack cuantizado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-2.25bpw (este) | 27,4B (safetensors) | 1.000.000 | STQ 2,25 bpw | Apache 2.0 | Apple Silicon via sushi |
| Qwen/Qwen4-35B-A3B (base) | 35B (nominal) | 1.000.000 | BF16 | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | API / flagship Qwen4 |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,25 bpw introduce degradacion medible: el KL medio de 0,130726 y el 80,66% de top-1 en held-out implican que aproximadamente 1 de cada 5 tokens predichos difiere del modelo BF16 en ese conjunto.
- El pack solo funciona con el runtime `sushi` en Apple Silicon macOS; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad y su uso en servidores con GPU.
- La tabla n-gram (40,6 GiB) se transmite en streaming, por lo que el rendimiento dependera del ancho de banda de memoria y del almacenamiento del equipo.
- Existe una discrepancia entre el nombre del modelo (35B) y los parametros reales en safetensors (27,4B) que la model card no aclara; conviene verificar antes de planificar requisitos.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos; al ser una cuantizacion agresiva, el riesgo de alucinacion puede aumentar respecto al modelo base, aunque no se cuantifica en la informacion disponible.
- Los idiomas soportados no estan listados; solo hay evidencia indirecta de coreano en la evaluacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la fidelidad del pack cuantizado para produccion de alta precision.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Sushi: https://github.com/beamivalice/sushi
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
