# Xylolabs/Qwen3.5-4B-NVFP4

## Resumen

Qwen3.5-4B-NVFP4 es una versión cuantizada a 4 bits en formato NVFP4 (FP4 E2M1 de ModelOpt) del modelo multimodal Qwen/Qwen3.5-4B, publicada por Xylolabs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer multimodal de tipo image-text-to-text con 4.659.865.088 parámetros totales y 32 capas en su decodificador de texto, capaz de procesar entradas de imagen y texto y generar respuestas conversacionales.

La relevancia de esta ficha concreta reside en la cuantización: Xylolabs aplica una técnica de cuantización post-entrenamiento basada en Full-Hessian Block-OBS combinada con GPTQ intra-bloque, logrando reducir el peso del modelo a 4,19 GB manteniendo las proyecciones lineales del decodificador de texto en FP4 de grupo 16, mientras preserva intactos (bit-exact) los 297 tensores del codificador visual, los embeddings, la cabeza de salida y los tensores MTP.

El resultado es un checkpoint que cabe en GPUs de consumo con suficiente VRAM y que, según las mediciones del autor, reduce la divergencia KL media frente al modelo BF16 original en un 54,68% (W4A16) y un 29,01% (W4A4) respecto a una cuantización RTN NVFP4 del mismo tamaño. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificador de texto de 32 capas, codificador visual y módulo MTP (multi-token prediction) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo 16) en las 248 proyecciones lineales del decodificador de texto; resto de tensores en precision original (lossless) |
| Idiomas soportados | no disponible (la calibración usó tokens bilingües, pero no se listan idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 4.189.356.304 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal que combina un codificador visual con un decodificador de texto de 32 capas, e incorpora un módulo MTP (multi-token prediction) con 15 tensores dedicados. La variante NVFP4 conserva la arquitectura íntegra y solo modifica la representación numérica de los pesos: las 248 proyecciones lineales del decodificador de texto se almacenan en ModelOpt group-16 NVFP4 (con tensores `weight`, `weight_scale`, `weight_scale_2` e `input_scale`), mientras que los 297 tensores del codificador visual (`model.visual`), `embed_tokens`, `lm_head`, las normas FP32 de atención lineal (`A_log`/`norm`) y los 15 tensores `mtp` permanecen bit-exact.

El proceso de cuantización emplea Full-Hessian Block-OBS, GPTQ intra-bloque con 16 columnas ordenadas por activación, refit de escalas FP8 E4M3 y descenso de coordenadas con Hessiano completo, calibrado sobre 128 x 1024 tokens bilingües limpios (sin solapamiento de 48 caracteres con los textos de evaluación BAR). No se documentan en la información disponible los datos de preentrenamiento del modelo base (número de tokens, composición del dataset) ni si hubo RLHF/DPO; esa información correspondería a la model card de Qwen/Qwen3.5-4B.

## Capacidades

- Generación de texto conversacional multi-turno en el pipeline image-text-to-text.
- Procesamiento de imágenes combinadas con texto (entrada image-text-to-text).
- Razonamiento y respuesta a partir de contexto visual y textual.
- Módulo MTP (multi-token prediction) presente en el checkpoint, lo que puede habilitar decodificación especulativa o generación acelerada según el runtime.
- Capacidades multilingües: no documentadas explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual conversacional en local: el checkpoint de 4,19 GB permite desplegar un modelo image-text-to-text en una GPU de consumo, útil para prototipos de asistencia que combinan capturas, diagramas o fotos con preguntas en lenguaje natural.
- Análisis de documentos con imágenes: al conservar intacto el codificador visual, se puede usar para extraer información de capturas, gráficos o formularios escaneados acompañados de instrucciones textuales.
- Evaluación de cuantización en pipelines de investigación: sirve como referencia para medir el impacto de NVFP4 frente a BF16 en tareas multimodales, gracias a las métricas KL y top-1 publicadas por el autor.
- Despliegue en servidores con vLLM: el comando documentado `vllm serve Xylolabs/Qwen3.5-4B-NVFP4 --quantization modelopt_fp4` permite servir el modelo en producción con soporte nativo de ModelOpt FP4.
- Prototipado en estaciones de trabajo con una sola GPU: el tamaño reducido facilita iterar sobre aplicaciones multimodales sin infraestructura multi-GPU.
- Generación de descripciones y respuestas sobre imágenes en entornos con restricciones de memoria: adecuado cuando el presupuesto de VRAM impide cargar el modelo BF16 completo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (KL y acuerdo top-1) frente al checkpoint BF16 completo, medidas sobre tres textos de evaluación BAR (WikiText-2, Chat y Held-out, posiciones 256..510). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 4,19 GB | 0,029575 | 92,21% | 0,017307 | 94,58% | 0,025445 | 92,81% | 0,024109 | 5/7 |
| Xylolabs NVFP4 (W4A4) | 4,19 GB | 0,077390 | 87,11% | 0,054234 | 90,36% | 0,079863 | 87,08% | 0,070496 | 5/7 |
| RTN NVFP4 mismo tamano (W4A16) | 4,19 GB | 0,059711 | 89,01% | 0,043225 | 91,56% | 0,057976 | 88,45% | 0,053638 | - |
| RTN NVFP4 mismo tamano (W4A4) | 4,19 GB | 0,105790 | 84,93% | 0,081744 | 88,44% | 0,113934 | 83,89% | 0,100489 | - |

Según el autor, la variante W4A16 logra una reducción del 54,68% en KL media frente a RTN NVFP4 W4A16, y la W4A4 una reducción del 29,01% frente a RTN NVFP4 W4A4, a igual tamaño de 4,19 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,2 GB solo para pesos en NVFP4; con overhead de runtime (KV cache, activaciones, buffers de vLLM) se recomienda al menos 8 GB de VRAM para contexto moderado.
- GPU recomendadas: NVIDIA con soporte de FP4 nativo (arquitecturas Blackwell, como B200/RTX 50) para aprovechar NVFP4; también puede ejecutarse en GPUs Ampere/Ada con emulación o dequantización, con menor eficiencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM; en 6 GB puede requerir contextos muy cortos.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (documentado por el autor); el formato safetensors es compatible con transformers. El autor ofrece además variantes GGUF, MLX (8/6/4/3 bits) y Tenstorrent-Tensix en repositorios separados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-NVFP4 | 4,66 B | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (BF16) | 4,66 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-GGUF | 4,66 B | no disponible | GGUF (varias) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4,66 B | no disponible | MLX 8-bit | Apache 2.0 | Hugging Face |

La comparación con modelos de otros autores no está disponible en la información proporcionada; las alternativas listadas son variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce degradación medible: el acuerdo top-1 frente a BF16 es del 92-94% (W4A16) y del 87-90% (W4A4), por lo que no es equivalente al modelo original.
- Los sesgos del modelo base no se documentan en esta ficha; deben consultarse en la model card de Qwen/Qwen3.5-4B.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización en tareas sensibles.
- La longitud de contexto y los idiomas soportados no se especifican en la información disponible; conviene verificar en la model card upstream antes de producción.
- El rendimiento óptimo de NVFP4 requiere hardware con soporte FP4 nativo; en GPUs anteriores la ventaja de velocidad puede no materializarse.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio por las modificaciones introducidas por Xylolabs.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión upstream: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
