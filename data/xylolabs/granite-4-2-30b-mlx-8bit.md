# Xylolabs/granite-4.2-30b-MLX-8bit

## Resumen

Xylolabs/granite-4.2-30b-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo ibm-granite/granite-4.2-30b de IBM, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base es un transformer de 29.276.770.304 parametros (aproximadamente 29,3 mil millones) orientado a generacion de texto y conversacion, distribuido bajo licencia Apache 2.0. La cuantizacion emplea cuantizacion afin de 8 bits con grupo de tamano 64 y normas, escalas y sesgos en BF16, lo que reduce el peso del repositorio a 31,1 GB frente a los aproximadamente 58 GB que ocuparia la version BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 30 mil millones de parametros en equipos de consumo con memoria unificada de 48 GB o superior, sin GPU dedicada. La model card reporta una divergencia KL media de 0,004315 y un acuerdo top-1 del 97,45 % frente a la referencia BF16 sobre WikiText-2, y de 0,002718 y 97,95 % respectivamente sobre prosa reservada, lo que indica una degradacion muy contenida respecto al modelo original.

Xylolabs publica en paralelo una variante de 4 bits (granite-4.2-30b-MLX-4bit) calibrada con OBS basado en Hessiano, pensada para equipos con menos memoria. Esta ficha se centra en la variante de 8 bits, que es la que ofrece mayor fidelidad numerica al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-30b), cuantizado en MLX |
| Parametros totales | 29.276.770.304 (aproximadamente 29,3 mil millones) |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afin, grupo de 64, normas/escalas/sesgos en BF16; existe variante de 4 bits OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es ibm-granite/granite-4.2-30b, un transformer de aproximadamente 29,3 mil millones de parametros. Esta publicacion no entrena el modelo desde cero, sino que aplica cuantizacion post-entrenamiento: pesos en 8 bits con cuantizacion afin y grupo de 64, manteniendo en BF16 las normas, escalas y sesgos para preservar estabilidad numerica. El resultado se empaqueta en el formato nativo de MLX, lo que permite cargarlo directamente con la libreria mlx de Apple.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La model card solo documenta el proceso de cuantizacion y su evaluacion: divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y sobre un conjunto de prosa reservado. La variante de 4 bits se calibro con OBS basado en Hessiano, tecnica que la model card menciona como parte del lanzamiento inicial.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base granite-4.2-30b; no se detallan en la model card de la cuantizacion.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un MacBook Pro o Mac Studio con 48 GB o mas de memoria unificada, ofreciendo un asistente conversacional privado sin conexion a servicios externos.
- Generacion de codigo en el flujo de trabajo del desarrollador: integrar el modelo en editores o scripts locales para autocompletado y explicacion de codigo, aprovechando la ventana de 32K tokens para incluir varios ficheros de contexto.
- Procesamiento de documentos largos: resumir o extraer informacion de contratos, informes o articulos de hasta 32K tokens en una sola pasada, manteniendo los datos en el equipo.
- Prototipado de agentes conversacionales: usar el modelo como backend local de un chatbot multi-turno durante el desarrollo, antes de migrar a infraestructura de produccion, gracias a la fidelidad del 8 bits respecto a BF16.
- Evaluacion comparativa de cuantizaciones: emplear esta variante de 8 bits como referencia practica frente a la de 4 bits para medir el impacto de la cuantizacion en tareas propias, usando las metricas KL y top-1 publicadas como linea base.
- Investigacion en privacidad: desplegar el modelo en entornos air-gapped para experimentos con datos sensibles donde no se permite enviar informacion a APIs externas.
- Educacion y demostraciones: ejecutar demostraciones de LLM en portatiles Apple Silicon sin necesidad de GPU dedicada, con un coste de memoria de aproximadamente 31 GB de pesos.

## Benchmarks y rendimiento

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 31,11 GB | 0,004315 | 97,45 % | 0,002718 | 97,95 % |
| Xylolabs MLX 4-bit (OBS) | 21,52 GB | 0,053661 | 90,90 % | 0,031955 | 93,08 % |

Las metricas comparan cada cuantizacion contra la referencia BF16 del modelo base. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos de 8 bits ocupan 31,11 GB; con cache KV y overhead de ejecucion conviene disponer de al menos 48 GB de memoria unificada.
- Equipos recomendados segun la model card: MacBook Pro o Mac mini con 48 GB (contexto 32K), MacBook Pro o Mac Studio con 64 GB (32K), Mac Studio con 128 GB (32K) y Mac Studio Ultra con 256 GB (32K).
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma nativa, ya que el formato es MLX para Apple Silicon; para NVIDIA habria que recurrir al modelo base en otro formato.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Apple Silicon con memoria unificada de 48 GB o mas.
- Opciones de despliegue: libreria mlx (`mlx_lm.generate`, `mlx_lm.server`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/granite-4.2-30b-MLX-8bit | 29,3 B | 32K | MLX 8-bit | Apache 2.0 | KL 0,004315 en WikiText-2; 31,11 GB |
| Xylolabs/granite-4.2-30b-MLX-4bit | 29,3 B | 32K | MLX 4-bit | Apache 2.0 | KL 0,053661 en WikiText-2; 21,52 GB |
| ibm-granite/granite-4.2-30b (BF16) | 29,3 B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de fidelidad; aproximadamente 58 GB |

No se dispone de datos de benchmarks de tareas para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion respecto a BF16: la divergencia KL de 0,004315 y el acuerdo top-1 del 97,45 % en WikiText-2 implican que aproximadamente 1 de cada 40 tokens predichos difiere del modelo de referencia.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documenta una evaluacion especifica en la model card.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento adecuado fuera de los idiomas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ibm-granite/granite-4.2-30b.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin reconversion.
- El contexto maximo documentado es de 32K tokens en la tabla de hardware; no se especifica si el modelo base soporta ventanas mayores.
- La model card no detalla el proceso de calibracion de la variante de 8 bits mas alla de la cuantizacion afin con grupo de 64.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit/blob/main/BENCHMARKS.md
