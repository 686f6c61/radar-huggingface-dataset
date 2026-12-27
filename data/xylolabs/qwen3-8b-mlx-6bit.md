# Xylolabs/Qwen3-8B-MLX-6bit

## Resumen
Xylolabs/Qwen3-8B-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo Qwen3-8B de Alibaba Qwen, preparada por Xylolabs para ejecucion en Apple Silicon mediante mlx-lm. El modelo base es un transformer denso causal de 8.2B parametros (6.95B sin embeddings) con 36 capas, GQA (32 cabezas Q, 8 KV) y 32,768 tokens de contexto nativo, ampliable a 131,072 con YaRN. La cuantizacion usa OBS/GPTQ con grupo de 64, mantiene embeddings y LM head en 8 bits y RMSNorms en BF16, y ocupa 6.655 GB de pesos (6.50 bits por peso).

El problema que resuelve es permitir inferencia de un modelo de 8B de razonamiento con muy poca perdida de precision en Macs: el KL frente al BF16 en WikiText-2 es 0.002370 y la concordancia top-1 es 97.91%. Es relevante ahora porque Qwen3 combina modo thinking y no-thinking en un unico modelo, soporte multilingue de mas de 100 idiomas y capacidad de agentes/tool calling, y esta variante MLX evita depender de CUDA o de APIs en flujos locales de desarrollo en macOS.

