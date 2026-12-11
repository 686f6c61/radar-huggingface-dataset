# Xylolabs/Qwen3-4B-Base-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-6bit es una cuantizacion de 6 bits del modelo base Qwen3-4B-Base, publicada por Xylolabs y optimizada para el framework MLX de Apple (Apple Silicon). El modelo original lo desarrolla el equipo Qwen de Alibaba y es un transformer causal denso de 4.022 millones de parametros (3.6B no correspondientes a embeddings), 36 capas y atencion con GQA (32 cabezas de consulta y 8 de clave-valor). Esta version no anade capacidades nuevas: su proposito es reducir el peso del modelo de 4.27 GB (8 bits) a 3.37 GB (6 bits) manteniendo una fidelidad alta respecto al BF16 de referencia.

La relevancia de esta ficha reside en la tecnica de cuantizacion aplicada: Full-Hessian Block-OBS de dos pasadas combinada con GPTQ intra-bloque, con un mapa de precision mixto (embeddings y lm_head en 8 bits, proyecciones de atencion y MLP en 6 bits, pesos RMSNorm en BF16). El autor reporta una divergencia KL de 0.004360 en WikiText-2 y un 96.69% de acuerdo top-1 frente al BF16, muy superior a la variante de 4 bits del mismo autor (KL 0.027769, top-1 91.50%).

El modelo base Qwen3-4B-Base se preentreno sobre 36 billones de tokens en 119 idiomas y soporta una longitud de contexto de 32.768 tokens. Esta cuantizacion esta pensada para ejecucion local en hardware Apple mediante mlx-lm; no incluye el post-entrenamiento conversacional (es la variante Base, no Instruct), por lo que su uso natural es como modelo de continuacion de texto o como punto de partida para ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV, qk layernorm |
| Parametros totales | 4.022.468.096 (4.0B; 3.6B no-embedding) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits affine (group_size=64) en proyecciones; 8 bits affine (group_size=64) en embeddings y lm_head; RMSNorm en BF16 |
| Idiomas soportados | No disponible en la ficha (el modelo base Qwen3 se preentreno en 119 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base es un transformer causal denso con 36 capas, atencion con grouped-query attention (32 cabezas de consulta, 8 de clave-valor) y qk layernorm en todas las capas para mejorar la estabilidad del entrenamiento. El preentrenamiento se estructuro en tres etapas: la primera orientada a modelado de lenguaje general y adquisicion de conocimiento, la segunda centrada en razonamiento (STEM, codigo y razonamiento logico) y la tercera dedicada a comprension de contexto largo, extendiendo las secuencias de entrenamiento hasta 32k tokens. El corpus total asciende a 36 billones de tokens en 119 idiomas, con mezcla de datos de codigo, STEM, razonamiento, libros, multilingue y datos sinteticos. Los hiperparametros se ajustaron mediante estudios de scaling law especificos para modelos densos.

Sobre esa base, Xylolabs aplica una cuantizacion post-entrenamiento de 6 bits con Full-Hessian Block-OBS de dos pasadas y reconstruccion de bloque, combinada con GPTQ intra-bloque. El mapa de precision es mixto: embeddings (con lm_head atado) en 8 bits affine con group_size=64, proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down) en 6 bits affine con group_size=64, y pesos RMSNorm (layernorm, q_norm, k_norm, norm) en BF16. Las metricas de fidelidad se midieron contra la referencia exacta en PyTorch BF16, con un control de auto-KL de 0.000000 y evaluando la variante de 8 bits en fp16 para evitar truncamiento de escalas BF16.

## Capacidades

