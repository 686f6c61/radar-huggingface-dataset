# Xylolabs/Kolibri-1.1-MLX-4bit

## Resumen

Kolibri-1.1-MLX-4bit es una conversion a 4 bits del modelo Aleph-Alpha/Kolibri-1.1 realizada por Xylolabs para el framework MLX de Apple. Se trata de un modelo de generacion de texto con arquitectura MoE (mixture of experts) orientado a conversacion multilingue en aleman e ingles, y su proposito principal es reducir el peso en disco y memoria del modelo original (43,61 GB en 4 bits) para que pueda ejecutarse en hardware Apple Silicon con memoria unificada.

El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato MLX (safetensors con cuantizacion propia de MLX), pensado para usarse con `mlx-lm`. La model card incluye mediciones de fidelidad numerica frente al original en FP8/BF16 (divergencia KL y tasa de acuerdo top-1 en distintos conjuntos: WikiText-2, chat, held-out y aleman), lo que permite evaluar la perdida por cuantizacion antes de desplegarlo.

Es relevante porque permite ejecutar un modelo MoE de gran tamano con 256K tokens de contexto en un Mac Studio con 64 GB de memoria unificada, manteniendo un acuerdo top-1 del 90-92% frente a la referencia BF16 en las cuatro metricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); arquitectura base no detallada en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 256K (segun tabla de memoria de la model card) |
| Tipos de cuantizacion | 4-bit (esta variante); disponible tambien 8-bit en `Xylolabs/Kolibri-1.1-MLX-8bit` |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); peso de repositorio: 43,6 GB |
| Libreria | mlx-lm (version probada: 0.32.2) |
| Modelo base | Aleph-Alpha/Kolibri-1.1 (relacion: quantized) |
| Fecha de creacion | 26 de noviembre de 2026 |
| Ultima actualizacion | 27 de diciembre de 2026 |
| Descargas | 1127 |
| Likes | 2 |

## Arquitectura y entrenamiento

La model card solo indica que el modelo base es un MoE y que esta variante es una conversion cuantizada a 4 bits del original `Aleph-Alpha/Kolibri-1.1`. El trabajo de Xylolabs consiste en la conversion y cuantizacion con su libreria `tensix-bfp-gptq`, no en el entrenamiento. No se detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento.

La unica informacion tecnica numerica publicada son las mediciones de fidelidad de cuantizacion frente a un BF16 GGUF desprocedente del FP8 original, con cuatro conjuntos de evaluacion (WikiText-2, chat, held-out y aleman), reportando divergencia KL y tasa top-1.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento y generacion de codigo (capacidades inferidas del pipeline `text-generation`/`conversational`; no se detallan benchmarks).
- Ventana de contexto muy amplia: hasta 256K tokens segun la model card.
- Ejecucion local en Apple Silicon via `mlx-lm`.
- Compatible con los flujos `mlx_lm.generate` y `mlx_lm.chat`.
- Soporte de agentes mediante el prompt "Slowstart for humans" para inicializar agents de programacion sobre el modelo.
- Tool calling / function calling: no disponible en la informacion.
- Modo de razonamiento explicito ("thinking"): no disponible en la informacion.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional local en aleman: el modelo cubre aleman e ingles y ofrece 256K de contexto, por lo que puede gestionar conversaciones largas en un Mac sin depender de APIs externas.
- Procesamiento de documentos extensos: con 256K tokens de ventana, puede resumir o responder preguntas sobre manuales, contratos o informes en aleman sin trocear en exceso.
- Desarrollo local en Apple Silicon: uso con `mlx_lm.chat` para prototipar prompts y comparar comportamiento frente a la variante 8-bit antes de desplegar.
- Integracion en agentes de programacion: la model card propone un prompt de arranque para que un coding agent cargue el modelo con `mlx-lm` y ejecute tareas de generacion de texto o codigo.
- Analisis de corpus en investigacion: las mediciones KL/top-1 sobre WikiText-2 y conjuntos held-out permiten justificar la variante 4-bit frente a la 8-bit en funcion del presupuesto de memoria y la tolerancia a degradacion.
- Chat de produccion interno para equipos hispanohablantes que trabajen con contenido en aleman/ingles: el modelo cubre las dos lenguas nativas y puede integrarse como backend de un asistente interno en entorno controlado.

## Benchmarks y rendimiento

La model card publica mediciones de fidelidad de cuantizacion frente a un BF16 GGUF desprocedente del FP8 original:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Aleman KL | Aleman top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kolibri-1.1 MLX 4-bit (esta) | 43,61 GB | 0,049350 | 91,22% | 0,041060 | 92,37% | 0,047258 | 90,35% | 0,036535 | 91,77% |
| Kolibri-1.1 MLX 8-bit | 79,85 GB | 0,037269 | 92,941% | 0,030178 | 94,039% | 0,034909 | 92,490% | 0,024459 | 93,471% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada: Mac Studio M5 Max con 64 GB de memoria unificada para la variante 4-bit (43,6 GB de pesos) con contexto completo de 256K. La 8-bit requiere 96 GB o mas (79,9 GB de pesos).
- En hardware Apple Silicon con menos de 64 GB de memoria unificada no cabe la variante 4-bit completa con contexto de 256K.
- GPU NVIDIA/AMD: no disponible; el formato MLX esta orientado a Apple Silicon y `mlx-lm`.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada en la model card); `mlx_lm.generate` y `mlx_lm.chat`. Otros runners (vLLM, llama.cpp, Ollama, TGI) no estan soportados directamente porque los pesos estan en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | Fidelidad top-1 WikiText-2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Kolibri-1.1 MLX 4-bit | 43,61 GB | 256K | 91,22% | Apache 2.0 | Hugging Face (esta ficha) |
| Kolibri-1.1 MLX 8-bit | 79,85 GB | 256K | 92,941% | Apache 2.0 | Hugging Face (`Xylolabs/Kolibri-1.1-MLX-8bit`) |
| Aleph-Alpha/Kolibri-1.1 (original) | no disponible | no disponible | referencia | Apache 2.0 (segun el modelo base) | Hugging Face |

No hay informacion sobre otros modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Perdida por cuantizacion: la variante 4-bit reduce el tamano a 43,6 GB pero empeora la fidelidad frente al 8-bit en todas las metricas (por ejemplo, WikiText-2 top-1 pasa de 92,941% a 91,22%). No es intercambiable con el original sin validar en el caso de uso concreto.
- Cobertura linguistica limitada a aleman e ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se detalla en la model card; como en cualquier modelo de lenguaje generativo debe validarse en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero se deben respetar los terminos de la model card del modelo base (`Aleph-Alpha/Kolibri-1.1`) y el aviso `NOTICE` que acredita al modelo fuente.
- Ejecucion restringida: `--trust-remote-code` es necesario segun los ejemplos de la model card, lo que implica ejecutar codigo remoto del autor; conviene revisar el codigo antes de su uso en entornos productivos.
- La model card esta en ingles y su mensaje principal esta orientado a usuarios de Apple Silicon; no incluye guias para despliegue en GPU o clusteres.
- La model card esta en ingles y su mensaje principal esta orientado a usuarios de Apple Silicon; no incluye guias para despliegue en GPU o clusteres.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kolibri-1.1-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Libreria de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks (dentro del repo): BENCHMARKS.md
