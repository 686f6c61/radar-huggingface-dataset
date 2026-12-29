# Xylolabs/Ornith-1.5-9B-MLX-8bit

## Resumen

Ornith-1.5-9B-MLX-8bit es una cuantización de 8 bits del modelo Ornith-1.5-9B (propiedad de ornith-ai) publicada por Xylolabs y empaquetada específicamente para mlx-lm en Apple Silicon. El objetivo es ofrecer una versión reducida del modelo base que conserve la máxima fidelidad numérica respecto al BF16 original, de modo que pueda ejecutarse en equipos Mac con memoria unificada limitada sin degradar apenas la calidad de generación.

El artefacto se distribuye en formato safetensors y MLX, con pesos que ocupan 9,805 GB en disco. Frente a las cuantizaciones de 4 y 6 bits, esta versión de 8 bits alcanza un acuerdo de siguiente token del 98,0 % con el modelo BF16, con una divergencia KL media de 0,0018 sobre WikiText-2, chat y prosa reservada. Es relevante para desarrolladores que quieren usar el modelo base en local sobre Mac (16 GB para 8K de contexto, 24 GB o más para 32K) apoyándose en decodificación especulativa MTP mediante oMLX.

La ficha describe una cuantización derivada: los parámetros de arquitectura, entrenamiento y capacidades corresponden al modelo base Ornith-1.5-9B, etiquetado como `qwen3_5` en los metadatos, y no todas esas especificaciones están detalladas en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; metadatos lo etiquetan como `qwen3_5` (familia Qwen 3.5) |
| Parametros totales | 9B nominales segun el nombre del modelo; sin verificar en la ficha |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K con 16 GB de memoria unificada; 32K con 24 GB o mas (segun el autor) |
| Tipos de cuantizacion | 8 bits (esta publicacion); el ecosistema ofrece tambien 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Ornith-1.5-9B ni sus datos de entrenamiento. Los metadatos etiquetan el modelo como `qwen3_5`, lo que sugiere la familia arquitectónica Qwen 3.5, y el tamaño nominal de 9B parámetros. El autor de la cuantización no documenta la composición del dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

La innovación documentada en esta publicación se concentra en el proceso de cuantización. El autor reporta una divergencia KL media de 0,0018 frente al modelo BF16 y un acuerdo de siguiente token del 98,0 %, con métricas separadas para WikiText-2 (KL 0,0027), chat (KL 0,0011) y prosa reservada (KL 0,0015). También se documenta soporte de decodificación especulativa MTP en oMLX a partir de la versión 0.8.6rc1, activable con `mtp_enabled = true`.

## Capacidades

- Generación de texto y conversación multi-turno según la etiqueta `conversational` del pipeline.
- Razonamiento y código: capacidad esperada del modelo base, no documentada explícitamente en esta ficha.
- Cuantización de 8 bits con fidelidad del 98,0 % en acuerdo de siguiente token frente a BF16.
- Decodificación especulativa MTP en oMLX >= 0.8.6rc1 para acelerar la inferencia.
- Ejecución nativa en Apple Silicon mediante mlx-lm y oMLX.
- Idiomas soportados: no disponible.
- Soporte de tool calling o function calling: no documentado en la ficha del autor.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con 8K de contexto en equipos de 16 GB de memoria unificada y 32K en equipos de 24 GB o más, destacable frente a alternativas cuantizadas de menor precisión.
- Prototipado de aplicaciones en Apple Silicon: con `mlx_lm.generate --model Xylolabs/Ornith-1.5-9B-MLX-8bit` se dispone rápidamente de un modelo de 9B con calidad cercana a BF16 (98,0 % de acuerdo top-1) sin configuración de GPUs dedicadas.
- Generación de código asistida en local: el modelo, orientado a conversación y etiquetado como familia Qwen 3.5, puede usarse como asistente de programación en editores sobre Mac, aunque el soporte específico de código no se documenta. Nota: el autor no confirma benchmarks de HumanEval ni tool calling.
- Comparación de cuantizaciones y control de calidad: investigadores pueden medir degradación entre las versiones de 3, 4, 6 y 8 bits del mismo modelo con las métricas KL y top-1 publicadas y replicar el protocolo sobre sus propios textos.
- Generación de prosa y resúmenes de documentos largos: con hasta 32K de contexto en Mac de 24 GB o más, es viable resumir informes o procesar documentos extensos en local.
- Despliegue de bajo coste en macOS mediante oMLX: el servidor oMLX permite servir el modelo como API HTTP local a partir de un directorio de modelos descargado con `hf download`.
- Inferencia acelerada con decodificación especulativa: activando `mtp_enabled = true` en oMLX, las aplicaciones sensibles a la latencia pueden beneficiarse de la decodificación MTP limitando la pérdida de fidelidad al 2 % respecto a BF16.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Fichero | Tamaño (GB) | KL media | KL WikiText-2 | KL chat | KL prosa reservada | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,126 | 0,1621 | 0,1716 | 0,1379 | 0,1769 | 83,0 % |
| Xylolabs MLX 4-bit | 5,431 | 0,0417 | 0,0463 | 0,0328 | 0,0461 | 91,1 % |
| ornith-ai MLX 6-bit | 7,276 | 0,0109 | 0,0135 | 0,0072 | 0,0119 | 95,6 % |
| Xylolabs MLX 6-bit | 7,566 | 0,0045 | 0,0055 | 0,0032 | 0,0048 | 97,3 % |
| Xylolabs MLX 8-bit | 9,805 | 0,0018 | 0,0027 | 0,0011 | 0,0015 | 98,0 % |