- Generacion de texto y modelado de lenguaje causal: es un modelo Base, no Instruct, por lo que su funcion principal es la continuacion de texto y el preentrenamiento, no el seguimiento de instrucciones.
- Razonamiento y conocimiento general: hereda del preentrenamiento en tres etapas de Qwen3, con enfasis en STEM, codigo y razonamiento logico en la segunda etapa.
- Capacidades multilingues: el modelo base cubre 119 idiomas; la ficha de la cuantizacion no detalla el subconjunto efectivo.
- Contexto largo: ventana de 32.768 tokens, adecuada para documentos extensos y contextos de codigo amplios.
- Punto de partida para ajuste fino: al ser Base, es adecuado para SFT, LoRA y DPO posteriores.
- Tool calling / function calling: no disponible de forma nativa en la variante Base (requiere post-entrenamiento).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa en la variante Base.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Continuacion de texto y prototipado en Apple Silicon: ejecucion local con `mlx_lm.generate` en Macs con chip M-series, usando el modelo como generador de texto base para experimentos rapidos sin GPU dedicada.
- Ajuste fino supervisado (SFT) sobre dominio propio: al ser un modelo Base de 4B y licencia Apache 2.0, sirve como punto de partida para entrenar tareas especificas (clasificacion, extraccion, resumen) con LoRA sobre datasets propios.
- Generacion de codigo en local para entornos con privacidad estricta: el contexto de 32k permite incluir archivos completos y dependencias en el prompt, y la cuantizacion de 6 bits reduce el peso a 3.37 GB para ejecucion en portatiles.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir, extraer entidades o responder preguntas sobre contratos, informes o articulos sin truncar el contenido.
- Base para entrenamiento de modelos conversacionales: partir de Qwen3-4B-Base cuantizado en MLX para experimentar con DPO o RLHF en hardware Apple, aprovechando la fidelidad de la cuantizacion de 6 bits (top-1 del 96.69% frente a BF16).
- Evaluacion comparativa de tecnicas de cuantizacion: usar esta variante como referencia de 6 bits frente a las de 4 y 8 bits del mismo autor para medir el impacto de la precision en tareas downstream concretas.
- Generacion de datos sinteticos y aumento de corpus: el modelo Base puede producir texto diverso en 119 idiomas para aumentar datasets de entrenamiento de modelos menores.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion reportadas por el autor, medidas contra la referencia exacta en PyTorch BF16 sobre WikiText-2 (80x512) y prosa reservada (40x512):

| Variante | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3.366 | 0.004360 | 96.69% | 0.003641 | 97.08% | 7/7 |
| Xylolabs MLX 8-bit | 4.274 | 0.002198 | 97.20% | 0.002210 | 97.24% | no disponible |
| Xylolabs MLX 4-bit | 2.482 | 0.027769 | 91.50% | 0.020365 | 92.55% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion concreta. El modelo base Qwen3-4B-Base remite a su blog y technical report para evaluaciones completas.

## Requisitos de hardware

- VRAM/peso en disco: 3.366 GB para los pesos en 6 bits; el repositorio ocupa 3.4 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato es MLX y no es compatible con CUDA de forma nativa.
- Memoria unificada recomendada: al menos 8 GB para inferencia comoda con contexto moderado; 16 GB o mas para contextos cercanos a 32k tokens.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que los pesos estan en formato MLX; para esas GPUs habria que usar la version original en transformers o una cuantizacion GGUF/AWQ equivalente.
- Consumer GPU: cabe en cualquier GPU con 4 GB o mas de VRAM si se convierte a otro formato, pero esta publicacion esta pensada para Mac.
- Opciones de despliegue: `mlx_lm.generate` (libreria mlx-lm); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL WikiText-2 | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-6bit | 4.0B | 32.768 | 6 bits MLX | 0.004360 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4.0B | 32.768 | 8 bits MLX | 0.002198 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4.0B | 32.768 | 4 bits MLX | 0.027769 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base (original) | 4.0B | 32.768 | BF16 | referencia | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes (Llama 3.2 3B, Phi-4-mini, Gemma 3 4B) no esta disponible en la informacion proporcionada. Dentro de la familia, la variante de 6 bits ocupa un punto intermedio: pesa un 21% menos que la de 8 bits y un 36% mas que la de 4 bits, con una fidelidad claramente superior a la de 4 bits y ligeramente inferior a la de 8 bits.

## Limitaciones y advertencias

- Es un modelo Base, no Instruct: no sigue instrucciones de forma fiable ni mantiene conversaciones estructuradas sin post-entrenamiento adicional.
- Riesgo de alucinacion: como todo modelo de lenguaje preentrenado, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el modelo hereda los del corpus de preentrenamiento de Qwen3.
- Limitacion de idioma: la ficha no detalla el subconjunto de idiomas efectivamente soportados, aunque el modelo base declara 119 idiomas.
- Compatibilidad restringida: los pesos en formato MLX solo se ejecutan con la libreria mlx-lm en Apple Silicon; no son directamente utilizables en CUDA, ROCm ni en la mayoria de servidores de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-Base y las obligaciones de atribucion.
- Sin benchmarks de tareas: no hay datos publicados de MMLU, HumanEval o GSM8K para esta cuantizacion, por lo que la evaluacion de calidad en tareas concretas queda pendiente de validacion propia.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-11) en los metadatos: conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Technical report de Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