La licencia Apache 2.0 del base model se mantiene en esta derivada, por lo que es apta para uso comercial. El repo tiene 871 descargas y se actualizo el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal denso (Qwen3) con GQA (32 Q / 8 KV), 36 capas |
| Parametros totales | 8.2B (6.95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32,768 tokens nativos; 131,072 con YaRN |
| Tipos de cuantizacion | MLX affine 6-bit, grupo 64, metodo OBS/GPTQ; embeddings y LM head en 8-bit; RMSNorms en BF16 |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card del base Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`), tamano de repo 6.7 GB |
| Tamano de pesos cuantizados | 6.655 GB (6.50 bpw) |

## Arquitectura y entrenamiento
El modelo base Qwen3-8B es un transformer causal denso con 36 capas y atencion con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor). Se entreno en dos fases (pretraining y post-training) y la model card del base describe mejoras en razonamiento, seguimiento de instrucciones, capacidades de agente y multilingueismo; no se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF frente a DPO.

Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato MLX affine de 6 bits usando OBS/GPTQ (grupo 64) sobre las proyecciones de atencion y MLP (gate/up/down_proj), manteniendo embeddings/LM head a 8 bits y RMSNorms en BF16 para reducir degradacion. El autor publica divergencia KL y acuerdo top-1 frente al BF16 como metricas de fidelidad. No se documenta decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades
- Generacion de texto conversacional y de proposito general en modo no-thinking.
- Razonamiento en modo thinking para logica, matematicas y codigo, conmutable dentro del mismo modelo (etiquetas think segun la model card del base).
- Generacion y explicacion de codigo en distintos lenguajes.
- Tool calling / function calling en modo thinking y no-thinking.
- Capacidades de agente y razonamiento multi-paso con integracion de herramientas externas.
- Multilingue: mas de 100 idiomas y dialectos, seguimiento de instrucciones y traduccion.
- Alineacion para escritura creativa, role-playing y dialogos multi-turno (segun la model card del base).
- Ejecucion local en Apple Silicon a traves de mlx-lm.

## Casos de uso
- Asistente de programacion local en macOS: usar la API de mlx-lm para autocompletar e integrar Qwen3-8B-MLX-6bit en editores o scripts de revision sobre Apple Silicon, aprovechando tool calling para ejecutar tareas de refactorizacion dentro de un flujo local.
- Atencion al cliente multilingue: desplegar un chatbot de soporte en un Mac Mini o Mac Studio que gestiona conversaciones multi-turno en mas de 100 idiomas gracias al contexto nativo de 32,768 tokens.
- Procesamiento de documentos largos: analisis de contratos, informes o transcripciones que requieran hasta 131,072 tokens activando YaRN, sin salir del entorno local ni enviar datos a APIs externas.
- Agentes automatizados de investigacion: construir un agente multi-paso con acceso a busqueda y calculadoras mediante tool calling, usando el modo thinking para descomponer tareas complejas.
- Generacion de codigo en pipelines internos: incluir el modelo en scripts de CI/CD para documentar funciones, generar tests o resumir cambios, con la ventaja de que los 6.655 GB caben en memoria unificada de un Mac con 16 GB o mas.
- Educacion y tutoria: ejercicios de matematicas y logica paso a paso en modo thinking, con cambio a modo directo para explicaciones breves.
- Traduccion y localizacion de contenidos tecnicos: aprovechar el soporte multilingue y la ventana larga para traducir documentacion tecnica por lotes.
- Prototipado de productos en entornos sin GPU dedicada: evaluar funcionalidades basadas en LLM antes de migrar a despliegues en servidor, usando el mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de evaluacion general (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion. El autor publica metricas de fidelidad frente a Qwen/Qwen3-8B BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8.703 | 0.000602 | 98.82 | 0.000502 | 99.06 | 5/7 |
| Xylolabs MLX 6-bit | 6.655 | 0.002370 | 97.91 | 0.001966 | 98.27 | 6/7 |
| Xylolabs MLX 4-bit | 4.717 | 0.051408 | 89.49 | 0.041108 | 91.87 | 6/7 |
| Xylolabs MLX 3-bit | 4.419 | 0.115225 | 86.42 | 0.096281 | 87.94 | 6/7 |

Las metricas se calculan con `step=1024` frente a BF16.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 6.655 GB de pesos; con overhead de contexto y estado KV se recomienda un minimo de 10-12 GB de memoria unificada. Para contexto de 32,768 tokens en GQA (8 cabezas KV) el estado KV es manejable pero crece con la longitud.
- Hardware objetivo: Apple Silicon (series M1 a M4, especialmente Macs con memoria unificada de 16 GB o mas y opciones Pro/Max con mayor ancho de banda).
- No esta pensado para GPUs NVIDIA o AMD con CUDA/ROCm: el formato es MLX affine y requiere mlx-lm.
- Despliegue: `mlx-lm` (recomendado, con `mlx_lm.generate`), tambien ejecutable desde scripts Python que usen la libreria MLX. No es compatible con vLLM, TGI ni llama.cpp en formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-6bit (este) | 8.2B | 32,768 (131,072 con YaRN) | MLX 6-bit, Apple Silicon | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (BF16 base) | 8.2B | 32,768 (131,072 con YaRN) | safetensors / transformers, CUDA y CPU | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-MLX-8bit | 8.2B | 32,768 (131,072 con YaRN) | MLX 8-bit, Apple Silicon | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-MLX-4bit | 8.2B | 32,768 (131,072 con YaRN) | MLX 4-bit, Apple Silicon | Apache 2.0 | Hugging Face |

La variante de 6 bits ocupa 6.655 GB frente a los 8.703 GB de la de 8 bits y mantiene KL muy bajo (0.002370 frente a 0.000602), equilibrando precision y huella en memoria. La de 4 bits baja a 4.717 GB pero con KL 0.051408. Para GPUs NVIDIA habria que acudir al modelo base o a formatos GGUF/AWQ de terceros, no disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Alucinacion: como modelo de 8B, puede generar hechos incorrectos con confianza; el modo thinking no elimina este riesgo.
- Sesgos: heredados del modelo base Qwen3-8B; no se detallan mitigaciones especificas en la informacion disponible.
- Contexto: 131,072 tokens requiere configurar YaRN; el rendimiento puede degradarse en extremos de la ventana y el coste en memoria crece linealmente con la longitud.
- Plataforma: solo Apple Silicon. No funciona en CUDA ni en entornos Linux x86 sin construccion compatible con MLX, que no es el caso de uso previsto.
- Compatibilidad de libreria: requiere `mlx-lm` actualizado; no es un formato GGUF ni transformers puro.
- Cuantizacion: aunque el KL es bajo, no es identico al BF16; tareas sensibles a precision (por ejemplo, matematica muy fina o codigo de baja tolerancia a errores) pueden mostrar diferencias.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la model card del base Qwen3-8B para cualquier termino adicional de comportamiento responsable.
- Repo con pocas descargas (871) y sin likes: la cuantizacion es reciente (creada el 5 de diciembre de 2026) y no tiene validacion amplia de la comunidad.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Variantes MLX de Xylolabs: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit, https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit, https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B (commit fijado `b968826d9c46`)
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Referencias arXiv citadas en tags: https://arxiv.org/abs/2309.00071 y https://arxiv.org/abs/2505.09388
