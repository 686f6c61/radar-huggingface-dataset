# Xylolabs/Phi-4-mini-instruct-MLX-8bit

## Resumen

Phi-4-mini-instruct-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer de la familia Phi-3/Phi-4 de Microsoft, orientado a generacion de texto conversacional y tareas de razonamiento en un tamano compacto. Esta version concreta aplica cuantizacion afin de 8 bits (grupo de 64, con normas, escalas y sesgos en BF16) sobre el checkpoint original en BF16, identificado por el commit cfbefacb.

La relevancia de esta ficha radica en que permite ejecutar el modelo en Macs con memoria unificada desde 16 GB, manteniendo una longitud de contexto de 32K segun la tabla de hardware del autor. El autor reporta una divergencia KL media de 0,077579 y una coincidencia top-1 del 86,05 % frente a la referencia BF16 en WikiText-2, lo que da una medida cuantitativa de la perdida de fidelidad introducida por la cuantizacion.

El repositorio ocupa 4,1 GB y se distribuye bajo licencia MIT, con la libreria mlx y el pipeline text-generation. La model card no detalla parametros totales, composicion del dataset de entrenamiento ni idiomas soportados; esos datos deben consultarse en la ficha del modelo base de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Phi-3/Phi-4 (tag phi3), segun la model card; detalles internos no disponibles |
| Parametros totales | no disponible (el recuento del hub esta sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K segun la tabla de hardware del autor |
| Tipos de cuantizacion | 8-bit affine con grupo de 64, normas, escalas y sesgos en BF16; el autor publica tambien una variante 4-bit (OBS) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repositorio | 4,1 GB |
| Tamano de la cuantizacion 8-bit | 4,08 GB (segun tabla de accuracy del autor) |
| Modelo base | microsoft/Phi-4-mini-instruct (commit cfbefacb) |
| Pipeline | text-generation |
| Descargas / likes | 175 / 0 |

## Arquitectura y entrenamiento

La model card identifica el modelo base como microsoft/Phi-4-mini-instruct y etiqueta la arquitectura como phi3. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion, datos de entrenamiento, numero de tokens vistos, composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base en esta ficha.

La contribucion tecnica de esta publicacion es la cuantizacion: se aplica cuantizacion affine de 8 bits con tamano de grupo 64 sobre los pesos del checkpoint BF16, manteniendo las normas, escalas y sesgos en BF16. El autor reporta metricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa held-out, y publica una variante 4-bit basada en OBS (Optimal Brain Surgeon) para comparacion. No se detalla el procedimiento de calibracion ni el conjunto de datos empleado para obtener las escalas.

## Capacidades

- Generacion de texto conversacional en modo instruct, segun el pipeline text-generation y la etiqueta conversational.
- Razonamiento y matematicas: capacidades esperables de la familia Phi-4-mini, aunque no se documentan resultados especificos en la informacion disponible.
- Generacion de codigo: no documentado explicitamente en la model card de esta cuantizacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el pipeline es exclusivamente text-generation.
- Ejecucion en Apple Silicon mediante MLX y mlx-lm.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos con memoria unificada desde 16 GB y mantener conversaciones de hasta 32K tokens de contexto, lo que lo hace adecuado para asistencia personal sin conexion a la nube.
- Prototipado rapido en portatiles Apple: al ocupar 4,08 GB en 8 bits, permite iterar sobre prompts y evaluaciones en un MacBook Air o Mac mini de 16 GB sin recurrir a GPU dedicada.
- Generacion de texto en aplicaciones de escritorio: integrable mediante la libreria mlx en apps macOS nativas para resumen, redaccion o reescritura de documentos con contexto largo.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, lo que permite usar este checkpoint como referencia para estudiar el impacto de la cuantizacion 8-bit frente a la variante 4-bit en tareas de generacion.
- Pipelines de procesamiento de texto por lotes en local: para tareas de clasificacion, extraccion o generacion masiva donde no se requiere maxima fidelidad y se prioriza el coste cero en infraestructura cloud.
- Base para fine-tuning ligero o adaptacion en MLX: al ser un checkpoint cuantizado en 8 bits con licencia MIT, puede servir como punto de partida para experimentos de adaptacion en entornos Apple Silicon, sujeto a las limitaciones de la cuantizacion.
- Docencia e investigacion: util para demostrar tecnicas de cuantizacion affine y evaluacion de fidelidad (KL, top-1) en modelos de lenguaje pequenos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64, BF16 norms/scales/biases) | 4,08 GB | 0,077579 | 86,05 % | 0,112911 | 83,14 % |
| Xylolabs MLX 4-bit (OBS) | 2,55 GB | 0,10625808759010281 | 83,59313725490196 % | 0,13925416157484752 | 81,32352941176471 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,08 GB de pesos en 8 bits; el autor indica que cabe en equipos con 16 GB de memoria unificada manteniendo contexto de 32K.
- Equipos recomendados por el autor: MacBook Air, Mac mini y MacBook Pro con 16, 24, 36, 48 y 64 GB; Mac Studio con 64, 128 y 256 GB; Mac Studio Ultra con 256 GB.
- Cabe en GPU consumer: si, en Apple Silicon con memoria unificada desde 16 GB. No se documenta soporte para GPU NVIDIA en esta publicacion (formato MLX).
- Opciones de despliegue: MLX y mlx-lm (`mlx_lm.generate --model Xylolabs/Phi-4-mini-instruct-MLX-8bit`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-MLX-8bit | no disponible | 32K | 8-bit affine g=64 | MIT | safetensors (MLX) |
| Xylolabs/Phi-4-mini-instruct-MLX-4bit | no disponible | no disponible | 4-bit (OBS) | MIT | safetensors (MLX) |
| microsoft/Phi-4-mini-instruct | no disponible en esta ficha | no disponible en esta ficha | BF16 (referencia) | MIT | safetensors |

La comparativa se limita a las tres variantes del mismo modelo base documentadas en la informacion disponible. No se dispone de datos de parametros, contexto ni rendimiento de modelos alternativos de otros autores en esta ficha.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: en WikiText-2 la coincidencia top-1 frente a BF16 es del 86,05 % y la KL media de 0,077579; en prosa held-out baja al 83,14 % y KL de 0,112911.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card de esta cuantizacion; deben consultarse en la ficha del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una caracteristica general de los modelos de lenguaje y debe mitigarse con verificacion en produccion.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; no se garantiza un rendimiento multilingue.
- Restricciones de licencia: MIT permite uso comercial, pero las condiciones del modelo base de Microsoft deben verificarse en su ficha original.
- El checkpoint esta empaquetado exclusivamente para MLX; no es directamente utilizable en ecosistemas CUDA sin conversion.
- El recuento de parametros del hub esta sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en integraciones que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (relativo al repo): ./BENCHMARKS.md
