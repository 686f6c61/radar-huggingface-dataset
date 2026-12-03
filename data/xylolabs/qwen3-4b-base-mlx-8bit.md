# Xylolabs/Qwen3-4B-Base-MLX-8bit

## Resumen

Qwen3-4B-Base-MLX-8bit es una cuantizacion en 8 bits del modelo base Qwen/Qwen3-4B-Base, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon (chips M-series). No se trata de un modelo entrenado desde cero, sino de una conversion de pesos que preserva la arquitectura y el conocimiento del modelo original de Qwen (Alibaba) reduciendo el peso en disco y memoria a 4,27 GB frente a los aproximadamente 8 GB que ocuparia el checkpoint en bfloat16.

El modelo base subyacente es un transformer denso de 4.022.468.096 parametros (4B), disenado para generacion de texto y como punto de partida para fine-tuning. Al ser un modelo base (no instruct), no incorpora alineacion conversacional ni etiquetas think; su utilidad principal es servir de sustrato para ajuste fino o para tareas de continuacion de texto y evaluacion de capacidades crudas.

La relevancia de esta ficha radica en que ofrece una ruta de inferencia local eficiente en Mac: la cuantizacion 8-bit affine con grupo 64 mantiene una divergencia KL muy baja respecto al modelo BF16 (0,001638 en WikiText-2 y 0,001325 en texto reservado), con un 97,18% y 97,52% de acuerdo top-1 respectivamente, lo que la hace practicamente indistinguible del original en la mayoria de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en MLX |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit affine, grupo 64, escalas y normas en bfloat16 (existe variante 4-bit del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-4B-Base (revision 906bfd4b), un transformer denso de 4B parametros. La conversion aplica cuantizacion affine de 8 bits con tamano de grupo 64 sobre todas las proyecciones lineales y los embeddings atados (tied embeddings), manteniendo escalas y normas en bfloat16. Este esquema de grupo pequeno reduce el error de cuantizacion por bloque y explica la baja divergencia KL observada.

No se dispone de informacion sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada; esa informacion corresponde a la model card de Qwen/Qwen3-4B-Base, no incluida aqui. La innovacion tecnica de esta publicacion es exclusivamente la conversion a MLX con verificacion empirica de fidelidad: se reportan metricas de KL y acuerdo top-1 frente a BF16 en WikiText-2 (80 chunks) y texto reservado (40 chunks), lo que permite cuantificar la perdida introducida por la cuantizacion.

## Capacidades

- Generacion de texto y continuacion de prompts, propia de un modelo base.
- Razonamiento y conocimiento general heredados de Qwen3-4B-Base.
- Capacidad de servir como base para fine-tuning (SFT, LoRA) en tareas especificas.
- Evaluacion de capacidades crudas del modelo sin sesgo de alineacion instruct.
- Inferencia local en Apple Silicon mediante mlx-lm.
- Soporte de tool calling / function calling: no disponible (modelo base, sin alineacion).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Fine-tuning local en Mac: el modelo sirve como punto de partida para ajuste fino con LoRA o QLoRA en un Mac con chip M-series, aprovechando el formato MLX y el bajo peso (4,27 GB) para iterar rapidamente sin GPU dedicada.
- Prototipado de aplicaciones de generacion de texto: desarrolladores que quieran validar pipelines de generacion en local antes de desplegar en la nube pueden usar mlx-lm con este checkpoint para pruebas de latencia y calidad.
- Evaluacion comparativa de cuantizaciones: investigadores pueden reproducir las metricas de KL y top-1 reportadas y comparar el comportamiento 8-bit frente a 4-bit en sus propios corpus.
- Generacion de texto en entornos con recursos limitados: al caber en memoria unificada de un Mac de 16 GB, permite ejecutar un modelo de 4B sin GPU dedicada.
- Base para tareas de continuacion y completado de codigo o texto tecnico tras un ajuste especifico, dado que el modelo base conserva el conocimiento del original.
- Experimentacion educativa: util para cursos y talleres sobre cuantizacion, MLX y despliegue local de LLM, con metricas de fidelidad publicadas y reproducibles.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad de cuantizacion frente al modelo BF16 original, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 4,27 GB | 2,48 GB |
| WikiText-2 KL | 0,001638 | 0,024561 |
| WikiText-2 top-1 | 97,18% | 91,70% |
| Texto reservado KL | 0,001325 | 0,019352 |
| Texto reservado top-1 | 97,52% | 93,04% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,27 GB de pesos; con overhead de inferencia en MLX, se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA de forma nativa; requiere MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; en 16 GB funciona con holgura.
- Opciones de despliegue: mlx-lm (CLI y API Python); no esta pensado para vLLM, llama.cpp, Ollama o TGI, que no consumen pesos MLX de forma directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,02B | no disponible | 8-bit MLX | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base (BF16) | 4,02B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,02B | no disponible | 4-bit MLX | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento en tareas que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable ni mantiene formato conversacional sin fine-tuning previo.
- No incorpora etiquetas think ni modo de razonamiento explicito.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay alineacion que lo mitigue.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingue depende del modelo base original.
- Longitud de contexto no disponible en la informacion proporcionada.
- Dependencia exclusiva del ecosistema MLX y hardware Apple Silicon; no es portable a CUDA sin reconversion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo base original.
- Las metricas de fidelidad publicadas son del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
