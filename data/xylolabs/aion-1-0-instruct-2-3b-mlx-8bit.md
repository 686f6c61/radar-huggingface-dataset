# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 8-bit es una cuantizacion en 8 bits para el framework MLX de Apple del modelo instructivo Aion 1.0 Instruct 2.3B, desarrollado originalmente por Microsoft. La ficha corresponde al repositorio publicado por Xylolabs, que ha convertido los pesos a formato MLX de 8 bits y ha anadido un puerto propio del codigo del modelo (`aion_instruct.py`) para que pueda ejecutarse con `mlx-lm` en hardware Apple Silicon.

El modelo resuelve el problema de ejecutar un LLM conversacional de 2.3B parametros en equipos Mac con memoria unificada, ofreciendo una ventana de contexto de 32K tokens y soporte para ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones). La cuantizacion a 8 bits reduce el repositorio a 2.43 GB con una divergencia KL media de 0.00047 frente a los pesos BF16 y un 98.96% de acuerdo top-1, lo que lo hace adecuado para despliegues locales en portatiles y estaciones de trabajo Mac.

Su relevancia actual radica en que permite inferencia de un modelo instructivo con contexto largo en hardware de consumo Apple sin necesidad de GPU dedicada, manteniendo una fidelidad numerica muy alta respecto al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer decoder-only por el tipo de modelo, pero no se detalla en la informacion proporcionada) |
| Parametros totales | 2.3B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante 4-bit publicada por el mismo autor |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Tamano del repositorio | 2.4 GB (2.43 GB segun la model card) |
| Modelo base | microsoft/Aion-1.0-Instruct-2.3B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. El nombre y el pipeline indican que se trata de un modelo de generacion de texto de tipo instructivo, y la model card menciona un fichero `aion_instruct.py` que actua como puerto MLX del codigo original del modelo, lo que sugiere una implementacion de transformer decoder-only con atencion causal, aunque no se confirma explicitamente.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras. La informacion disponible se centra en el proceso de cuantizacion: los pesos BF16 del modelo base de Microsoft se han convertido a MLX 8-bit, y se reporta una divergencia KL media de 0.00047 y un acuerdo top-1 del 98.96% frente a los pesos BF16 evaluados en float32 sobre chat retenido y WikiText-2. Como innovacion destacable del repositorio, se incluye el puerto MLX del codigo del modelo, que requiere `--trust-remote-code` para cargarse con `mlx-lm`.

## Capacidades

- Generacion de texto conversacional en modo instructivo.
- Razonamiento y respuesta a instrucciones en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Ventana de contexto de 32K tokens, adecuada para conversaciones multi-turno y documentos largos.
- Ejecucion local en hardware Apple Silicon mediante MLX.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con memoria unificada de 36 GB o superior, sin depender de servicios en la nube.
- Prototipado de aplicaciones de chat en espanol y otros idiomas europeos: al soportar es, de, pt, it y fr, sirve para validar flujos conversacionales multilingues antes de escalar a modelos mayores.
- Generacion de resumenes y analisis de documentos largos: la ventana de 32K permite procesar informes o articulos completos en una sola pasada en un MacBook Pro con chip M5 Max.
- Desarrollo de asistentes de soporte en entornos con requisitos de privacidad: al ejecutarse localmente con MLX, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.
- Educacion y experimentacion: investigadores pueden estudiar el efecto de la cuantizacion 8-bit frente a 4-bit usando las metricas KL y top-1 publicadas, con un coste de memoria de 2.43 GB.
- Integracion en pipelines de generacion de texto en macOS: mediante `mlx-lm` se puede automatizar la generacion de descripciones, respuestas o borradores en aplicaciones nativas de Apple.
- Evaluacion comparativa de cuantizaciones: el repositorio publica graficas de divergencia KL y acuerdo top-1 por tamano de fichero, util para decidir entre la variante 8-bit y 4-bit segun la memoria disponible.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a los pesos BF16, evaluadas en float32 sobre chat retenido y WikiText-2:

| Cuantizacion | Tamano | KL media (texto mixto) | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 2.43 GB | 0.00047 | 98.96% |
| Xylolabs MLX 4-bit | 1.639 GB | 0.01738 | 94.17% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2.43 GB para los pesos en 8-bit; la model card recomienda equipos con 36 GB o mas de memoria unificada para contexto de 32K, aunque el peso del modelo es mucho menor.
- GPU recomendadas: Apple Silicon con GPU de 32 o 40 nucleos (Mac Studio M5 Max, MacBook Pro 14-inch M5 Max), Mac Studio M5 Ultra de 80 nucleos.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no se documenta soporte para GPU NVIDIA en esta cuantizacion MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada) con `--trust-remote-code`; el modelo no esta pensado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Existe una variante 4-bit de 1.639 GB para equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Aion-1.0-Instruct-2.3B-MLX-8bit | 2.3B | 32K | MIT | MLX safetensors 8-bit | Hugging Face |
| Xylolabs Aion-1.0-Instruct-2.3B-MLX-4bit | 2.3B | 32K | MIT | MLX safetensors 4-bit | Hugging Face |
| microsoft/Aion-1.0-Instruct-2.3B (base) | 2.3B | 32K | MIT (segun el repo derivado) | BF16 | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de 2.3B no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- La cuantizacion 8-bit introduce una divergencia KL media de 0.00047 y un 1.04% de desacuerdo top-1 frente a BF16; en tareas sensibles a precision puede ser relevante.
- Requiere `--trust-remote-code` porque `mlx-lm` solo carga `aion_instruct.py` con esa opcion, lo que implica ejecutar codigo del repositorio.
- Solo es ejecutable en hardware Apple Silicon con MLX; no hay soporte documentado para CUDA, ROCm ni CPU generica en este formato.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones por idioma mas alla de los ocho soportados.
- La licencia MIT permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos agenticos complejos sin validacion adicional.
- El modelo tiene 2.3B parametros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Modelo base: microsoft/Aion-1.0-Instruct-2.3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
