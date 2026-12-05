# scottlowry/Ornith-1.5-35B-A3B-oQ5e-fp16-mtp

## Resumen

Ornith-1.5-35B-A3B-oQ5e-fp16-mtp es una cuantizacion mixta del modelo base ornith-ai/Ornith-1.5-35B-A3B, publicada por el usuario scottlowry. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 35.951.822.704 parametros totales y arquitectura identificada como qwen3_5_moe, lo que sugiere un linaje derivado de la familia Qwen 3.5. Esta version concreta esta pensada para su uso con la libreria MLX de Apple, es decir, para inferencia en hardware Apple Silicon.

La cuantizacion se ha realizado con la herramienta oQ de oMLX (version v0.7.4.dev1) en modo de precision mixta, alcanzando un promedio efectivo de 6,033 bits por peso sobre el checkpoint completo. El resultado ocupa 27,1 GB en el repositorio y 25,250 GiB de almacenamiento real de tensores, un tamano que permite ejecutar un modelo de ~36.000 millones de parametros en equipos con memoria unificada de 32 GB o superior.

El modelo incorpora tres componentes diferenciados: el modelo de lenguaje (34.661 millones de parametros), un modulo de vision (447 millones) y una cabeza MTP (multi-token prediction, 845 millones). La presencia de vision y de decodificacion multi-token lo convierte en un checkpoint multimodal con aceleracion de inferencia integrada, aunque la model card no detalla el rendimiento esperado ni los benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit (grupo 64), 6-bit (grupo 64), 8-bit (grupos 64 y 128), FP16 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Bits efectivos por peso | 6,033 (promedio del checkpoint) |
| Tamano del repositorio | 27,1 GB (25,250 GiB de tensores) |
| Componentes | LM 34.661B, vision 0,447B, MTP head 0,845B |
| Libreria | mlx |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) etiquetada como qwen3_5_moe, lo que indica un diseño derivado de la familia Qwen 3.5 de Alibaba. La distribucion de pesos cuantizados revela que el 91,838% de los parametros logicos (33.018B) se almacenan en 5 bits con grupo de 64, mientras que un 6,008% (2.160B) se mantiene en 8 bits con grupo de 64, presumiblemente para preservar la precision de capas sensibles como las de atencion o las proyecciones de salida. El modulo de vision se conserva integramente en FP32 (0,447B), lo que sugiere que el cuantizador oQ excluye deliberadamente los tensores visuales del proceso de compresion.

La cabeza MTP (multi-token prediction) de 0,845B permite generar varios tokens por paso de decodificacion, una tecnica de decodificacion especulativa que acelera la inferencia sin necesidad de un modelo borrador externo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card unicamente documenta el proceso de cuantizacion, actualizado el 11 de noviembre de 2026 con oMLX v0.7.4.dev1.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base MoE de ~36.000 millones de parametros.
- Procesamiento de vision: el checkpoint incluye un modulo visual de 447 millones de parametros en FP32, por lo que admite entradas de imagen.
- Decodificacion multi-token (MTP): la cabeza dedicada permite generar varios tokens por paso, reduciendo la latencia en hardware Apple Silicon.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, pero plausibles dado el linaje Qwen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint esta disenado para MLX y ocupa 25,250 GiB, por lo que puede ejecutarse en un Mac Studio o MacBook Pro con 32 GB o mas de memoria unificada, sin necesidad de GPU dedicada.
- Prototipado de asistentes multimodales en escritorio: la combinacion de modulo de vision y LM permite construir aplicaciones que describan imagenes o respondan preguntas sobre capturas de pantalla directamente en el equipo del desarrollador.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparen precision mixta frente a cuantizacion uniforme pueden usar este checkpoint como referencia de 6,033 bits/weight frente a alternativas de 4 u 8 bits.
- Generacion de texto acelerada por MTP: la cabeza multi-token prediction resulta util en escenarios interactivos donde la latencia de decodificacion importa, como autocompletado o chat en tiempo real.
- Despliegue en entornos con restricciones de red: al ser un modelo local, encaja en flujos de trabajo que no pueden enviar datos a APIs externas, como procesamiento de documentos internos.
- Benchmarking de hardware Apple: sirve para medir throughput y latencia de un MoE de 36B en chips M-series bajo MLX, comparando configuraciones de memoria y versiones de oMLX.
- Fine-tuning ligero sobre la base cuantizada: aunque la cuantizacion limita el ajuste completo, el checkpoint puede servir como punto de partida para experimentos de adaptadores sobre MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 25,250 GiB solo de pesos, mas overhead de contexto y cache KV; se recomienda un minimo de 32 GB de memoria unificada y 48-64 GB para contextos largos.
- GPU recomendadas: hardware Apple Silicon (series M1 Pro/Max/Ultra, M2, M3, M4) con memoria unificada suficiente; el formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GB o mas de memoria unificada; no es compatible directamente con RTX 4090 ni otras GPUs discretas sin conversion de formato.
- Opciones de despliegue: MLX y oMLX (herramienta del cuantizador); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors MLX no es directamente portable a ellos sin conversion.
- Latencia y throughput: no disponibles; la presencia de MTP sugiere mejoras frente a decodificacion token a token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-oQ5e-fp16-mtp | 35,95B (MoE) | no disponible | Mixta 5/6/8-bit + FP16/FP32, 6,033 bpp | no disponible | MLX, safetensors |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35,95B (MoE) | no disponible | Original (probablemente BF16/FP16) | no disponible | Hugging Face |
| Alternativas de la familia Qwen 3.5 MoE | no disponible | no disponible | Multiples | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparacion cuantitativa con alternativas. La comparacion con el modelo base es la unica significativa: esta version reduce el peso de ~72 GB (estimado en BF16) a 27,1 GB, a costa de una perdida de precision no cuantificada en la model card.

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible; no puede asumirse uso comercial sin consultar la licencia del modelo base ornith-ai/Ornith-1.5-35B-A3B.
- La cuantizacion mixta a 6,033 bits/weight puede degradar la calidad frente al modelo original, especialmente en tareas de razonamiento matematico o generacion de codigo; no se documenta la perdida de rendimiento.
- El modulo de vision se mantiene en FP32, lo que incrementa el peso del checkpoint sin que se documente si el resto del pipeline visual esta adaptado a MLX.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para produccion multilingue.
- El formato MLX limita el despliegue a hardware Apple; no es portable directamente a ecosistemas CUDA sin conversion.
- El checkpoint se actualizo el 11 de noviembre de 2026; versiones anteriores pueden tener pesos distintos, por lo que conviene verificar el hash antes de usarlo en pipelines reproducibles.
- No se documentan resultados de benchmarks, por lo que cualquier afirmacion de rendimiento seria especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scottlowry/Ornith-1.5-35B-A3B-oQ5e-fp16-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
