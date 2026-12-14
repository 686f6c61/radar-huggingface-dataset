# Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit

## Resumen

Llama-3.1-8B-Instruct-MLX-6bit es una distribucion cuantizada a 6 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es el transformer autoregresivo de 8B parametros de Meta, ajustado por instrucciones con SFT y RLHF, con una ventana de contexto de 128.000 tokens y entrenado sobre mas de 15 billones de tokens. Esta version no altera la arquitectura: solo reduce la precision de los pesos para disminuir el espacio en disco y la memoria necesaria durante la inferencia.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac con un coste de memoria contenido. Segun la model card, los pesos ocupan 6,525 GB con 6,50 bits efectivos por peso, lo que permite cargar el modelo en equipos con memoria unificada moderada. La cuantizacion se realizo con OBS/GPTQ (group_size=64), una tecnica que busca preservar la calidad respecto a la cuantizacion round-to-nearest, y se acompana de una tabla de evaluacion frente a la referencia BF16.

El modelo conserva las capacidades del Llama 3.1 Instruct original: generacion de texto y codigo, dialogo multilingue (incluido el castellano), razonamiento y soporte de conversaciones multi-turno. Su publico objetivo son desarrolladores que quieran ejecutar un asistente de 8B en local sobre macOS con la libreria mlx-lm, sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Llama 3.1) con Grouped-Query Attention (GQA) |
| Parametros totales | 8B (modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 6-bit affine con group_size=64 (6,50 bits efectivos por peso); el autor publica tambien variantes de 8, 4 y 3 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (segun la model card del modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors en formato MLX (dos shards: model-00001-of-00002.safetensors y model-00002-of-00002.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B Instruct original: un transformer decoder-only con 32 capas, atencion con Grouped-Query Attention para mejorar la escalabilidad de la inferencia y contexto nativo de 128.000 tokens. El modelo base fue preentrenado por Meta sobre una mezcla nueva de datos publicos en linea que supera los 15 billones de tokens, con fecha de corte de conocimiento en diciembre de 2023, y posteriormente alineado mediante SFT y RLHF para mejorar utilidad y seguridad en dialogos.

Esta publicacion de Xylolabs no reentrena ni modifica la arquitectura: convierte los pesos del checkpoint `0e9e39f249a1` de Meta a MLX y aplica cuantizacion OBS/GPTQ con group_size=64. Segun la model card, `embed_tokens` y `lm_head` se cuantizan a 6 bits affine (g64), las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) de las 32 capas y las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) tambien a 6 bits affine (g64), mientras que las capas de normalizacion se mantienen en float16. El resultado son 6,50 bits efectivos por peso y un tamano de 6,525 GB.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno, heredadas del ajuste por instrucciones de Llama 3.1 Instruct.
- Generacion de codigo y asistencia en tareas de programacion, dado que el modelo base fue entrenado con datos multilingues de texto y codigo.
- Razonamiento y resolucion de problemas de matematicas y logica dentro de los limites de un modelo de 8B.
- Capacidades multilingues en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Manejo de contextos largos de hasta 128.000 tokens, util para resumir documentos extensos o mantener conversaciones con mucho historial.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking, vision ni audio para esta distribucion cuantizada.

## Casos de uso

- Asistente de escritorio en macOS: el modelo se carga con mlx-lm sobre memoria unificada de Apple Silicon y sirve como chatbot local sin conexion, aprovechando los 6,525 GB de pesos para caber en equipos de 16 GB o mas.
- Procesamiento de documentos largos: con 128.000 tokens de contexto se pueden resumir informes, contratos o transcripciones extensas en una sola pasada, algo adecuado para flujos de trabajo ofimaticos en local.
- Generacion de codigo en el editor: al estar basado en Llama 3.1 Instruct, puede completar funciones, explicar fragmentos y proponer pruebas dentro de extensiones de IDE que invoquen el modelo via mlx-lm.
- Prototipado de agentes conversacionales: util para iterar en local sobre prompts y flujos multi-turno antes de desplegar en infraestructura mayor, reduciendo coste y latencia de desarrollo.
- Traduccion y redaccion multilingue: cubre castellano, ingles, frances, aleman, italiano, portugues, hindi y tailandes, lo que permite tareas de traduccion o reescritura sin salir del equipo.
- Educacion y experimentacion: investigadores pueden comparar el efecto de la cuantizacion de 6 bits frente a BF16 usando la tabla de KL y top-1 publicada por el autor, sin necesidad de GPU dedicada.
- Atencion al cliente offline en entornos con requisitos de privacidad: al ejecutarse en local, los datos de las conversaciones no abandonan el dispositivo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

La model card incluye una evaluacion de fidelidad de la cuantizacion frente a la referencia `meta-llama/Llama-3.1-8B-Instruct` en BF16 (bos=128000, step=256). No se publican resultados de benchmarks de tareas como MMLU, HumanEval o GSM8K en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 6,525 GB; con overhead de ejecucion (cache KV, buffers) conviene disponer de al menos 10-12 GB de memoria unificada para contextos moderados, y mas para contextos cercanos a 128.000 tokens.
- Hardware objetivo: Apple Silicon con memoria unificada (familias M1, M2, M3 y M4), ya que el formato es MLX y la libreria de referencia es mlx-lm.
- Cabe en equipos consumer Mac con 16 GB de memoria unificada; en configuraciones de 8 GB el margen es muy ajustado y puede requerir contextos reducidos o la variante de 4 bits.
- No esta pensado para GPUs NVIDIA ni CUDA: para ese hardware habria que usar el checkpoint original de Meta en otro formato (por ejemplo GGUF o safetensors estandar).
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), y en general el ecosistema MLX para macOS. No se documentan vLLM, TGI, llama.cpp ni Ollama para esta distribucion concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Xylolabs Llama-3.1-8B-Instruct-MLX-6bit | 8B | 128k | 6-bit MLX (GPTQ, g64) | 6,525 GB | Llama 3.1 Community | Hugging Face, 315 descargas |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128k | BF16 | ~16 GB | Llama 3.1 Community | Hugging Face (oficial) |
| Xylolabs Llama-3.1-8B-Instruct-MLX-4bit | 8B | 128k | 4-bit MLX | 4,643 GB | Llama 3.1 Community | Hugging Face (mismo autor) |
| Xylolabs Llama-3.1-8B-Instruct-MLX-8bit | 8B | 128k | 8-bit MLX | 8,532 GB | Llama 3.1 Community | Hugging Face (mismo autor) |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion medible: KL de 0,002071 en WikiText-2 y top-1 del 98,00 % frente a la referencia BF16, segun la tabla del autor. Es pequena, pero no nula.
- El "answer check" del autor es 6/7 para la variante de 6 bits, lo que indica que al menos una respuesta de la prueba no coincide con la referencia.
- El modelo base puede alucinar, especialmente en tareas de conocimiento factual o con contextos muy largos; conviene validar las salidas en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al derivar de Llama 3.1 hereda los sesgos del preentrenamiento y del ajuste de Meta.
- Restricciones de licencia: se aplica la Llama 3.1 Community License, que permite uso comercial con condiciones (incluida la politica de uso aceptable en USE_POLICY.md y obligaciones de atribucion "Built with Llama").
- Dependencia de plataforma: el formato MLX limita el uso a macOS con Apple Silicon; no es portable directamente a CUDA sin reconvertir los pesos.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face, por lo que el tamano de 8B procede de la denominacion del modelo base y no de una comprobacion independiente.
- Idiomas: aunque el modelo base soporta ocho idiomas, la calidad fuera de ingles puede ser inferior y no se han publicado evaluaciones por idioma para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio de Llama 3: https://github.com/meta-llama/llama3
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Paper de referencia citado en los tags (arXiv:2204.05149): https://arxiv.org/abs/2204.05149
