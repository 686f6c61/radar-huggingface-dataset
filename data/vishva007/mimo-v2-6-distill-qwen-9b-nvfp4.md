# Vishva007/MiMo-V2.6-Distill-Qwen-9B-NVFP4

## Resumen

MiMo-V2.6-Distill-Qwen-9B-NVFP4 es una versión cuantizada en NVFP4 del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicado por el usuario Vishva007. Se trata de un checkpoint derivado que aplica cuantización de 4 bits con formato NVFP4 mediante AutoRound/SignRound sobre el modelo original de Xiaomi, que a su vez es un destilado de la familia MiMo-V2.6 sobre una base Qwen. El objetivo es reducir de forma drástica el consumo de VRAM manteniendo las capacidades agénticas, de generación de código, de tool calling y de decisión multimodal del modelo original.

El modelo es multimodal de tipo image-text-to-text y está orientado a cargas de trabajo agénticas y de razonamiento estructurado. Los módulos no textuales (codificador visual) y las capas de Multi-Token Prediction (MTP) se conservan en bfloat16 sin cuantizar para preservar la fidelidad del razonamiento multimodal y permitir decodificación especulativa. El repositorio ocupa 8,9 GB y declara 6.382.968.544 parámetros reales en los safetensors, aunque el nombre comercial del modelo base haga referencia a 9B.

