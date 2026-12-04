# Xylolabs/Qwen2.5-14B-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-14B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen2.5-14B de Alibaba Qwen, publicada por Xylolabs para su ejecucion nativa en Apple Silicon. El modelo base es un transformer decoder-only denso de 14.770.033.664 parametros (14,77 mil millones), entrenado originalmente para generacion de texto, razonamiento, codigo y matematicas, con soporte multilingue y ventana de contexto de hasta 32K tokens segun la tabla de hardware del autor.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 14B en equipos Mac con memoria unificada de 24 GB o superior, algo imposible con los pesos BF16 originales (que rondarian los 29-30 GB). El autor reporta una divergencia KL media de 0,001686 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 97,65%, lo que indica una perdida de calidad muy contenida respecto al modelo original.

Se trata de una cuantizacion afin de 8 bits (grupo de 64, normas, escalas y sesgos en BF16) empaquetada con la libreria MLX, distribuida bajo licencia Apache 2.0 heredada del modelo base. La ficha se centra en las caracteristicas del artefacto cuantizado y en las del Qwen2.5-14B subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), cuantizado en MLX |
| Parametros totales | 14.770.033.664 (14,77 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 32K tokens segun tabla de hardware del autor (8K con 24 GB de memoria unificada) |
| Tipos de cuantizacion | 8 bits afin, grupo de 64, normas/escalas/sesgos en BF16; existe variante 4 bits OBS mixta (4/6/8 bits) |
| Idiomas soportados | no disponible en la model card (el modelo base Qwen2.5 es multilingue, con soporte declarado de ingles y chino y otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 15,7 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen2.5-14B (commit 97e1e763) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un reentrenamiento. La arquitectura subyacente es la de Qwen2.5-14B: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU, embeddings de tokens y sesgos de atencion (QKV bias), y RoPE para codificacion posicional. El autor no detalla en la model card la composicion del dataset original ni las fases de alineacion del modelo base (pretraining, SFT, RLHF/DPO), por lo que esos datos deben consultarse en la model card oficial de Qwen/Qwen2.5-14B.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion. Para la variante de 8 bits se aplica cuantizacion afin con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor menciona ademas el uso de calibracion Hessian OBS para la variante de 4 bits (mezcla de 4, 6 y 8 bits). La evaluacion de fidelidad se realiza midiendo divergencia KL media y concordancia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que constituye una validacion cuantitativa poco habitual en cuantizaciones comunitarias.

## Capacidades

- Generacion de texto conversacional y de formato largo, heredada del modelo base Qwen2.5-14B.
- Razonamiento y matematicas: el modelo base Qwen2.5 esta entrenado especificamente para tareas de matematicas y razonamiento logico.
- Generacion de codigo: el modelo base incluye un entrenamiento reforzado en lenguajes de programacion.
- Soporte multilingue: el modelo base Qwen2.5 cubre decenas de idiomas (ingles, chino y otros); la model card de esta cuantizacion no lista idiomas concretos.
- Tool calling / function calling: capacidad del modelo base Qwen2.5; no verificada especificamente en esta cuantizacion.
- Razonamiento multi-paso y uso como agente: el modelo base soporta flujos de agente; no hay validacion especifica en la model card de la cuantizacion.
- Modo thinking: no disponible en la informacion proporcionada (Qwen2.5 no incorpora modo de razonamiento explicito con etiquetas think de forma nativa, a diferencia de Qwen3).
- Vision y audio: no soportados (es un modelo de texto).

## Casos de uso

- Asistente de desarrollo en local sobre Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un MacBook Pro de 36 GB o mas para autocompletado, explicacion de codigo y refactorizacion sin enviar datos a la nube, gracias a la ventana de 32K tokens.
- Procesamiento de documentos largos en escritorio: analisis de contratos, informes o articulos de hasta 32K tokens en un Mac Studio de 64-128 GB, aprovechando la baja perdida de calidad (KL 0,001686) frente al BF16.
- Prototipado de agentes con tool calling: usar el modelo como cerebro de un agente local que invoque funciones (busqueda, calculo, APIs) en un entorno de desarrollo, con el modelo servido via MLX y contexto suficiente para trazas multi-paso.
- Generacion de codigo en pipelines de CI/CD locales: integracion como paso de revision o generacion de tests en runners macOS con Apple Silicon, donde no hay GPU NVIDIA disponible.
- Chatbot de atencion al cliente en despliegue on-premise: con 32K de contexto puede mantener conversaciones multi-turno con historial extenso en hardware Mac de escritorio, evitando dependencias cloud.
- Investigacion y evaluacion de cuantizaciones: servir como referencia de 8 bits para comparar fidelidad (KL, top-1) frente a la variante de 4 bits del mismo autor en experimentos de compresion.
- Traduccion y redaccion multilingue en local: aprovechar las capacidades multilingues del modelo base en flujos de trabajo de escritorio sin conexion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64, BF16) | 15,69 GB | 0,001686 | 97,65% | 0,000745 | 98,23% |
| MLX 4-bit OBS mixta (4/6/8 bits) | 8,54 GB | 0,068835 | 90,77% | 0,015175 | 94,10% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 15,7 GB para los pesos en 8 bits; el autor indica que cabe en Mac con 24 GB de memoria unificada (contexto 8K) y recomienda 36 GB o mas para contexto de 32K.
- GPU/equipos recomendados: Apple Silicon exclusivamente (MLX). MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con memoria unificada de 24, 36, 48, 64, 128 o 256 GB segun la tabla del autor.
- GPU consumer NVIDIA: no compatible de forma nativa con MLX; requeriria conversion a otro formato (GGUF, safetensors estandar) para usarse en RTX 4090 u otras.
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.server` (API compatible con OpenAI) y otras herramientas del ecosistema MLX. No se distribuye en GGUF ni Ollama en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-MLX-8bit | 14,77 B | hasta 32K | MLX safetensors 8 bits | Apache 2.0 | Hugging Face (2 descargas) |
| Xylolabs/Qwen2.5-14B-MLX-4bit | 14,77 B | hasta 32K | MLX safetensors 4/6/8 bits mixtos | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen2.5-14B (base) | 14,77 B | 32K (segun modelo base) | safetensors BF16 | Apache 2.0 | Hugging Face oficial |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo con alternativas; la comparacion se limita a tamano, formato y licencia.

## Limitaciones y advertencias

- Perdida de fidelidad frente al BF16: aunque baja, existe (KL 0,001686 en WikiText-2, top-1 97,65%); en tareas sensibles a la precision puede haber degradacion.
- Compatibilidad restringida: solo funciona con MLX en Apple Silicon; no es directamente usable en CUDA, ROCm ni CPU convencional sin conversion.
- Idiomas no declarados: la model card no lista idiomas soportados; el comportamiento multilingue depende del modelo base y no esta validado en esta cuantizacion.
- Riesgo de alucinacion: inherente al modelo base Qwen2.5-14B; no se mitiga con la cuantizacion.
- Sesgos: no documentados en la model card; deben asumirse los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del modelo base Qwen2.5-14B (tambien Apache 2.0) y las condiciones de atribucion.
- Popularidad muy baja: 2 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente de la calidad.
- Contexto efectivo limitado por memoria: con 24 GB de memoria unificada el autor solo garantiza 8K de contexto, no los 32K del modelo base.
- No incluye vision ni audio: es un modelo exclusivamente de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
