# timbuksu/Ling-3.2-Air-NVFP4-FLARE

## Resumen

Ling-3.2-Air-NVFP4-FLARE es un paquete de inferencia en formato Flare para el modelo multimodal Ling-3.2-Air de inclusionAI, cuantizado a NVFP4/MXFP8 y exportado por el usuario timbuksu. No se trata de un modelo entrenado desde cero, sino de una compilación específica de kernels CUDA precompilados, pesos comprimidos con CSF y grafos CUDA capturados, destinada a servir el modelo en una única GPU NVIDIA Blackwell SM120 (gb202) de 96 GiB mediante el runtime en Rust Flare, sin Python ni compilación en tiempo de ejecución.

El modelo subyacente es un decoder híbrido de 42 capas que combina 35 capas KDA (atención lineal) con 7 capas de Gated MLA con cabeceras agrupadas, 40 capas MoE de 512 expertos y 2 MLPs densos, más una torre de visión de 27 capas `qwen3_moe_vit` con proyector MLP de 2 capas y M-RoPE 3D. Soporta contexto nativo de 262.144 tokens, decodificación especulativa con cabecera MTP y hasta 16 peticiones concurrentes de texto y 4 de visión.

Su relevancia radica en que demuestra un despliegue de un MoE multimodal de gran tamaño en un solo acelerador Blackwell con cuantización NVFP4 calibrada por GPTQ, algo que los runtimes convencionales (Transformers, vLLM, SGLang, llama.cpp) no pueden cargar directamente por el formato propietario de este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder híbrido de 42 capas (35 KDA + 7 Gated MLA head-wise, 2 MLP densos + 40 MoE de 512 expertos) + capa 42 Gated MLA + MTP MoE + torre de visión `qwen3_moe_vit` de 27 capas + proyector MLP de 2 capas (M-RoPE 3D) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE de 512 expertos por capa en 40 capas; número de expertos activos no indicado) |
| Longitud de contexto | 262.144 tokens (256K nativos); chunk de prefill de 4.096 tokens |
| Tipos de cuantizacion | NVFP4 calibrado con GPTQ en expertos enrutados (W4A16 en decode, W4A4 en prefill, escalas comprimidas con CSF); MXFP8 en proyecciones densas, de atención y compartidas; BF16 en `kv_b_proj`/`g_proj` de MLA, torre de visión, proyector, normas, embeddings y `lm_head` objetivo; cabecera draft MTP en MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare nativo (kernels CUDA precompilados, pesos CSF, grafos CUDA); el checkpoint fuente en formato ModelOpt safetensors está en `timbuksu/Ling-3.2-Air-NVFP4-FLARE-src` |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 42 capas que alterna 35 capas KDA (atención lineal, presumiblemente del tipo Kimi Delta Attention) con 7 capas de Gated MLA con cabeceras agrupadas. De las capas FFN, 2 son MLPs densos y 40 son capas MoE con 512 expertos cada una. Se añade una capa 42 de Gated MLA con cabecera MTP (multi-token prediction) para decodificación especulativa, más una torre de visión `qwen3_moe_vit` de 27 capas con proyector MLP de 2 capas y codificación posicional M-RoPE 3D centrada.

No se dispone de datos sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO). La cuantización sí está documentada: los expertos enrutados usan NVFP4 calibrado con GPTQ con escalas comprimidas mediante CSF, las proyecciones densas y de atención usan MXFP8, y se mantienen en BF16 las proyecciones críticas de MLA (`kv_b_proj`, `g_proj`), la torre de visión, el proyector, las normas, los embeddings y el `lm_head` objetivo. La decodificación especulativa emplea la cabecera MTP en MXFP8 con verificación exacta contra el `lm_head` BF16, con anchos adaptativos de 1 a 8 y hasta 7 tokens draft por ronda, y una capacidad de tokens especulativos de 64.

## Capacidades

