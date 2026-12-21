# Xylolabs/granite-3.0-8b-base-MLX-4bit

## Resumen

`Xylolabs/granite-3.0-8b-base-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo base `ibm-granite/granite-3.0-8b-base` de IBM, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo original es un transformer decoder-only de 8.000 millones de parametros entrenado por IBM con licencia Apache 2.0, y esta version lo adapta al framework MLX de Apple mediante una cuantizacion mixta de 4, 6 y 8 bits con calibracion Hessian OBS (grupo de 64, normas, escalas y sesgos en BF16).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en Macs con 16 GB de memoria unificada manteniendo una ventana de contexto de 32.000 tokens, algo inviable con los pesos en BF16. El autor reporta una divergencia KL media de 0,0249 y una coincidencia top-1 del 92,05 % frente a la referencia BF16 en WikiText-2, con un tamano de repositorio de 6,0 GB.

Al tratarse de una cuantizacion de un modelo *base* (no instruct), no incorpora plantilla de chat ni ajuste por instrucciones: su uso natural es la continuacion de texto, el fine-tuning posterior y la evaluacion de modelos, no la conversacion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base de IBM Granite 3.0) |
| Parametros totales | 8B (segun el nombre del modelo base; recuento sin verificar en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8-bit, affine, grupo g=64, OBS Hessian; normas/escalas/sesgos en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-3.0-8b-base`, un transformer decoder-only denso de 8.000 millones de parametros. Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento en MLX con calibracion Hessian OBS, asignando precision mixta (4, 6 y 8 bits) por capa y manteniendo normas, escalas y sesgos en BF16 para limitar la degradacion. El grupo de cuantizacion es de 64 elementos.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF/DPO) ni sobre innovaciones tecnicas del modelo base mas alla de lo que indica su nombre y arquitectura. El autor publica una evaluacion de fidelidad frente a la referencia BF16 en WikiText-2 y prosa reservada, que es el unico dato tecnico de calibracion disponible.

## Capacidades

- Generacion de texto autoregresiva (modelo base, sin ajuste por instrucciones).
- Continuacion de texto y *few-shot prompting* clasico.
- Punto de partida para fine-tuning supervisado y ajuste por instrucciones.
- Evaluacion comparativa de tecnicas de cuantizacion (el autor publica metricas KL y top-1).
- Ejecucion local en Apple Silicon mediante MLX (`mlx_lm.generate`).
- Ventana de contexto de 32K tokens segun la tabla de hardware.
- No dispone de plantilla de chat, tool calling, modo de razonamiento ni capacidades multimodales en esta version.

## Casos de uso

- **Fine-tuning en Mac local**: usar el modelo 4-bit como base para ajuste ligero (LoRA/QLoRA) sobre tareas de dominio en un Mac con 16-24 GB de memoria unificada, aprovechando que el checkpoint ocupa 6,0 GB.
- **Evaluacion de cuantizacion**: comparar la fidelidad de esta cuantizacion 4-bit frente a la version 8-bit del mismo autor (`Xylolabs/granite-3.0-8b-base-MLX-8bit`) usando las metricas KL y top-1 publicadas como referencia.
- **Prototipado de aplicaciones de texto en Apple Silicon**: integrar el modelo via `mlx_lm` en scripts de generacion de texto, resumen o extraccion para validar ideas antes de escalar a un servidor.
- **Generacion de texto con contexto largo**: procesar documentos de hasta 32K tokens (informes, articulos, contratos) para tareas de continuacion o analisis en un portatil Mac.
- **Investigacion de tecnicas de cuantizacion**: reproducir el pipeline Hessian OBS y la evaluacion KL/top-1 del autor para estudiar el impacto de la precision mixta en modelos de 8B.
- **Generacion de datos sinteticos en local**: producir texto de entrenamiento o ejemplos *few-shot* sin depender de APIs externas, con coste cero de inferencia y privacidad total.
- **Benchmarking de hardware Apple**: medir throughput y latencia de MLX en distintos chips (M1 a M4 Ultra) con un modelo de tamano representativo de 8B.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 (divergencia KL media y coincidencia top-1):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 5,99 GB | 0,024944 | 92,05 % | 0,020731 | 91,77 % |
| Xylolabs MLX 8-bit | 8,68 GB | 0,0008088 | 98,28 % | 0,0009477 | 98,11 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: el checkpoint ocupa 5,99 GB en disco; en inferencia se necesita ademas el KV cache para el contexto. El autor indica que cabe en 16 GB de memoria unificada con contexto de 32K.
- **Macs compatibles (segun el autor)**: MacBook Air y Mac mini con 16 GB; MacBook Pro y Mac mini con 24, 36 y 48 GB; MacBook Pro y Mac Studio con 64 GB; Mac Studio con 128 GB; Mac Studio Ultra con 256 GB. Todos con contexto de 32K.
- **GPU**: no aplica en el sentido convencional; MLX esta disenado para Apple Silicon (unified memory). No se reporta soporte para GPU NVIDIA en esta publicacion.
- **Cabe en consumer**: si, en cualquier Mac con 16 GB o mas de memoria unificada.
- **Opciones de despliegue**: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/granite-3.0-8b-base-MLX-4bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-MLX-4bit | 8B | 32K | 4-bit mixto MLX | Apache 2.0 | Hugging Face, 183 descargas |
| Xylolabs/granite-3.0-8b-base-MLX-8bit | 8B | 32K | 8-bit MLX | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.0-8b-base | 8B | 32K (segun base) | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas (MMLU, HumanEval, etc.) para comparar con alternativas de otros autores; la comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- **Modelo base, no instruct**: no incluye plantilla de chat ni ajuste por instrucciones; no debe usarse directamente como asistente conversacional sin fine-tuning previo.
- **Degradacion por cuantizacion**: la cuantizacion 4-bit reduce la coincidencia top-1 al 92,05 % en WikiText-2 frente al 98,28 % de la version 8-bit; para tareas sensibles a la precision conviene evaluar la 8-bit.
- **Solo Apple Silicon**: el formato MLX no es portable a GPU NVIDIA ni a CPU convencional sin conversion; no se mencionan alternativas GGUF en esta publicacion.
- **Riesgo de alucinacion**: al ser un modelo base sin alineamiento, la generacion puede derivar en contenido factuamente incorrecto o incoherente, especialmente con prompts abiertos.
- **Idiomas no especificados**: la model card no declara idiomas soportados; no se puede asumir buen rendimiento multilingue sin evaluacion propia.
- **Sesgos**: no se documentan sesgos conocidos en la informacion proporcionada; el modelo base de IBM puede heredar sesgos de su dataset de entrenamiento.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar las condiciones del modelo base original de IBM para confirmar compatibilidad.
- **Recuento de parametros sin verificar**: el repositorio advierte que el recuento de parametros no esta verificado; el tamano de 8B se infiere del nombre del modelo base, no de los pesos.
- **Descargas bajas**: 183 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion independiente de las metricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
