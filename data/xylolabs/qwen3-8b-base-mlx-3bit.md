# Xylolabs/Qwen3-8B-Base-MLX-3bit

## Resumen

Xylolabs/Qwen3-8B-Base-MLX-3bit es una cuantizacion en 3 bits, en formato MLX, del modelo Qwen/Qwen3-8B-Base, publicada por Xylolabs. Se distribuye como safetensors para la libreria MLX (ml-explore/mlx-lm), con un tamano de repositorio de 3,5 GB, lo que permite ejecutar un modelo de 8,2B parametros en equipos con memoria unificada limitada, tipicamente Apple Silicon. El modelo base es un transformer causal denso de Qwen, con 36 capas, 32 cabezas de atencion para Q y 8 para KV (GQA) y una longitud de contexto de 32.768 tokens.

La relevancia de esta ficha es practica: la cuantizacion 3-bit reduce el peso en disco a 3,531 GB frente a los 8,703 GB de la variante 8-bit del mismo autor, a costa de un deterioro medible en la fidelidad respecto al BF16 de referencia. El autor publica metricas de divergencia KL y de top-1 sobre WikiText-2 y prosa reservada, lo que permite cuantificar esa perdida. La licencia es Apache 2.0, heredada del modelo base.

Conviene senalar que el modelo base Qwen3-8B-Base es un modelo de preentrenamiento, no un modelo instruido: no incluye ajuste por instrucciones ni alineamiento conversacional, pese a que la pipeline declarada sea text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV, qk layernorm |
| Parametros totales | 8,2B (6,95B sin embeddings), segun el modelo base |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3-bit affine (group_size 64 en proyecciones de atencion, 128 en MLP); embeddings y lm_head en 4-bit affine group_size 128; pesos de RMSNorm en BF16 |
| Idiomas soportados | no disponible en la ficha del modelo cuantizado; el modelo base declara preentrenamiento en 119 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B-Base, un transformer causal denso de 36 capas con atencion por consultas agrupadas (32 cabezas para Q, 8 para KV) y normalizacion qk layernorm en todas las capas. Qwen indica que el preentrenamiento se realizo en tres fases sobre un corpus de 36 billones de tokens en 119 idiomas, con mezcla de datos de codigo, STEM, razonamiento, libros, multilingue y datos sinteticos; la tercera fase extiende la longitud de secuencia hasta 32k tokens. No se documenta en la informacion disponible el uso de RLHF o DPO en el modelo base, que es un checkpoint exclusivamente de preentrenamiento.

La aportacion de Xylolabs es la cuantizacion: un esquema mixto que mantiene los embeddings y el lm_head (sin atar) en 4 bits con group_size 128, cuantiza las proyecciones de atencion (q, k, v, o) a 3 bits con group_size 64, las proyecciones MLP (gate, up, down) a 3 bits con group_size 128 y conserva las normas en BF16. El autor etiqueta el esquema como OBS/GPTQ y reporta un promedio inferior a 4,5 bits por peso. Frente a la referencia BF16, la variante 3-bit obtiene una KL de 0,140719 y un 82,96% de acuerdo top-1 en WikiText-2 (80x512), y una KL de 0,101262 con 85,29% top-1 en prosa reservada (40x512); la comprobacion de respuestas con decodificacion greedy da 7/7, igual que las variantes 4-bit y 6-bit.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto en modo base; no es un modelo de chat ni sigue instrucciones de forma fiable sin ajuste posterior.
- Razonamiento y conocimiento general adquiridos en el preentrenamiento multilingue del modelo base (STEM, codigo, libros).
- Capacidad de continuacion de codigo y de texto tecnico heredada del corpus de Qwen3.
- Contexto de 32.768 tokens, util para tareas de comprension de documentos largos.
- Soporte multilingue heredado del modelo base (119 idiomas declarados por Qwen); no hay evaluacion especifica publicada para esta cuantizacion.
- No dispone de tool calling, function calling, modo agente, modo thinking ni capacidades de vision o audio documentadas en la informacion disponible.
- Inferencia nativa en el ecosistema MLX de Apple (ml-explore/mlx-lm), ejecutable con `mlx_lm.generate`.

## Casos de uso

