# OpenMOSS-Team/MOSS-VL-Realtime-FP8

## Resumen
MOSS-VL-Realtime-FP8 es la version cuantizada en FP8 del modelo de vision-lenguaje MOSS-VL-Realtime, desarrollado por OpenMOSS-Team. Esta pensado para comprension de imagen, video largo e interaccion en streaming en tiempo real, con una interfaz que procesa fotogramas uno a uno acompanados de marcas de tiempo. El checkpoint conserva la interfaz de streaming del modelo base y anade cuantizacion FP8 dinamica en pesos y activaciones, junto con una cache KV en INT8 gestionada mediante HQQ.

El modelo resuelve el problema de ejecutar inferencia de video en tiempo real con requisitos de memoria contenidos: el checkpoint validado con 30 fotogramas alcanza un pico de 25 522 MiB de VRAM de proceso y 26 249 MiB de memoria total de GPU, incluyendo una linea base de 727 MiB. Con 11 336 371 208 parametros, el repositorio ocupa 15,8 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial e investigador.

Es relevante ahora porque combina tres elementos poco frecuentes en modelos abiertos: cuantizacion FP8 con escalas estaticas por canal y activaciones dinamicas por token, cache KV INT8 con HQQ, y un protocolo de streaming con tokens de control para gestionar turnos de respuesta sobre video continuo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje con 36 capas de lenguaje no cruzadas y 12 capas de atencion cruzada, encoder de vision y merger (detalle completo no disponible) |
| Parametros totales | 11 336 371 208 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 en 252 capas lineales de auto-atencion/MLP con escalas estaticas por canal y activaciones FP8 dinamicas por token; BF16 en capas de atencion cruzada, encoder de vision, merger, embeddings, norms y lm_head; cache KV HQQ INT8 con group size 64 y residual BF16 de longitud 128 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), con codigo local `modeling_moss_vl.py` y `trust_remote_code=True` |

## Arquitectura y entrenamiento
El modelo es un vision-lenguaje con un encoder de vision y un merger en BF16 que alimentan un bloque de lenguaje de 36 capas no cruzadas mas 12 capas de atencion cruzada. Las 252 capas lineales de auto-atencion y MLP de las capas no cruzadas estan cuantizadas en FP8 E4M3 con escalas estaticas por canal y activaciones de entrada FP8 dinamicas por token, mientras que las capas de atencion cruzada permanecen en BF16. La cache KV de Transformers usa HQQ INT8 con group size 64 y un residual BF16 de 128, y el backend de atencion es FlashAttention 2.

La cuantizacion se aplica sobre el modelo base OpenMOSS-Team/MOSS-VL-Realtime y se distribuye con `recipe.yaml` (receta de compressed-tensors), `config.json` y `generation_config.json`, que activa automaticamente la cache KV HQQ INT8. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la preservacion de la interfaz de streaming con marcas de tiempo fotograma a fotograma bajo cuantizacion, con tokens de control como `<|silence|>`, `<|round_start|>` y `<|round_end|>`.

## Capacidades
- Comprension de imagen y de video largo, con pipeline `video-text-to-text`.
- Inferencia en streaming en tiempo real: sesiones que aceptan fotogramas PIL con marcas de tiempo no decrecientes y emiten fragmentos de texto de forma incremental.
- Gestion de turnos mediante tokens de control (`<|silence|>`, `<|round_start|>`, `<|round_end|>`) que permiten permanecer en silencio cuando no hay cambios relevantes.
- Generacion de texto descriptivo y narracion de eventos en video.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de extraccion de caracteristicas (tag `feature-extraction` en el Hub).
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso
- Vigilancia y analisis de video en directo: el modelo puede consumir fotogramas a 1 FPS y emitir descripciones solo cuando detecta cambios relevantes, gracias a los tokens de silencio y a la gestion de turnos por `round_start`/`round_end`.
- Narracion automatica de retransmisiones o visitas guiadas: la validacion del autor con un video aereo de Xinjiang a 1 FPS y 30 fotogramas produjo una descripcion relevante en chino, lo que demuestra su uso para locucion descriptiva continua.
- Asistentes para personas con discapacidad visual: la salida incremental por fragmentos permite sintetizar voz en paralelo mientras se procesan nuevos fotogramas, con latencia controlada por `max_tokens_per_turn`.
- Monitorizacion industrial o de trafico: el modelo puede procesar flujos de camaras con marcas de tiempo y emitir alertas textuales cuando aparece un evento, integrándose en pipelines que filtren los tokens de control.
- Analisis de video largo con preguntas: el soporte de `video-text-to-text` permite resumir o responder preguntas sobre grabaciones extensas, aunque la longitud de contexto no esta documentada.
- Prototipado de agentes multimodales en tiempo real: la API `create_realtime_session` con `frame_queue_size`, `max_tokens_per_turn` y `max_new_tokens` facilita construir demos interactivas con una sola sesion activa por instancia de modelo.
- Despliegue en entornos con GPU de 24-32 GB: al requerir algo mas de 26 GiB en el test validado, encaja en GPUs profesionales de gama media y en configuraciones multi-GPU con `device_map="auto"`.