- Generación de texto y razonamiento multimodal (texto e imagen como entrada).
- Comprensión de imágenes mediante la torre `qwen3_moe_vit`, con hasta 4.194.304 píxeles por imagen y buckets de parches de 256, 1.024, 4.096 y 16.384.
- Modo de razonamiento explícito con etiquetas think, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}` en `/v1/chat/completions`.
- Decodificación especulativa con cabecera MTP y selección adaptativa de ancho (1 a 8).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Servicio concurrente: hasta 16 peticiones de texto y 4 ranuras de visión simultáneas.
- Entrada de imágenes en formato OpenAI `image_url` (data URLs o base64 PNG/JPEG/WebP).
- Plantilla de chat Jinja de Bailing V3 con control de `enable_thinking`.
- No se documenta soporte explícito de tool calling, function calling ni uso de agentes en la información disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a los 262.144 tokens de contexto, el modelo puede procesar informes, contratos o expedientes completos con figuras y tablas incrustadas en una sola pasada, sin troceado agresivo.
- Atención al cliente multimodal: admite conversaciones multi-turno con 16 peticiones concurrentes de texto y 4 de visión, lo que permite que varios usuarios envíen capturas o fotos de productos y reciban respuestas en el mismo hilo.
- Procesamiento de imágenes de alta resolución: con hasta 4,2 megapíxeles por imagen y buckets de parches configurables, es adecuado para OCR de documentos, inspección visual de planos o lectura de etiquetas en imágenes de calidad variable.
- Generación asistida con razonamiento controlado: el modo think permite activar cadenas de razonamiento para tareas complejas y desactivarlo para respuestas directas de baja latencia, útil en asistentes de soporte técnico o análisis de datos.
- Despliegue en infraestructura de un solo acelerador: al ejecutarse en una única GPU SM120 de 96 GiB con TP=1, encaja en entornos on-premise con una RTX PRO 6000 Blackwell Server Edition, sin necesidad de clúster multi-GPU.
- Servicio de inferencia de baja latencia con decodificación especulativa: la cabecera MTP con anchos adaptativos reduce el número de pasos de decodificación, útil en aplicaciones interactivas con requisitos de tiempo de respuesta ajustados.
- Integración en contenedores Docker: la imagen `ghcr.io/timothysu/hyperflare-inference:ling-3.2-air` permite desplegar el servicio sin toolkit CUDA ni Python en el contenedor, simplificando la operación en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está diseñado para una única GPU NVIDIA SM120 / gb202 de 96 GiB (RTX PRO 6000 Blackwell Server Edition), con tensor parallelism igual a 1. El tamaño del repositorio es de 84,4 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (SM120, 96 GiB). No se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo; el requisito mínimo documentado es un acelerador Blackwell SM120 de 96 GiB.
- Despliegue: runtime Flare en Rust (`flare run timbuksu/Ling-3.2-Air-NVFP4-FLARE --gpus 0`) o contenedor Docker `ghcr.io/timothysu/hyperflare-inference:ling-3.2-air` (linux/amd64, requiere driver NVIDIA y NVIDIA Container Toolkit). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este paquete directamente.
- Latencia y throughput: no disponible. El paquete se exportó con `--lock-gpu-clocks` en SM120, lo que sugiere que las cifras de rendimiento dependen de relojes bloqueados, pero no se publican valores concretos.
- Configuración de servicio: puerto 8000 por defecto, `--ulimit memlock=-1:-1`, y perfil seccomp con permisos `io_uring` si se habilita offload de prefix-cache a disco en Docker.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-Air-NVFP4-FLARE (este) | no disponible (MoE de 512 expertos, 40 capas) | 262.144 tokens | Texto e imagen | MIT | Paquete Flare para SM120 96 GiB; fuente en `Ling-3.2-Air-NVFP4-FLARE-src` |
| inclusionAI/Ling-3.2-Air | no disponible | no disponible | Texto e imagen (presumible) | no disponible | Hugging Face, checkpoint original |
| timbuksu/Ling-3.2-Air-NVFP4-FLARE-src | no disponible | no disponible | Texto e imagen | MIT (según este paquete) | Hugging Face, safetensors ModelOpt para Flare |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría (por ejemplo, otros MoE multimodales cuantizados a 4 bits); los parámetros totales y activos del modelo base no están publicados en la información disponible.

## Limitaciones y advertencias

- El paquete solo funciona en GPUs NVIDIA Blackwell SM120 (gb202) de 96 GiB; no es portable a otras arquitecturas ni a GPUs de menor memoria.
- No es cargable por Transformers, vLLM, SGLang ni llama.cpp; requiere el runtime Flare o la imagen Docker específica.
- La cuantización NVFP4 en expertos y MXFP8 en proyecciones puede introducir degradación de calidad frente al modelo en BF16; no se publican evaluaciones que cuantifiquen esa pérdida.
- El proceso de arranque exige aprobar explícitamente la clave de firma Ed25519 del publicador (`timbuksu`) mediante `--dangerously-accept-publisher` y `--dangerously-approve-key`; en modo interactivo hay que teclear el nombre del publicador. Es un paso de confianza que conviene revisar en entornos de producción.
- Los idiomas soportados no están documentados, por lo que no se puede garantizar el rendimiento multilingüe.
- No se documenta soporte de tool calling ni de flujos de agentes; si se necesitan, habría que evaluarlo empíricamente.
- El modo think está activado por defecto en la plantilla de chat; para respuestas directas hay que pasar `enable_thinking: false`, lo que afecta a latencia y coste.
- La licencia MIT del paquete no aclara necesariamente los términos del modelo base de inclusionAI; conviene verificar la licencia del checkpoint original antes de uso comercial.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/timbuksu/Ling-3.2-Air-NVFP4-FLARE
- Checkpoint fuente en formato Flare (safetensors ModelOpt): https://huggingface.co/timbuksu/Ling-3.2-Air-NVFP4-FLARE-src
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.2-Air
- Imagen Docker de servicio: ghcr.io/timothysu/hyperflare-inference:ling-3.2-air
- Repositorio del runtime Flare (rama `ling-3.2-air-tp1-blackwell`): timothysu/hyperflare-inference (no se proporciona URL directa en la información disponible)
