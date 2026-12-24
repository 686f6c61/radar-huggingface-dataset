# Xylolabs/Qwen2.5-14B-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-14B-MLX-8bit es una cuantizacion de 8 bits del modelo Qwen/Qwen2.5-14B, desarrollada por Xylolabs y distribuida en formato MLX (Apple Silicon) mediante la libreria ml-explore/mlx-lm. Se trata de un transformer denso de 14.000 millones de parametros orientado a generacion de texto y conversacion, pensado para ejecutarse de forma local en ordenadores con chips Apple (M1/M2/M3/M4 y variantes Pro, Max y Ultra).

El modelo resuelve el problema de ejecutar un LLM de 14B en memoria unificada de Apple Silicon manteniendo alta fidelidad respecto a la referencia BF16: la cuantizacion 8-bit con cuantizacion afin (group size 64) y normas, escalas y sesgos en BF16 alcanza un KL de 0,001686 en WikiText-2 y un 97,65 % de acuerdo top-1. El repositorio ocupa 15,69 GB, por lo que cabe en Mac con 24 GB de memoria unificada para contextos de hasta 8K, y en 36 GB o mas para contextos de 32K.

Es relevante ahora porque permite desplegar localmente un modelo de calidad cercana a BF16 sin GPU dedicada, aprovechando el backend Metal de MLX, y ofrece un compañero de 4 bits (8,54 GB) para equipos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 14B (modelo base Qwen/Qwen2.5-14B; recuento del repo sin verificar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K segun la model card (8K en configuraciones de 24 GB de memoria) |
| Tipos de cuantizacion | 8-bit afin, group size 64, normas/escalas/sesgos en BF16; variante 4-bit OBS disponible en repo hermano |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx) |
| Tamano del repositorio | 15,69 GB |
| Modelo base | Qwen/Qwen2.5-14B (commit 97e1e763) |
| Libreria | ml-explore/mlx-lm |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B original: un transformer decoder-only denso con atencion multi-cabeza, normalizacion RMSNorm y capas MLP SwiGLU habituales en la familia Qwen2. El modelo no ha sido reentrenado por Xylolabs; el trabajo consiste exclusivamente en la cuantizacion post-entrenamiento a 8 bits mediante cuantizacion afin con tamano de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para reducir la deriva numerica.

Los datos de entrenamiento originales (numero de tokens, composicion del dataset y uso de RLHF/DPO) no estan disponibles en la informacion proporcionada para esta ficha. La innovacion destacable aportada por esta version es la cuantizacion: la model card reporta fidelidad frente a la referencia BF16 medida en KL media y acuerdo top-1 sobre WikiText-2 y prosa retenida, y ofrece un repo hermano cuantizado a 4 bits con OBS (Optimal Brain Surgery) como alternativa de menor huella.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas exactos no disponibles en la informacion proporcionada).
- Razonamiento multi-turno y conversacional, con soporte de contexto largo (hasta 32K segun la model card).
- Generacion de codigo, matematicas y tareas generales de lenguaje, heredadas de Qwen2.5-14B.
- Etiquetas think en la familia base (modo de razonamiento opcional), segun el modelo original; no confirmado para esta cuantizacion en la informacion disponible.
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm.
- No se menciona soporte explicito de tool calling, vision ni audio en la model card de esta version.

## Casos de uso

- Asistente de desarrollo en local para Mac: ejecutar `mlx_lm.generate` o `mlx_lm.server` con el modelo 8-bit para autocompletado de codigo, generacion de tests y consultas tecnicas sin salir del equipo.
- Atencion al cliente en entornos privados: gestion de conversaciones multi-turno con hasta 32K tokens de contexto en Mac Studio o MacBook de 36 GB o mas, manteniendo los datos sin salir del dispositivo.
- Procesado y resumen de documentos largos: analisis de informes o expedientes extensos usando el contexto de 32K en equipos con 36 GB o mas de memoria unificada.
- Generacion de codigo en pipelines locales: integracion con scripts de desarrollo en macOS para ayudar en revision de PRs, generacion de documentacion y explicaciones de fragmentos, aprovechando la fidelidad del 8-bit frente a BF16.
- Firmas y validaciones locales en portatil: tareas de extraccion y redaccion sobre documentos confidenciales en MacBook con 24 GB, con contexto de hasta 8K.
- Aplicacion de escritorio macOS con IA embebida: apps nativas que usan el framework MLX para ofrecer resumenes, reescritura y respuestas contextuales sin conexion a la red.
- Evaluacion de calidad de cuantizacion para investigacion: usar este repo como referencia de 8-bit para comparar contra BF16 y contra la variante de 4 bits OBS del mismo autor.

