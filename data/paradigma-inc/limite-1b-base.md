# paradigma-inc/limite-1b-base

## Resumen

Limite 1B - Base es el checkpoint posterior al preentrenamiento de la familia Limite 1B, desarrollada por paradigma-inc. Se trata de un modelo de lenguaje causal de aproximadamente 1.035 millones de parametros (1,03 B) orientado a generacion de texto, matematicas y razonamiento, que se distribuye con pesos en formato safetensors y requiere codigo de arquitectura personalizado (`trust_remote_code=True`) para cargarse con Transformers.

El modelo emplea una arquitectura hibrida de atencion con ventanas locales y globales combinadas (layout de atencion hibrida local/global), lo que condiciona los backends de atencion soportados: SDPA funciona con `DynamicCache` y `StaticCache`, mientras que FlashAttention 2 solo es valido con `DynamicCache`. Esta pensado como base sobre la que se construyen checkpoints posteriores de la familia, siendo el checkpoint mas reciente publicado el denominado Limite 1B - Violetto.

Su relevancia practica reside en el tamano: con poco mas de mil millones de parametros cabe en GPU de consumo y se puede replicar por proceso en configuraciones multi-GPU, aunque la implementacion oficial de Transformers no soporta sharding, tensor parallelism ni pipeline parallelism. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales sobre los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion hibrida local/global (codigo personalizado, `custom_code`) |
| Parametros totales | 1.035.253.888 (1,03 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo distribuye safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,1 GB) |

## Arquitectura y entrenamiento

La model card describe un layout de atencion hibrida con ventanas locales y globales combinadas. Este diseno es el motivo por el que la combinacion de FlashAttention 2 con `StaticCache` se rechaza de forma explicita: segun el autor, esa combinacion no produce logits numericamente correctos para este esquema de atencion. Las rutas de inferencia validadas son SDPA con `DynamicCache`, SDPA con `StaticCache` mixta global/sliding-window, SDPA con `StaticCache` y `torch.compile`, y FlashAttention 2 con `DynamicCache`. FlashAttention 2 se valido a traves de la integracion `kernels-community/flash-attn2` con `kernels==0.12.3`; el paquete nativo `flash_attn` instalado por separado no ha sido cualificado de forma independiente.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card indica que la implementacion en Transformers es diferenciable y expone la perdida estandar de modelo causal, pero que el entrenamiento completo, el gradient checkpointing, PEFT/LoRA y los flujos de entrenamiento distribuido no han sido validados formalmente y no forman parte de la interfaz soportada. El entorno de referencia validado es Python 3.12, PyTorch 2.11.0 (CUDA 13.0) y Transformers 5.6.2 sobre una NVIDIA H100.

## Capacidades

- Generacion de texto autoregresiva mediante la API estandar de Transformers (`AutoModelForCausalLM`).
- Razonamiento y resolucion de problemas matematicos, segun las etiquetas del modelo (`mathematics`, `reasoning`) y el ejemplo de la model card (ecuaciones lineales sencillas).
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template` con `add_generation_prompt`).
- Inferencia por replicas independientes: un proceso por GPU con `device_map={"": local_rank}`.
- Compatibilidad con `torch.compile` cuando se usa SDPA con `StaticCache`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia matematica basica en produccion: el modelo esta etiquetado para `mathematics` y el ejemplo oficial resuelve ecuaciones lineales, por lo que encaja en tutoria o generacion de ejercicios con verificacion posterior.
- Servicio de generacion de texto de bajo coste: con 1,03 B de parametros y licencia Apache-2.0, se puede desplegar en una sola GPU de consumo para tareas de completado y resumen sin coste de licencia.
- Despliegue por replicas en multi-GPU: usando un proceso por GPU con `device_map={"": local_rank}` se puede escalar horizontalmente en un nodo con varias GPU sin necesidad de tensor parallelism.
- Serving de alta concurrencia: la model card remite a la integracion con vLLM para continuous batching y planificacion multi-GPU de peticiones, adecuada para APIs con muchas solicitudes concurrentes.
- Base para ajuste fino propio: al ser el checkpoint de post-pretraining, sirve como punto de partida para especializacion, aunque el autor advierte que PEFT/LoRA y el entrenamiento distribuido no estan validados formalmente.
- Prototipado e investigacion en atencion hibrida: la implementacion diferenciable y las rutas SDPA/FlashAttention 2 permiten experimentar con el esquema local/global en entornos controlados.
- Chat conversacional ligero: la plantilla de chat integrada permite construir asistentes de dominio acotado con contexto multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia aritmetica, 1,03 B de parametros en BF16/FP16 ocupan aproximadamente 2,1 GB de pesos, a los que hay que sumar cache KV y overhead del runtime; en cuantizaciones de 8 y 4 bits el peso se reduciria aproximadamente a 1 GB y 0,5 GB respectivamente, pero el autor no publica variantes cuantizadas.
- GPU validadas oficialmente: NVIDIA H100 con Python 3.12, PyTorch 2.11.0 (CUDA 13.0) y Transformers 5.6.2. Otras combinaciones de hardware y versiones no han sido cualificadas formalmente.
- GPU de consumo: por tamano, el modelo deberia caber en GPU de consumo con suficiente VRAM para pesos mas cache KV, pero no hay validacion oficial publicada en ese hardware.
- Despliegue: Transformers con SDPA (por defecto portable) o FlashAttention 2 via `kernels-community/flash-attn2`; para serving en produccion con continuous batching y multi-GPU se indica la integracion con vLLM. No se documentan rutas con llama.cpp, Ollama ni TGI.
- Limitacion de paralelismo: la implementacion de Transformers soporta una sola replica completa por proceso; no soporta sharding automatico o explicito, tensor parallelism ni pipeline parallelism.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`: la carga ejecuta codigo de arquitectura descargado del propio repositorio, lo que implica revisar y confiar en ese codigo antes de usarlo en produccion.
- Combinacion de atencion rechazada: FlashAttention 2 con `StaticCache` se rechaza de forma explicita porque produce logits incorrectos para el layout hibrido; hay que usar SDPA con `StaticCache` o FlashAttention 2 con `DynamicCache`.
- Sin soporte de paralelismo: no hay tensor parallelism, pipeline parallelism ni sharding en la implementacion de Transformers; el escalado se limita a replicas independientes por GPU.
- Entrenamiento no soportado oficialmente: gradient checkpointing, PEFT/LoRA y entrenamiento distribuido no estan validados y quedan fuera de la interfaz soportada.
- Validacion de hardware estrecha: solo se ha cualificado H100 con las versiones indicadas; el resto de combinaciones no esta formalmente validado.
- Idiomas no documentados: se desconoce la cobertura linguistica real del modelo.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, robustez o tasas de alucinacion; al ser un checkpoint base, no se documenta alineacion conversacional.
- Contexto maximo no publicado: se desconoce la longitud de contexto efectiva, lo que impide planificar cargas con ventanas largas.
- Licencia: Apache-2.0 permite uso comercial y modificacion, pero no se ofrece garantia ni indemnizacion por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paradigma-inc/limite-1b-base
- Checkpoint mas reciente de la familia (Limite 1B - Violetto): https://huggingface.co/paradigma-inc/limite-1b-violetto
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.21646
- Integracion con vLLM: https://github.com/paradigma-inc/limite-violetto