Su relevancia actual radica en que permite desplegar un modelo multimodal con soporte de tool calling y decodificación especulativa en GPUs de gama alta de consumo o en nodos únicos de datacenter, con una ventana de contexto configurable de hasta 32.768 tokens en la receta de servicio incluida. La licencia MIT facilita su uso comercial, aunque la model card está claramente orientada a la promoción de servicios de terceros (RunPod).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas MTP para decodificación especulativa; familia qwen3_5 |
| Parámetros totales | 6.382.968.544 (según safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de servicio recomendada (`--max-model-len 32768`) |
| Tipos de cuantización | NVFP4 (4 bits) con AutoRound/SignRound; módulos `mtp`, `mtp.fc` y `visual` en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, que combina una arquitectura transformer multimodal con un codificador visual y capas de Multi-Token Prediction (MTP) para decodificación especulativa. La cuantización se realizó con AutoRound/SignRound con `iters=1000`, `sym=True` y `group_size=16`, calibrada con 512 muestras de longitud de secuencia 2048 y `batch_size=2` con `gradient_accumulate_steps=4`. Los módulos `mtp`, `mtp.fc` y `visual` se mantuvieron en bfloat16 sin cuantizar para preservar la fidelidad del razonamiento multimodal y la ejecución especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La model card del checkpoint cuantizado tampoco detalla innovaciones adicionales más allá de la propia cuantización NVFP4 y la preservación de MTP y del codificador visual.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo agéntico.
- Generación de código y soporte de tool calling / function calling (parser `qwen3_coder` en vLLM).
- Razonamiento estructurado con modo thinking configurable (etiquetas think; la receta de servicio lo desactiva por defecto con `enable_thinking: false`).
- Capacidades multimodales image-text-to-text, incluyendo decisión estructurada sobre imágenes mediante el endpoint `/v1/systemone` con preguntas de tipo elección y criterios.
- Decodificación especulativa mediante MTP (`num_speculative_tokens: 1`) para acelerar la inferencia.
- Soporte de agentes y razonamiento multi-paso orientado a resolución de problemas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens y tool calling habilitado, integrándose en un servidor vLLM con prefix caching para reutilizar contexto entre turnos.
- Generación de código en producción: el soporte de tool calling con parser `qwen3_coder` y el modo agéntico permiten integrarlo en pipelines de CI/CD para revisión, generación y corrección automática de parches.
- Decisión estructurada sobre imágenes: mediante el endpoint `/v1/systemone` se pueden definir preguntas de elección con criterios (por ejemplo, verificar la presencia de un objeto) y obtener respuestas JSON estructuradas, útil en control de calidad visual o moderación de contenido.
- Agentes autónomos multi-paso: la combinación de razonamiento, tool use y decodificación especulativa MTP lo hace adecuado para orquestadores de agentes que necesitan baja latencia por paso.
- Asistentes de documentación técnica con imágenes: al ser image-text-to-text, puede responder preguntas sobre diagramas, capturas o esquemas junto con texto, en escenarios de soporte interno.
- Despliegue en nodos únicos con VRAM limitada: la cuantización NVFP4 reduce el footprint frente al modelo en bfloat16, permitiendo servir el modelo en una sola GPU de gama alta de consumo o de datacenter con `--gpu-memory-utilization 0.90` y KV cache en fp8.
- Procesamiento por lotes de alto throughput: con `--max-num-seqs 128`, `--max-num-batched-tokens 12288` y chunked prefill, es apto para cargas de clasificación y extracción de información a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 8,9 GB; con overhead de KV cache en fp8 y contexto de 32.768 tokens, se recomienda al menos 24 GB de VRAM para una sola instancia, y 40-80 GB para mayor concurrencia (`--max-num-seqs 128`).
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumo, RTX 4090 (24 GB) o RTX 5090 si se dispone de ella.
- Cabe en GPU de consumo: sí, en RTX 4090 con contexto y concurrencia moderados; ajustar `--max-model-len` y `--max-num-seqs` según VRAM disponible.
- Opciones de despliegue: vLLM (receta oficial de la model card, requiere `--trust-remote-code` y versiones nightly superiores a v0.32.0 para el endpoint `/v1/systemone`); no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la decodificación especulativa MTP con 1 token especulativo está pensada para reducir latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vishva007/MiMo-V2.6-Distill-Qwen-9B-NVFP4 | 6.382.968.544 | 32.768 (config. recomendada) | MIT | safetensors NVFP4 | Cuantizado, multimodal, MTP |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | no disponible | no disponible | no disponible | safetensors bfloat16 | Modelo base sin cuantizar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización NVFP4 a 4 bits puede introducir degradación en tareas sensibles a precisión numérica; los módulos visual y MTP se preservan en bfloat16, pero el resto del transformer está cuantizado.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación ni evaluación de seguridad del modelo base ni del checkpoint cuantizado.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento multilingüe homogéneo.
- La longitud de contexto de 32.768 tokens corresponde a la configuración de servicio recomendada, no necesariamente al máximo entrenado; contextos mayores pueden degradar la calidad.
- El endpoint `/v1/systemone` requiere versiones nightly de vLLM superiores a v0.32.0; en versiones estables puede no estar disponible.
- La licencia MIT del checkpoint no exime de verificar la licencia del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B para uso comercial.
- La model card incluye enlaces de afiliado a RunPod y plantillas de despliegue de terceros; deben tratarse como contenido promocional, no como parte técnica del modelo.
- El identificador del modelo en los ejemplos de la model card (`OpenTensorLab/MiMo-V2.6-Distill-Qwen-9B-NVFP4`) no coincide con el ID del repositorio (`Vishva007/...`), lo que puede provocar errores al copiar la receta de servicio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/MiMo-V2.6-Distill-Qwen-9B-NVFP4
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- RunPod (enlace de afiliado presente en la model card): https://runpod.io?ref=iabrlp7z
- Plantilla RunPod PyTorch 2.15 CUDA 13.2: https://runpod.io/console/deploy?template=0rsw686010&ref=iabrlp7z
- Plantilla RunPod PyTorch 2.15 CUDA 13.4: https://runpod.io/console/deploy?template=0s0rhdfaqy&ref=iabrlp7z
- Plantilla RunPod PyTorch 2.14 CUDA 12.6: https://runpod.io/console/deploy?template=d7lxsa4w9m&ref=iabrlp7z
- Plantilla RunPod PyTorch 2.14 CUDA 13.0: https://runpod.io/console/deploy?template=yk0y6j6rpg&ref=iabrlp7z
- Plantilla RunPod PyTorch 2.14 CUDA 13.2: https://runpod.io/console/deploy?template=gsp4gwx0nw&ref=iabrlp7z
- Plantilla RunPod PyTorch 2.13 CUDA 12.6: https://runpod.io/console/deploy?template=gmlupxnxfk&ref=iabrlp7z
- Plantilla RunPod PyTorch 2.13 CUDA 13.0: https://runpod.io/console/deploy?template=y3j8xvk4f4&ref=iabrlp7z
- Plantilla RunPod PyTorch 2.13 CUDA 13.2: https://runpod.io/console/deploy?template=vigpissn5w&ref=iabrlp7z