## Benchmarks y rendimiento

Fidelidad de cuantizacion reportada por la model card, respecto a la referencia BF16 en WikiText-2 y prosa retenida:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin, g=64, BF16 normas/escalas/sesgos) | 15,69 GB | 0,001686 | 97,65 % | 0,000745 | 98,23 % |
| Xylolabs MLX 4-bit (OBS) | 8,54 GB | 0,068835 | 90,77 % | 0,015175 | 94,10 % |

No se han publicado en la informacion disponible resultados de benchmarks como MMLU, HumanEval o GSM8K para esta version cuantizada.

## Requisitos de hardware

- VRAM / memoria unificada recomendada: 24 GB minimo para 8K de contexto; 36 GB o mas para 32K.
- Equipos compatibles segun la model card: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con Apple Silicon.
- Tabla de compatibilidad declarada:

| Hardware | Memoria unificada | Variante | Contexto |
|---|---:|---|---:|
| MacBook Pro / Mac mini | 24 GB | 8-bit | 8K |
| MacBook Pro | 36 GB | 8-bit | 32K |
| MacBook Pro / Mac mini | 48 GB | 8-bit | 32K |
| MacBook Pro / Mac Studio | 64 GB | 8-bit | 32K |
| Mac Studio | 128 GB | 8-bit | 32K |
| Mac Studio Ultra | 256 GB | 8-bit | 32K |

- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.server`); no es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato (requiere MLX).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Alternativa de menor memoria: repo hermano de 4 bits (8,54 GB) para configuraciónes de 16 GB.
- CUDA y GPUs NVIDIA: no soportado en esta version; requiere backend Metal de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Fidelidad vs BF16 | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-MLX-8bit | 14B | 32K | 15,69 GB | KL 0,001686 (WikiText-2) | Apache 2.0 | MLX |
| Xylolabs/Qwen2.5-14B-MLX-4bit (OBS) | 14B | 32K | 8,54 GB | KL 0,068835 (WikiText-2) | Apache 2.0 | MLX |
| Qwen/Qwen2.5-14B (BF16 original) | 14B | 32K | no disponible en la informacion | referencia | Apache 2.0 | multi-runtime |
| Qwen2.5-14B cuantizaciones para llama.cpp/Ollama (GGUF Q8) | 14B | 32K | no disponible | no disponible | Apache 2.0 | llama.cpp/Ollama |

La ventaja diferencial de esta version es la ejecucion nativa en Metal con MLX y una fidelidad documentada frente a BF16, a cambio de limitar el despliegue a hardware Apple. Para comparar contra GGUF o runtime CUDA no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; hereda los sesgos y posibles errores de Qwen2.5-14B.
- Riesgo de alucinacion: presente en cualquier modelo de 14B; no se proporcionan datos especificos de evaluacion de veracidad.
- Limitaciones de contexto: en configuraciones de 24 GB de memoria unificada el contexto efectivo se reduce a 8K; el 32K solo se garantiza con 36 GB o mas.
- Idioma: la model card no detalla la lista exacta de idiomas soportados; el uso en espanol no esta verificado en la informacion proporcionada.
- Compatibilidad: los pesos son de MLX; no son directamente utilizables en CUDA, vLLM, llama.cpp, Ollama o TGI.
- Tamano de repo y requisitos: 15,69 GB de descarga y al menos 24 GB de memoria unificada para su ejecucion.
- Licencia Apache 2.0: permite uso comercial, pero conviene mantener la atribucion y los avisos de copyright del modelo base original.
- Cuantizacion: la perdida frente a BF16 es pequena pero no nula (97,65 % de acuerdo top-1 en WikiText-2); si la aplicacion es sensible a exactitud, debe evaluarse frente al BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Variante 4-bit OBS: https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq (enlace citado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
