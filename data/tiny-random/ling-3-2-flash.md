# tiny-random/ling-3.2-flash

## Resumen

Ling-3.2-flash es un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) desarrollado por inclusionAI (Ant Group), disenado para cargas de trabajo de razonamiento hibrido, codigo y agentes con ventanas de contexto muy largas. El modelo original, segun las fuentes publicas, cuenta con 560.000 millones de parametros totales y aproximadamente 25.000 millones de parametros activos, con una ventana de contexto de hasta 1 millon de tokens y capacidad nativa de entrada de texto, imagen y video. Su arquitectura combina atencion hibrida KDA/MLA con expertos en formato bloque-FP8 y un tower de vision.

El repositorio que nos ocupa, `tiny-random/ling-3.2-flash`, no es el modelo real: es un checkpoint diminuto de inicializacion aleatoria generado a partir de la arquitectura del modelo base para tareas de prueba y depuracion del stack de inferencia (SGLang). Contiene 100.275.616 parametros reales y pesa 0,1 GB, replicando la estructura de capas, expertos, atencion y tower de vision del modelo original a escala reducida.

Es relevante ahora porque permite a desarrolladores validar pipelines de despliegue con la arquitectura `bailing_moe_v3_vl` sin necesidad de aprovisionar cientos de GB de VRAM, y porque documenta de forma explicita los detalles estructurales del Ling-3.2-flash real (capas decodificadoras, rangos LoRA, precision de checkpoint, configuracion de vision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE hibrida KDA/MLA con vision tower) |
| Parametros totales | 100.275.616 (checkpoint tiny); 560.000 millones en el modelo base |
| Parametros activos | no disponible para el tiny; ~25.000 millones en el modelo base |
| Longitud de contexto | 1.000.000 tokens (modelo base); 2048 en el ejemplo de servicio del tiny |
| Tipos de cuantizacion | FP8 bloque 128x128 (expertos); mezcla BF16/F32 en el checkpoint |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 141,16 MB) |

## Arquitectura y entrenamiento

El checkpoint tiny replica la arquitectura `bailing_moe_v3_vl` del Ling-3.2-flash original: un transformer MoE con 16 capas decodificadoras (frente a 72 en el modelo real), 4 capas densas antes del bloque MoE, 16 expertos enrutados con top-k=8 (frente a 512/8), anchura oculta de 128, anchura densa de 512 y anchura de experto de 512. La atencion usa cabeceras de 8 con rango LoRA de KV de 512 y rango LoRA de Q de 128, manteniendo las mismas anchuras de QK nope+RoPE (128+64) y V (128) que el modelo grande. Incluye una capa MTP (multi-token prediction) y un tower de vision de 4 capas de profundidad con anchura oculta de 32 (frente a 27/1152 en el original). El vocabulario es de 157.184 tokens con embeddings no atados.

El modelo base emplea una arquitectura hibrida que combina atencion KDA (kernelized delta attention) con MLA (multi-head latent attention), organizada en grupos KDA-MLA de 8. Los expertos se almacenan en FP8 con bloques de cuantizacion de 128x128, mientras que algunas partes se mantienen en BF16 o F32. El checkpoint tiny fue generado con inicializacion aleatoria (no entrenado) por el script `.meta/create_model.py`, presumiblemente usando GPT-6.1-Sol segun la model card. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento hibrido (modo de razonamiento segun las fuentes del modelo base).
- Procesamiento de imagen y video (pipeline image-text-to-text, tower de vision integrado).
- Capacidad de conversacion multi-turno.
- Soporte de contexto largo (hasta 1M tokens en el modelo base).
- Orientado a tareas de codigo y flujos de agentes (segun las fuentes publicas del modelo base).
- El checkpoint tiny no esta entrenado: sus salidas son aleatorias y no tienen valor semantico.

## Casos de uso

