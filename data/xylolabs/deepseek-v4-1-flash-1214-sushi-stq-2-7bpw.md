# Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw es un empaquetado cuantizado en formato STQ (Sushi Trellis Quantization) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario Xylolabs. El modelo base, desarrollado por DeepSeek AI, es una versión mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con arquitectura de mezcla de expertos (MoE) y capacidades de imagen-texto-a-texto. Esta cuantización reduce el peso del modelo a 2,7 bits por parámetro (bpw) para permitir su ejecución en Macs Apple Silicon de 256 GB de RAM, con 183,1 GiB residentes en memoria y el módulo FP8 Engram transmitido desde SSD.

La relevancia de este empaquetado radica en que hace viable el despliegue local de un modelo de gran tamaño en hardware de consumo de gama alta (Apple Silicon), manteniendo una fidelidad medida frente a la referencia FP8/MXFP4 del modelo original. Incluye tres etapas de DSpark y visión en BF16. El repositorio ocupa 196,6 GB y requiere descargar dos shards adicionales del modelo base (203,07 GB) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun tags `deepseek_v41`; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | STQ (Sushi Trellis Quantization) a 2,7 bpw; formatos alternativos: GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-1.75bpw, Basalt |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado trellis) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una arquitectura de mezcla de expertos (MoE) según la nomenclatura y los tags del repositorio (`deepseek_v41`, `deepseek`). La model card del empaquetado no detalla el número de parámetros, la composición del dataset de entrenamiento, el número de tokens ni si se empleó RLHF o DPO. Tampoco se especifica la longitud de contexto ni innovaciones técnicas del modelo base más allá de la mención a "DSpark" (tres etapas) y al módulo "Engram" en FP8.

