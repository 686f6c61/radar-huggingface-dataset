# schneewolflabs/Kintsugi-v2-Base-35B-A3B-s1

## Resumen

Kintsugi-v2-Base-35B-A3B-s1 es un checkpoint de ajuste fino completo (SFT, «Stage 1», previo a una fase ORPO no incluida en este repositorio) del modelo multimodal y MoE Qwen/Qwen4-35B-A3B, desarrollado por Schneewolf Labs. Parte de los pesos BF16 originales del modelo base, sobre los que aplica antes del entrenamiento un overlay de `lm_head` de rango 1 denominado Enpitsu-JA v2.1, y entrena únicamente el backbone de atención/DeltaNet y los expertos MoE enrutados.

La arquitectura es de tipo Mixture-of-Experts (clase `Qwen4MoeTextDecoderLayer`), multimodal imagen-texto, con torre de visión congelada y cabeza MTP también congelada. El autor indica ~56,8B parámetros totales y ~34,5B entrenables; la etiqueta A3B sugiere ~3B parámetros activos por token. El repositorio ocupa 111,9 GB en safetensors BF16 (tres shards), lo que permite inferencia en hardware de gama alta pero no en GPU de consumo sin cuantizar.

Su relevancia es acotada: es un checkpoint intermedio de un pipeline propio (Merlina 3.2.9 + Grimoire 2.3.0) con 0 descargas y 0 likes en el momento de la consulta, entrenado sobre un dataset pequeño (2.554 filas) y con secuencia máxima de 2.048 tokens. Resulta útil como referencia de reproducibilidad del proceso de SFT y para experimentar con la variante de `lm_head` orientada a japonés, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), clase de capa `Qwen4MoeTextDecoderLayer`; backbone de atención y DeltaNet, torre de visión congelada, cabeza MTP congelada |
| Parametros totales | ~56,8B (según la model card del autor) |
| Parametros activos | ~3B (inferido de la denominación A3B; no se detalla en la ficha del autor) |
| Longitud de contexto | No especificada para el modelo; el entrenamiento se realizó con secuencia máxima de 2.048 tokens |
| Tipos de cuantizacion | No se publican cuantizaciones; los pesos se distribuyen en BF16 |
| Idiomas soportados | en, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 111,96 GB, BF16) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo (`sft`, `use_lora=false`, `use_4bit=false`) sobre Qwen/Qwen4-35B-A3B en precisión `bfloat16`, con FSDP `FULL_SHARD` y `fsdp_transformer_layer_cls=Qwen4MoeTextDecoderLayer`, distribuido en 4× NVIDIA H200 (RunPod Secure Cloud). Antes del congelado y del envoltorio FSDP se aplicó un overlay de rango 1 sobre `lm_head` (`kessel-overlay-lmhead.safetensors`, Enpitsu-JA v2.1) sobre los pesos BF16 del modelo base.

Los módulos no pertenecientes al backbone quedaron congelados: `ple_embedding`, `.ple.`, `model.visual.`, `visual.`, `embed_tokens`, `lm_head` y `mtp.`, preservando bit a bit el `lm_head` de Enpitsu-JA v2.1, los embeddings n-gram PLE, la torre de visión, los embeddings de tokens y la cabeza MTP. Solo se actualizaron los expertos MoE enrutados y el backbone de atención/DeltaNet, con ~34,5B parámetros entrenables de ~56,8B totales.

Datos y proceso: dataset `schneewolflabs/Kintsugi-v2-Stage1-SFT` (split `train`, 2.554 filas, barajado, `test_size=0.001`), formato `raw` con `enable_thinking=true` y `auto_detect_thinking=true`, entrenamiento sobre todos los turnos de asistente (`train_on=all_assistant`). Una época (159 pasos de optimizador), batch por dispositivo 4, acumulación de gradientes 1 (batch global efectivo 16), `max_sequence_length=2048` con `max_prompt_length=1024` y `prompt_truncation=keep_end`. Optimizador `adamw_8bit` (beta1 0,9, beta2 0,999, eps 1e-8), learning rate 8e-6 con scheduler coseno y `warmup_ratio=0.06`, weight decay 0,01, `max_grad_norm=1.0`, gradient checkpointing activado y semilla 42. Pérdida en el paso 1: 0,9379; pérdida final en el paso 159: 0,8391 (mínimo 0,7682). Memoria GPU pico: ~95,0 GiB por GPU. Entorno: `torch 2.11.0+cu128`, `transformers 5.27.1`, `accelerate 1.16.0`, `bitsandbytes 0.51.0`.

## Capacidades

- Generación de texto con soporte declarado de modo de razonamiento: el entrenamiento usó `enable_thinking=true` con detección automática de etiquetas think en los datos.
- Procesamiento de imagen y texto (`pipeline_tag`: image-text-to-text), con torre de visión heredada y congelada del modelo base Qwen4-35B-A3B.
- Capacidad multilingüe limitada a inglés, japonés y chino según los metadatos del repositorio.
- Mejora esperada en japonés por el overlay `lm_head` de rango 1 (Enpitsu-JA v2.1), que no ha sido verificada con evaluaciones publicadas.
- Cabeza de predicción multi-token (MTP) preservada bit a bit del modelo base, lo que en principio habilita decodificación especulativa, aunque no se documentan mediciones.
- Soporte de tool calling y de flujos agénticos: no documentado en la información disponible, aunque el modelo base y el formato de etiquetas de la familia Qwen suelen contemplarlo.
- No se documentan capacidades de audio, vídeo ni ejecución de código.