- Pruebas de integracion de SGLang: validar que el servidor levanta correctamente con la arquitectura `bailing_moe_v3_vl`, comprobando endpoints `/v1/chat/completions` con texto, imagen y video antes de desplegar el modelo real.
- Desarrollo de pipelines multimodales: probar el procesamiento de imagenes (via OpenCV) y video (via decord o torchcodec) con el procesador remoto del modelo sin consumir recursos de GPU significativos.
- CI/CD de infraestructura de inferencia: usar el checkpoint tiny en tests automatizados que verifiquen compatibilidad de versiones de SGLang, backend de atencion Triton y configuracion de tensor parallelism (TP=4).
- Validacion de cuantizacion FP8 por bloques: comprobar que el cuantizador por grupos de 128 elementos funciona correctamente con la anchura oculta de 128 del checkpoint.
- Depuracion de code paths de vision: verificar la ruta de lectura de video con `FORCE_BAILINGNATIVE_VIDEO_READER=decord` y la integracion de FFmpeg/torchcodec.
- Benchmarking de latencia del servidor: medir overhead de arranque, memoria estatica (mem-fraction-static 0.2) y throughput base del stack SGLang sin la carga del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint tiny ocupa 141,16 MB en disco y puede servirse con TP=4 en GPUs de consumo, aunque el ejemplo oficial usa configuracion multi-GPU.
- VRAM estimada para el tiny: inferior a 1 GB en bfloat16, mas overhead de SGLang (mem-fraction-static 0.2).
- GPU recomendadas para el tiny: cualquier GPU con soporte de Triton y al menos 4 GB de VRAM; el ejemplo usa TP=4.
- Para el modelo base (560B totales, ~25B activos): el autor recomienda TP=8 en 8 GPU de clase 141 GB (H20-3e/H200) o nodos Blackwell de 4 GPU; TP=8 en H100/H800 de 80 GB.
- Despliegue: SGLang es el unico backend verificado en la model card (`sglang serve`). Requiere `--trust-remote-code`, `--enable-multimodal` y `--attention-backend triton`.
- Dependencias: `opencv-python-headless` y `decord` para el procesamiento de imagen/video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash (base) | 560.000 M | ~25.000 M | 1.000.000 | no disponible | Hugging Face, OpenRouter, NanoGPT |
| tiny-random/ling-3.2-flash | 100,3 M | no disponible | 2048 (ejemplo) | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con modelos alternativos concretos de la misma categoria.

## Limitaciones y advertencias

- El checkpoint tiny tiene pesos inicializados aleatoriamente: no ha sido entrenado y sus salidas carecen de coherencia o utilidad semantica.
- No debe usarse en produccion ni para evaluar calidad; su unico proposito es testing y depuracion de infraestructura.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- Los idiomas soportados no estan documentados en la informacion disponible.
- El modelo base puede alucinar y presentar sesgos, aunque no se han documentado sesgos especificos.
- El checkpoint tiny mantiene la anchura oculta en 128 para que el cuantizador bloque-FP8 de 128 funcione; esto limita la fidelidad estructural respecto al modelo real.
- El code path de video requiere FFmpeg o la variable `FORCE_BAILINGNATIVE_VIDEO_READER=decord`; sin ellas el import de torchcodec falla.
- El procesador es codigo remoto: requiere `--trust-remote-code`, lo que implica ejecutar codigo no auditado.

## Enlaces

- [Hugging Face: tiny-random/ling-3.2-flash](https://huggingface.co/tiny-random/ling-3.2-flash)
- [Hugging Face: inclusionAI/Ling-3.2-flash](https://huggingface.co/inclusionAI/Ling-3.2-flash)
- [OpenRouter: Ling 3.2 Flash](https://openrouter.ai/inclusionai/ling-3.2-flash:free)
- [Ant Ling developer docs](https://developer.ant-ling.com/en/docs/models/ling/)
- [Gradually.ai: Ling-3.2-flash](https://www.gradually.ai/en/ai-models/ling-3.2-flash/)
- [NanoGPT: Ling 3.2 Flash](https://nano-gpt.com/models/text/inclusionai/ling-3.2-flash)
- [Ant Ling](https://www.ant-ling.com/en/)