La cuantización STQ (Sushi Trellis Quantization) es una técnica de cuantización mediante retículas (trellis) que comprime los pesos a 2,7 bits por parámetro. El pack mantiene la visión en BF16 y el módulo Engram en FP8 transmitido desde SSD, lo que permite que el modelo residente ocupe 183,1 GiB en RAM en equipos Apple Silicon de 256 GB. La precisión se midió en 2x NVIDIA H200 frente a la referencia FP8/MXFP4 del upstream, con 8.176 tokens predichos por split y 40 prompts greedy.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`).
- Capacidades de visión: el pack incluye visión en BF16, por lo que el modelo procesa imágenes junto con texto.
- Razonamiento y matemáticas: el modelo base está orientado a tareas de razonamiento, aunque no se detallan capacidades específicas en la información disponible.
- Generación de código: no se detalla explícitamente, pero el modelo base pertenece a la familia DeepSeek, orientada a código y razonamiento.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Modo de pensamiento (etiquetas think): no se menciona en la información disponible.

## Casos de uso

- **Despliegue local en Mac Apple Silicon de 256 GB**: el pack está diseñado para ejecutarse con `sushi serve` en equipos de 256 GB de RAM, con 183,1 GiB residentes y el módulo Engram transmitido desde SSD. Es adecuado para desarrolladores que quieren inferencia local de un modelo grande sin GPU dedicada.
- **Asistentes multimodales en local**: al incluir visión en BF16, el modelo puede procesar imágenes y texto en conversaciones, útil para prototipos de asistentes que analizan capturas o documentos escaneados sin enviar datos a la nube.
- **Investigación y evaluación de cuantizaciones**: el pack incluye métricas de fidelidad (KL y top-1) frente a la referencia FP8/MXFP4, lo que lo convierte en un caso de estudio para investigar el impacto de la cuantización trellis a 2,7 bpw en modelos MoE grandes.
- **Prototipado de pipelines image-text-to-text**: el pipeline declarado es `image-text-to-text`, por lo que puede integrarse en flujos que reciben imagen y texto y devuelven texto, como descripción de imágenes o respuesta a preguntas visuales.
- **Comparación de formatos de cuantización**: el autor publica variantes GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-1.75bpw y Basalt, lo que permite comparar precisión y tamaño entre formatos en un mismo modelo base.
- **Entornos con restricciones de privacidad**: la licencia MIT y la ejecución local permiten usar el modelo en escenarios donde los datos no pueden salir del equipo, siempre que se cumplan los requisitos de hardware.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia FP8/MXFP4 del modelo base, medidas en 2x NVIDIA H200 con 8.176 tokens predichos por split y 40 prompts greedy:

| Pack | Tamano | Residente | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.7bpw | 399,68 GB | 183,1 GiB | 0,095238 | 90,80% | 0,053625 | 90,94% | 0,075499 | 89,15% | 40/40 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card del modelo base menciona una tabla comparativa con DS-V4.1-Flash-1017, Minimax M4, Kimi K3.1 Pro y GPT 6.2 So, pero los valores no están incluidos en la información proporcionada.

## Requisitos de hardware

- **VRAM/RAM estimada**: 183,1 GiB residentes en RAM en Apple Silicon de 256 GB; el módulo Engram en FP8 se transmite desde SSD. El pack completo ocupa 399,68 GB en disco, más 203,07 GB de los dos shards adicionales del modelo base.
- **GPU recomendadas**: el pack está orientado a Apple Silicon de 256 GB; las métricas de precisión se midieron en 2x NVIDIA H200, pero no se indica que el pack STQ sea ejecutable en GPU NVIDIA.
- **¿Cabe en GPU de consumo?**: no en GPUs de consumo convencionales; requiere un Mac Apple Silicon de 256 GB de RAM unificada.
- **Opciones de despliegue**: `sushi serve` (herramienta del autor para Apple Silicon). El autor publica formatos alternativos GGUF, NVFP4, MLX-4bit y MLX-3bit para otros entornos.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | No disponible | No disponible | KL 0,095 en WikiText-2; top-1 90,80% | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | Referencia FP8/MXFP4 | MIT | Hugging Face |
| Xylolabs DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw | No disponible | No disponible | No disponible en la informacion | MIT | Hugging Face |
| Xylolabs DeepSeek-V4.1-Flash-1214-MLX-4bit | No disponible | No disponible | No disponible en la informacion | MIT | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otras familias (Minimax M4, Kimi K3.1 Pro, GPT 6.2 So) porque los valores de la tabla comparativa del modelo base no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- **Recuento de parámetros no verificado**: la información de Hugging Face advierte explícitamente de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- **Dependencia de shards externos**: el pack requiere descargar dos shards adicionales (203,07 GB) del modelo base y verificar sus hashes SHA-256; sin ellos no funciona.
- **Hardware muy específico**: está diseñado para Apple Silicon de 256 GB; no es ejecutable en GPUs de consumo ni en la mayoría de servidores sin adaptación.
- **Riesgo de alucinación**: no se dispone de datos específicos sobre tasas de alucinación del modelo base ni de la cuantización.
- **Idiomas no especificados**: no se listan los idiomas soportados, por lo que no se puede garantizar cobertura multilingüe.
- **Contexto no especificado**: no se indica la longitud de contexto, lo que limita la planificación de casos de uso con ventanas largas.
- **Licencia MIT**: permite uso comercial, pero el modelo base y los shards externos deben cumplir también su propia licencia (MIT según la model card).
- **Fidelidad de la cuantización**: la comparación se realizó frente a la referencia FP8/MXFP4 con 40 prompts greedy y 8.176 tokens por split; no hay benchmarks estándar publicados que confirmen el rendimiento en tareas downstream.

## Enlaces

- [Hugging Face: Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw](https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Repositorio sushi](https://github.com/beamivalice/sushi)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Formato GGUF](https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF)
- [Formato NVFP4](https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4)
- [Formato MLX-4bit](https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit)
- [Formato MLX-3bit](https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit)
- [Formato Sushi-STQ-1.75bpw](https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw)
- [Formato Basalt](https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt)
- [DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Chat DeepSeek](https://chat.deepseek.com/)
- [Web DeepSeek](https://www.deepseek.com/)
- [Hugging Face DeepSeek AI](https://huggingface.co/deepseek-ai)
