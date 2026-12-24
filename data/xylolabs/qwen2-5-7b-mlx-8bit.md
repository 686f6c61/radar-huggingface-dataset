# Xylolabs/Qwen2.5-7B-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen2.5-7B de Alibaba Qwen, publicada por Xylolabs para su ejecucion en Apple Silicon mediante el framework MLX. El modelo base es un transformer denso de 7.000 millones de parametros, orientado a generacion de texto y conversacion, con una ventana de contexto nativa de 32.768 tokens. Esta version cuantizada reduce el peso del repositorio a 8,1 GB, lo que permite ejecutarlo en equipos Mac con memoria unificada de 16 GB o superior.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en hardware Apple con una perdida de calidad muy contenida: segun los datos del autor, la cuantizacion 8-bit mantiene un 97,73 % de coincidencia top-1 con la referencia BF16 en WikiText-2 y una divergencia KL media de 0,001196. Frente a la variante 4-bit del mismo autor, la 8-bit sacrifica tamano a cambio de una fidelidad casi identica al modelo original.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia local en macOS con `mlx-lm`, no para servidores GPU tradicionales. Su publicacion data de diciembre de 2026 y cuenta con un numero reducido de descargas (278), lo que indica un proyecto de nicho dentro del ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), cuantizacion afín de 8 bits con grupo de 64 y normas/escalas/sesgos en BF16 |
| Parametros totales | 7B (modelo base Qwen2.5-7B; recuento sin verificar en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (hasta 8K en equipos de 16 GB de memoria unificada) |
| Tipos de cuantizacion | 8-bit (esta version); el autor publica tambien una variante 4-bit OBS |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-7B original, que emplea una arquitectura transformer densa de tipo decoder-only con atencion por ventana deslizante y mecanismos de RoPE. La cuantizacion aplicada por Xylolabs es de 8 bits en formato afín (affine) con tamano de grupo 64, manteniendo normas, escalas y sesgos en precision BF16 para preservar la estabilidad numerica. El peso resultante es de 8,09 GB.

No se dispone en la informacion proporcionada de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). La model card unicamente documenta el proceso de cuantizacion y sus metricas de fidelidad frente a la referencia BF16, no el entrenamiento original. La innovacion tecnica destacable de esta publicacion es precisamente el metodo de cuantizacion: el autor reporta una divergencia KL media de 0,001196 en WikiText-2 y un 97,73 % de coincidencia top-1, valores muy cercanos a la referencia sin cuantizar. Para la variante 4-bit, el autor emplea una tecnica OBS (Optimal Brain Surgeon) con peor fidelidad (KL de 0,0329, top-1 del 91,15 %).

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Razonamiento y resolucion de problemas de complejidad media.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen2.5-7B).
- Soporte de tool calling y function calling segun las capacidades del modelo base.
- Razonamiento multi-paso y uso en agentes, sujeto a las limitaciones del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante `mlx-lm`, con decodificacion eficiente en memoria unificada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 24 GB o mas de memoria unificada, lo que permite mantener historiales largos sin salir del dispositivo.
- Generacion de codigo en entornos de desarrollo locales: con tool calling y 32K de contexto, puede integrarse en flujos de autocompletado o revision de codigo en un MacBook Pro sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en local, con la privacidad que implica no enviar datos a terceros.
- Prototipado de agentes en Apple Silicon: sirve como modelo de desarrollo para probar pipelines de agentes con function calling antes de desplegar en infraestructura GPU.
- Analisis y resumen de correos o notas personales: el modelo puede clasificar, resumir y responder borradores en un flujo local con baja latencia en hardware Apple.
- Educacion y tutoria offline: permite desplegar un asistente de estudio en un Mac mini o MacBook Air de 16 GB con contexto de 8K, util en entornos sin conectividad o con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el par 8-bit/4-bit del mismo autor facilita medir el impacto de la cuantizacion en tareas reales antes de elegir el compromiso tamano/calidad.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,09 GB | 0,001196 | 97,73 % | 0,000872 | 97,99 % |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,032929 | 91,15 % | 0,015313 | 93,55 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,09 GB de pesos; con overhead de inferencia y KV cache, se recomienda al menos 16 GB de memoria unificada para contexto de 8K.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en MacBook Air y Mac mini con 16 GB (contexto 8K); MacBook Pro y Mac mini con 24 GB o mas permiten 32K de contexto.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con soporte de `mlx_lm.server` para exponer una API compatible con OpenAI. No aplica vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-MLX-8bit | 7B | 32K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (278 descargas) |
| Xylolabs/Qwen2.5-7B-MLX-4bit | 7B | 32K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B (BF16) | 7B | 32K | Safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos comparables en formato MLX. Frente al BF16 original, la 8-bit reduce el peso de aproximadamente 15 GB a 8,09 GB con una perdida de fidelidad muy baja (KL 0,0012). Frente a la 4-bit del mismo autor, la 8-bit duplica el tamano pero mejora la coincidencia top-1 de 91,15 % a 97,73 %.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen2.5-7B.
- Riesgo de alucinacion: presente, como en cualquier modelo de 7B; no hay datos especificos de evaluacion en la informacion disponible.
- Limitaciones de contexto o idioma: el contexto maximo de 32K se reduce a 8K en equipos de 16 GB de memoria unificada. Los idiomas soportados no estan documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-7B.
- Caveat de produccion: el formato MLX solo es compatible con Apple Silicon; no puede desplegarse en servidores NVIDIA ni en la mayoria de infraestructuras cloud estandar. El recuento de parametros del repo esta sin verificar y no debe usarse para estimar VRAM.
- El numero de descargas (278) y la ausencia de likes indican un proyecto con poca validacion comunitaria; conviene evaluar su calidad en las tareas concretas antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
