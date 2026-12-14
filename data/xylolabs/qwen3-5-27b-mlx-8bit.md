# Xylolabs/Qwen3.5-27B-MLX-8bit

## Resumen

Qwen3.5-27B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs. El objetivo es ofrecer una version del modelo base optimizada para ejecucion en Apple Silicon mediante el framework MLX, con una perdida de calidad muy reducida respecto a la referencia en BF16. El paquete incluye tambien una variante de 4 bits con cuantizacion OBS para entornos con menos memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de aproximadamente 27.000 millones de parametros en equipos Mac con memoria unificada de 48 GB o superior, manteniendo una fidelidad de token top-1 del 98,40 % en WikiText-2 y del 98,67 % en prosa reservada, con una divergencia KL media de 0,003420 y 0,000993 respectivamente. El repositorio ocupa 28,6 GB y se distribuye bajo licencia Apache 2.0.

La model card no detalla la arquitectura interna del modelo base (transformer denso o MoE), el numero exacto de parametros ni la longitud de contexto nativa; unicamente se documenta el contexto practico recomendado por hardware, que es de 32K tokens en todas las configuraciones listadas. El pipeline declarado es text-generation y la libreria es mlx, con pesos en safetensors cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-27B; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible (el nombre indica 27B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (contexto practico documentado por hardware) |
| Tipos de cuantizacion | 8 bits afin (grupo g=64, normas/escalas/sesgos en BF16); variante 4 bits OBS disponible en otro repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado |

## Arquitectura y entrenamiento

Esta publicacion es una cuantizacion, no un entrenamiento desde cero. El modelo base es Qwen/Qwen3.5-27B (commit `81a287ca`), del que no se aportan detalles de arquitectura, composicion del dataset ni proceso de alineacion (RLHF/DPO) en la informacion disponible. La cuantizacion aplicada es de 8 bits con esquema afin y tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precision numerica en las capas sensibles.

La innovacion tecnica destacable es el proceso de cuantizacion de Xylolabs, que reporta metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,003420 y acuerdo top-1 del 98,40 % en WikiText-2, y 0,000993 / 98,67 % en un conjunto de prosa reservado. La variante de 4 bits (OBS) del mismo autor muestra una degradacion mayor (KL de 0,0212 en WikiText-2, top-1 del 94,28 %), lo que situa a la version de 8 bits como la opcion de mayor fidelidad dentro de la familia.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-27B, aunque la model card no las detalla explicitamente.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion nativa en Apple Silicon mediante MLX, con integracion directa en `mlx_lm`.

## Casos de uso

- Inferencia local en Mac con 48 GB o mas: ejecutar el modelo con `mlx_lm.generate` para prototipado y generacion de texto sin depender de la nube, aprovechando la ventana de 32K tokens documentada.
- Asistentes conversacionales de escritorio: desplegar un chatbot multi-turno en un MacBook Pro o Mac Studio con memoria unificada de 64 GB, manteniendo la conversacion en local por privacidad.
- Generacion de codigo en estaciones de trabajo Apple: usar el modelo como copiloto en editores o scripts locales, con la ventaja de no enviar codigo propietario a servicios externos.
- Procesamiento de documentos largos: aprovechar el contexto de 32K tokens para resumir o extraer informacion de contratos, informes o articulos en una sola pasada.
- Evaluacion comparativa de cuantizaciones: utilizar el par 8 bits / 4 bits del mismo autor para medir el impacto de la cuantizacion en tareas propias, con metricas de referencia ya publicadas (KL y top-1).
- Investigacion en eficiencia de inferencia: servir como caso de estudio de cuantizacion afin con grupo 64 y normas en BF16 sobre hardware Apple, comparando latencia y calidad frente a BF16.
- Desarrollo offline en entornos sin GPU dedicada: emplear Mac mini o Mac Studio como nodo de inferencia para tareas de generacion de texto de baja concurrencia.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 (publicadas por el autor):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,003420 | 98,40 % | 0,000993 | 98,67 % |
| Xylolabs MLX 4-bit (OBS) | 15,49 GB | 0,021178 | 94,28 % | 0,022542 | 94,14 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores miden fidelidad de cuantizacion, no capacidad del modelo.

## Requisitos de hardware

- Memoria unificada necesaria: 48 GB como minimo documentado para la variante de 8 bits; el repo ocupa 28,58 GB.
- Equipos compatibles segun el autor: MacBook Pro / Mac mini con 48 GB, MacBook Pro / Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K tokens.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. No se documenta soporte en CUDA.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere Apple Silicon con memoria unificada de 48 GB o mas.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3.5-27B-MLX-8bit`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-8bit | ~27B (no verificado) | 32K (practico) | 8 bits afin, g=64 | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3.5-27B-MLX-4bit | ~27B (no verificado) | 32K (practico) | 4 bits OBS | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3.5-27B (base) | ~27B (no verificado) | no disponible | BF16 | Apache 2.0 | Multiplataforma |

La comparativa se limita a la familia del mismo modelo base, ya que la informacion disponible no incluye datos de rendimiento en tareas que permitan contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU convencional sin conversion.
- Requiere al menos 48 GB de memoria unificada para la variante de 8 bits; por debajo de ese umbral hay que recurrir a la version de 4 bits.
- La cuantizacion introduce una degradacion medible: 98,40 % de acuerdo top-1 en WikiText-2 implica que aproximadamente 1,6 de cada 100 tokens predichos difieren de la referencia BF16.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir del nombre "27B".
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue concreto.
- Riesgo de alucinacion y sesgos: no documentados en la model card; son heredados del modelo base y deben evaluarse en el caso de uso concreto.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-27B por si anaden restricciones adicionales.
- No se documenta soporte de tool calling, agentes ni modo thinking; no asumir estas capacidades sin validacion previa.
- El repositorio tiene pocas descargas (118) y ningun "like", lo que reduce la validacion comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