## Casos de uso

- Evaluación comparativa de estrategias de ajuste fino: el checkpoint permite replicar el pipeline Merlina + Grimoire sobre Qwen4-35B-A3B con FSDP y medir el efecto del congelado selectivo (expertos y backbone frente a visión, embeddings y `lm_head`) en una ablación controlada.
- Investigación del overlay de `lm_head` para japonés: al conservar bit a bit el `lm_head` de Enpitsu-JA v2.1, sirve para estudiar si un ajuste de rango 1 en la cabeza de salida mejora la generación en `ja` sin tocar vocabulario ni embeddings.
- Punto de partida para una segunda fase de alineación (ORPO): la propia ficha indica que este es el estado previo a ORPO, de modo que puede reutilizarse como inicialización para experimentos de preferencia con datos propios.
- Prototipado multimodal con contexto moderado: tareas de descripción de imágenes, extracción de información de capturas o documentos y respuesta a preguntas sobre imagen en inglés, japonés o chino, dentro de la ventana de 2.048 tokens empleada en entrenamiento.
- Análisis de coste de infraestructura: permite estimar requisitos reales de memoria (95 GiB por GPU en entrenamiento con FSDP en 4× H200) y planificar presupuestos de ajuste fino de modelos MoE de ~57B parámetros.
- Reproducción de entrenamiento en entornos de nube: los hiperparámetros y el entorno de software están documentados con precisión (159 pasos, lr 8e-6, batch global 16, semilla 42), lo que facilita auditar la reproducibilidad del experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos numéricos de proceso son los de entrenamiento: pérdida inicial 0,9379, pérdida final 0,8391, mínimo 0,7682 tras 159 pasos y 1 época sobre 2.554 filas.

## Requisitos de hardware

- VRAM en entrenamiento (dato real del autor): ~95,0 GiB por GPU con FSDP `FULL_SHARD`, gradient checkpointing y BF16 en 4× NVIDIA H200.
- VRAM en inferencia: no publicada. Como referencia de orden de magnitud, los pesos BF16 ocupan 111,96 GB, por lo que la carga completa no cabe en una GPU de consumo; se requiere cuantización para acercarse a gama alta de consumo.
- GPU recomendadas para servir el modelo sin cuantizar: H200, H100 o A100 de 80 GB en configuración multi-GPU.
- GPU de consumo: no cabe en BF16 en ninguna RTX; con cuantización de 4 bits sería necesario validarlo empíricamente, ya que no hay `llama.cpp`/GGUF publicados.
- Opciones de despliegue: compatible con `transformers` (biblioteca declarada) y con endpoints compatibles (`endpoints_compatible` en los tags); para servidores de alto rendimiento vLLM o TGI serían las opciones naturales, aunque no hay confirmación del autor. No hay repositorio GGUF, Ollama ni cuantizaciones AWQ/GPTQ publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kintsugi-v2-Base-35B-A3B-s1 | ~56,8B totales / ~3B activos (MoE) | No especificado; entrenado a 2.048 | apache-2.0 | SFT de 1 época, multimodal, congelado selectivo, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B totales / ~3B activos | No disponible en la información | No disponible en la información | Modelo base oficial; base de este ajuste |
| Enpitsu-JA (variante v2.1 del overlay) | No disponible | No disponible | No disponible | Aporta únicamente el `lm_head` de rango 1 usado en el overlay |
| Otras variantes Qwen4-35B-A3B | No disponibles | No disponibles | No disponibles | No constan en la información proporcionada |

No hay más modelos comparables documentados en la información disponible; la comparación en benchmarks queda pendiente de publicación de resultados.

## Limitaciones y advertencias

- Checkpoint intermedio: es un estado «Stage 1» previo a ORPO, no un modelo final alineado.
- Entrenamiento muy corto y dataset reducido: 2.554 filas y 159 pasos, con pérdida de entrenamiento de 0,8391; no se reportan métricas de validación, por lo que el riesgo de sobreajuste al dominio del dataset es relevante.
- Ventana de entrenamiento de 2.048 tokens: el comportamiento con contextos mucho más largos no está validado, aunque la arquitectura base pueda soportarlos.
- Idiomas limitados a inglés, japonés y chino en los metadatos; el español no figura como idioma soportado y el rendimiento en `es` es desconocido.
- Riesgo de alucinación no cuantificado: no hay evaluaciones publicadas de fidelidad ni de seguridad.
- Módulos congelados (torre de visión, embeddings, `lm_head`, PLE y cabeza MTP) implican que las capacidades visuales no se han adaptado al nuevo conjunto de datos.
- Licencia apache-2.0 declarada en el repositorio, pero las condiciones del modelo base Qwen/Qwen4-35B-A3B no están detalladas en la información disponible; conviene verificarlas antes de uso comercial.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- Tamaño de 111,96 GB en tres shards: descarga e inferencia costosas; requiere almacenamiento y memoria elevados.
- El recuento de parámetros no está verificado por la plataforma y procede de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/schneewolflabs/Kintsugi-v2-Base-35B-A3B-s1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/schneewolflabs/Kintsugi-v2-Stage1-SFT
- Merlina (herramienta de entrenamiento): https://github.com/Schneewolf-Labs/Merlina
- Grimoire (framework complementario): https://github.com/Schneewolf-Labs/grimoire
- Imagen «Trained with Merlina»: https://raw.githubusercontent.com/Schneewolf-Labs/Merlina/refs/heads/main/frontend/madewithmerlina_smol.png
