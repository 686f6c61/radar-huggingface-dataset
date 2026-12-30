# Xylolabs/Qwen3-1.7B-MLX-3bit

## Resumen
Xylolabs/Qwen3-1.7B-MLX-3bit es una version cuantizada a 3 bits del Qwen3-1.7B original, desarrollado por Qwen (Alibaba Cloud). La cuantizacion ha sido realizada por Xylolabs y los pesos estan en formato MLX, lo que significa que estan optimizados para la ejecucion en Apple Silicon (macOS). Se trata de un modelo denso de 1.7B parametros con arquitectura transformer causal, disenado para generacion de texto y tareas conversacionales.

Lo relevante de esta version es su reduccion extrema del peso (0.749 GB en disco), que permite ejecutar un modelo de 1.7B en dispositivos con memoria unificada limitada, como portatiles Mac con 8 GB de RAM. No obstante, la cuantizacion a 3 bits introduce una perdida significativa de precision respecto al modelo original en BF16, lo que se traduce en una menor fidelidad en las respuestas. El modelo hereda la ventana de contexto de 32,768 tokens y las capacidades multilingues e de razonamiento de la familia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 1.7B (1.4B no-embedding) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32,768 tokens |
| Tipos de cuantizacion | 3-bit (aunque el mapa de precision usa 4-bit affine para embed_tokens y 3-bit affine para capas lineales; group_size 64 y 128) |
| Idiomas soportados | no disponible (la model card del base menciona soporte para 100+ idiomas, pero la card de esta version no lo detalla) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Capas | 28 |
| Cabezas de atencion | GQA: 16 para Q y 8 para KV |
| Tamano del repo | 0.8 GB (0.749 GB segun tabla de precisión) |
| Libreria | mlx |

## Arquitectura y entrenamiento
El modelo base Qwen3-1.7B es un transformer causal denso con 28 capas, atencion de grupo consulta (GQA) con 16 cabezas de query y 8 de key-value. Ha sido entrenado en dos fases: preentrenamiento y post-entrenamiento. La model card del base indica que el modelo soporta conmutacion entre modo "thinking" (razonamiento explicito) y modo no-thinking dentro del mismo modelo. No se proporcionan cifras exactas de tokens de entrenamiento ni composicion del dataset en la informacion disponible.

La cuantizacion aqui aplicada es una cuantizacion de 3 bits mediante la libreria MLX, con un mapa de precision heterogeneo: los embeddings (tied lm_head) a 4-bit affine con group_size 128; las proyecciones de atencion (q, k, v, o) a 3-bit affine con group_size 64; las proyecciones del MLP (gate, up, down) a 3-bit affine con group_size 128; y los pesos de RMSNorm en BF16. Esta mezcla busca equilibrar el tamano total y la preservacion de la fidelidad. El autor menciona tecnicas de GPTQ/OBS para la cuantizacion, aunque no detalla el proceso exacto.

## Capacidades
- Generacion de texto autoregresiva en modo chat y completion.
- Soporte de modo "thinking" (etiquetas think) y no-thinking, heredado del Qwen3 base.
- Razonamiento logico, matematicas y generacion de codigo (según la model card del base).
- Capacidades de agentes y tool calling "preciso" segun el Qwen3 base, aunque no hay validacion especifica para esta cuantizacion.
- Soporte multilingue (100+ idiomas segun el base, no verificado en la version 3-bit).
- Razonamiento multi-paso y seguimiento de instrucciones.

## Casos de uso
- Ejecucion local en Mac con Apple Silicon: usar esta version de 0.749 GB para ejecutar Qwen3-1.7B en un MacBook Air con 8 GB de RAM mediante `mlx_lm.generate`, cuando el modelo en BF16 (3.2 GB) no cabe o resulta demasiado lento.
- Prototipado rapido de chat: integrar en scripts locales para conversaciones de baja complejidad donde la latencia y el uso de memoria son mas criticos que la precision exacta.
- Generacion de codigo en entornos con recursos limitados: el modelo puede sugerir fragmentos de codigo en editores locales (estilo autocomplete) siempre que se acepte una mayor tasa de errores que con la version 4-bit o 8-bit.
- Clasificacion y extraccion de texto: tareas de procesamiento de lenguaje natural en local, como resumen o etiquetado, donde la ventana de 32k tokens permite procesar documentos largos.
- Educacion y demostraciones: ejecutar un LLM completo en un portatil para ensenar conceptos de IA sin depender de la nube.
- Evaluacion comparativa de cuantizaciones: servir como punto de referencia para medir el efecto de la cuantizacion 3-bit frente a 4/6/8-bit en tareas reales, usando la tabla de precisión proporcionada.

