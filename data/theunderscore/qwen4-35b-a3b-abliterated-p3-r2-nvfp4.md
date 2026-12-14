# TheUnderscore/Qwen4-35B-A3B-abliterated-P3-r2-NVFP4

## Resumen

Qwen4-35B-A3B-abliterated-P3-r2-NVFP4 es un checkpoint derivado de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal (image-text-to-text) de la familia Qwen4. El autor, TheUnderscore, parte del modelo base en BF16, le aplica un merge con el LoRA de abliteración "abliterated-P3 r2" de SC117 (que elimina los mecanismos de rechazo del modelo base) y posteriormente cuantiza el resultado a NVFP4 con nvidia-modelopt 0.48.0. El resultado pasa de 113,7 GB en BF16 a 47,0 GB en NVFP4, con 42.730.400.403 parámetros totales según los metadatos del Hub.

El interés de este checkpoint es doble: por un lado, ofrece una versión abliterada del modelo base, orientada a casos de uso donde el filtrado de contenido del modelo original resulta limitante; por otro, demuestra una pipeline reproducible de merge de LoRA en formato GGUF y exportación inversa a safetensors de Hugging Face, validada bit a bit (912/912 tensores idénticos), lo que permite cuantizar con nvidia-modelopt sin perder equivalencia numérica respecto a una cuantización directa del modelo fusionado.

La cuantización NVFP4 es idéntica en esquema a la empleada por RadixArk/Venus para sus releases de Qwen4-35B-A3B, por lo que los shards resultantes son numéricamente intercambiables con un pack de RadixArk sobre los mismos pesos base; la única diferencia son los pesos del merge LoRA. Requiere 1Cat-vLLM (build Volta/SM70) para las rutas MoE fusionadas en SM70.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe / qwen4exp), multimodal image-text-to-text |
| Parametros totales | 42.730.400.403 (metadatos Hub) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible (el ejemplo de uso fija max_model_len=8192) |
| Tipos de cuantizacion | NVFP4 (float4, grupo 16) en expertos MoE; FP8 E4M3 per-tensor en tabla n-gram (PLE/Engram); BF16 en atención, embeddings, norms, lm_head, MTP y hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4, con arquitectura `qwen4_moe`/`qwen4exp`, que incluye expertos MoE, una tabla n-gram (PLE/Engram) de aproximadamente 20 GB del payload, capas MTP (multi-token prediction) con sus propios expertos, y hyper-connections. El checkpoint aquí descrito no ha sido entrenado desde cero: es el resultado de fusionar el modelo base BF16 con un LoRA de abliteración (156 tensores F16, "abliterated-P3 r2" de SC117) mediante `llama-export-lora`, exportar el GGUF fusionado de vuelta a safetensors HF con un exportador inverso escrito a mano y validado mediante round-trip bit-exacto (912/912 tensores), y cuantizar finalmente con `nvidia-modelopt` 0.48.0.

La cuantización emplea `NVFP4QTensor.quantize` con tamaño de grupo BLOCK 16 sobre el bloque fusionado gate+up y sobre `down_proj`, un `weights_scaling_factor_2` derivado de amax igual a `amax / (6 * 448)`, `input_scale` fijado a 1.0, expertos MTP en BF16 y la tabla n-gram en FP8 E4M3 per-tensor. El proceso es data-free, basado en amax, con streaming en CPU y un experto cada vez. El bloque fusionado gate/up comparte una única escala global para satisfacer la comprobación de escalas finas (skinny-scale) de SM70. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si el modelo base empleó RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imágenes junto con texto en la entrada, según el pipeline `image-text-to-text`.
- Comportamiento "abliterado": el merge con el LoRA de abliteración reduce o elimina los mecanismos de rechazo del modelo base, lo que amplía el rango de prompts que el modelo responde sin negativa.
- Capacidades de código y matemáticas del modelo base: no disponibles en detalle en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no figuran en los metadatos).
- Etiquetas think: la model card no las menciona; se remite al modelo base para instrucciones de prompting.
- Parámetros de muestreo recomendados por el finetune base: temperature 1.0, top_p 0.95, top_k 20, min_p 0, presence_penalty 0, repetition_penalty 1.0.

## Casos de uso

