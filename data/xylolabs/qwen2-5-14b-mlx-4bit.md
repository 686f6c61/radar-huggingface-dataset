# Xylolabs/Qwen2.5-14B-MLX-4bit

## Resumen
Xylolabs/Qwen2.5-14B-MLX-4bit es una cuantizacion a 4 bits del modelo Qwen2.5-14B original de Alibaba (revision `97e1e763`), empaquetada en formato MLX de Apple para ejecucion nativa en Apple Silicon. La cuantizacion emplea una mezcla de precisiones 4/6/8 bits con escalado afín de grupo de 64 (`g=64`), ademas de normas, escalas y sesgos en BF16, lo que reduce el tamano en disco a 8,54 GB frente a los ~28 GB del BF16 de referencia. El modelo mantiene la ventana de contexto de 32K tokens propia de la familia Qwen2.5 (limitada a 8K en equipos de 16 GB de memoria unificada) e incluye soporte de generacion de texto conversacional.

El cambio de perspectiva respecto al modelo base es operativo: esta variante no busca liderar benchmarks, sino hacer viable la inferencia local de un modelo de ~14B de parametros en portatiles y equipos de escritorio de Apple con 16-256 GB de memoria unificada mediante `mlx_lm`. Es relevante para desarrolladores que trabajan en flujos de codigo asistido por agentes desde macOS, porque el card incluye un quickstart directo con la libreria `mlx-lm` y una guia abreviada para agentes de programacion.

