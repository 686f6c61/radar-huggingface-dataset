# Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw

## Resumen
DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw es una cuantización extrema del modelo multimodal DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek AI) publicada por Xylolabs. Se trata de un empaquetado en formato STQ (Sushi Trellis Quantization) a 1,75 bits por peso, diseñado específicamente para ejecutarse en Macs Apple Silicon con 128 a 192 GB de memoria unificada, con 119,8 GiB residentes en RAM y el módulo FP8 Engram transmitido en streaming desde el SSD.

El modelo base es un modelo image-text-to-text conversacional con arquitectura DeepSeek V4.1, que incluye una etapa de visión en BF16 y un mecanismo denominado DSpark de tres etapas. Esta cuantización reduce el peso del modelo a 331,71 GB (frente a los cientos de gigabytes del original) manteniendo una fidelidad medida de 84,21% top-1 en WikiText-2 y 40/40 en verificación de respuestas frente a la referencia FP8/MXFP4.

La relevancia de esta ficha radica en que permite ejecutar un modelo de frontera multimodal en hardware de consumo de gama alta (Mac Studio, MacBook Pro con chip M-series de 128-192 GB) sin GPU dedicada NVIDIA, algo que hasta ahora requería infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (deepseek_v41), multimodal image-text-to-text con etapa de visión BF16 y módulo Engram FP8 |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ (Sushi Trellis Quantization) a 1,75 bpw; el modelo base y otros formatos incluyen FP8, MXFP4, GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-2.7bpw y Basalt |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato trellis, librería `trellis`); tamaño del repo 128,6 GB; pack completo 331,71 GB con shards Engram adicionales de 203,07 GB |

## Arquitectura y entrenamiento
El modelo base DeepSeek-V4.1-Flash-1214 es un modelo multimodal de la familia DeepSeek V4.1, sucesor de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La model card del upstream menciona una etapa de visión en BF16 y un componente denominado DSpark de tres etapas, así como un módulo Engram que en esta cuantización se mantiene en FP8 y se transmite en streaming desde el SSD durante la inferencia.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización STQ (Sushi Trellis Quantization) es una técnica de cuantización por trellis que logra ratios extremos (1,75 bits por peso) preservando la fidelidad de la distribución de salida, medida mediante divergencia KL frente a la referencia FP8/MXFP4.

## Capacidades
- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de imágenes: el modelo base incluye etapa de visión en BF16, por lo que acepta entradas de imagen y texto.
- Razonamiento y matemáticas: el modelo base declara rendimiento "a la par con modelos open source varias veces su tamaño" en sus benchmarks, aunque no se detallan cifras concretas en la información disponible.
- Generación de código: no confirmado explícitamente en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: cuantización extrema a 1,75 bpw con streaming de módulo Engram desde SSD; ejecución nativa en Apple Silicon mediante `sushi serve`.

## Casos de uso
- **Inferencia local en Mac Studio o MacBook Pro de 128-192 GB**: el pack está diseñado para ejecutarse con 119,8 GiB residentes en RAM y el módulo Engram en streaming desde SSD, permitiendo usar un modelo de frontera multimodal sin GPU NVIDIA dedicada. Adecuado para desarrolladores que trabajan en local con privacidad de datos.
- **Asistentes multimodales de escritorio**: al soportar image-text-to-text, se puede integrar en aplicaciones de escritorio que reciben capturas de pantalla, documentos escaneados o fotos y generan respuestas conversacionales, todo en local.
- **Prototipado de pipelines RAG multimodales**: para experimentar con recuperación aumentada sobre documentos que mezclan texto e imágenes sin depender de APIs externas, aprovechando la licencia MIT.
- **Evaluación de técnicas de cuantización extrema**: investigadores que estudian el compromiso entre tamaño de modelo y fidelidad pueden usar este pack como referencia de 1,75 bpw y compararlo con las variantes 2,7 bpw, MLX-3bit, MLX-4bit y GGUF del mismo autor.
- **Despliegue en entornos con restricciones de conectividad**: al ejecutarse completamente en local tras la descarga, es adecuado para entornos aislados o con requisitos de soberanía de datos.
- **Investigación en eficiencia de memoria**: el diseño con streaming de Engram desde SSD y etapa de visión BF16 sirve como caso de estudio de gestión de memoria en inferencia de modelos grandes en hardware de consumo.

