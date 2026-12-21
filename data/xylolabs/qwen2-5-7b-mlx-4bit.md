# Xylolabs/Qwen2.5-7B-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen2.5-7B (commit `d1497293`), desarrollada por Xylolabs para ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base Qwen2.5-7B es un transformer decoder-only de 7.000 millones de parametros con 32.768 tokens de contexto, orientado a generacion de texto conversacional, razonamiento, codigo y matematicas.

La relevancia de esta publicacion radica en el metodo de cuantizacion: emplea calibracion OBS (Optimal Brain Surgeon) basada en Hessian con precision mixta 4/6/8 bits en capas afines (group size 64), manteniendo normas, escalas y sesgos en BF16. Segun la model card, el resultado ocupa 4,39 GB y conserva un 91,15 % de acuerdo top-1 con la referencia BF16 en WikiText-2, lo que permite ejecutar un modelo de 7B con contexto de 32K en equipos Apple Silicon con 16 GB de memoria unificada.

El repositorio se publica bajo licencia Apache 2.0, con 230 descargas y 0 likes en el momento de la consulta, y se acompania de una variante de 8 bits del mismo autor para escenarios donde prima la fidelidad numerica sobre el ahorro de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado en MLX con calibracion OBS Hessian y precision mixta 4/6/8 bits |
| Parametros totales | 7B (heredados del modelo base Qwen/Qwen2.5-7B; el recuento no ha sido verificado de forma independiente) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | 4 bits con precision mixta 4/6/8 bits en capas afines, group size 64, normas/escalas/sesgos en BF16; existe variante de 8 bits del mismo autor |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen2.5 declara soporte multilingue, pero esta ficha no dispone del detalle) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`), tamano de repo 4,4 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del transformer decoder-only Qwen2.5-7B. La arquitectura subyacente es la de Qwen2.5, con atencion causal estandar y ventana de contexto de 32.768 tokens. No se ha realizado ningun entrenamiento adicional: se trata de una compresion post-entrenamiento del checkpoint BF16 original.

La innovacion tecnica de esta ficha es el procedimiento de cuantizacion. Xylolabs aplica calibracion OBS (Optimal Brain Surgeon) guiada por la matriz Hessiana, asignando precision mixta de 4, 6 y 8 bits a las capas afines con group size 64, mientras mantiene las normas, escalas y sesgos en BF16. La evaluacion se realiza mediante divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y un corpus de prosa reservado. Segun la model card, la version de 4 bits obtiene una KL de 0,032929 y un 91,15 % de acuerdo top-1 en WikiText-2, y 0,015313 de KL con 93,55 % top-1 en el conjunto reservado; la variante de 8 bits alcanza 0,001196 de KL y 97,73 % top-1 en WikiText-2. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens usados ni la composicion del corpus.

## Capacidades

- Generacion de texto conversacional multi-turno en el modelo base Qwen2.5-7B.
- Razonamiento y resolucion de problemas de matematicas y logica (capacidades heredadas del modelo base).
- Generacion y comprension de codigo en varios lenguajes.
- Soporte de tool calling y function calling en el modelo base Qwen2.5 (no verificado especificamente en esta cuantizacion).
- Capacidad de seguir instrucciones y mantener el formato de chat de Qwen2.5.
- Ejecucion local en Apple Silicon mediante `mlx-lm`, con contexto de hasta 32K tokens.
- Capacidades multilingues: no detalladas en la model card; el modelo base Qwen2.5 declara soporte para multiples idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en esta ficha.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.generate` o `mlx_lm.chat` sobre Apple Silicon con 16 GB de memoria unificada, gestionando conversaciones multi-turno con hasta 32K tokens de contexto sin enviar datos a la nube.
- Generacion de codigo en el portatil del desarrollador: con 4,39 GB de pesos, cabe en un MacBook Air de 16 GB y permite autocompletado, explicacion de codigo y refactorizacion local con latencia aceptable para uso interactivo.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir contratos, articulos o informes tecnicos de decenas de paginas en una sola pasada, sin trocear el texto.
- Prototipado de agentes y tool calling: el modelo base Qwen2.5 soporta function calling, por lo que puede integrarse en flujos de agente que consulten APIs o bases de datos antes de responder.
- Analisis de datos y matematicas en notebooks: el modelo puede resolver problemas aritmeticos y explicar resultados en entornos locales donde no se permite acceso a APIs externas por motivos de privacidad.
- Evaluacion de cuantizaciones: el repositorio incluye metricas KL y top-1 frente a BF16, lo que lo convierte en un caso practico para estudiar el impacto de la cuantizacion OBS en modelos de 7B.
- Despliegue en entornos sin GPU NVIDIA: al estar en formato MLX, es una alternativa para equipos Apple que no pueden ejecutar CUDA y necesitan un modelo de 7B con contexto largo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a BF16), no benchmarks de tareas como MMLU o HumanEval.

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 4,39 GB | 0,032929 | 91,15 % | 0,015313 | 93,55 % |
| Xylolabs MLX 8-bit | 8,09 GB | 0,001196 | 97,73 % | 0,000872 | 97,99 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,39 GB de pesos en 4 bits; la model card indica que cabe en equipos Apple Silicon con 16 GB de memoria unificada manteniendo contexto de 32K.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato MLX no se ejecuta en GPUs NVIDIA ni AMD.
- Cabe en consumer GPU: si, en MacBook Air y Mac mini de 16 GB; la model card lista configuraciones de 16, 24, 36, 48, 64, 128 y 256 GB, todas con contexto de 32K.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` y `mlx_lm.chat`), y el run guide de Model Zoo de Xylolabs. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no consumen pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-MLX-4bit | 7B | 32K | MLX (safetensors) | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Xylolabs/Qwen2.5-7B-MLX-8bit | 7B | 32K | MLX (safetensors) | Apache 2.0 | Hugging Face, 8,09 GB |
| Qwen/Qwen2.5-7B (BF16) | 7B | 32K | Safetensors | Apache 2.0 | Hugging Face, ~15 GB |
| Qwen2.5-7B-Instruct-GGUF (comunidad) | 7B | 32K | GGUF | Apache 2.0 | Hugging Face, multiplataforma |

La ventaja frente a la version BF16 es el ahorro de memoria (4,39 GB frente a ~15 GB) con una perdida moderada de fidelidad (91,15 % top-1 en WikiText-2). Frente a las cuantizaciones GGUF de la comunidad, la version MLX solo es utilizable en Apple Silicon, pero esta optimizada para el framework nativo de Apple. La variante de 8 bits del mismo autor ofrece mayor fidelidad (97,73 % top-1) a cambio de casi duplicar el tamano.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base Qwen2.5-7B; la model card no documenta evaluaciones de sesgo especificas para esta cuantizacion.
- Riesgo de alucinacion: presente como en cualquier modelo de 7B; la cuantizacion a 4 bits puede incrementar ligeramente la tasa de errores respecto a BF16, segun refleja el 91,15 % de acuerdo top-1.
- Limitaciones de contexto e idioma: el contexto maximo es de 32K tokens; la model card no detalla los idiomas soportados, aunque el modelo base Qwen2.5 declara soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la model card.
- Compatibilidad: los pesos en formato MLX solo funcionan en Apple Silicon con `mlx-lm`; no son cargables en vLLM, llama.cpp, Ollama ni TGI.
- Caveat de produccion: el modelo es una cuantizacion de 4 bits con precision mixta; para tareas sensibles a la fidelidad numerica se recomienda evaluar la variante de 8 bits del mismo autor.
- El recuento de parametros no ha sido verificado de forma independiente; el tamano de pesos (4,39 GB) es el dato fiable para planificacion de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Run guide de Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
