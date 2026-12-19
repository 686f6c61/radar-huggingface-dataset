# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit es una cuantizacion de 2 bits del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por NetProjects y empaquetada en formato MLX para Apple Silicon. El modelo base es un mixto de expertos (MoE) de 30.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenado por NVIDIA para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1 millon de tokens.

El build aplica la receta LayerFit v3 de NetProjects, que combina busqueda del rango de redondeo por grupo de pesos con realimentacion de error GPTQ. El resultado comprime el modelo a 11,5 GB y lo hace ejecutable en Macs de 18 GB de memoria unificada mediante la libreria estandar `mlx-lm`. Es relevante porque permite ejecutar localmente un MoE de 30B con contexto muy largo en hardware de consumo Apple, manteniendo una fidelidad al modelo original notablemente superior a la de una cuantizacion de 2 bits convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida transformer + Mamba (`nemotron_h`), 23 capas de expertos con 128 expertos cada una |
| Parametros totales | 30B (segun denominacion del modelo base) |
| Parametros activos | ~3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (modelo base) |
| Tipos de cuantizacion | 2-bit mixta: expertos en 2 bits, atencion/Mamba/experto compartido en 8 bits, embeddings y capa de salida en 8 bits, routers y normas en BF16 |
| Idiomas soportados | No disponible (la model card indica que el texto de calibracion incluye varios idiomas, pero no lista los idiomas soportados) |
| Licencia | OpenMDW 1.1 (`other`, `license_name: openmdw-1.1`) |
| Formato de pesos | MLX (`safetensors`), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `nemotron_h`, una hibrida que combina capas de atencion con capas Mamba (modelos de espacio de estados) dentro de un esquema de mezcla de expertos. Dispone de 23 capas de expertos con 128 expertos por capa, mas capas de atencion, Mamba y un experto compartido. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden al modelo base de NVIDIA y no se reproducen en esta ficha.

