# Xylolabs/Qwen3-8B-Base-MLX-3bit

## Resumen

`Xylolabs/Qwen3-8B-Base-MLX-3bit` es una version cuantizada a 3 bits, en formato MLX y safetensors, del modelo denso `Qwen/Qwen3-8B-Base` de la familia Qwen3 (Alibaba Qwen Team). La conversion y cuantizacion la realiza Xylolabs mediante GPTQ/OBS con un mapa de precision mixto (3 bits en atencion y MLP, 4 bits en embeddings y lm_head, BF16 en las normas). El objetivo es reducir el peso en disco hasta 3,5 GB para ejecutar un modelo de 8.200 millones de parametros en hardware Apple Silicon con memoria unificada limitada.

El modelo base es un transformer causal denso de 36 capas, 32 cabezas de consulta y 8 de clave/valor (GQA), con una ventana de contexto de 32.768 tokens. Qwen3 se preentreno sobre 36 billones de tokens en 119 idiomas, con un entrenamiento en tres fases: conocimiento general, razonamiento (STEM y codigo) y extension de contexto hasta 32k. Al ser una variante de la fase de preentrenamiento (sufijo Base), no incorpora las etapas de alineacion conversacional del Qwen3 instruct.

Es relevante porque permite desplegar localmente un modelo de 8B con cuantizacion agresiva por debajo de 4,5 bits por peso, midiendo la perdida de fidelidad frente a la referencia BF16. La model card publica divergencia KL y acuerdo top-1 en WikiText-2 y texto en prosa reservado, con 7/7 en comprobaciones de completado con decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 Q, 8 KV), qk layernorm |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX 3 bits (mapa mixto: 3bit affine en atencion y MLP, 4bit affine en embeddings y lm_head, BF16 en normas) |
| Idiomas soportados | no disponibles en la model card de la cuantizacion; el modelo base se preentreno en 119 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

Tamano del repositorio: 3,5 GB. Cuantizacion de grupo: atencion 3bit `group_size=64`; MLP 3bit `group_size=128`; embeddings y lm_head 4bit `group_size=128` (no atados); normas en BF16. Modelo base: `Qwen/Qwen3-8B-Base` (commit `49e3418fbbbc`).

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con 36 capas, GQA con 32 cabezas de query y 8 de clave/valor, y qk layernorm. La ventana de contexto es de 32.768 tokens, ampliada en la tercera fase del preentrenamiento de Qwen3. El corpus sumo 36 billones de tokens en 119 idiomas, con mezcla de datos de codigo, STEM, razonamiento, libros, multilingues y sinteticos; los hiperparametros se ajustaron mediante estudios de scaling law por fase. No se indica RLHF ni DPO, coherente con un checkpoint de solo preentrenamiento.

La capa especifica de esta ficha es la cuantizacion: tanto el peso de `embed_tokens` y `lm_head` (sin atar) como las proyecciones `q,k,v,o` y `gate,up,down` se cuantizan con metodos GPTQ/OBS de Xylolabs, y las normas (`layernorm`, `q_norm`, `k_norm`, `norm`) se mantienen en BF16. La model card aclara que la variante 3 bits se penso para uso con memoria limitada, por debajo de 4,5 bits por peso, y no como sustituto de las variantes 4, 6 u 8 bits en precision.

## Capacidades

- Generacion de texto autoregresiva a partir del modelo base (sin alineacion conversacional; el tag `conversational` aparece en los tags de HF).
- Razonamiento y conocimiento general por preentrenamiento de 36 billones de tokens.
- Capacidad de codigo y matematicas heredada del modelo base (fases de preentrenamiento centradas en STEM y codigo).
- Multilingue: el modelo base cubre 119 idiomas, aunque la card no detalla el rendimiento tras cuantizar a 3 bits.
- Completado de texto con decodificacion greedy: la card reporta 7/7 en comprobaciones de respuesta.
- No hay datos sobre funcionamiento con function calling, agentes ni modos de pensamiento en la ficha; pertenecen a los modelos instruct alineados, no a este checkpoint base.
- No se indica vision ni audio.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el conjunto de pesos ocupa 3,5 GB, de modo que un Mac de 16 GB puede cargar el modelo y reservar espacio para el KV cache de una peticion larga sin paginacion agresiva.
- Generacion de texto en aplicaciones de escritorio: la libreria mlx-lm permite ejecutar `mlx_lm.generate --model Xylolabs/Qwen3-8B-Base-MLX-3bit --prompt "..."` sin servidor Python completo, util para autocompletado y borradores en editores locales.
- Prototipos de razonamiento y codigo offline: al heredar el preentrenamiento en STEM y codigo del modelo base, sirve para llenar codigo, generar docstrings o resolver problemas de programacion en entornos sin GPU NVIDIA.
- Investigacion sobre el impacto de la cuantizacion: la card publica KL y acuerdo top-1 frente a BF16, por lo que sirve de punto de comparacion para estudiar el degradado de preentrenamiento a 3 bits.
- Clasificacion y etiquetado rapido en lotes: con contexto de 32k se pueden procesar documentos completos con prompts de extraccion o resumen antes de pasar los resultados a un modelo de mayor precision.
- Base para ajuste fino ligero: `Xylolabs` publica tambien versiones 4, 6 y 8 bits con la misma licencia Apache 2.0, lo que permite usar esta 3 bits en pruebas y la 8 bits (8,7 GB) en validacion con la misma API de mlx-lm.
- Pipelines de datos privados: al ejecutarse localmente sin llamadas a la nube, encaja en tareas de reescritura o anonimizacion de texto que no pueden salir del puesto de trabajo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia PyTorch BF16 (8 bits evaluados en `fp16`) en WikiText-2 (`80x512`) y prosa reservada (`40x512`), con decodificacion greedy en mlx-lm:

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada | Comprobacion de respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3 bits (esta ficha) | 3,531 | 0,140719 | 82,96% | 0,101262 | 85,29% | 7/7 |
| Xylolabs MLX 4 bits | 4,997 | 0,028978 | 92,09% | 0,018921 | 93,77% | 7/7 |
| Xylolabs MLX 6 bits | 6,967 | 0,004402 | 96,67% | 0,002395 | 97,52% | 7/7 |
| Xylolabs MLX 8 bits | 8,703 | 0,003066 | 95,96% | 0,001345 | 97,83% | - |
| Referencia BF16 | - | - | - | - | - | 7/7 |

