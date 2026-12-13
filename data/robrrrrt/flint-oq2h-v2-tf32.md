# robrrrrt/flint-oQ2h-v2-tf32

## Resumen

flint-oQ2h-v2-tf32 es una cuantización mixta del modelo base RecursiveSI/flint, publicada por el usuario robrrrrt. El checkpoint reduce un modelo de 39.785B parámetros lógicos (según la distribución de pesos de la model card; el recuento real de safetensors es de 4.880.865.760 parámetros) a un peso efectivo de 2,785 bits por parámetro, con un tamaño de repo de 13,9 GB. La cuantización se realizó con oQ de oMLX v0.8.6rc1, empleando un escritor oQh v2 con codificación trellis para los expertos enrutados.

El modelo está pensado para inferencia con la librería MLX, pero esta build concreta se generó en Linux con CUDA (NVIDIA H200) usando el conversor standalone de oMLX, no en Apple silicon. La model card la marca explícitamente como beta, sin benchmarks de calidad y sin probar en Apple silicon. Además, el autor la declara superada por robrrrrt/flint-oQ2h-v2, que corrige la precisión de matmuls (fp32 completo en lugar de TF32) y se ha validado en Apple silicon.

La relevancia de esta ficha es doble: por un lado, documenta un formato de cuantización poco habitual (trellis 2/2,5/3 bits sobre expertos enrutados) que requiere builds específicas de oMLX para cargarse; por otro, sirve como referencia histórica del proceso de conversión. No es un modelo recomendado para producción, sino un checkpoint de comparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con expertos enrutados y expertos compartidos; transformer según el modelo base RecursiveSI/flint |
| Parametros totales | 4.880.865.760 (safetensors); 39.785B parámetros lógicos según la distribución de pesos de la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (límite del modelo); en la práctica depende de la memoria del Mac (ver requisitos de hardware) |
| Tipos de cuantizacion | oQh v2 trellis 2-bit, 2,5-bit y 3-bit; affine 8-bit grupo 128 y grupo 64; BF16 en una fracción mínima; media efectiva de 2,785 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, librería MLX (no cargable con mlx-lm ni mlx-vlm estándar; requiere build oMLX que lea oQh v2) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base RecursiveSI/flint en bfloat16, revisión 2a247be0c0aec895ccb0ac7ca92229ec6df37288. La arquitectura subyacente es de mezcla de expertos: la distribución de pesos distingue expertos enrutados (85,0% del almacenamiento, 11,780 GB) de atención, expertos compartidos y otras capas (10,2%), y embeddings y cabeza de salida (4,7%). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta build es el pipeline de cuantización. Se usó oMLX v0.8.6rc1 (commit d2e1db5c, rama feat/standalone-cuda-oqh sobre upstream 8460f8d2), con el escritor oQh v2 que almacena los expertos enrutados como códigos trellis (tq_words, signos de rotación y escalas de fila por experto). Las matrices de Gram y la retroalimentación de error se calcularon en el backend CUDA de MLX, la búsqueda trellis en un helper CUDA y las factorizaciones en CPU con NumPy. La calibración empleó 128 muestras de 512 tokens. La build se inició en el commit a755e62e y falló al 92% por desbordamiento de segmented_mm en la capa 46, experto 36; se reanudó en d2e1db5c, que solo cambia el recálculo de Grams no finitos. No se incluyó la cabeza MTP ni torres no textuales.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline text-generation declarado.
- Razonamiento y generación de código: capacidades heredadas del modelo base, no verificadas en esta build.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está cumplimentado.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la model card indica que se dejaron fuera las torres no textuales, por lo que esta build es solo texto.
- Contexto largo: hasta 256K tokens según el modelo base, sujeto a la memoria disponible en el dispositivo.

## Casos de uso