La innovacion de este build concreto es el metodo LayerFit v3: para cada grupo de pesos busca el rango de redondeo optimo ponderando la importancia de cada entrada sobre texto de calibracion, y aplica realimentacion de error GPTQ (Frantar et al., ICLR 2023) para corregir en los pesos siguientes el error introducido al redondear. Al haber 128 expertos por capa, cada experto se redondea sobre el texto que realmente se enruta hacia el, y se conserva el redondeo mas cercano al original en texto de validacion. El conjunto de calibracion mezcla respuestas del propio modelo, texto general, codigo y varios idiomas, incluido el conjunto de oMLX (Apache-2.0). Segun la model card, a igual tamano esto reduce la KL de 0,236 a 0,090 en respuestas propias y de 0,409 a 0,221 en documentos frente al redondeo independiente de cada peso.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento activado por defecto (etiquetas think; se desactiva con `enable_thinking=False`).
- Programacion agentica y generacion de codigo, segun el diseno del modelo base.
- Soporte de tool calling y function calling, con API compatible con OpenAI mediante `mlx_lm.server`.
- Razonamiento multi-paso y uso en flujos de agentes.
- Contexto muy largo (hasta 1M tokens en el modelo base), adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: la calibracion incluye varios idiomas, pero no se detalla la cobertura real.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo sin salir del equipo, aprovechando el soporte de tool calling para invocar herramientas de compilacion o pruebas desde `mlx_lm.server`.
- Agente autonomo de multiples pasos en portatil: con 3B parametros activos y contexto de hasta 1M tokens, es viable mantener trazas largas de razonamiento y llamadas a herramientas en una sesion local.
- Analisis de documentacion tecnica extensa: la ventana de contexto permite cargar manuales o repositorios completos; la model card reporta KL de 0,221 en documentos para este build.
- Atencion al cliente automatizada en local: conversaciones multi-turno con historial largo y baja huella de memoria (13,5 GB de pico medido), sin depender de la nube.
- Prototipado de pipelines de IA en Apple Silicon: sirve para validar prompts, plantillas de chat y flujos de tool calling antes de desplegar en infraestructura mayor.
- Evaluacion de cuantizacion y comparativas: util como referencia para medir el impacto de 2 bits frente a builds de 3 o 4 bits del mismo modelo en tareas de razonamiento (GSM8K 47/50 en este build).
- Generacion asistida de codigo en entornos con restricciones de conectividad: al ejecutarse con `mlx-lm` localmente, no requiere acceso a red.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos el 19 de diciembre de 2026 en un MacBook Pro M5 Max (128 GB) frente a los pesos BF16 de NVIDIA ejecutados en MLX, sobre texto no usado para construir los builds:

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 | 17,2 GB |
| LayerFit 2.5-bit | 13,4 GB | 93,7% | 85,8% | 0,046 | 0,142 | 47/50 | 15,4 GB |
| LayerFit 2-bit (este build) | 11,5 GB | 91,2% | 81,9% | 0,090 | 0,221 | 47/50 | 13,5 GB |
| Plain 2-bit, mismo tamano | 11,5 GB | 85,7% | 74,8% | 0,236 | 0,409 | 39/50 | 13,5 GB |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 13,5 GB de pico medidos en las pruebas de la model card; el autor recomienda un Mac de 18 GB o mas para este build.
- GPU recomendadas: Apple Silicon con 18 GB o mas de memoria unificada (los datos de rendimiento se midieron en un MacBook Pro M5 Max de 128 GB).
- No es ejecutable en GPU NVIDIA/AMD con CUDA: el formato es MLX y requiere Apple Silicon. Para llama.cpp existe una version GGUF publicada por el mismo autor.
- Despliegue: `mlx-lm` (chat, generacion y servidor con API compatible con OpenAI). No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Build | Tamano | Mismo siguiente token (respuestas propias) | KL respuestas propias | GSM8K | Memoria pico | Licencia |
|---|---|---|---|---|---|---|
| LayerFit 2-bit (este build) | 11,5 GB | 91,2% | 0,090 | 47/50 | 13,5 GB | OpenMDW 1.1 |
| Plain 2-bit, mismo tamano | 11,5 GB | 85,7% | 0,236 | 39/50 | 13,5 GB | OpenMDW 1.1 |
| LayerFit 2.5-bit | 13,4 GB | 93,7% | 0,046 | 47/50 | 15,4 GB | OpenMDW 1.1 |
| LayerFit 3-bit | 15,2 GB | 95,2% | 0,026 | 47/50 | 17,2 GB | OpenMDW 1.1 |
| LayerFit 4-bit | 18,9 GB | 96,7% | 0,012 | 46/50 | 20,8 GB | OpenMDW 1.1 |

Otras alternativas publicadas del mismo modelo base: `dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e` (18,9 GB, 96,7% en respuestas propias, KL 0,012) y `masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e` (15,2 GB, 94,7% en respuestas propias, KL 0,032). No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 2 bits introduce perdida de fidelidad medible: KL de 0,090 en respuestas propias y 0,221 en documentos frente al BF16, y un 8,8% de discrepancias en el siguiente token en respuestas propias.
- El modelo base incluye notas de sesgo, explicabilidad, privacidad y seguridad de NVIDIA que se redistribuyen con este build; deben revisarse antes de uso en produccion.
- La licencia OpenMDW 1.1 es una licencia `other`; conviene verificar sus terminos para uso comercial antes de desplegar.
- El modelo esta empaquetado exclusivamente para MLX/Apple Silicon; no es directamente utilizable en infraestructura CUDA sin recurrir a otra conversion.
- El modo de pensamiento esta activado por defecto, lo que incrementa el numero de tokens generados y la latencia si no se desactiva explicitamente.
- No se detalla la cobertura multilingue real ni los idiomas soportados.
- No hay datos de benchmarks estandar (MMLU, HumanEval) ni de latencia/throughput publicados para este build.
- El recuento de parametros no esta verificado en la ficha de Hugging Face; el tamano de 30B/3B procede de la denominacion del modelo base.
- Build publicado por NetProjects, no afiliado a NVIDIA; la trazabilidad de la cuantizacion depende del repositorio del autor.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build LayerFit 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Version GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Codigo original de GPTQ: https://github.com/IST-DASLab/gptq
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Build oQ4e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ3.5e de masaomi346: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- NetProjects: https://netprojects.com
