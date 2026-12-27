# Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por Xylolabs. El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas y atencion con GQA (32 cabezas para Q y 8 para KV), disenado especificamente para razonamiento en modo thinking prolongado. La version 2507 mejora de forma sustancial a Qwen3-4B Thinking original en matematicas, razonamiento logico, codigo, uso de herramientas y comprension de contexto largo.

La relevancia de esta publicacion concreta reside en que ofrece el modelo en un formato optimizado para Apple Silicon mediante MLX, con un peso de 3,27 GB (frente a 4,27 GB en 8 bits y 2,32 GB en 4 bits), lo que permite ejecutar un modelo de 262.144 tokens de contexto nativo en portatiles y equipos Mac con memoria unificada. Segun las metricas del propio autor, la cuantizacion a 6 bits mantiene un 96,81% de acuerdo top-1 con la referencia BF16 en WikiText-2, lo que lo convierte en un punto intermedio que preserva casi toda la fidelidad del modelo original a cambio de un ahorro de aproximadamente 1 GB respecto a la version de 8 bits.

El modelo se distribuye bajo licencia Apache 2.0, usa pesos safetensors, y esta pensado para su uso con la libreria mlx-lm mediante `mlx_lm.generate` o directamente en aplicaciones que consuman modelos MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA, 36 capas |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien variantes 4-bits y 8-bits |
| Idiomas soportados | No disponible en la informacion (el modelo base declara multilingue, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, cuantizacion 6-bit), tamano de repo 3,3 GB; los pesos cuantizados ocupan 3,27 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 36 capas con atencion multi-cabeza agrupada (32 cabezas de consulta y 8 de clave/valor), 4.000 millones de parametros totales y ventana de 262.144 tokens nativa. Pertenece a la generacion Qwen3-2507, en la que Alibaba incremento la profundidad y longitud del razonamiento ("thinking") respecto a la version Qwen3-4B Thinking publicada unos meses antes. Este modelo solo funciona en modo thinking: las etiquetas think se insertan de forma automatica en la plantilla de chat y el modelo emite la respuesta dentro de ese bloque, por lo que en produccion no es necesario activar `enable_thinking=True`.

No se dispone de detalles publicados en la informacion proporcionada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset, ni si hubo fases concretas de RLHF o DPO (la model card del autor solo enlaza a la documentacion general de Qwen). La innovacion tecnica destacable de esta publicacion concreta es la cuantizacion a 6 bits realizada por Xylolabs sobre la referencia BF16, con trazabilidad de fidelidad publicada: divergencia KL de 0,003970 en WikiText-2, 0,004281 en Chat, 0,004056 en held-out, y acuerdo top-1 del 96,81%, 97,10% y 96,84% respectivamente; con un "answer check" de 7/7 frente a la referencia, segun las tablas del autor.

## Capacidades

- Generacion de texto y conversacion multi-turno con razonamiento explicito en modo thinking.
- Razonamiento logico y matematico de alta dificultad: mejoras notables en AIME25 (81,3), HMMT25 (55,5) y PolyMATH (46,2).
- Conocimiento enciclopedico y cientifico: MMLU-Pro 74,0, MMLU-Redux 86,1, GPQA 65,8, SuperGPQA 47,8.
- Generacion y resolucion de codigo: LiveCodeBench v6 55,2, CFEval 1852, OJBench 17,9.
- Uso de herramientas y function calling: BFCL-v3 71,2 y evaluaciones de agentes TAU1/TAU2 con mejoras sustanciales.
- Razonamiento de varios pasos en escenarios de agente (TAU2-Retail 53,5, TAU2-Airline 58,0, TAU2-Telecom 27,2).
- Seguimiento de instrucciones y alineacion: IFEval 87,4, Arena-Hard v2 34,9 (win rate evaluado por GPT-4.1).
- Generacion creativa y de escritura extensa: Creative Writing v3 75,6, WritingBench 83,3.
- Multilingue: MultiIF 77,3, MMLU-ProX 64,2, INCLUDE 64,4; sin listado explicito de idiomas.
- Comprension de contexto largo mejorada hasta 262K tokens de manera nativa.

## Casos de uso

