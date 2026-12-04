# Xylolabs/Qwen2.5-14B-MLX-4bit

## Resumen

Qwen2.5-14B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen2.5-14B de Alibaba Qwen, publicada por Xylolabs y empaquetada en el formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer denso de 14.770.033.664 parametros (aproximadamente 14,77 mil millones) con licencia Apache 2.0, entrenado originalmente por el equipo de Qwen para generacion de texto, conversacion, codigo y razonamiento. Esta version concreta no altera la arquitectura ni el entrenamiento: aplica una cuantizacion afin mixta de 4, 6 y 8 bits sobre los pesos en BF16 del checkpoint original.

La relevancia de este artefacto es practica: permite ejecutar un modelo de casi 15 mil millones de parametros en equipos Apple con memoria unificada de 16 GB o superior, algo imposible con los pesos completos en BF16 (que rondarian los 29 GB). El repositorio ocupa 8,5 GB y la model card documenta la perdida de fidelidad frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada, lo que facilita evaluar el coste de la compresion antes de desplegarlo.

El modelo conserva la ventana de contexto de Qwen2.5 (hasta 32K tokens segun la tabla de hardware del autor, con 8K en configuraciones de 16 GB de memoria) y esta pensado para inferencia local en Mac mediante la libreria MLX. No se trata de un modelo nuevo ni de un fine-tuning: es un checkpoint cuantizado con relacion `quantized` respecto a `Qwen/Qwen2.5-14B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), cuantizacion MLX con affine group size 64 y normas/escalas/sesgos en BF16 |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K tokens (8K en equipos de 16 GB de memoria unificada, segun el autor) |
| Tipos de cuantizacion | 4-bit OBS mixta (pesos de 4, 6 y 8 bits), affine group size 64; existe variante 8-bit del mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen2.5 es multilingue, pero esta ficha no documenta la lista concreta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), tamano de repo 8,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B es un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y funciones de activacion SwiGLU, la arquitectura estandar de la familia Qwen2.5. Esta version no modifica la topologia: Xylolabs aplica una cuantizacion post-entrenamiento con calibracion OBS (Optimal Brain Surgeon, basada en la matriz Hessiana) que asigna precision mixta de 4, 6 y 8 bits a los pesos, manteniendo normas, escalas y sesgos en BF16 para preservar estabilidad numerica. El resultado son 8,54 GB de pesos frente a los 15,69 GB de la variante 8-bit del mismo autor.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original (numero de tokens, composicion, fases de RLHF o DPO) ni sobre innovaciones de decodificacion especulativa. La model card unicamente documenta el proceso de cuantizacion y su evaluacion de fidelidad: divergencia KL media de 0,068835 sobre WikiText-2 y 0,015175 sobre prosa reservada, con acuerdo top-1 del 90,77% y 94,10% respectivamente frente a la referencia BF16. La variante 8-bit del mismo autor alcanza KL de 0,001686 y 0,000745, lo que sirve de referencia del coste de bajar a 4 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno en el formato de chat de Qwen2.5 (roles system, user y assistant).
- Razonamiento y matematicas, heredados del modelo base Qwen2.5-14B.
- Generacion y comprension de codigo en multiples lenguajes de programacion.
- Soporte de tool calling y function calling segun el formato del modelo base (no verificado de forma independiente en esta cuantizacion).
- Capacidad de seguir instrucciones y mantener contexto largo, hasta 32K tokens en equipos con memoria suficiente.
- Capacidades multilingues heredadas del modelo base; la lista exacta de idiomas no esta documentada en esta ficha.
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think; es un modelo de texto puro.

## Casos de uso

- Asistente de desarrollo en local: ejecutar el modelo en un MacBook Pro con 24 GB o mas para autocompletar codigo, explicar fragmentos y generar tests sin enviar codigo a servicios externos, aprovechando la ventana de 32K tokens para incluir varios ficheros de contexto.
- Atencion al cliente en prototipos: desplegar un chatbot multi-turno sobre MLX en un Mac mini como entorno de demostracion, con contexto suficiente para hilos largos de conversacion y sin coste de API.
- Procesamiento de documentos largos: resumir informes, contratos o articulos de hasta 32K tokens en equipos con 24 GB o mas de memoria unificada, manteniendo los datos en la maquina.
- Generacion de codigo en pipelines de CI/CD locales: integrar el modelo via `mlx_lm` en scripts de revision de parches o generacion de documentacion tecnica en runners macOS con Apple Silicon.
- Investigacion y evaluacion de cuantizacion: usar el checkpoint como referencia practica para medir el impacto de la cuantizacion 4-bit frente a la variante 8-bit del mismo autor, comparando KL y acuerdo top-1 en dominios propios.
- Educacion y experimentacion: permitir a estudiantes ejecutar un modelo de 14B en hardware de consumo Apple para practicas de prompting, evaluacion y ajuste de hiperparametros sin depender de GPUs dedicadas.
- Asistencia offline en entornos con restricciones de red: al ejecutarse localmente, sirve para tareas de redaccion y analisis en portatiles sin conexion, siempre que el equipo tenga al menos 16 GB de memoria unificada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo documenta metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 normas/escalas/sesgos) | 15,69 GB | 0,001686 | 97,65% | 0,000745 | 98,23% |
| MLX 4-bit OBS (4/6/8-bit mixto, affine g=64, BF16 normas/escalas/sesgos) | 8,54 GB | 0,068835 | 90,77% | 0,015175 | 94,10% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,54 GB de pesos; con overhead de contexto y runtime se recomienda un minimo de 16 GB de memoria unificada para 8K de contexto y 24 GB o mas para 32K.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX; no esta pensado para GPUs NVIDIA o AMD con CUDA/ROCm.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 16 GB o superior; el autor confirma MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate` documentado por el autor) y el ecosistema MLX; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no soportan este formato directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-14B-MLX-4bit | 14,77B | Hasta 32K (8K en 16 GB) | MLX 4-bit OBS mixta | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen2.5-14B-MLX-8bit | 14,77B | No disponible | MLX 8-bit affine | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen2.5-14B (BF16) | 14,77B | 32K segun modelo base | Sin cuantizar | Apache 2.0 | Hugging Face, safetensors |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento frente a otras familias. La diferencia clave entre las tres es el equilibrio tamano/fidelidad: 8,54 GB con KL de 0,0688 en WikiText-2 frente a 15,69 GB con KL de 0,0017, y el checkpoint BF16 completo como referencia sin perdida.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida medible de fidelidad: acuerdo top-1 del 90,77% en WikiText-2, lo que implica que aproximadamente 1 de cada 10 tokens predichos difiere de la referencia BF16 en ese corpus.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B; la cuantizacion puede agravarlo en tareas de razonamiento o codigo de alta precision.
- Sesgos conocidos del modelo base no documentados en esta ficha; se recomienda evaluar en el dominio de uso antes de produccion.
- Restriccion de plataforma: solo funciona en Apple Silicon mediante MLX; no es desplegable en GPUs NVIDIA, AMD ni en servidores x86 convencionales.
- Contexto reducido a 8K en equipos de 16 GB de memoria unificada, frente a los 32K del modelo base.
- La lista de idiomas soportados no esta documentada en la informacion proporcionada.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint cuantizado en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
