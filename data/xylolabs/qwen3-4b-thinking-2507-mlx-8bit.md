# Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (framework MLX) del modelo Qwen/Qwen3-4B-Thinking-2507, un transformer de 4B parametros de la familia Qwen3 en su variante "Thinking" con fecha de corte 2507. Lo publica Xylolabs, un tercero que distribuye versiones cuantizadas del modelo base de Qwen (Alibaba) en 3, 4, 6 y 8 bits para ejecucion local en chips Apple M-series.

El modelo resuelve el problema de ejecutar un LLM con modo de razonamiento extendido (cadena de pensamiento) en equipos con memoria unificada limitada: la cuantizacion 8-bit reduce el peso del repositorio a 4,3 GB frente al BF16 de referencia, con una divergencia KL media de 0,001442 frente a BF16 en WikiText-2 y un 98,27 % de acuerdo en el token top-1. Esta pensado para desarrolladores que quieren inferencia local en macOS sin sacrificar casi nada de precision respecto al modelo original.

Es relevante ahora porque el ecosistema MLX permite aprovechar la GPU integrada de los Mac para inferencia con pesos cuantizados nativamente, y esta ficha ofrece datos objetivos de degradacion (KL y top-1) frente a BF16, algo poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizado en 8 bits para MLX |
| Parametros totales | 4B (modelo base Qwen3-4B-Thinking-2507; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); la familia Xylolabs ofrece tambien 3, 4 y 6 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Thinking-2507, un transformer denso de 4B parametros de la familia Qwen3, entrenado por Qwen (Alibaba) con un regimen de post-entrenamiento orientado a razonamiento extendido ("thinking"), en el que el modelo genera una cadena de pensamiento antes de la respuesta final. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden a la ficha del modelo base y no estan incluidos en la informacion disponible.

La innovacion de esta publicacion es la cuantizacion: Xylolabs aplica cuantizacion 8-bit compatible con MLX sobre los pesos BF16 del modelo base (commit 768f209d) y publica una evaluacion de fidelidad frente a BF16 en tres conjuntos (WikiText-2, chat y prosa reservada), midiendo divergencia KL media y acuerdo top-1. Segun la model card, la variante 8-bit mantiene 98,27 % de acuerdo top-1 en WikiText-2 y 98,65 % en chat, con una KL media de 0,001442 y 0,002618 respectivamente. No se documentan cambios en la arquitectura ni en el entrenamiento respecto al modelo original.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento multi-paso mediante modo "thinking" (etiquetas think): el modelo genera una cadena de razonamiento antes de responder.
- Resolucion de problemas matematicos y logicos derivados del entrenamiento de Qwen3.
- Generacion y comprension de codigo (capacidad heredada del modelo base Qwen3; no se detallan benchmarks en la informacion disponible).
- Soporte multilingue: no disponible en la informacion proporcionada (la model card no lista idiomas).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- Inferencia local en Apple Silicon mediante MLX (mlx-lm).

## Casos de uso

- Asistente de razonamiento local en macOS: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air de 16 GB con contexto de hasta 32K tokens, aprovechando el modo thinking para tareas de analisis que requieren pasos intermedios.
- Prototipado de aplicaciones de chat sin conexion: al pesar 4,3 GB y caber en un Mac de 16 GB, permite desarrollar y probar flujos conversacionales en local sin depender de API externas.
- Analisis de documentos largos: los 32K tokens de contexto permiten resumir o extraer informacion de contratos, informes o articulos completos en una sola pasada, siempre que la memoria unificada lo permita.
- Generacion de codigo asistida en el editor: integracion via mlx-lm en scripts o herramientas de desarrollo locales para autocompletado y explicacion de codigo, con la ventaja de no enviar codigo propietario a la nube.
- Educacion y tutoria: el modo thinking hace visible el razonamiento paso a paso, util para explicar problemas de matematicas o logica a estudiantes.
- Evaluacion comparativa de cuantizaciones: usar la tabla de KL y top-1 publicada para decidir entre la variante 8-bit (4,274 GB) y la 6-bit (3,269 GB) segun la memoria disponible y la tolerancia a degradacion.
- Inferencia en entornos con restricciones de red: despliegue en Mac mini o Mac Studio como servicio local para equipos de investigacion sin acceso a Internet.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,274 | 0,001442 | 98,27 % | 0,002618 | 98,65 % | 0,001809 | 97,86 % | - |
| Xylolabs MLX 6-bit | 3,269 | 0,003970 | 96,81 % | 0,004281 | 97,10 % | 0,004056 | 96,84 % | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,055407 | 88,86 % | 0,061059 | 89,20 % | 0,067007 | 87,63 % | - |
| Xylolabs MLX 3-bit | 2,061 | 0,101756 | 87,28 % | 0,104437 | 87,78 % | 0,087469 | 86,24 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: el repositorio ocupa 4,3 GB; segun la model card cabe en Mac con 16 GB de memoria unificada y contexto de 32K tokens.
- Hardware recomendado (segun la model card): MacBook Air / Mac mini 16 GB, MacBook Pro / Mac mini 24 GB, MacBook Pro 36 GB, MacBook Pro / Mac mini 48 GB, MacBook Pro / Mac Studio 64 GB, Mac Studio 128 GB, Mac Studio Ultra 256 GB.
- GPU: exclusivamente Apple Silicon (MLX); no es compatible con CUDA ni con GPU NVIDIA (A100, H100, RTX 4090) en el formato publicado.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit --prompt "Hello"`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4B | 32K | MLX 8-bit (4,274 GB) | Apache 2.0 | Hugging Face, 191 descargas |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit | 4B | 32K | MLX 6-bit (3,269 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4B | 32K | MLX 4-bit (2,318 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | No disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |

La variante 8-bit es la mas fiel al BF16 de la familia (KL 0,0014 frente a 0,0040 en 6-bit y 0,055 en 4-bit), a cambio de 1 GB adicional respecto a la 6-bit. El modelo base BF16 ofrece la maxima fidelidad pero requiere mas memoria y no esta optimizado para MLX.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: 98,27 % de acuerdo top-1 en WikiText-2 y 97,86 % en prosa reservada; no es identico al modelo BF16.
- Riesgo de alucinacion inherente al modelo base Qwen3-4B, agravado por el modo thinking, que puede producir cadenas de razonamiento largas con errores intermedios.
- La model card no lista los idiomas soportados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-Thinking-2507.
- Compatibilidad limitada a Apple Silicon y MLX; no hay pesos GGUF ni safetensors estandar para CUDA.
- El recuento de parametros no esta verificado y el dato de "4B" procede del nombre del modelo base.
- El modelo tiene 191 descargas y 0 likes: es una cuantizacion comunitaria con poca validacion externa.
- El contexto maximo de 32K esta indicado en la tabla de hardware; no se detalla si es el limite nativo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