- Razonamiento matematico y resolucion de problemas de competicion: para problemas tipo AIME/HMMT, el modelo obtiene 81,3 y 55,5 respectivamente, y el modo thinking explicito permite auditar la cadena de razonamiento adoptada.
- Agentes de soporte y atencion al cliente con tool calling: los resultados en BFCL-v3 (71,2) y TAU2 (53,5 en Retail, 58,0 en Airline) lo hacen adecuado para flujos multi-paso donde el modelo debe consultar APIs y mantener el estado de la conversacion.
- Analisis de documentos extensos: la ventana nativa de 262.144 tokens permite cargar informes, contratos o repositorios completos sin truncar, util para resumen, extraccion y Q&A sobre corpus largos.
- Asistente de programacion local en portatiles Mac: al estar cuantizado en MLX a 6 bits (3,27 GB), se puede integrar en entornos de desarrollo con memoria unificada para autocompletado, revision de codigo y explicacion de errores sin enviar codigo a la nube.
- Automatizacion de tareas de escritura tecnica y contenido: los resultados en WritingBench (83,3) y Creative Writing v3 (75,6) lo respaldan para generacion de articulos, documentacion y borradores con trazabilidad de razonamiento.
- Evaluacion y pruebas de agentes multi-paso en desarrollo: por su tamao reducido y su soporte para function calling, sirve como modelo de pruebas en pipelines de CI o entornos de investigacion para validar disenos de agente antes de escalar a modelos mayores.
- Despliegue en dispositivos Apple sin GPU dedicada: gracias a la libreria MLX se puede ejecutar con `mlx_lm.generate` en MacBook con memoria unificada suficiente, util para demos offline y prototipos de IA en local.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base Qwen3-4B-Thinking-2507 (no especificos de la cuantizacion 6-bit, aunque se reporta fidelidad frente a la referencia BF16):

| Categoria | Benchmark | Qwen3-4B-Thinking-2507 | Qwen3-4B Thinking | Qwen3-30B-A3B Thinking |
|---|---|---:|---:|---:|
| Conocimiento | MMLU-Pro | 74,0 | 70,4 | 78,5 |
| Conocimiento | MMLU-Redux | 86,1 | 83,7 | 89,5 |
| Conocimiento | GPQA | 65,8 | 55,9 | 65,8 |
| Conocimiento | SuperGPQA | 47,8 | 42,7 | 51,8 |
| Razonamiento | AIME25 | 81,3 | 65,6 | 70,9 |
| Razonamiento | HMMT25 | 55,5 | 42,1 | 49,8 |
| Razonamiento | LiveBench 20241125 | 71,8 | 63,6 | 74,3 |
| Codigo | LiveCodeBench v6 | 55,2 | 48,4 | 57,4 |
| Codigo | CFEval | 1852 | 1671 | 1940 |
| Codigo | OJBench | 17,9 | 16,1 | 20,7 |
| Alineacion | IFEval | 87,4 | 81,9 | 86,5 |
| Alineacion | Arena-Hard v2 | 34,9 | 13,7 | 36,3 |
| Alineacion | Creative Writing v3 | 75,6 | 61,1 | 79,1 |
| Alineacion | WritingBench | 83,3 | 73,5 | 77,0 |
| Agente | BFCL-v3 | 71,2 | 65,9 | 69,1 |
| Agente | TAU1-Retail | 66,1 | 33,9 | 61,7 |
| Agente | TAU1-Airline | 48,0 | 32,0 | 32,0 |
| Agente | TAU2-Retail | 53,5 | 38,6 | 34,2 |
| Agente | TAU2-Airline | 58,0 | 28,0 | 36,0 |
| Agente | TAU2-Telecom | 27,2 | 17,5 | 22,8 |
| Multilingue | MultiIF | 77,3 | 66,3 | 72,2 |
| Multilingue | MMLU-ProX | 64,2 | 61,0 | 73,1 |
| Multilingue | INCLUDE | 64,4 | 61,8 | 71,9 |
| Multilingue | PolyMATH | 46,2 | 40,0 | 46,1 |

Fidelidad de la cuantizacion 6-bit frente a BF16 (datos del autor):

| Metrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| KL divergence | 0,003970 | 0,004281 | 0,004056 |
| Top-1 agreement | 96,81% | 97,10% | 96,84% |

Para comparar en tamano, el autor publica tambien 8-bit (4,27 GB, KL WikiText-2 0,001442, top-1 98,28%) y 4-bit (2,32 GB, KL WikiText-2 0,055407, top-1 88,86%). El 6-bit evita la caida de fidelidad apreciable del 4-bit manteniendo un tamano un ~23% menor que el 8-bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~3,3 GB para el archivo de pesos a 6 bits; sumando overhead de runtime MLX y KV cache, el consumo realista arranca en unos 4-5 GB para contextos moderados. El KV cache crece linealmente con el contexto (hasta 262K tokens), por lo que contextos muy largos requieren mas memoria adicional.
- GPU recomendadas: disenado para Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX. No es un formato ejecutable directamente en GPUs NVIDIA con el stack CUDA habitual.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 8 GB en adelante; 16 GB o mas recomienda comodidad para contextos largos. En NVIDIA no es aplicable sin reconvertir pesos.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.server`) y ecosistema MLX; para servidores Linux/CUDA seria necesario usar el modelo base Qwen3-4B-Thinking-2507 en formatos GGUF (llama.cpp/Ollama) o safetensors (vLLM/TGI).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit | 4,0B (3,6B sin embeddings) | 262.144 | Apache 2.0 | MLX safetensors 6-bit | Peso 3,27 GB; fidelidad top-1 96,81% frente a BF16 |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 8-bit | 4,27 GB; fidelidad mayor (top-1 98,28%) a cambio de 1 GB extra |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX safetensors 4-bit | 2,32 GB; fidelidad degradada (top-1 88,86%) |
| Qwen/Qwen3-4B-Thinking-2507 (base BF16) | 4,0B | 262.144 | Apache 2.0 | Safetensors BF16 | Referencia de maxima fidelidad; requiere ~8 GB de pesos |
| Qwen3-30B-A3B Thinking (MoE) | 30B totales, 3B activos | No disponible en la info | Apache 2.0 (segun Qwen3) | Safetensors | Mas potente en conocimiento y codigo, pero MoE de mayor huella total |

## Limitaciones y advertencias

- Solo modo thinking: no se puede desactivar el razonamiento; todas las respuestas se generan tras un bloque de razonamiento, lo que incrementa la latencia y el consumo de tokens en tareas triviales.
- Longitud de pensamiento aumentada: el propio autor recomienda usarlo en tareas complejas; en tareas sencillas el tiempo de generacion puede ser desproporcionado.
- Cuantizacion 6-bit: introduce una divergencia KL de ~0,004 frente a BF16; aceptable en la mayoria de casos pero no despreciable en tareas de precision (evaluacion matematica estricta, extraccion literal). Para maxima fidelidad usar 8-bit o BF16.
- Alucinacion: como todo modelo de razonamiento, puede generar cadenas plausibles pero incorrectas; los benchmarks publicados no sustituyen evaluaciones en el dominio propio.
- Idiomas: la model card no enumera los idiomas soportados; los benchmarks multilingues (MultiIF, MMLU-ProX, INCLUDE) muestran rendimiento inferior al de Qwen3-30B-A3B Thinking, por lo que en produccion multilingue conviene validar por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion siempre que se conserve el aviso de licencia. No hay restricciones adicionales declaradas en la informacion disponible.
- Portabilidad: los pesos estan en formato MLX, especifico de Apple Silicon; no se ejecutan en Linux/CUDA sin reconversion. No hay garantia de despliegue en vLLM/TGI en su forma actual.
- Contexto de 262K: el KV cache es proporcional a la longitud; en Macs con poca memoria unificada cargar contextos muy largos provocara swapping o fallo de asignacion.
- Caveat de produccion: el repo tiene 510 descargas y 0 likes en la fecha de consulta, sin historicos de mantenimiento; para entornos criticos, se recomienda evaluar tambien el modelo base oficial de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Guia de ejecucion (model zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-mlx-6bit/
- libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Paper referenciado en tags (arXiv): https://arxiv.org/abs/2505.09388