## Benchmarks y rendimiento

| Benchmark | MOSS-VL-Realtime-FP8 | MOSS-VL-Realtime (BF16) |
|---|---|---|
| OVOBench Avg | 70,66 | 70,86 |
| StreamingBench Avg | 62,93 | 62,42 |
| OmniMMI PA | 65,50 | 66,00 |

La degradacion respecto al modelo BF16 es minima: -0,20 en OVOBench, +0,51 en StreamingBench y -0,50 en OmniMMI. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto o codigo.

## Requisitos de hardware
- VRAM estimada: el test validado de streaming con 30 fotogramas alcanzo un pico de 25 522 MiB de VRAM de proceso y 26 249 MiB de memoria total de GPU, con una linea base de 727 MiB.
- GPU recomendadas: NVIDIA con mas de 26 GiB de memoria disponible; no se especifican modelos concretos en la informacion proporcionada.
- Cabe en GPU de consumo de 24 GB solo si se recurre a sharding multi-GPU con `device_map="auto"`; no se documenta una variante GGUF ni cuantizaciones de menor precision.
- Opciones de despliegue: Transformers 4.57.1 con `trust_remote_code=True`, FlashAttention 2.8.1, compressed-tensors 0.14.0.1 y HQQ 0.2.8.post1; el autor indica explicitamente que este checkpoint no es una release de SGLang. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Entorno validado: Python 3.12.8, PyTorch 2.8.0 con CUDA 12.8, Accelerate 1.12.0, y FFmpeg en el `PATH` para decodificacion de video.
- Latencia y throughput: no disponibles; el ejemplo de streaming usa `time.sleep(1.0)` entre fotogramas y `max_tokens_per_turn=12`, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MOSS-VL-Realtime-FP8 | 11 336 371 208 | no disponible | apache-2.0 | Hugging Face (OpenMOSS-Team) | Cuantizacion FP8 + KV INT8, streaming en tiempo real |
| MOSS-VL-Realtime (BF16) | no disponible | no disponible | apache-2.0 | Hugging Face (OpenMOSS-Team) | Modelo base sin cuantizar; 70,86 / 62,42 / 66,00 en OVOBench, StreamingBench y OmniMMI |
| Otras alternativas de vision-lenguaje en streaming | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se cuantifica; al ser un modelo de descripcion de video, la generacion de eventos inexistentes es un riesgo a mitigar con prompts restrictivos como el del ejemplo del autor ("Stay silent when there is no meaningful update").
- Limitaciones de idioma: solo ingles y chino; el resto de idiomas no estan soportados de forma declarada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True` y codigo local (`modeling_moss_vl.py`), por lo que conviene auditar dicho codigo antes de desplegarlo en produccion.
- Una instancia del modelo soporta una sola sesion de streaming activa; no hay multiplexacion documentada de sesiones concurrentes.
- La cache KV HQQ INT8 se activa desde `generation_config.json`; no debe sustituirse por el archivo del modelo BF16 ni anadirse una segunda configuracion de cuantizacion, o el modelo puede degradarse o fallar.
- Los tokens de control (`<|silence|>`, `<|round_start|>`, `<|round_end|>`) deben filtrarse o renderizarse segun el protocolo de la aplicacion; de lo contrario apareceran en la salida al usuario.
- El checkpoint esta validado en Transformers y no en SGLang; el soporte en otros motores de inferencia no esta garantizado.
- Requiere mas de 26 GiB de VRAM en el escenario validado, lo que excluye GPUs de consumo de 24 GB en configuracion de una sola tarjeta.
- No se dispone de informacion sobre longitud de contexto, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-VL-Realtime-FP8
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-VL-Realtime
- Version en chino de la model card: https://huggingface.co/OpenMOSS-Team/MOSS-VL-Realtime-FP8/blob/main/README_zh.md
- Informe tecnico (arXiv): https://arxiv.org/pdf/2608.15045
- Referencia adicional (arXiv): https://arxiv.org/abs/2606.07639
- Web del modelo: https://www.moss-ai.com/models/moss-vl-realtime
- Documentacion de la API: https://platform.moss.cn/en/docs/scenarios/vl-realtime
- Repositorio de codigo: https://github.com/OpenMOSS/MOSS-VL