No se publican resultados de benchmark de tareas estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible. La card remite al blog de Qwen3 para la evaluacion detallada del modelo base.

## Requisitos de hardware

- Almacenamiento y memoria del modelo: 3,531 GB de pesos, segun la tabla de la card (repositorio de 3,5 GB).
- Memoria unificada estimada: los 3,5 GB de pesos mas el KV cache; con 32.768 tokens de contexto y 36 capas, 8 cabezas KV de 128 dimensiones, el KV cache en BF16 ronda los 0,5 GB por peticion, por lo que 8-16 GB de memoria unificada son suficientes en un Mac Apple Silicon.
- GPU/SoC recomendados: exclusivamente Apple Silicon con Metal y MLX (`ml-explore/mlx-lm`); no es un formato directamente ejecutable en CUDA con vLLM, TGI ni llama.cpp, que no consumen safetensors MLX.
- Comportamiento en GPU de consumidor NVIDIA: no disponible; requiriria convertir los pesos a otro formato.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/Qwen3-8B-Base-MLX-3bit --prompt "Hello"` o integracion en scripts con la libreria mlx-lm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---|---|---|---|
| `Xylolabs/Qwen3-8B-Base-MLX-3bit` | 8,2B (denso) | 32.768 | 3,531 GB | Apache 2.0 | MLX safetensors 3 bits |
| `Xylolabs/Qwen3-8B-Base-MLX-4bit` | 8,2B (denso) | 32.768 | 4,997 GB | Apache 2.0 | MLX safetensors 4 bits |
| `Xylolabs/Qwen3-8B-Base-MLX-8bit` | 8,2B (denso) | 32.768 | 8,703 GB | Apache 2.0 | MLX safetensors 8 bits |
| `Qwen/Qwen3-8B-Base` (BF16) | 8,2B (denso) | 32.768 | no disponible (referencia BF16) | Apache 2.0 | safetensors transformers |

Frente a las variantes 4, 6 y 8 bits del mismo autor, la 3 bits reduce el peso un 29% respecto a la 4 bits y mas de un 59% frente a la 8 bits, pero multiplica la KL de WikiText-2 por 4,9 respecto a la 4 bits (0,140719 frente a 0,028978) y baja el top-1 de 92,09% a 82,96%. No se han incluido otros modelos comparables por la falta de datos en la informacion disponible.

## Limitaciones y advertencias

- El modelo base es de solo preentrenamiento: no esta alineado para conversacion, rechazo de peticiones dañinas ni formato de chat; el tag `conversational` de HF no implica alineacion.
- Alucinacion: al ser un modelo base, tiende a continuar el texto sin advertencias y no dispone de ninguna capa de RLHF/DPO que reduzca afirmaciones inventadas.
- Perdida de precision: a 3 bits, la KL en WikiText-2 es de 0,140719 y el top-1 cae al 82,96% frente a BF16; la propia card lo etiqueta como variante "for memory-limited use", no como reemplazo de las variantes de mayor precision.
- Sesgos y requisitos de seguridad: no hay documentacion en la ficha sobre sesgos en el modelo base ni tras la cuantizacion.
- Idiomas: no disponibles en la card de la cuantizacion; el modelo base cubre 119 idiomas, pero no hay resultados que muestren el impacto de la cuantizacion en idiomas distintos del ingles.
- Licencia: Apache 2.0, permite uso comercial con los deberes de aviso de copyright y licencia; conviene revisar tambien los terminos del modelo base `Qwen/Qwen3-8B-Base`.
- Plataforma: los pesos son MLX; para CUDA, vLLM o llama.cpp habria que rehacer la conversion desde el modelo base, y no se garantiza la equivalencia de los resultados.
- Requisito de version: `transformers<4.51.0` falla con `KeyError: 'qwen3'` al cargar el modelo base, en caso de usar la via de transformers.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variantes del mismo autor: [4 bits](https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit), [6 bits](https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit), [8 bits](https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit)
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico de Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Detalle de benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit/blob/main/BENCHMARKS.md