- Experimentacion local en Mac con memoria unificada limitada: permite cargar un modelo de 8,2B en unos 3,5 GB de pesos y probar generacion con `mlx_lm.generate` sin necesidad de GPU dedicada.
- Prototipado de aplicaciones de generacion de texto en Apple Silicon: sirve como base para mediciones de latencia y consumo de memoria antes de decidir el salto a 4, 6 u 8 bits.
- Continuacion de texto y generacion de borradores tecnicos: al ser un modelo base, encaja en tareas de completado y no en conversacion con instrucciones, siempre que se use prompting por few-shot.
- Extraccion de conocimiento y preguntas factuales simples en fase de exploracion: el 82,96% de acuerdo top-1 en WikiText-2 indica que conserva buena parte del comportamiento del modelo de referencia para contenido general, aunque con deriva notable en casos limite.
- Base para fine-tuning ligero o adaptadores (LoRA) en entornos de desarrollo con recursos reducidos, despuues de validar la perdida de calidad frente a la variante 4-bit (4,997 GB).
- Evaluacion comparativa de cuantizaciones: el autor publica un BENCHMARKS.md con la KL y el top-1 de las variantes 3, 4, 6 y 8 bits, lo que permite usar este checkpoint como referencia de analisis de compromiso memoria-calidad.
- Investigacion sobre degradacion por cuantizacion agresiva: la combinacion de 3 bits en atencion y MLP con 4 bits en embeddings y BF16 en normas permite estudiar el efecto del esquema por grupo de capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos publicados son metricas de fidelidad de la cuantizacion frente a la referencia BF16 en PyTorch:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,531 | 0,140719 | 82,96% | 0,101262 | 85,29% | 7/7 |
| Xylolabs MLX 4-bit | 4,997 | 0,028978 | 92,09% | 0,018921 | 93,77% | 7/7 |
| Xylolabs MLX 6-bit | 6,967 | 0,004402 | 96,67% | 0,002395 | 97,52% | 7/7 |
| Xylolabs MLX 8-bit | 8,703 | 0,003066 | 95,96% | 0,001345 | 97,83% | no disponible |

Protocolo declarado por el autor: evaluacion contra la referencia BF16 en PyTorch (8-bit evaluado en fp16) sobre WikiText-2 (80x512) y prosa reservada (40x512); la comprobacion de respuestas usa decodificacion greedy en mlx-lm (BF16 = 7/7).

## Requisitos de hardware

- Peso en disco de la cuantizacion 3-bit: 3,531 GB; el repositorio ocupa 3,5 GB. La ordenacion del conteo de parametros de la ficha de HF no esta verificada y no se usa para estimar memoria.
- Entorno objetivo: Apple Silicon con MLX (ml-explore/mlx-lm). No hay pesos GGUF ni safetensors convertibles directamente a llama.cpp sin una conversion adicional.
- Memoria unificada estimada: la carga de los pesos ronda los 3,5 GB; el pico real depende del tamano del prompt, del KV cache (contexto de hasta 32.768 tokens) y del backend, y no esta publicado por el autor.
- No cabida en GPU consumer NVIDIA por la via de MLX: MLX esta orientado a silicio de Apple; para NVIDIA habria que usar una de las variantes GGUF o un checkpoint PyTorch, no publicados en esta ficha.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), integraciones MLX en entornos de servidor de Apple y el Model Zoo de Xylolabs. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-3bit | 8,2B | 32.768 | safetensors MLX, 3-bit | apache-2.0 | KL 0,140719 / top-1 82,96% (WikiText-2) |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8,2B | 32.768 | safetensors MLX, 4-bit | apache-2.0 | KL 0,028978 / top-1 92,09% |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8,2B | 32.768 | safetensors MLX, 8-bit | apache-2.0 | KL 0,003066 / top-1 95,96% |
| Qwen/Qwen3-8B-Base (original) | 8,2B (6,95B sin embeddings) | 32.768 | PyTorch/BF16 | apache-2.0 | referencia |

La comparativa significativa para esta ficha es frente a las otras cuantizaciones MLX del mismo autor: la 3-bit reduce el tamano un 29,3% respecto a la 4-bit (3,531 GB frente a 4,997 GB) a cambio de multiplicar por 4,86 la KL en WikiText-2 y por 5,36 en prosa reservada, con una caida de 9,13 puntos porcentuales de top-1. No hay modelos comparables de otros autores evaluados con el mismo protocolo en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no mantiene conversaciones, no sigue instrucciones ni respeta formatos tipo chat. La pipeline text-generation y los tags "conversational" de la ficha de HF no implican alineamiento.
- La cuantizacion 3-bit pierde calidad de forma sustancial: 82,96% de top-1 en WikiText-2 frente al 92,09% de la 4-bit y al 95,96% de la 8-bit. Para tareas sensibles a la exactitud conviene usar la 4-bit como minimo.
- Riesgo de alucinacion: al ser un modelo de lenguaje sin verificado externo, puede generar contenido factualmente falso; la cuantizacion agresiva incrementa la deriva respecto a la referencia.
- Idiomas: la ficha del cuantizado no declara lista de idiomas; la cobertura de 119 idiomas corresponde al modelo base y no esta verificada tras la cuantizacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no exime de cumplir las condiciones del modelo base Qwen3-8B-Base, tambien Apache 2.0.
- Requisito de version: Qwen3 necesita `transformers>=4.51.0` para rutas que no sean MLX; con versiones anteriores aparece `KeyError: 'qwen3'`.
- Dependencia de plataforma: los pesos solo son utilizables en el ecosistema MLX; no hay conversion GGUF publicada por el autor.
- No hay evaluacion de sesgos ni de comportamiento en produccion en la informacion disponible; el checkpoint no ha pasado pruebas de seguridad.
- El recuento de parametros de la ficha de Hugging Face esta sin verificar y no debe usarse para dimensionar memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-3bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de referencia del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
