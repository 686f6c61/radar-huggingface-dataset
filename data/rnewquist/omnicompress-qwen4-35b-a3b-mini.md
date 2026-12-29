# rnewquist/OmniCompress-Qwen4-35B-A3B-Mini

## Resumen

OmniCompress-Qwen4-35B-A3B-Mini es una distribucion ultracomprimida del modelo Qwen4-35B-A3B, publicada por el usuario rnewquist en Hugging Face. Se trata de una version cuantizada con la libreria LittleBit-MLX (metodo OmniCompress-T4-4G-Loop5) pensada para ejecutarse en dispositivos Apple mediante MLX y Metal, concretamente en iPhone Duo (Apple A20 Pro, 12 GB de RAM) y en Macs con Apple Silicon. El objetivo declarado es servir como motor de inferencia local para la aplicacion Omni Chat Mini.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del repositorio. La distribucion comprimida ocupa aproximadamente 4,14 GiB en disco, con un archivo `model.safetensors` de 3,87 GiB que emplea cuantizacion QTIP trellis de 1024 estados a 1,5-2,0 bits por peso, combinada con cuantizacion Hadamard de 3/4 bits y SVD espectral. Segun los metadatos del Hub, el repositorio contiene 3.302.943.360 parametros en pesos y ocupa 4,5 GB.

La relevancia de esta publicacion radica en que demuestra una via para ejecutar modelos MoE de gran tamano en hardware de consumo Apple con memoria muy limitada, sustituyendo tablas n-gram de 38,15 GiB por un surrogate PLE de rango 256 de 8 MiB. No obstante, el repositorio tiene cero descargas y cero likes, y la model card proporcionada describe la variante "Duo" en lugar de la "Mini", por lo que la informacion disponible es incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base); 3.302.943.360 parametros en los pesos del repositorio segun metadatos del Hub |
| Parametros activos | 3.000 millones (segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP trellis de 1024 estados a 1,5-2,0 bits por peso; Hadamard de 3/4 bits; embedding 4-bit affine interleaved (W\|S\|B); etiqueta 8-bit en el Hub |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `embed_tokens_q4.bin` y `tiktoken.model` |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture of Experts heredado de Qwen4-35B-A3B, con 35.000 millones de parametros totales y 3.000 millones activos por token. Sobre el modelo base, este repositorio aplica una compresion agresiva mediante LittleBit-MLX con el metodo OmniCompress-T4-4G-Loop5. El archivo `model.safetensors` de 3,87 GiB combina cuantizacion QTIP trellis de 1024 estados a 1,5-2,0 bits por peso para las capas MoE, cuantizacion Hadamard de 3/4 bits y SVD espectral. Ademas, segun la model card de la variante Duo, se sustituyen tablas n-gram de 38,15 GiB por un surrogate PLE (parametric lookup embedding) de rango 256 de 8 MiB.

El repositorio incluye un archivo `mmap_embed_q4/embed_tokens_q4.bin` de 272,8 MiB con embedding cuantizado a 4 bits en formato affine interleaved (W|S|B, 1.152 bytes por fila), y un vocabulario BPE nativo en `tiktoken.model` de 4,60 MiB con `special_tokens.json`. Se incluye tambien un `mobile_manifest.json` con checksums SHA-256 para descargas reanudables en segundo plano. No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en inferencia local sobre Apple Silicon mediante MLX y Metal.
- Ejecucion en dispositivos con memoria limitada: disenado para iPhone Duo (Apple A20 Pro, 12 GB de RAM) y Macs con Apple Silicon.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, aunque no se documentan capacidades especificas en la informacion disponible.
- Soporte de descarga reanudable en segundo plano mediante `mobile_manifest.json` con checksums SHA-256.
- Vocabulario BPE nativo con tokens especiales incluidos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Chat local en iPhone Duo: el modelo ocupa 4,14 GiB y esta disenado para ejecutarse en un dispositivo con 12 GB de RAM, lo que permite conversaciones privadas sin conexion a la nube en la aplicacion Omni Chat Mini.
- Asistente personal en Mac con Apple Silicon: al usar MLX y Metal, puede integrarse en aplicaciones de escritorio macOS que requieran inferencia local sin depender de servicios externos.
- Prototipado de aplicaciones moviles con IA generativa: los desarrolladores pueden probar flujos de generacion de texto en dispositivo antes de pasar a modelos mas grandes en servidor.
- Descarga y despliegue en entornos con conectividad intermitente: el manifiesto con checksums SHA-256 permite descargas reanudables en segundo plano, util para distribuir el modelo a usuarios finales.
- Evaluacion de tecnicas de compresion extrema: el repositorio sirve como referencia tecnica para investigar cuantizacion QTIP trellis, Hadamard y SVD espectral aplicadas a modelos MoE.
- Inferencia con memoria restringida en entornos Apple: para aplicaciones donde no es viable cargar el modelo base de 35.000 millones de parametros sin comprimir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,14 GiB de almacenamiento para los pesos comprimidos; el modelo esta disenado para un dispositivo con 12 GB de RAM (iPhone Duo con Apple A20 Pro).
- GPU recomendadas: Apple A20 Pro (iPhone Duo) y Apple Silicon Macs mediante MLX y Metal.
- Compatibilidad con GPU de consumo: no se documenta soporte para GPU NVIDIA o AMD; el formato es MLX, especifico de Apple.
- Opciones de despliegue: MLX y Metal; la libreria indicada en el Hub es mlx. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OmniCompress-Qwen4-35B-A3B-Mini | 35B totales / 3B activos (base); 3.302.943.360 en pesos del repo | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible | no disponible |
| OmniCompress-Qwen4-35B-A3B-Duo | 35B totales / 3B activos (base); 4,14 GiB comprimidos | no disponible | Apache 2.0 | Hugging Face, formato MLX |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card proporcionada describe la variante "Duo" y no la "Mini", por lo que las especificaciones de compresion pueden no coincidir exactamente con este repositorio.
- El repositorio registra cero descargas y cero likes, lo que indica que no ha sido validado por la comunidad.
- La cuantizacion a 1,5-2,0 bits por peso implica una perdida de precision significativa frente al modelo base; no se documenta la degradacion de calidad resultante.
- No se documentan los idiomas soportados ni la longitud de contexto.
- El formato MLX limita el despliegue a hardware Apple; no es portable a GPU NVIDIA, AMD ni a entornos Linux con CUDA.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento, por lo que no debe asumirse en produccion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuyas condiciones no se detallan, conviene verificar la licencia del modelo Qwen4-35B-A3B original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Mini
- Manifiesto movil (variante Duo): https://huggingface.co/rnewquist/OmniCompress-Qwen4-35B-A3B-Duo/resolve/main/mobile_manifest.json
