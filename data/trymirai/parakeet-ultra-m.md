# trymirai/parakeet-ultra-M

## Resumen

Parakeet Ultra M es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario trymirai en Hugging Face, derivado de dos fuentes upstream: el modelo base, decoder y joiner de Moondream Parakeet Ultra, y los pesos del encoder cuantizados a 4 bits con Gram-GPTQ procedentes de SonoJot Parakeet v2, reempaquetados para MLX. La arquitectura declarada en los tags es `parakeet_tdt`, es decir, un modelo transducer con decodificación TDT (Token-and-Duration Transducer), un esquema habitual en la familia Parakeet de NVIDIA para transcripción de voz.

El repositorio ocupa aproximadamente 0,5 GB, lo que resulta coherente con un encoder cuantizado a 4 bits y componentes auxiliares en formato safetensors. El modelo se distribuye bajo licencia Apache 2.0 y no registra descargas ni likes en el momento de la consulta, lo que indica que se trata de una publicación reciente y de alcance muy limitado.

Su relevancia es acotada pero concreta: ofrece una variante ligeramente cuantizada y optimizada para el stack MLX de Apple, lo que permite ejecutar ASR de la familia Parakeet en hardware Apple Silicon sin depender de GPUs NVIDIA. No obstante, la información pública disponible es mínima y no incluye métricas de evaluación ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (Gram-GPTQ) en el encoder; pesos repackados para MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT, un transducer que combina un encoder acústico con un predictor (decoder) y un joiner, y que predice de forma conjunta tokens y duraciones. Esta familia de modelos está diseñada para transcripción de voz en streaming y offline, y suele emplear convoluciones subsampling en el encoder junto con atención para modelar contexto acústico.

No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO. Lo único documentado en la model card es el origen de los componentes: base, decoder y joiner provienen de Moondream Parakeet Ultra, mientras que el encoder procede de SonoJot Parakeet v2, cuantizado a 4 bits mediante Gram-GPTQ y posteriormente reempaquetado para MLX. No se detalla si se realizó algún ajuste adicional tras la combinación de estos componentes.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante arquitectura transducer TDT.
- Decodificación conjunta de tokens y duraciones, adecuada para transcripción con marcas temporales.
- Ejecución en el stack MLX de Apple, lo que facilita su uso en macOS con Apple Silicon.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales más allá del audio de entrada.
- No se especifican los idiomas soportados.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede ejecutarse en un Mac con Apple Silicon gracias al reempaquetado para MLX, transcribiendo audio sin enviar datos a servicios en la nube.
- Subtitulado de vídeo offline: la arquitectura TDT predice duraciones, lo que permite generar marcas temporales aproximadas para subtítulos.
- Dictado por voz en aplicaciones de escritorio: integrable en apps macOS mediante MLX para convertir voz en texto en tiempo real.
- Procesamiento por lotes de grabaciones: al ocupar el repositorio unos 0,5 GB, cabe en memoria unificada de equipos consumer y permite procesar archivos de audio en local.
- Prototipado de pipelines ASR: útil como punto de partida para experimentar con la familia Parakeet sin necesidad de GPU NVIDIA.
- Evaluación comparativa de cuantización: al ser una variante 4-bit de un modelo upstream, sirve para medir el impacto de la cuantización Gram-GPTQ en calidad de transcripción frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,5 GB, por lo que la huella de inferencia debería ser del orden de pocos GB, aunque no se confirma.
- GPU recomendadas: no disponible. El reempaquetado para MLX sugiere uso en Apple Silicon (series M1, M2, M3, M4).
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, pero no hay datos confirmados.
- Opciones de despliegue: MLX (formato objetivo del reempaquetado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| trymirai/parakeet-ultra-M | Parakeet TDT (4-bit encoder, MLX) | No disponible | Apache 2.0 | Hugging Face |
| Moondream Parakeet Ultra | Parakeet TDT (upstream base) | No disponible | No disponible | Hugging Face |
| SonoJot Parakeet v2 | Parakeet (encoder 4-bit Gram-GPTQ) | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa entre estas variantes.

## Limitaciones y advertencias

- La model card es mínima: no hay información sobre idiomas, contexto, datos de entrenamiento ni evaluación, lo que dificulta valorar su calidad en producción.
- Al derivar de un encoder cuantizado a 4 bits, es esperable cierta pérdida de precisión frente al modelo upstream, aunque no se cuantifica.
- El reempaquetado para MLX limita su uso directo a entornos Apple; no se documenta compatibilidad con otros runtimes.
- Riesgo de alucinación en ASR: como todo modelo transducer, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no cubiertos.
- No se especifican sesgos conocidos ni cobertura lingüística.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos upstream citados (Moondream Parakeet Ultra y SonoJot Parakeet v2), que no se detallan en la información disponible.
- El modelo no tiene descargas ni likes registrados, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/parakeet-ultra-M
- Upstream base (Moondream Parakeet Ultra): https://huggingface.co/moondream/parakeet-ultra/tree/73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b
- Upstream encoder (SonoJot Parakeet v2): https://huggingface.co/SonoJot/sonojot-parakeet-v2/tree/7f28587be126a74f51828c54f9c406f9b25e3d39