## Benchmarks y rendimiento
La model card del pack incluye mediciones de fidelidad frente a la referencia upstream FP8/MXFP4, realizadas en 2x NVIDIA H200 sobre WikiText-2, chat y texto held-out (8.176 tokens predichos por split; 40 prompts greedy):

| Pack | Tamaño | Residente | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-1.75bpw | 331,71 GB | 119,8 GiB | 0,285300 | 84,21% | 0,162303 | 82,63% | 0,172852 | 82,91% | 40/40 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para el modelo base ni para esta cuantización.

## Requisitos de hardware
- **VRAM/RAM estimada**: 119,8 GiB residentes en memoria unificada para esta cuantización; el pack completo ocupa 331,71 GB en disco, más 203,07 GB de shards Engram adicionales descargados del upstream.
- **Hardware objetivo**: Macs Apple Silicon con 128 a 192 GB de memoria unificada (Mac Studio, MacBook Pro de gama alta).
- **GPU recomendadas**: no aplica GPU NVIDIA dedicada para el despliegue previsto; las mediciones de fidelidad se realizaron en 2x NVIDIA H200, pero el pack está orientado a Apple Silicon.
- **Consumer GPU**: no está pensado para GPUs de consumo NVIDIA; requiere Apple Silicon de gama alta.
- **Opciones de despliegue**: `sushi serve` (repositorio beamivalice/sushi) en Apple Silicon; el autor ofrece formatos alternativos GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-2.7bpw y Basalt para otros entornos.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Residente | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs Sushi-STQ-1.75bpw | STQ 1,75 bpw | 331,71 GB | 119,8 GiB | MIT | Apple Silicon 128-192 GB |
| Xylolabs Sushi-STQ-2.7bpw | STQ 2,7 bpw | no disponible | no disponible | MIT | Apple Silicon |
| Xylolabs MLX-3bit | MLX 3-bit | no disponible | no disponible | MIT | Apple Silicon |
| Xylolabs MLX-4bit | MLX 4-bit | no disponible | no disponible | MIT | Apple Silicon |
| Xylolabs NVFP4 | NVFP4 | no disponible | no disponible | MIT | NVIDIA |
| Xylolabs GGUF | GGUF | no disponible | no disponible | MIT | Multiplataforma |

Todas las variantes comparten el mismo modelo base DeepSeek-V4.1-Flash-1214 y licencia MIT; las diferencias están en el ratio de compresión, el formato y la plataforma objetivo. No se dispone de datos de rendimiento de las variantes alternativas en la información proporcionada.

## Limitaciones y advertencias
- **Cuantización extrema**: 1,75 bpw implica una pérdida de fidelidad medible (KL de 0,285 en WikiText-2, top-1 de 84,21%); para tareas sensibles a la precisión conviene evaluar las variantes de mayor bpw.
- **Dependencia de streaming desde SSD**: el módulo Engram en FP8 se transmite desde el SSD, por lo que el rendimiento depende de la velocidad del almacenamiento y puede degradarse en discos lentos.
- **Requisito de descarga adicional**: es necesario descargar dos shards Engram de 203,07 GB del repositorio upstream y verificar sus SHA-256 antes de ejecutar.
- **Plataforma restringida**: el pack está diseñado para Apple Silicon con 128-192 GB; no es directamente desplegable en GPUs NVIDIA sin usar otra variante.
- **Sesgos y alucinaciones**: no se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada; al tratarse de un modelo de lenguaje grande, cabe esperar alucinaciones en tareas factuales.
- **Idiomas**: no se especifican los idiomas soportados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- **Licencia MIT**: permisiva para uso comercial, pero el modelo base y los shards upstream deben cumplir también sus propias condiciones.
- **Recuento de parámetros no verificado**: el tamaño de pesos no debe usarse para inferir el número de parámetros ni los requisitos de VRAM.

## Enlaces
- Hugging Face (pack): https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio upstream (revisión 8108c1f477ea): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-sushi-stq-1.75bpw/
- Repositorio sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Variante Sushi-STQ-2.7bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Variante Basalt: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
