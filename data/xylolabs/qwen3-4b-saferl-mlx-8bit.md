# Xylolabs/Qwen3-4B-SafeRL-MLX-8bit

## Resumen
Qwen3-4B-SafeRL-MLX-8bit es una cuantizacion a 8 bits del modelo Qwen3-4B-SafeRL de Qwen, publicada por Xylolabs en formato MLX para su uso con la libreria mlx-lm de Apple en chips Apple Silicon. El modelo base pertenece a la familia Qwen3, con arquitectura transformer y 4B parametros, y esta orientado a generacion de texto conversacional con un ajuste adicional de seguridad mediante RL (SafeRL). Esta cuantizacion busca reducir el peso en disco y memoria a 4.274 GB manteniendo una divergencia KL media de 0.0019 frente a los pesos BF16, lo que equivale a una concordancia top-1 del 97.9%.

La relevancia inmediata de esta publicacion radica en que permite ejecutar un modelo Qwen3 de 4B en Mac con Apple Silicon con un contexto de 32K tokens, sin necesidad de GPU dedicada. Xylolabs publica ademas variantes de 3, 4 y 6 bits y ofrece comparativas de fidelidad frente al modelo original, lo que facilita elegir el equilibrio entre tamano y precision.

La ficha se basa en la model card del repositorio y en los metadatos de Hugging Face; no hay informacion detallada sobre el proceso de entrenamiento de SafeRL ni sobre benchmarks de calidad de tarea (MMLU, HumanEval, etc.).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, inferida del modelo base; no detallada en la model card) |
| Parametros totales | 4B (segun nombre del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 8-bit MLX (existen tambien variantes 3-bit, 4-bit y 6-bit publicadas por el mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura ni el proceso de entrenamiento. El repositorio es una cuantizacion a 8 bits en formato MLX del modelo Qwen/Qwen3-4B-SafeRL, que a su vez pertenece a la familia Qwen3 de Qwen. Segun la nomenclatura del modelo base, este pasa por un ajuste adicional de seguridad denominado SafeRL (probablemente refinamiento con aprendizaje por refuerzo orientado a seguridad, aunque la card no lo especifica).

El autor publica metricas de fidelidad de la cuantizacion: la variante 8-bit obtiene una divergencia KL media de 0.0019 frente a los pesos BF16 (WikiText-2: 0.0020; chat: 0.0016; texto held-out: 0.0020) y una concordancia top-1 del 97.9%. Para comparar, la variante 6-bit de Xylolabs tiene un KL medio de 0.0044 y top-1 del 97.3%, mientras que la cuantizacion 6-bit RTN estandar de mlx-lm alcanza KL medio 0.0108 y top-1 del 95.9%. No se ha publicado informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional y de uso general (pipeline text-generation).
- Razonamiento, codigo y matematicas: capacidades heredadas de la familia Qwen3, aunque la model card no las desglosa explicitamente.
- Multilingue: no disponible; los idiomas no estan declarados en el repositorio.
- Modo de razonamiento extendido: no confirmado en la model card; no se mencionan etiquetas think ni modo thinking.
- Tool calling / function calling: no confirmado en la model card.
- Soporte de agentes: no documentado en la model card.
- Capacidades multimodales (vision, audio): no disponibles; el repositorio es solo text-generation.
- Ejecucion local en Apple Silicon mediante mlx-lm.

## Casos de uso
- Ejecucion local en Mac con Apple Silicon: usar mlx-lm.generate para cargar el modelo en memoria (4.274 GB de pesos) y generar texto directamente en un Mac con chip M-series, sin GPU dedicada ni conexion a la nube.
- Chat conversacional en escritorio: integrar el modelo en una aplicacion de escritorio para macOS con mlx-lm como backend, aprovechando los 32K tokens de contexto para mantener historiales largos de conversacion.
- Asistente de codigo en local: al ser una variante del modelo Qwen3-4B, puede emplearse como asistente de codigo offline en editores que permitan un backend local via mlx-lm, sujeta a validar el rendimiento real con pruebas propias.
- Prototipado rapido de aplicaciones de IA generativa en Mac: cargar el modelo con el comando de inicio rapido de la card para experimentar con prompts sin infraestructura cloud.
- Evaluacion comparativa de cuantizaciones: usar las variantes 3/4/6/8-bit de Xylolabs para medir el impacto de la precision en tareas concretas y elegir el punto de equilibrio entre tamano y calidad.
- Investigacion sobre inferencia cuantizada: el repositorio publica metricas KL y top-1 frente a BF16, lo que lo hace util como comparativa de referencia para estudiar metodos de cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion frente a los pesos BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1.713 GB | 0.2443 | 0.2109 | 0.2205 | 0.2252 | 80.7% |
| Xylolabs MLX 4-bit | 2.318 GB | 0.0644 | 0.0620 | 0.0669 | 0.0644 | 89.1% |
| Xylolabs MLX 6-bit | 3.366 GB | 0.0048 | 0.0043 | 0.0041 | 0.0044 | 97.3% |
| mlx-lm 6-bit RTN | 3.366 GB | 0.0114 | 0.0099 | 0.0112 | 0.0108 | 95.9% |
| Xylolabs MLX 8-bit | 4.274 GB | 0.0020 | 0.0016 | 0.0020 | 0.0019 | 97.9% |

Estas cifras miden proximidad al modelo original BF16, no calidad absoluta de tarea.

## Requisitos de hardware
- VRAM/espacio en memoria: 4.274 GB para los pesos en 8 bits (4.3 GB de tamano de repositorio). Ademas hay que contar memoria para el KV cache y el runtime de la aplicacion, especialmente con contexto de 32K.
- GPU recomendadas: Apple Silicon (chips M-series de Apple), entorno natural de MLX/mlx-lm. No esta planteado para CUDA en la documentacion disponible.
- Cabe en hardware consumer: si, en ordenadores Mac con Apple Silicon con al menos unos 8-16 GB de memoria unificada, dependiendo del contexto y de la carga adicional.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-SafeRL-MLX-8bit --prompt "Hello"`). Otras herramientas (vLLM, llama.cpp, Ollama, TGI) no estan indicadas; al ser formato MLX, su uso requiere conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4B | 32K | MLX 8-bit (4.274 GB) | Apache 2.0 | KL medio 0.0019 / top-1 97.9% |
| Xylolabs/Qwen3-4B-SafeRL-MLX-6bit | 4B | 32K | MLX 6-bit (3.366 GB) | Apache 2.0 | KL medio 0.0044 / top-1 97.3% |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4B | 32K | MLX 4-bit (2.318 GB) | Apache 2.0 | KL medio 0.0644 / top-1 89.1% |
| Xylolabs/Qwen3-4B-SafeRL-MLX-3bit | 4B | 32K | MLX 3-bit (1.713 GB) | Apache 2.0 | KL medio 0.2252 / top-1 80.7% |

Comparacion frente a otros modelos de 4B de otros autores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- No hay datos de benchmark de tarea (MMLU, HumanEval, GSM8K) en la card; el rendimiento real del modelo en tareas concretas debe validarse empiricamente.
- Al ser una cuantizacion a 8 bits, existe una perdida residual de fidelidad frente a BF16 (KL media 0.0019, top-1 97.9%), pequena pero no nula.
- El uso previsto es MLX en Apple Silicon; en otros entornos (CUDA, vLLM, llama.cpp) habria que convertir los pesos.
- Idiomas soportados no declarados en el repositorio; no se puede asumir cobertura multilingue concreta sin comprobacion.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad.
- El ajuste SafeRL sugiere orientacion a seguridad, pero la card no detalla el metodo ni sus garantias; no se debe asumir una mitigacion completa de sesgos o contenido danino.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; verificar tambien la licencia del modelo base Qwen/Qwen3-4B-SafeRL.
- El modelo se publica en una cuantizacion de terceros (Xylolabs), no del autor original del modelo base; conviene revisar el modelo base para informacion de entrenamiento y sesgos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-8bit/
- Repositorio y assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
