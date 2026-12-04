# Xylolabs/Phi-4-reasoning-MLX-4bit

## Resumen

Phi-4-reasoning-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (framework MLX) del modelo microsoft/Phi-4-reasoning, realizada por Xylolabs. El modelo base es un transformer denso de aproximadamente 14.660 millones de parametros orientado a tareas de razonamiento, desarrollado originalmente por Microsoft Research. Esta version comprime los pesos a 4 bits mediante calibracion Hessian OBS (Optimal Brain Surgeon) con precision mixta (4/6/8 bits) y grupos de cuantizacion de 64 elementos, reduciendo el repositorio a 8,57 GB frente a los 15,58 GB de la variante de 8 bits.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de casi 15B parametros en ordenadores Mac con memoria unificada desde 16 GB, algo imposible con los pesos en BF16. La model card reporta una divergencia KL media de 0,016709 en WikiText-2 y una concordancia top-1 del 93,70% frente a la referencia BF16, lo que indica una degradacion medible pero contenida respecto al modelo original.

El modelo hereda la licencia MIT del modelo base y esta pensado para generacion de texto y conversacion con capacidad de razonamiento extendido. No se dispone de informacion sobre idiomas soportados en la model card ni en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `phi3`), modelo base microsoft/Phi-4-reasoning |
| Parametros totales | 14.659.507.200 (~14,66B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K tokens segun hardware (8K en equipos de 16 GB de memoria unificada) |
| Tipos de cuantizacion | 4-bit con precision mixta 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 (OBS/Hessian) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Tamano del repositorio | 8,57 GB (4-bit) frente a 15,58 GB (8-bit) |
| Commit del modelo base | `1de18ec9` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Phi-4-reasoning de Microsoft, un transformer denso de tipo decoder-only identificado con el tag `phi3`. Esta version no introduce cambios arquitectonicos: es una cuantizacion post-entrenamiento del checkpoint original, por lo que conserva la estructura de capas, el vocabulario y el esquema de atencion del modelo base. El proceso de cuantizacion aplica calibracion Hessian OBS (Optimal Brain Surgeon) para decidir la asignacion de bits por capa, combinando precision de 4, 6 y 8 bits segun la sensibilidad de cada matriz de pesos, con grupos affine de 64 elementos y normas, escalas y sesgos mantenidos en BF16.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original de Phi-4-reasoning (numero de tokens, composicion, fases de RLHF/DPO o innovaciones como decodificacion especulativa). La model card de esta cuantizacion unicamente documenta el procedimiento de compresion y la evaluacion de fidelidad: divergencia KL media y concordancia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, con los valores ya citados (KL 0,016709 y top-1 93,70% en WikiText-2; KL 0,009729 y top-1 95,21% en prosa reservada).

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento extendido: el modelo base Phi-4-reasoning esta disenado para tareas que requieren cadenas de razonamiento largas (la model card no detalla el uso de etiquetas think en esta version cuantizada).
- Razonamiento matematico y logico, heredado del modelo base.
- Generacion y comprension de codigo, heredado del modelo base (sin validacion especifica en esta cuantizacion).
- Capacidad multilingue: no documentada en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la model card de esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente para esta version.
- Ejecucion local en Apple Silicon mediante `mlx_lm`, con contexto configurable segun memoria unificada.

## Casos de uso

- Asistente de razonamiento en local para desarrolladores: ejecutar el modelo con `mlx_lm.generate` en un MacBook con 24 GB o mas permite disponer de un asistente de casi 15B parametros sin conexion a servicios externos, util para prototipado y trabajo con datos sensibles.
- Analisis de documentos largos en portatil: con contexto de hasta 32K tokens en equipos de 32 GB o mas, el modelo puede resumir y razonar sobre informes tecnicos o legales extensos sin salir del dispositivo.
- Resolucion de problemas matematicos paso a paso: el origen Phi-4-reasoning lo hace adecuado para tareas de razonamiento matematico donde se requiere justificar cada paso, con la salvedad de la degradacion por cuantizacion.
- Generacion de codigo en entornos air-gapped: al ejecutarse completamente en local, encaja en flujos de desarrollo con restricciones de confidencialidad donde no se permite enviar codigo a APIs externas.
- Educacion y tutoria interactiva: conversaciones multi-turno con explicaciones razonadas, desplegables en aulas o entornos sin conectividad.
- Evaluacion comparativa de cuantizaciones: el par 4-bit/8-bit del mismo autor y la metrica KL publicada permiten a investigadores medir el impacto real de la compresion en sus propias tareas antes de fijar una variante en produccion.
- Prototipado rapido en Mac mini o Mac Studio como servidor local de inferencia para equipos pequenos, aprovechando la memoria unificada de 48-128 GB para servir el modelo con contexto completo.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 15,58 GB | 8,57 GB |
| WikiText-2 KL media | 0,000518 | 0,016709 |
| WikiText-2 top-1 | 98,29% | 93,70% |
| Prosa reservada KL media | 0,000409 | 0,009729 |
| Prosa reservada top-1 | 98,58% | 95,21% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para la variante 4-bit con contexto de 8K (MacBook Air, Mac mini).
- 24 GB o mas: contexto de hasta 32K (MacBook Pro, Mac mini).
- 36, 48, 64, 128 y 256 GB: contexto de 32K segun la tabla del autor (MacBook Pro, Mac Studio, Mac Studio Ultra).
- GPU: exclusivamente Apple Silicon (MLX); no hay soporte CUDA documentado para este repositorio.
- No cabe en GPUs de consumo tipo RTX 4090 mediante este formato; para CUDA seria necesario convertir los pesos a otro formato (no documentado por el autor).
- Despliegue: `mlx_lm.generate` (libreria MLX); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Phi-4-reasoning-MLX-4bit (este) | ~14,66B | 8K-32K segun RAM | MLX safetensors, Apple Silicon | MIT | KL 0,0167 en WikiText-2 frente a BF16 |
| Xylolabs/Phi-4-reasoning-MLX-8bit | ~14,66B | 32K segun RAM | MLX safetensors, Apple Silicon | MIT | 15,58 GB; KL 0,000518, top-1 98,29% |
| microsoft/Phi-4-reasoning (BF16) | ~14,66B | No disponible en esta ficha | safetensors, multiplataforma | MIT | Referencia de fidelidad; requiere ~29 GB en BF16 |
| Otros modelos de razonamiento de tamano similar | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Degradacion por cuantizacion: la divergencia KL de 0,016709 y el 93,70% de concordancia top-1 en WikiText-2 implican que aproximadamente 6 de cada 100 tokens predichos difieren del modelo BF16; en tareas de razonamiento de cadena larga el error puede acumularse.
- Sesgos: no documentados en la model card; se heredan los del modelo base Phi-4-reasoning, no evaluados en esta version.
- Alucinacion: riesgo inherente a los modelos de lenguaje y potencialmente amplificado por la compresion a 4 bits; no hay evaluacion especifica publicada.
- Contexto limitado a 8K en equipos de 16 GB de memoria unificada, lo que restringe casos de uso con documentos largos en el hardware minimo.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equivalente al del modelo base.
- Dependencia de plataforma: solo Apple Silicon mediante MLX; no es portable directamente a CUDA o CPU sin conversion adicional.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente, lo que desaconseja adoptarlo en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