- Evaluación de formatos de cuantización: sirve para comparar la calidad de oQh v2 trellis frente a affine 8-bit y BF16 en el mismo modelo base, usando el repo como referencia en experimentos de compresión.
- Investigación sobre decodificación en Apple silicon: permite medir el consumo de memoria y el rendimiento de un MoE de 39,8B lógicos comprimido a 2,785 bits/peso en Macs de 24 a 128 GB, con la tabla de contexto de la model card como guía.
- Pruebas de compatibilidad de runtimes: útil para validar builds de oMLX que lean oQh v2, dado que mlx-lm y mlx-vlm estándar no cargan este checkpoint.
- Reproducción del pipeline de conversión: la model card detalla commits, hardware y parámetros de calibración, lo que permite reproducir el proceso de cuantización en CUDA con H200.
- Generación de texto local en Macs de gama alta: en equipos de 36 GB o más, el modelo puede sostener el contexto completo de 256K para tareas de resumen o análisis de documentos largos, siempre que se use una build compatible de oMLX.
- Referencia histórica y auditoría: al estar superado por flint-oQ2h-v2, se conserva para comparar el efecto de TF32 frente a fp32 en la calidad de la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "No quality benchmarks yet".

## Requisitos de hardware

- VRAM/tamaño en disco: 13,9 GB de archivo; el peso cuenta a 1,05× el tamaño de archivo en el presupuesto de memoria de oMLX.
- Caché KV: aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- Memoria en Apple silicon (guard de memoria equilibrado por defecto): 24 GB permite 23K tokens (límite de 2/3) o 90K (límite del 75%); 36 GB, 48 GB, 64 GB, 96 GB y 128 GB permiten el contexto completo de 256K.
- GPU recomendadas: la build se generó en una NVIDIA H200 (140 GiB) con driver 580.196.07; para inferencia en Apple silicon se requiere una build de oMLX con soporte oQh v2.
- GPU de consumo: no hay datos de ejecución en RTX 4090 u otras GPU de consumo; el formato MLX está orientado a Apple silicon.
- Opciones de despliegue: oMLX (build que lea oQh v2); no compatible con mlx-lm ni mlx-vlm estándar; vLLM, llama.cpp, Ollama y TGI no están soportados según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| flint-oQ2h-v2-tf32 | 4,88B reales / 39,785B lógicos | 256K | oQh v2 trellis, 2,785 bits/peso | Apache 2.0 | Beta, superado, sin probar en Apple silicon |
| flint-oQ2h-v2 | no disponible | 256K | oQh v2 trellis, fp32 completo | Apache 2.0 | Recomendado por el autor, probado en Apple silicon |
| RecursiveSI/flint (base) | no disponible | 256K | BF16 | no disponible | Modelo base en bfloat16 |

No se dispone de datos de benchmarks para comparar el rendimiento real entre estas variantes.

## Limitaciones y advertencias

- Checkpoint superado: el autor recomienda usar robrrrrt/flint-oQ2h-v2, construido con matmuls fp32 completos y probado en Apple silicon.
- Estado beta: generado con un conversor standalone de oMLX que no es una release oficial; no probado en Apple silicon y sin benchmarks de calidad.
- Compatibilidad restringida: requiere una build de oMLX que lea oQh v2; mlx-lm y mlx-vlm estándar no pueden cargarlo.
- Precisión de matmul: esta build usó TF32 por defecto en CUDA, lo que puede afectar a la calidad frente a la versión fp32.
- Solo texto: se excluyeron las torres no textuales y la cabeza MTP.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican los del modelo base, no evaluados aquí.
- Idiomas: no especificados, por lo que no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el estado beta y la falta de validación desaconsejan producción sin evaluación previa.
- Contexto práctico limitado por hardware: en Macs de 24 GB el contexto efectivo baja a 23K–90K tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/flint-oQ2h-v2-tf32
- Versión recomendada: https://huggingface.co/robrrrrt/flint-oQ2h-v2
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/d2e1db5c6dd6b7b35ef8b4e8544eaafd11971aa1