- Despliegue en hardware Volta (SM70): el checkpoint está específicamente construido para las rutas MoE fusionadas de SM70 en 1Cat-vLLM, por lo que es adecuado para entornos con GPUs Volta (por ejemplo, V100) donde otras cuantizaciones NVFP4 no disponen de kernels optimizados.
- Inferencia con memoria limitada mediante tensor parallelism: con `tensor_parallel_size=2` cabe en 2x16 GB, lo que permite servir el modelo en configuraciones de dos GPUs consumer o de gama media con 16 GB cada una.
- Offloading de la tabla n-gram: el payload de ~20 GB correspondiente a la tabla PLE puede sacarse de VRAM con `-lzm on` (lazy mmap) o `-ot per_layer_token_embd=CPU`, lo que facilita ejecutar el modelo en GPUs con VRAM ajustada (nunca combinando ambas opciones).
- Investigación sobre abliteración y seguridad: el checkpoint permite estudiar el efecto del merge LoRA "abliterated-P3 r2" sobre el comportamiento de rechazo del modelo base, comparando respuestas frente a Qwen/Qwen4-35B-A3B sin modificar.
- Evaluación de pipelines de cuantización NVFP4: al ser numéricamente intercambiable con los packs de RadixArk/Venus sobre los mismos pesos base, sirve como referencia para validar herramientas de cuantización y comparar precisión entre BF16, FP8 y NVFP4.
- Reproducción de merges LoRA en GGUF: los scripts incluidos (`step1_convert.sh`, `step2_merge.sh`, `step3b_export_hf.py`, `step4_roundtrip.sh`) permiten reproducir y auditar el flujo completo de conversión HF->GGUF, merge y exportación inversa con validación bit-exacta.
- Aplicaciones multimodales image-text-to-text: al heredar el pipeline del modelo base, puede emplearse en tareas de descripción de imágenes, VQA o diálogo con imágenes, siempre que el hardware y el runtime (1Cat-vLLM) estén disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 47,0 GB; la tabla n-gram (PLE) representa ~20 GB del payload y puede sacarse de VRAM con `-lzm on` o `-ot per_layer_token_embd=CPU` (no combinar ambas).
- Configuración mínima documentada: 2x16 GB con `tensor_parallel_size=2` usando 1Cat-vLLM.
- GPU recomendadas: no disponibles en la información proporcionada; el checkpoint está optimizado para SM70 (Volta, por ejemplo V100) mediante el build de 1Cat-vLLM.
- Cabe en GPU consumer: sí, en el escenario documentado de 2x16 GB con tensor parallelism; no se indica si cabe en una única GPU consumer.
- Opciones de despliegue: 1Cat-vLLM (build Volta/SM70, obligatorio para las rutas MoE fusionadas SM70); vLLM estándar no está confirmado en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TheUnderscore/Qwen4-35B-A3B-abliterated-P3-r2-NVFP4 | 42.730.400.403 totales | no disponible | NVFP4 + FP8 + BF16 (safetensors) | apache-2.0 | Merge abliterado + cuantización NVFP4; requiere 1Cat-vLLM SM70 |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | BF16 | apache-2.0 | Modelo base sin abliterar; referencia de prompting |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | no disponible | no disponible | GGUF (incluye LoRA F16) | no disponible | Fuente del LoRA abliterated-P3 r2 |
| Packs NVFP4 de RadixArk/Venus para Qwen4-35B-A3B | no disponible | no disponible | NVFP4 | no disponible | Esquema de cuantización idéntico; shards numéricamente intercambiables salvo por los pesos del merge |

## Limitaciones y advertencias

- El merge de abliteración elimina o reduce los mecanismos de rechazo del modelo base; esto puede producir respuestas a prompts que el modelo original rechazaría, con implicaciones de seguridad y cumplimiento que deben evaluarse antes de usar en producción.
- Riesgo de alucinación: no se han publicado evaluaciones específicas del checkpoint; el comportamiento del modelo base en este aspecto no está cuantificado en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Longitud de contexto no disponible; el ejemplo de uso limita `max_model_len` a 8192, lo que sugiere que contextos mayores pueden requerir configuración adicional o no estar soportados en este despliegue.
- Dependencia de runtime: requiere 1Cat-vLLM (build Volta/SM70) para las rutas MoE fusionadas; no se garantiza funcionamiento en vLLM estándar ni en otros runtimes.
- La cuantización NVFP4 puede degradar la precisión respecto al BF16 original; no se han publicado métricas de degradación.
- Restricciones de licencia: apache-2.0 según los metadatos, pero la licencia del LoRA de abliteración de SC117 no está disponible en la información proporcionada; conviene verificarla antes de uso comercial.
- El checkpoint no incluye datos de benchmarks propios; cualquier afirmación de rendimiento debe basarse en evaluaciones externas.
- La tabla n-gram (PLE) de ~20 GB condiciona el despliegue: sin offloading, la VRAM necesaria es considerablemente mayor que la de los pesos cuantizados.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-abliterated-P3-r2-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio del LoRA de abliteración: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- LoRA F16: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/resolve/main/Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf
- Documentación del pipeline de merge: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-abliterated-P3-r2-NVFP4/blob/main/apply_lora_gguf.md
- Runtime 1Cat-vLLM: https://github.com/1CatAI/1Cat-vLLM
