# Xylolabs/Phi-4-reasoning-plus-MLX-4bit

## Resumen

Phi-4-reasoning-plus-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria ml-explore/mlx-lm. El modelo base es un transformer de la familia Phi-4 orientado a razonamiento, y esta version cuantizada reduce el repositorio a 8,57 GB, lo que permite ejecutarlo en equipos Mac con memoria unificada desde 16 GB.

La cuantizacion emplea calibracion Hessian OBS con precision mixta (4-bit/6-bit/8-bit, affine con group size 64 y normas/escalas/sesgos en BF16). El autor reporta una divergencia KL de 0,019656 y una coincidencia top-1 del 93,26% frente a la referencia BF16 en WikiText-2, y de 0,011268 y 95,00% en prosa retenida.

Es relevante para desarrolladores que quieran ejecutar un modelo de razonamiento de la familia Phi-4 localmente en Mac sin GPU dedicada, con una perdida de precision acotada y medida frente a la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Phi-4 (familia phi3 en MLX), cuantizacion OBS de precision mixta |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K segun hardware (8K en equipos de 16 GB de memoria unificada) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta affine, group size 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-reasoning-plus, un transformer de la familia Phi-4 especializado en razonamiento. Esta publicacion no entrena un modelo nuevo: aplica una cuantizacion de 4 bits con calibracion Hessian OBS sobre la revision `69baf852` del modelo base, con precision mixta (4, 6 y 8 bits) y group size 64, manteniendo normas, escalas y sesgos en BF16. El repositorio ocupa 8,57 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. El autor publica una evaluacion de fidelidad de la cuantizacion frente a la referencia BF16: divergencia KL de 0,019656 y coincidencia top-1 del 93,26% en WikiText-2; 0,011268 y 95,00% en prosa retenida. Existe una variante hermana de 8 bits (Xylolabs/Phi-4-reasoning-plus-MLX-8bit) de 15,58 GB con KL de 0,000669 y top-1 del 98,35% en WikiText-2.

## Capacidades

- Generacion de texto y razonamiento (el modelo base es de la familia Phi-4-reasoning-plus, orientada a tareas de razonamiento).
- Conversacion multi-turno (pipeline `text-generation`, tags `conversational`).
- Ejecucion local en Apple Silicon via MLX (`mlx_lm.generate`).
- Cuantizacion de precision mixta con perdida de precision medida frente a BF16.
- Soporte de tool calling, function calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada para esta ficha.

## Casos de uso

- Razonamiento local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro o Mac Studio con 24 GB o mas de memoria unificada y 32K de contexto, sin GPU dedicada.
- Prototipado en portatil: usar la variante de 4 bits en un MacBook Air o Mac mini de 16 GB con contexto de 8K para pruebas de prompts de razonamiento antes de pasar a la variante de 8 bits.
- Evaluacion de cuantizacion: comparar la salida de esta version de 4 bits con la de 8 bits y con la referencia BF16 usando las metricas KL y top-1 publicadas.
- Despliegue en entornos sin CUDA: equipos Apple Silicon donde no hay acceso a GPUs NVIDIA ni a vLLM/TGI.
- Generacion de texto conversacional offline: integracion en herramientas locales de escritorio mediante la libreria MLX, sin dependencia de servicios en la nube.
- Investigacion reproducible: el autor publica `BENCHMARKS.md` y graficas de KL y top-1, lo que permite reproducir la evaluacion de fidelidad de la cuantizacion.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 (publicadas por el autor):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,57 GB | 0,019656 | 93,26% | 0,011268 | 95,00% |
| Xylolabs MLX 8-bit | 15,58 GB | 0,000669 | 98,35% | 0,000452 | 98,73% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 16 GB (8K de contexto), 24 GB (32K), 36 GB (32K), 48 GB (32K), 64 GB (32K), 128 GB (32K), 256 GB (32K), segun la tabla del autor.
- Equipos: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con Apple Silicon.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato es MLX para Apple Silicon.
- Despliegue: `mlx_lm.generate --model Xylolabs/Phi-4-reasoning-plus-MLX-4bit --prompt "Hello"`; libreria ml-explore/mlx-lm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Xylolabs/Phi-4-reasoning-plus-MLX-4bit | 8,57 GB | 8K-32K segun RAM | MIT | KL 0,019656 / top-1 93,26% (WikiText-2) |
| Xylolabs/Phi-4-reasoning-plus-MLX-8bit | 15,58 GB | 32K | MIT | KL 0,000669 / top-1 98,35% (WikiText-2) |
| microsoft/Phi-4-reasoning-plus (BF16) | No disponible | No disponible | MIT | Referencia de la cuantizacion |

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una perdida medible de fidelidad (KL 0,019656, top-1 93,26% en WikiText-2) frente a BF16; para tareas sensibles a precision conviene la variante de 8 bits.
- El contexto utilizable depende de la memoria unificada: 8K en equipos de 16 GB y 32K en equipos de 24 GB o mas.
- Solo ejecutable en Apple Silicon con MLX; no hay pesos GGUF ni safetensors estandar para CUDA.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos del modelo base: no disponibles en la informacion proporcionada.
- Licencia MIT; no se indican restricciones adicionales de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Variante 8 bits: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