El repo tiene 8,5 GB y 326 descargas en el momento de redactar esta ficha, con una actualizacion reciente. La licencia es Apache 2.0, coincidente con la del modelo base Qwen2.5, lo que permite uso comercial sin restricciones conocidas derivadas de la cuantizacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, decodificador causal) |
| Parametros totales | ~14 000 millones (modelo base Qwen2.5-14B, dato no verificado por el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (reducido a 8 192 en equipos de 16 GB de memoria unificada) |
| Tipos de cuantizacion | 4-bit MLX con mezcla 4/6/8-bit, grupo de 64, OBS (Optimal Brain Slicing), normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible (el card no lista idiomas; el modelo base Qwen2.5 soporta multilingue amplio, pero no se detalla en este repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (compatible con `mlx_lm`); no se distribuye GGUF |

## Arquitectura y entrenamiento
El modelo base Qwen2.5-14B es un transformer decoder-only de la familia Qwen2, entrenado por Alibaba y publicado con licencia Apache 2.0. Esta variante es una cuantizacion post-entrenamiento (PTQ) realizada por Xylolabs: no se reentrena el modelo, sino que se comprime cada capa con una combinacion adaptativa de 4, 6 y 8 bits (denominada "mixed affine") y un algoritmo de cuantizacion basado en OBS (Optimal Brain Slicing) que minimiza la perdida de calidad. La precision global dominante es 4 bits y el grupo de afinidad tiene tamano `g=64`, mientras que normas, escalas y sesgos se mantienen en BF16 para preservar estabilidad numerica. El resultado es un checkpoint de 8,54 GB, aproximadamente el 30% del peso BF16 original.

El card no describe datos de entrenamiento, RLHF, DPO ni innovaciones de inferencia (como decodificacion especulativa) especificas de esta cuantizacion. Se documenta una calibracion frente al modelo BF16 de referencia en WikiText-2 y en un corpus de prosa reservada, mediante divergencia KL media y acuerdo top-1: 0,0688 de KL y 90,77% top-1 en WikiText-2; 0,0152 de KL y 94,10% top-1 en held-out. La version 8-bit del mismo autor obtiene 0,00169 de KL y 97,65% top-1 en WikiText-2, lo que permite cuantificar el compromiso fidelidad/tamano.

## Capacidades
- Generacion de texto autoregresiva y conversaciones multi-turno.
- Razonamiento matematico y de sentido comun (heredado de Qwen2.5-14B, sin validacion especifica en este repo).
- Generacion y edicion de codigo en multiples lenguajes, con soporte de tool calling/function calling heredado del modelo base.
- Flujos de agentes: el card incluye un quickstart especifico para agentes de programacion.
- Capacidad multilingue (no detallada en este repo, pero el modelo base Qwen2.5 cubre una coleccion amplia de idiomas).
- Relleno de contexto largo hasta 32K tokens, util para búsqueda, extraccion y resumen de documentos largos.
- Ejecucion nativa en Apple Silicon mediante `mlx_lm` (sin necesidad de llama.cpp ni de GPU NVIDIA).
- No soporta vision, audio ni modo "thinking" explicito en esta variante.

## Casos de uso
- Asistente de codigo local en MacBook: con 16-24 GB de memoria unificada se puede cargar el modelo y mantener conversaciones de 8K-32K tokens; encaja en pequeños equipos Apple sin depender de API externas.
- Reescritura y generacion de documentacion tecnica en repos locales: la ventana de 32K permite introducir archivos largos y mantener el contexto durante varias iteraciones.
- Generacion asistida de tests unitarios en pipelines de desarrollo (CI local, pre-commit): el modelo se integra via `mlx_lm` como paso de pre-revision y no requiere conexion a internet.
- Analisis de documentos de 8-32K tokens: extraccion de campos, resumen estructurado y respuesta a preguntas sobre ficheros completos, util en correos, informes o actas.
- Prototipado rapido de agentes: el repositorio trae una receta para agentes de codigo que localizan el modelo y ejecutan el flujo de `Slowstart for humans`.
- Educacion y laboratorios: una cuantizacion 4-bit de un modelo 14B permite hacer experimentos de prompting, RAG y evaluacion de calidad en portatiles sin GPU dedicada.
- Evaluacion de compromiso fidelidad/coste: al coexistir esta variante con la de 8 bits del mismo autor, es util para comparar KL y top-1 frente a la referencia BF16 y decidir el tamano para produccion.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad frente a BF16 en lugar de benchmarks estandar (MMLU, HumanEval, GSM8K). Tabla del card:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,54 GB | 0,068835 | 90,77% | 0,015175 | 94,10% |
| Xylolabs MLX 8-bit | 15,69 GB | 0,0016859 | 97,65% | 0,0007451 | 98,23% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Para benchmarks del modelo base Qwen2.5-14B hay que consultar la ficha de Qwen, que no forma parte de este repositorio.

## Requisitos de hardware
- VRAM/equivalente: 8,54 GB de pesos en 4-bit, mas cache KV. La tabla del card indica el modelo cabe desde 16 GB de memoria unificada en Apple Silicon.
- Equipos Apple compatibles segun el card:

| Hardware | Memoria unificada | Contexto |
|---|---:|---:|
| MacBook Air / Mac mini | 16 GB | 8K |
| MacBook Pro / Mac mini | 24 GB | 32K |
| MacBook Pro | 36 GB | 32K |
| MacBook Pro / Mac mini | 48 GB | 32K |
| MacBook Pro / Mac Studio | 64 GB | 32K |
| Mac Studio | 128 GB | 32K |
| Mac Studio Ultra | 256 GB | 32K |

- GPU NVIDIA: no es el objetivo de esta variante; no se ha probado ni documentado en el card. Para GPU NVIDIA habria que usar el modelo base Qwen2.5-14B en formato safetensors original o una cuantizacion GGUF/AWQ de terceros.
- Despliegue: `mlx_lm` es la libreria oficial (`mlx_lm.generate --model Xylolabs/Qwen2.5-14B-MLX-4bit --prompt "Hello"`). No hay archivo GGUF, por lo que Ollama y llama.cpp no son compatibles de forma directa sin reconvertir.
- Latencia y throughput: no disponibles. El card no publica mediciones de tokens/s por chip.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-MLX-4bit | ~14B | 32K (8K en 16 GB) | 8,54 GB | Apache 2.0 | 4-bit MLX con mezcla 4/6/8-bit y OBS; orientado a Apple Silicon |
| Xylolabs/Qwen2.5-14B-MLX-8bit | ~14B | 32K | 15,69 GB | Apache 2.0 | Mejor fidelidad (KL 0,00169 en WikiText-2) a cambio de casi el doble de peso |
| Qwen/Qwen2.5-14B (bf16) | ~14B | 32K | ~28 GB | Apache 2.0 | Referencia sin perdida de cuantizacion; requiere GPU o Mac con bastante memoria |
| Qwen/Qwen2.5-14B-Instruct-GGUF (Q4_K_M) | ~14B | 32K | ~9 GB | Apache 2.0 | Variante para llama.cpp/Ollama y GPU NVIDIA; formato y esquema de cuantizacion distintos |

La comparativa con modelos de otras familias (Llama 3.1 13B, Mistral-Nemo 12B) no esta en la informacion proporcionada y no se puede emitir sin datos de benchmark verificados.

## Limitaciones y advertencias
- Cuantizacion 4-bit con mezcla 4/6/8-bit: el acuerdo top-1 frente a BF16 es del 90,77% en WikiText-2, lo que implica una perdida medible de calidad respecto al modelo original, especialmente en tareas sensibles a precision (matematicas, codigo compacto).
- El modelo base Qwen2.5-14B puede alucinar hechos y generar codigo incorrecto; la cuantizacion no corrige sesgos ni alucinaciones, solo las preserva.
- En equipos de 16 GB de memoria unificada el contexto queda limitado a 8K tokens segun el card; esto puede afectar a casos de uso con documentos largos.
- Esta variante solo corre en Apple Silicon con `mlx_lm`; no hay GGUF, portanto no es directamente nestecompatible con llama.cpp, Ollama, vLLM o TGI. Si el despliegue objetivo es Linux/NVIDIA, este repo no es la opcion adecuada.
- No se listan idiomas soportados en el card; antes de desplegar en produccion multilingue conviene validar con los idiomas reales del proyecto.
- La licencia Apache 2.0 permite uso comercial, pero el card no publica restricciones adicionales ni notas sobre atribucion del modelo base Qwen.
- El autor del repo (Xylolabs) no es el autor del modelo base; para auditar la cuantizacion conviene contrastar la tabla de fidelidad frente a BF16 con una evaluacion propia.
- El numero de descargas (326) y de likes (0) es bajo, por lo que la validacion comunitaria es limitada en el momento de la ficha.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen2.5-14b-mlx-4bit/
- Libreria de inferencia: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion (enlazado desde el card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repo: BENCHMARKS.md (enlazado dentro de la ficha del repositorio)
