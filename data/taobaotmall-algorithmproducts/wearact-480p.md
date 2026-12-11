# TaobaoTmall-AlgorithmProducts/WearAct-480p

## Resumen

WearAct-480p es un modelo generativo de vídeo para *virtual try-on* (probador virtual) en streaming, desarrollado por TaobaoTmall-AlgorithmProducts (Alibaba). Se trata de un checkpoint de difusión causal afinado sobre el backbone Wan-AI/Wan2.2-TI2V-5B, con aproximadamente 5.000 millones de parámetros en `bfloat16`. El modelo edita flujos de vídeo fragmento a fragmento sin acceder a fotogramas futuros, lo que permite aplicaciones interactivas en tiempo real.

El problema que resuelve es el de la sustitución de prendas en vídeo de forma coherente temporalmente y sin alucinaciones. A diferencia de los enfoques de try-on por imagen, WearAct procesa secuencias de vídeo de forma causal, manteniendo la identidad del sujeto y la integridad de la prenda a lo largo de todo el clip. Incorpora dos innovaciones clave: WearAlign (alineamiento de la prenda de referencia) y Event-Guided Streaming RL (aprendizaje por refuerzo guiado por eventos para decidir entre ejecutar el cambio de prenda o rechazarlo cuando no es físicamente plausible).