No se han publicado resultados de benchmarks de tareas estándar en la información disponible.

## Requisitos de hardware

- Los pesos de esta cuantización ocupan 9,805 GB en disco.
- Memoria unificada recomendada por el autor: 16 GB para 8K de contexto; 24 GB o más para 32K.
- Pensado para Apple Silicon (unified memory); no se documentan requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`) y oMLX (`omlx serve`), con decodificación especulativa MTP en oMLX >= 0.8.6rc1.
- VRAM estimada: no disponible más allá de los 9,805 GB de pesos y las recomendaciones de memoria unificada indicadas.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamaño (GB) | KL media | Top-1 medio | Licencia |
|---|---|---:|---:|---:|---|
| Ornith-1.5-9B-MLX-8bit (Xylolabs) | 8 bits | 9,805 | 0,0018 | 98,0 % | MIT |
| Ornith-1.5-9B-MLX-6bit (Xylolabs) | 6 bits | 7,566 | 0,0045 | 97,3 % | MIT |
| Ornith-1.5-9B-MLX-4bit (Xylolabs) | 4 bits | 5,431 | 0,0417 | 91,1 % | MIT |
| Ornith-1.5-9B-MLX-3bit (Xylolabs) | 3 bits | 4,126 | 0,1621 | 83,0 % | MIT |
| Ornith-1.5-9B-MLX-6bit (ornith-ai) | 6 bits | 7,276 | 0,0109 | 95,6 % | no disponible en esta ficha |

La comparativa se limita a variantes de cuantización del mismo modelo base dentro del ecosistema MLX; no se dispone de datos comparativos frente a modelos de otros autores con la misma tarea.

## Limitaciones y advertencias

- Cuantización: la fidelidad frente a BF16 es del 98,0 % en top-1, por lo que persiste una divergencia media KL de 0,0018; en tareas sensibles puede haber diferencias frente al modelo original.
- La cuantización de 8 bits ocupa cerca del doble que la de 4 bits (9,805 GB frente a 5,431 GB) y requiere 24 GB de memoria unificada para el contexto máximo de 32K.
- Restricción de plataforma: el formato MLX está orientado a Apple Silicon; no es directamente portable a CUDA.
- Idiomas soportados no documentados en la ficha del autor.
- No se documenta soporte de tool calling, agentes o razonamiento multi-paso; no debe asumirse su disponibilidad sin verificación sobre el modelo base.
- Licencia MIT: permite uso comercial y modificación, pero debe conservarse el aviso de copyright correspondiente.
- Riesgo de alucinación inherente a modelos generativos de 9B; no hay evaluación independiente publicada en esta ficha.
- El tamaño de parámetros no figura verificado; el nombre indica 9B nominales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-8bit/
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Repositorio de método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit/blob/main/BENCHMARKS.md
