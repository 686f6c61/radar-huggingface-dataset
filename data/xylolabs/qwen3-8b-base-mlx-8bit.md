# Xylolabs/Qwen3-8B-Base-MLX-8bit

## Resumen

Qwen3-8B-Base-MLX-8bit es una cuantizacion a 8 bits del modelo base Qwen/Qwen3-8B-Base, publicada por Xylolabs y empaquetada en el formato MLX para su ejecucion en Apple silicon. El modelo original es un transformer denso de 8.000 millones de parametros desarrollado por Alibaba Qwen, mientras que esta variante aplica cuantizacion de 8 bits con un peso total en disco de 8,70 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en equipos con memoria unificada de Apple (128 GB, 256 GB o 512 GB) mediante la libreria `mlx-lm`, con una perdida de fidelidad medida muy baja frente a la referencia BF16. Se trata, ademas, de un modelo base (no instruido), por lo que no incorpora alineamiento conversacional ni plantillas de chat propias y requiere ajuste fino o prompts especificos para tareas concretas.

El contexto declarado en la model card es de 32K tokens, la licencia es Apache-2.0 (heredada del modelo original) y el repositorio ocupa 8,7 GB. El modelo cuenta con 190 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B-Base), cuantizado a 8 bits para MLX |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B-Base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante 4-bit del mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 8,70 GB en disco |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B-Base, un transformer denso de 8.000 millones de parametros. Esta publicacion no reentrena el modelo: aplica cuantizacion de 8 bits sobre los pesos del modelo base y los empaqueta en el formato que consume `mlx-lm` sobre el framework MLX de Apple. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO; al tratarse de un modelo base, no incorpora alineamiento conversacional.

La innovacion tecnica destacable de esta variante es su fidelidad medida frente a la referencia BF16: la model card reporta una divergencia KL de 0,002972 en WikiText-2 (top-1 del 95,69 %) y de 0,001163 en held-out (top-1 del 97,73 %), frente a la variante 4-bit del mismo autor, que obtiene KL de 0,024076 y 0,015168 respectivamente. El modelo se ejecuta mediante `mlx-lm`, con el comando `mlx_lm.generate`. No se mencionan en la informacion disponible tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (sin lista declarada en la informacion disponible).
- Modelo base: no incorpora plantilla de chat ni alineamiento instruccional; requiere ajuste fino o prompting especifico para tareas de instruccion.
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base Qwen3-8B-Base, sin datos de benchmarks en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Contexto de 32K tokens segun la model card.

## Casos de uso

- Generacion de texto en local sobre Apple silicon: el modelo se ejecuta con `mlx-lm` en equipos con memoria unificada de 128 GB o superior, ocupando 8,70 GB en disco, lo que permite prototipar generacion de texto sin GPU dedicada.
- Ajuste fino (fine-tuning) como modelo base: al ser un modelo base sin alineamiento, es adecuado como punto de partida para adaptarlo a dominios concretos (juridico, medico, tecnico) con datasets propios.
- Completado de codigo y texto tecnico: el modelo base puede usarse para completar fragmentos de codigo o documentacion tecnica mediante prompts de continuacion.
- Evaluacion comparativa de cuantizacion: la model card incluye metricas de KL y top-1 frente a BF16 y frente a la variante 4-bit, lo que permite usar esta ficha para estudiar el compromiso entre tamano y fidelidad en pipelines de investigacion.
- Procesamiento de documentos largos: con 32K tokens de contexto, el modelo puede procesar articulos, informes o contratos extensos en una sola pasada para tareas de resumen o extraccion.
- Generacion de datos sinteticos: al ser un modelo base, puede utilizarse para generar corpus de texto para entrenamiento o aumento de datos en entornos controlados.
- Inferencia en entornos sin GPU NVIDIA: al estar empaquetado para MLX, permite desplegar inferencia en Macs con memoria unificada, evitando la dependencia de CUDA.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,70 GB | 0,002972 | 95,69 % | 0,001163 | 97,73 % |
| Xylolabs MLX 4-bit | 4,996857 GB | 0,024076 | 92,373 % | 0,015168 | 94,294 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,70 GB de pesos en disco para la variante 8-bit; el consumo en memoria en tiempo de ejecucion no esta detallado en la informacion proporcionada.
- GPU recomendadas: Apple silicon con memoria unificada de 128 GB, 256 GB o 512 GB, segun la tabla de la model card.
- Cabe en consumer GPU: no se indica compatibilidad con GPU NVIDIA en la informacion disponible; el formato MLX esta orientado a Apple silicon.
- Opciones de despliegue: `mlx-lm` sobre MLX (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8B | 32K | MLX, 8 bits (8,70 GB) | Apache-2.0 | Hugging Face (190 descargas) |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8B | 32K | MLX, 4 bits (4,996857 GB) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base | 8B | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |

La variante 8-bit ofrece mayor fidelidad (KL de 0,002972 frente a 0,024076 en WikiText-2) a cambio de casi el doble de tamano en disco que la 4-bit. El modelo base original en BF16 sirve como referencia de fidelidad, pero no esta empaquetado para MLX.

## Limitaciones y advertencias

- Es un modelo base: no tiene plantilla de chat ni alineamiento instruccional, por lo que no debe esperarse un comportamiento conversacional correcto sin ajuste fino o prompting especifico.
- No se dispone de informacion sobre sesgos conocidos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas en la informacion disponible.
- Limitaciones de contexto o idioma: el contexto declarado es de 32K tokens; no se ha detallado la lista de idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben revisar los cambios listados en `NOTICE`.
- El formato MLX limita el despliegue a Apple silicon; no hay soporte declarado para GPU NVIDIA en la informacion disponible.
- La model card no detalla el metodo exacto de cuantizacion ni los parametros de calibracion empleados.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit/blob/main/accuracy-by-size.csv