Es relevante ahora porque aborda el try-on de vídeo en un régimen de streaming con memoria KV constante (O(1)) mediante ventanas deslizantes y tokens *sink*, lo que lo hace viable para producción interactiva. El checkpoint está pensado para 480p con resolución por buckets de relación de aspecto (hasta 832×480) y se distribuye con licencia CC-BY-NC-ND-4.0, es decir, solo para uso no comercial y sin obras derivadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) causal con patch embedding TokenCat de 48 canales; destilado de Wan2.2-TI2V-5B |
| Parámetros totales | 4.999.787.712 (~5,0B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | streaming causal continuo; ventana local `local_attn_size=4` con tokens sink (memoria KV O(1)) |
| Tipos de cuantización | no disponible (checkpoint publicado en bfloat16 plano) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | cc-by-nc-nd-4.0 |
| Formato de pesos | safetensors (`model.safetensors`, 825 tensores, 9,31 GiB) + `config.json` |

## Arquitectura y entrenamiento

WearAct-480p es un generador de difusión de tipo DiT causal construido sobre Wan2.2-TI2V-5B. Utiliza un patch embedding y una cabeza de salida compartidos de 48 canales (`enable_tokencat=true`, `patch_input_channels=48`) que coinciden con el VAE 3D de 48 canales de Wan2.2. El procesamiento es por bloques: `num_frame_per_block=2` implica 2 fotogramas latentes por chunk (5 fotogramas RGB en el chunk 0 y 8 fotogramas RGB en cada chunk posterior). Emplea RoPE relativo a ventana deslizante con modo `window_chunk_sink`, fijando tokens de referencia de la prenda y tokens sink del primer chunk, lo que mantiene la memoria KV acotada en flujos largos.

El muestreo es progresivo y agresivo en coste: 4 pasos de denoising (`[1000, 750, 500, 250]`) en el chunk 0 y solo 2 pasos (`[1000, 500]`) por chunk en el resto del stream. El entrenamiento combina destilación sobre Wan2.2-5B, el mecanismo WearAlign para alinear la prenda de referencia y Event-Guided Streaming RL, que entrena al modelo para distinguir entre *Execution* (aplicar la prenda) y *Rejection* (rechazar el cambio cuando no es plausible), evitando alucinaciones. El modelo es *prompt-free* en cuanto a interacción persona-prenda: no requiere prompt textual para decidir la interacción, aunque la API acepta un prompt descriptivo. Los detalles sobre volumen de tokens de entrenamiento y composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Generación y edición de vídeo *video-to-video* para virtual try-on de prendas superiores sobre personas en movimiento.
- Streaming causal por chunks: emite fotogramas de salida inmediatamente por cada chunk, sin mirar fotogramas futuros.
- Interacción persona-prenda sin prompt: ejecución física del cambio de prenda o rechazo libre de alucinaciones (Event-Guided Streaming RL).
- Coherencia temporal a lo largo de secuencias largas gracias a la ventana deslizante con tokens sink y memoria KV O(1).
- Soporte de múltiples relaciones de aspecto mediante buckets 480p: (480, 832), (544, 736), (640, 640), (736, 544), (832, 480).
- Condicionamiento por imagen de referencia de la prenda e imagen/vídeo de entrada.
- Capacidades multilingües limitadas a inglés y chino (prompts).
- No se documentan tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Probador virtual en comercio electrónico: dado un vídeo del cliente y una imagen de la prenda, generar un vídeo donde el cliente la lleva puesta, con coherencia temporal y sin necesidad de captura 3D. Adecuado por su naturaleza causal y su resolución 480p.
- Demostración interactiva en web en tiempo real: el modo streaming por chunks permite emitir fotogramas conforme llega el vídeo de entrada, habilitando experiencias tipo espejo en la demo 720p en vivo.
- Previsualización de catálogo de moda: generar clips cortos de modelos virtuales probando distintas prendas a partir de una referencia, reduciendo coste de producción fotográfica.
- Filtrado automático de solicitudes no plausibles: el modo *Rejection* evita generar resultados falsos cuando la prenda no encaja físicamente, útil en pipelines de validación automática.
- Investigación en difusión causal de vídeo: sirve como checkpoint de referencia para estudiar destilación y RL en streaming de vídeo con memoria acotada.
- Evaluación comparativa sobre WearAct-Bench: permite reproducir resultados del benchmark oficial con inferencia batch multi-GPU (`torchrun --nproc_per_node=8`).
- Integración en aplicaciones de edición de vídeo: sustituir prendas en clips existentes manteniendo identidad y movimiento, mediante la API `WanVideoEditPipeline.stream`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio referencia el dataset WearAct-Bench y un script de inferencia batch (`benchmark/infer_be...`), pero no se incluyen cifras numéricas de métricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos en bfloat16 ocupan ~9,31 GiB, más el VAE de Wan2.2 y el codificador de texto `umt5-xxl` (bf16), por lo que se requiere holgura adicional de memoria.
- GPU recomendadas: no especificadas en la información; por tamaño y uso de `bfloat16` con `cuda:0`, se orienta a GPU de datacenter (A100, H100) y, presumiblemente, a GPU consumer de gama alta con suficiente VRAM (no confirmado).
- ¿Cabe en GPU consumer?: no confirmado en la documentación; el tamaño de pesos (~9,31 GiB) más módulos auxiliares sugiere que solo en GPU con VRAM amplia.
- Opciones de despliegue: pipeline propio `inference/main.py` y API Python `WanVideoEditPipeline`; inferencia batch multi-GPU con `torchrun`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles; el diseño con 2 pasos de denoising por chunk y ventana KV O(1) está orientado a baja latencia en streaming, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WearAct-480p | ~5,0B | Causal por chunks, KV O(1) | Virtual try-on en vídeo | cc-by-nc-nd-4.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B (base) | ~5,0B | Generación texto/imagen a vídeo (no causal streaming) | Generación de vídeo | según modelo base (no disponible aquí) | Hugging Face |
| Alternativas de try-on en vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de try-on en vídeo en la información proporcionada; la comparación con el backbone Wan2.2-TI2V-5B se limita a la relación de destilación y reutilización de módulos (VAE, codificador de texto).

## Limitaciones y advertencias

- Licencia CC-BY-NC-ND-4.0: prohíbe uso comercial y obras derivadas; no apta para producción comercial sin licencia adicional.
- Resolución limitada a 480p por buckets; la demo en vivo es 720p, pero el checkpoint publicado es 480p.
- Idiomas de prompt limitados a inglés y chino.
- Riesgo de alucinación mitigado por el modo *Rejection*, pero no eliminado; pueden aparecer artefactos en prendas complejas o movimientos rápidos.
- Dependencia de módulos del modelo base (config, VAE `Wan2.2_VAE.pth`, codificador `umt5-xxl`); no es autónomo.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que dificulta auditar sesgos demográficos o de vestimenta.
- Sin cifras publicadas de benchmarks ni de latencia/throughput; la evaluación en producción requiere pruebas propias.
- El modelo está orientado a prendas superiores y a interacción persona-prenda; otros tipos de prenda no están confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/TaobaoTmall-AlgorithmProducts/WearAct-480p
- ModelScope: https://modelscope.cn/models/TaoTianGroup/WearAct-480p
- Demo en vivo (720p): https://wearact-streaming-demo.alibaba-inc.com/
- Página del proyecto: https://taobaotmall-algorithmproducts.github.io/wearact/
- Repositorio de código: https://github.com/TaobaoTmall-AlgorithmProducts/WearAct
- Paper (arXiv): https://arxiv.org/abs/2612.13700
- Dataset de benchmark (Hugging Face): https://huggingface.co/datasets/TaobaoTmall-AlgorithmProducts/WearAct-Bench
- Dataset de benchmark (ModelScope): https://modelscope.cn/datasets/TaoTianGroup/WearAct-Bench
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