## Benchmarks y rendimiento
Los unicos datos disponibles son los de precision de la cuantizacion, medidos contra la referencia PyTorch BF16 (evaluada en fp16) en WikiText-2 (80x512), chat de texto plano (39x512) y prosa held-out (40x512). No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible para esta version cuantizada.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0.749 | 0.379982 | 74.52% | 0.350496 | 76.42% | 0.388331 | 72.34% |
| Xylolabs MLX 8-bit | 1.828 | 0.003646 | 97.16% | 0.002889 | 97.57% | 0.003697 | 97.17% |
| Xylolabs MLX 6-bit | 1.504 | 0.005933 | 96.69% | 0.005041 | 96.99% | 0.006148 | 96.39% |
| Xylolabs MLX 4-bit | 0.990 | 0.095176 | 85.87% | 0.085936 | 87.73% | 0.095957 | 85.58% |

La degradacion de la version 3-bit es notable: la KL media es aproximadamente 4 veces mayor que la de 4-bit y mas de 60 veces mayor que la de 8-bit. El top-1 cae al 72-76%, frente al 85-87% de 4-bit.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: aproximadamente 0.8-1.0 GB en memoria unificada (0.749 GB de pesos mas overhead de activaciones y cache KV).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con MLX. No es ejecutable directamente en GPUs NVIDIA/AMD sin conversion previa a otro formato (GGUF/HF).
- Cabe en GPU consumer: si, en cualquier Mac con 8 GB de memoria unificada o superior. No esta pensado para GPUs dedicadas consumer (RTX) por el formato MLX.
- Opciones de despliegue: `mlx-lm` (unica libreria soportada segun la card), con `mlx_lm.generate`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en esta version.
- Latencia y throughput estimados: no disponible. La card no proporciona datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (KL) | Formato | Licencia |
|---|---|---|---|---|---|
| Xylolabs Qwen3-1.7B-MLX-3bit | 1.7B | 32,768 | 0.38 (WikiText-2) | MLX safetensors | apache-2.0 |
| Xylolabs Qwen3-1.7B-MLX-4bit | 1.7B | 32,768 | 0.095 | MLX safetensors | apache-2.0 |
| Xylolabs Qwen3-1.7B-MLX-8bit | 1.7B | 32,768 | 0.0036 | MLX safetensors | apache-2.0 |
| Qwen3-1.7B (BF16 original) | 1.7B | 32,768 | referencia | safetensors (HF) | apache-2.0 |

La eleccion entre estas versiones depende del equilibrio memoria/precision: la 3-bit es la mas ligera pero con mayor degradacion; la 4-bit es un compromiso razonable; la 8-bit ofrece precision casi identica al original a costa de 2.4 veces mas memoria.

## Limitaciones y advertencias
- Precision degradada: la cuantizacion a 3 bits reduce significativamente la fidelidad (KL 0.35-0.39; top-1 72-76%). No es recomendable para tareas que requieran alta exactitud (matematicas, codigo critico, extraccion de datos).
- Alucinacion: como cualquier LLM, y especialmente con cuantizacion agresiva, el riesgo de alucinacion aumenta. La model card advierte de posibles repeticiones infinitas; se recomienda `presence_penalty=1.5` y parametros de muestreo adecuados.
- Compatibilidad: solo funciona con MLX en Apple Silicon. No es portable a CUDA sin conversion a otro formato. Requiere `mlx-lm` actualizado.
- Idiomas: no se han verificado capacidades multilingues en esta version cuantizada; la degradacion puede afectar especialmente a idiomas poco representados.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las notificaciones de licencia del modelo base y del proceso de cuantizacion.
- Sin benchmarks clasicos: no hay datos de MMLU, HumanEval ni GSM8K para esta version, por lo que no se puede comparar con otros modelos en esas metricas.
- Tarea de thinking: la cuantizacion a 3 bits podria comprometer el modo "thinking" y la gestion de las etiquetas think, pero no hay datos que lo confirmen.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-3bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Papel arXiv (referencia en tags): https://arxiv.org/abs/2505.09388
