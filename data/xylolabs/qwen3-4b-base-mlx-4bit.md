# Xylolabs/Qwen3-4B-Base-MLX-4bit

## Resumen

Qwen3-4B-Base-MLX-4bit es una cuantizacion de 4 bits del modelo base Qwen3-4B-Base de Alibaba Qwen, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple (Apple Silicon). No se trata de un modelo nuevo, sino de una version comprimida de los pesos originales que reduce el tamano del repositorio a 2,5 GB (frente a los aproximadamente 8 GB en bfloat16) manteniendo una fidelidad alta respecto al modelo de referencia.

El modelo subyacente, Qwen3-4B-Base, es un transformer denso de 4.022 millones de parametros con licencia Apache-2.0. Al ser la variante "Base", no ha pasado por fases de alineacion tipo RLHF/DPO, por lo que es un modelo de continuacion de texto y no un asistente conversacional afinado, aunque la model card lo etiqueta como "conversational" en la pipeline.

La relevancia de esta publicacion esta en su estrategia de cuantizacion: no es un simple redondeo a 4 bits, sino una cuantizacion afin de precision mixta asignada mediante un problema de mochila (knapsack) guiado por sensibilidad de Fisher, con optimizacion OBS de Hessiana completa en dos pasadas. El autor reporta reducciones de divergencia KL de entre el 64 % y el 67 % respecto a su primera version de 4 bits, y resultados mejores que un Q4_K_M de tamano equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits afin de precision mixta (4/6/8 bits por capa, grupo 32/64); escalas y normas en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B-Base original: un transformer denso de 4.022 millones de parametros. Esta ficha no dispone de los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de alineacion), por lo que no se pueden aportar cifras concretas al respecto; consultese la model card de Qwen/Qwen3-4B-Base para esos datos.

La innovacion tecnica de esta publicacion esta integrada en el proceso de cuantizacion, no en el entrenamiento. Los pesos se comprimen con cuantizacion afin de precision mixta: los embeddings atados quedan a 6 bits con grupo 64, y las 252 proyecciones lineales del decodificador se distribuyen en 171 a 4 bits grupo 64, 6 a 4 bits grupo 32, 63 a 6 bits grupo 64 y 12 a 8 bits grupo 64. La asignacion de bits por capa se resuelve como un problema de mochila ponderado por la sensibilidad de Fisher de cada capa. La optimizacion usa OBS (Optimal Brain Surgeon) con Hessiana completa en dos pasadas, seguida de un reajuste (refit) de escalas y sesgos. El resultado es un paquete de 2,48 GB.

## Capacidades

- Generacion de texto y continuacion de secuencias, al ser un modelo base sin alineacion conversacional.
- Razonamiento y conocimiento general heredados del Qwen3-4B-Base.
- Capacidad de codigo y matematicas propia del modelo base (no se aportan cifras especificas).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo de razonamiento (thinking), vision ni audio en esta variante.
- Ejecucion local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: permite cargar un modelo de 4B en memoria unificada con un peso de 2,48 GB, ideal para experimentar con generacion de texto sin GPU dedicada.
- Continuacion de texto y autocompletado en aplicaciones de escritorio: el modelo base es adecuado para tareas de prediccion de texto donde no se requiere formato conversacional.
- Generacion de codigo en entornos locales: al derivar de Qwen3-4B-Base, puede emplearse para sugerencias de codigo en editores o scripts, con la ventaja de no requerir conexion a la nube.
- Investigacion sobre cuantizacion: sirve como referencia practica para estudiar el impacto de la precision mixta y la optimizacion OBS en la fidelidad de un modelo comprimido, comparando KL y top-1 frente a BF16.
- Fine-tuning ligero o evaluacion de tecnicas de adaptacion sobre pesos cuantizados en MLX, para pipelines de investigacion en hardware Apple.
- Despliegue de bajo consumo en dispositivos: al reducir el peso a 2,48 GB, es viable en equipos con memoria unificada limitada para tareas de generacion offline.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad de cuantizacion frente a BF16 (Qwen/Qwen3-4B-Base@906bfd4b), medidas en WikiText-2 (80 fragmentos) y texto reservado (40 fragmentos):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Texto reservado KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,27 GB | 0,001638 | 97,18 % | 0,001325 | 97,52 % |
| MLX 4-bit | 2,48 GB | 0,024561 | 91,70 % | 0,019352 | 93,04 % |

El autor indica que esta version de 4 bits reduce la KL de WikiText-2 un 64,2 % y la de texto reservado un 66,8 % respecto a su primera release de 4 bits, y que es un 39,8 % y un 46,5 % inferior a un Q4_K_M del mismo modelo (2,50 GB). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon (MLX): el paquete ocupa 2,48 GB, por lo que cabe en equipos con memoria unificada de 8 GB o superior, con margen para el contexto.
- No esta pensado para GPU NVIDIA/AMD ni para CUDA; requiere el framework MLX.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), con soporte de carga directa desde el Hub.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,02 B | no disponible | 4 bits mixta (2,48 GB) | Apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,02 B | no disponible | 8 bits (4,27 GB) | Apache-2.0 | MLX safetensors |
| Qwen/Qwen3-4B-Base (BF16) | 4,02 B | no disponible | bfloat16 | Apache-2.0 | safetensors |

La comparacion con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo base sin alineacion, no esta optimizado para seguir instrucciones ni para mantener conversaciones; puede producir salidas incoherentes en formato de chat.
- La cuantizacion a 4 bits introduce perdida de fidelidad: la KL frente a BF16 es de 0,0246 en WikiText-2 y el top-1 baja al 91,70 %, por lo que no es equivalente al modelo original.
- Riesgo de alucinacion inherente a un modelo de 4B sin fases de alineacion.
- Limitaciones de idioma no documentadas; no se garantiza un rendimiento multilingue equilibrado.
- Dependencia exclusiva del ecosistema MLX/Apple Silicon: no es desplegable en CUDA sin conversion adicional.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y el archivo NOTICE con los cambios realizados.
- No se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
