# Xylolabs/phi-4-MLX-8bit

## Resumen

phi-4-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo microsoft/phi-4, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería mlx-lm. El modelo base phi-4 es un transformer denso de Microsoft orientado a razonamiento, matemáticas y generación de código, con una ventana de contexto de 16.000 tokens.

Esta variante aplica cuantización afín de 8 bits con grupo de 64 (g=64), manteniendo normas, escalas y sesgos en BF16, lo que reduce el peso a 15,58 GB con una divergencia KL media de 0,000678 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 97,91 %. El modelo se publica con licencia MIT y está pensado para inferencia local en equipos Mac con memoria unificada de 24 GB o superior.

Su relevancia radica en ofrecer una alternativa de cuantización de alta fidelidad para usuarios de Apple Silicon que necesitan ejecutar phi-4 sin renunciar apenas a precisión respecto al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia phi3, según tags del repo) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K según la tabla de hardware de la model card; 16K es el contexto nativo de phi-4 |
| Tipos de cuantizacion | 8 bits afín con grupo de 64 (g=64), normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (librería mlx) |

## Arquitectura y entrenamiento

phi-4-MLX-8bit es una cuantización post-entrenamiento del modelo microsoft/phi-4 (commit `2db69c1c`). La arquitectura subyacente es un transformer denso de la familia phi3, tal como indican los tags del repositorio. La cuantización emplea un esquema afín de 8 bits con tamaño de grupo 64, manteniendo en BF16 las normas, escalas y sesgos para preservar la precisión numérica.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La model card únicamente documenta la metodología de evaluación de la cuantización: divergencia KL media y concordancia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation).
- Razonamiento y matemáticas, heredados del modelo base phi-4.
- Generación de código, capacidad propia de la familia phi-4.
- Ejecución local en Apple Silicon mediante mlx-lm.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia local en Mac: ejecutar phi-4 en un MacBook Pro o Mac mini con 24 GB de memoria unificada usando `mlx_lm.generate`, aprovechando la cuantización de 8 bits para mantener la fidelidad respecto a BF16.
- Asistente de programación offline: integrar el modelo en un flujo de desarrollo local en macOS para autocompletado y explicación de código sin conexión a servicios en la nube.
- Procesamiento de documentos con contexto largo: con 32K tokens de contexto en equipos de 36 GB o más, el modelo puede resumir o analizar documentos extensos en local.
- Prototipado de aplicaciones de razonamiento matemático: usar el modelo como motor de resolución de problemas en cuadernos o scripts de investigación en Apple Silicon.
- Evaluación de cuantizaciones: servir como referencia de alta fidelidad (KL de 0,000678) para comparar con la variante de 4 bits del mismo autor en estudios de degradación por cuantización.
- Despliegue en estaciones de trabajo Mac Studio: con 64-256 GB de memoria unificada, ejecutar el modelo con contexto completo de 32K para tareas de generación de texto de larga duración.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 15,58 GB | 0,000678 | 97,91 % | 0,000487 | 98,37 % |
| Xylolabs MLX 4-bit (OBS) | 8,57 GB | 0,02209 | 92,37 % | 0,01109 | 95,12 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 24 GB para contexto de 8K en MacBook Pro o Mac mini.
- 36 GB o más: contexto completo de 32K en MacBook Pro.
- 48 GB: MacBook Pro o Mac mini con contexto de 32K.
- 64 GB: MacBook Pro o Mac Studio con contexto de 32K.
- 128 GB: Mac Studio con contexto de 32K.
- 256 GB: Mac Studio Ultra con contexto de 32K.
- Tamaño del repo: 15,6 GB; tamaño de la cuantización: 15,58 GB.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/phi-4-MLX-8bit --prompt "Hello"`).
- No compatible con GPUs NVIDIA ni con vLLM, llama.cpp, Ollama o TGI, al estar en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs phi-4-MLX-8bit | 8-bit afín g=64 | 15,58 GB | 0,000678 | 97,91 % | MIT |
| Xylolabs phi-4-MLX-4bit (OBS) | 4-bit OBS | 8,57 GB | 0,02209 | 92,37 % | MIT |
| microsoft/phi-4 (BF16) | Sin cuantizar | No disponible | Referencia | Referencia | MIT |

No hay disponibles en la información proporcionada comparativas con cuantizaciones GGUF o de otros autores del mismo modelo.

## Limitaciones y advertencias

- Exclusivo para Apple Silicon: el formato MLX no se puede ejecutar en GPUs NVIDIA ni en la mayoría de entornos de servidor Linux.
- La cuantización de 8 bits introduce una degradación mínima pero no nula (KL de 0,000678 frente a BF16).
- El contexto máximo práctico depende de la memoria unificada: con 24 GB solo se alcanzan 8K tokens, frente a los 32K de los equipos de 36 GB o más.
- No se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada.
- Los idiomas soportados no están documentados; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero debe respetarse la licencia del modelo base microsoft/phi-4.
- El recuento de parámetros no está verificado en el repositorio; no deben inferirse tamaños de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Variante 4-bit: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
