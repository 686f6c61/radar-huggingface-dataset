# Xylolabs/Llama-3.2-3B-MLX-4bit

## Resumen

Llama-3.2-3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo meta-llama/Llama-3.2-3B de Meta, publicada por Xylolabs. Esta pensada para ejecutarse en Apple Silicon (MacBook, Mac mini, Mac Studio), donde MLX es el framework nativo de inferencia y aprovecha la memoria unificada del chip. El problema que resuelve es ejecutar un modelo de 3B parametros con 32K de contexto en equipos de consumo con 16 GB o menos de memoria unificada, algo inviable sin cuantizar.

La cuantizacion es mixta (afin de 4, 6 y 8 bits, con grupo g=64 y normas/escalas/sesgos en BF16) y el repositorio ocupa 1.9 GB. Frente a la version BF16 de referencia, Xylolabs publica una divergencia KL media de 0.0359 y un acuerdo top-1 del 90.18% en WikiText-2, con 88.92% en texto reservado. Es relevante para desarrolladores que quieran correr Llama 3.2 3B en local en macOS con buen equilibrio entre memoria y calidad, dado que existe tambien una variante 8-bit de 3.41 GB con calidad casi identica a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.2, no disponible el detalle arquitectonico en la informacion proporcionada) |
| Parametros totales | 3B (modelo base meta-llama/Llama-3.2-3B); el alcance del recuento de parametros del repo no esta verificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits mixta (4/6/8 bits, affine, grupo g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint meta-llama/Llama-3.2-3B (revision `13afe512`), convertido a formato MLX y comprimido a 4 bits. La cuantizacion es mixta: no todos los tensores usan el mismo ancho, sino que se asignan 4, 6 u 8 bits segun el tensor, con grupos de 64 elementos y normas, escalas y sesgos mantenidos en BF16. Este esquema, identificado como "OBS" en la model card, busca minimizar la perdida de calidad frente a una cuantizacion uniforme de 4 bits.

No se proporcionan datos de entrenamiento: el modelo no se ha entrenado de nuevo, es una conversion y cuantizacion del base de Meta, por lo que la composicion del dataset, numero de tokens y procesos de RLHF/DPO corresponden a los de Llama 3.2 3B y no se detallan en la informacion disponible. La model card si aporta metricas de fidelidad de la cuantizacion: KL media de 0.035929 con top-1 de 90.18% en WikiText-2, y KL de 0.036630 con top-1 de 88.92% en texto reservado.

## Capacidades

- Generacion de texto en formato conversacional y de completado (pipeline text-generation).
- Razonamiento y generacion de codigo heredados del modelo base Llama 3.2 3B.
- Contexto de 32K tokens, adecuado para documentos medianos y conversaciones multi-turno extensas.
- Capacidades multilingues: no se detallan en la informacion proporcionada (el modelo base soporta varios idiomas, pero no se confirma en esta ficha).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Capacidades de vision: no aplica; corresponde a la familia de texto de Llama 3.2 3B.

## Casos de uso

- Asistente local en Mac: ejecutar Llama 3.2 3B en un MacBook Air o Mac mini de 16 GB con contexto de 32K para tareas de escritura, resumen y Q&A sin conexion a la nube.
- Prototipado de aplicaciones macOS: integrar el modelo mediante mlx_lm.generate o la libreria MLX-LM para probar prompts y flujos conversacionales antes de pasar a un modelo mayor.
- Generacion de codigo off-line: completar fragmentos y explicar codigo en entornos sin acceso a API externa, aprovechando la familiaridad de Llama 3.2 con lenguajes populares.
- Chatbot de documentacion interno: procesar documentos tecnicos de hasta 32K tokens en local para responder preguntas sobre ellos en entornos con requisitos de privacidad.
- Automatizacion de tareas de texto en el escritorio: clasificacion, extraccion de campos y reescritura de textos largos con baja latencia en hardware Apple.
- Evaluacion de calidad de cuantizacion: usar el par de repositorios 4-bit/8-bit de Xylolabs para comparar la perdida de calidad (KL y top-1) frente a BF16 en el propio corpus del proyecto.
- Educacion e investigacion: experimentar con MLX y arquitecturas de cuantizacion mixta en Apple Silicon sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Incluye metricas de fidelidad de cuantizacion frente a BF16:

| Quant | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (mixta 4/6/8 bits, BF16 normas/escalas/sesgos) | 1.85 GB | 0.035929 | 90.18% | 0.036630 | 88.92% |
| Xylolabs MLX 8-bit | 3.41 GB | 0.001035 | 97.68% | 0.001092 | 97.64% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 1.9 GB; segun la model card cabe con 32K de contexto en equipos Apple con 16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra).
- Caben en consumer: si, en MacBook Air/Mac mini con 16 GB hasta Mac Studio Ultra con 256 GB, segun la tabla del autor.
- GPU dedicadas (A100, H100, RTX 4090): no indicadas; MLX esta orientado a Apple Silicon, aunque el formato safetensors podria convertirse a GGUF para otras plataformas (no confirmado en la informacion proporcionada).
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-MLX-4bit`; libreria ml-explore/mlx-lm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-MLX-4bit | 3B | 32K | KL 0.0359, top-1 90.18% (WikiText-2) | Llama 3.2 Community License | Hugging Face, 258 descargas |
| Xylolabs Llama-3.2-3B-MLX-8bit | 3B | 32K | KL 0.0010, top-1 97.68% (WikiText-2) | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-3B (BF16) | 3B | 32K | referencia (KL 0) | Llama 3.2 Community License | Hugging Face |

Otras alternativas de 3B cuantizadas en MLX no se detallan en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de calidad: 90.18% de top-1 frente a BF16 en WikiText-2; para tareas sensibles a matices es preferible la 8-bit (97.68%).
- Riesgo de alucinacion inherente a los modelos de 3B: no apto para tareas que exijan exactitud factual sin verificacion.
- Limitaciones de idioma: no se detalla el soporte multilingue en la informacion proporcionada; el rendimiento en idiomas distintos del ingles del modelo base puede degradarse mas tras la cuantizacion.
- Licencia: Llama 3.2 Community License con Acceptable Use Policy; revisar restricciones para uso comercial y obligaciones de atribucion ("Built with Llama").
- Solo MLX: la ejecucion esta pensada para Apple Silicon; en otras plataformas haria falta conversion.
- Riesgo de seguridad: el modelo es una conversion de terceros; verificar integridad de los pesos y confiar en el autor del repositorio.
- No se proporcionan datos sobre sesgos especificos de esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-mlx-4bit/
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
