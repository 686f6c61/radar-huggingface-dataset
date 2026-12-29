# prithivMLmods/MiniCPM-o-5_5-NVFP4

## Resumen

MiniCPM-o-5_5-NVFP4 es una version cuantizada en NVFP4 del modelo openbmb/MiniCPM-o-5_5, un modelo agente omni-modal nativo full-duplex de arquitectura MoE con 35B de parametros totales y 3B activos (35B-A3B), desarrollado por OpenBMB. La cuantizacion la ha realizado prithivMLmods mediante un proceso data-free y weight-only en formato NVFP4A16 con compressed-tensors, reduciendo el peso en BF16 de 66,95 GiB a 23,29 GiB (aproximadamente un 65% menos, una reduccion de 2,87x).

El modelo base combina atencion lineal Gated DeltaNet con capas de atencion completa, e integra codificadores de vision y audio, un decodificador TTS y un pipeline de agente omni-modal que procesa y genera texto, imagen, audio y voz en tiempo real. Esta variante NVFP4 esta disenada para inferencia local en GPU NVIDIA Blackwell (sm120, GB202, B200, B300 y RTX Pro 6000), donde los kernels NVFP4 de cuarta generacion permiten ejecutar un modelo de 35B con un peso de 23,29 GiB en una unica GPU profesional.

Es relevante ahora porque permite desplegar un modelo omni-modal de 35B en hardware local Blackwell sin renunciar a las capacidades de percepcion en tiempo real: los codificadores de audio y vision, el TTS, los routers MoE y las capas Gated DeltaNet se mantienen en BF16 para preservar la fidelidad de la percepcion y la estabilidad del streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: capas Gated DeltaNet (atencion lineal) y capas de atencion completa; multimodal omni-agent (vision, audio, TTS) |
| Parametros totales | 35B (35B-A3B segun el modelo base) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (NVFP4A16, `nvfp4-pack-quantized`, `group_size=16`, escalado simetrico `tensor_group`); pesos cuantizados a 4 bits, activaciones y KV cache en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards, 23,29 GiB) + scripts de codigo remoto y assets |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o-5_5 usa una arquitectura MoE de 40 capas con 256 expertos enrutados por capa, mas un experto compartido por capa, con un tamano oculto del LLM de 2048. Combina 30 capas de atencion lineal Gated DeltaNet con 10 capas de atencion completa (capas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39). Ademas integra un codificador de audio de 24 capas (`apm.*` y `audio_projection_layer.*`), un codificador de vision de 27 capas (`vpm.*` y `resampler.*`) y un decodificador TTS con vocoder (`tts.*`) para sintesis de voz a 24 kHz. El pipeline es any-to-any y soporta modo full-duplex para conversacion en tiempo real.

La variante NVFP4 se ha generado mediante cuantizacion data-free y weight-only shard a shard sobre los 16 ficheros safetensors. Se cuantizaron 30.720 matrices de expertos enrutados (40 capas x 256 expertos x 3 proyecciones gate/up/down), 120 matrices de expertos compartidos y 40 proyecciones de atencion completa (`q,k,v,o`), sumando 30.880 claves `weight_packed`. Se mantuvieron intactos 1.481 tensores en BF16: codificadores de audio y vision, TTS, las 30 capas Gated DeltaNet, routers MoE, LayerNorms, embeddings y `lm_head`. El error relativo de Frobenius en la comprobacion de `llm.model.layers.0.mlp.shared_expert.down_proj.weight` es de 0,0939. No hay datos disponibles en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto, razonamiento y codigo con arquitectura MoE de 3B parametros activos.
- Percepcion multimodal de imagen y audio mediante codificadores dedicados en BF16.
- Sintesis de voz (TTS) a 24 kHz con decodificador y vocoder incluidos.
- Modo full-duplex: percepcion y generacion simultaneas en tiempo real para conversacion por voz.
- Pipeline any-to-any: acepta y produce combinaciones de texto, imagen y audio.
- Comportamiento de agente omni-modal (etiqueta `omni-agent`), orientado a interaccion multi-turno y multi-paso.
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion local en GPU NVIDIA Blackwell con kernels NVFP4 (`sm120`, `GB202`, `B200`, `B300`, `RTX Pro 6000`).

## Casos de uso

- Asistentes de voz full-duplex en tiempo real: el modelo puede mantener conversaciones de voz con percepcion y sintesis simultaneas por su arquitectura full-duplex y el decodificador TTS a 24 kHz incluido. Adecuado para atencion al cliente o asistentes personales en local.
- Agente multimodal en escritorio: procesamiento de capturas de pantalla, imagenes y audio del usuario con respuesta de texto o voz, ejecutado en una workstation con RTX Pro 6000 Blackwell sin envio de datos a la nube.
- Analisis de audio y transcripcion en flujo continuo: el codificador de audio de 24 capas en BF16 permite procesar audio entrante con fidelidad preservada, apto para resumenes de reuniones o monitorizacion en tiempo real.
- Copiloto de codigo con contexto visual: el modelo combina generacion de codigo con entrada de imagenes (diagramas, capturas de errores) y soporte de razonamiento multi-paso, integrable en entornos de desarrollo.
- Atencion al cliente automatizada: gestion de conversaciones multi-turno con entrada de imagen y voz, usando el pipeline any-to-any y la sintesis de voz para respuestas habladas.
- Despliegue local de un modelo de 35B en un unico nodo Blackwell: gracias a los 23,29 GiB de pesos NVFP4, es viable ejecutar un modelo omni-modal de 35B en una sola GPU profesional, util para entornos con requisitos de privacidad.
- Sistemas de clasificacion e indexacion multimodal: con `feature-extraction` como tarea declarada y capacidades de vision y audio, puede usarse para generar representaciones de contenido multi-modo en pipelines de busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos comprimidos ocupan 23,29 GiB; las activaciones y la KV cache permanecen en BF16, por lo que la VRAM total depende del contexto y el batch. Con un contexto moderado se situa en torno a 24-28 GiB, aunque la cifra exacta no esta disponible.
- GPU recomendadas: NVIDIA Blackwell (`sm120`, `GB202`), B200, B300 y RTX Pro 6000, segun las etiquetas del modelo y las notas de ejecucion. Los kernels NVFP4 portables por hardware estan orientados a estas GPU.
- Compatibilidad con GPU consumer: no disponible. El modelo esta etiquetado especificamente para hardware profesional Blackwell y requiere el kernel Marlin MoE de `compressed-tensors` para NVFP4A16.
- Opciones de despliegue: vLLM o vLLM-Omni con soporte de `MiniCPM-o 5.5` y kernel Marlin MoE NVFP4A16; SGLang-Omni (cookbook disponible); `minicpmo-utils[all]>=2.0.5` y `torchaudio` para sintesis de voz. La configuracion de cuantizacion se carga desde `config.json["quantization_config"]`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5_5-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors NVFP4 en HF |
| openbmb/MiniCPM-o-5_5 | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors BF16 en HF |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Unica alternativa identificable en la informacion proporcionada: el modelo base sin cuantizar. La ventaja de la variante NVFP4 es el peso (23,29 GiB frente a 66,95 GiB), a cambio de depender de kernels NVFP4 en Blackwell.

## Limitaciones y advertencias

- La cuantizacion introduce error: la comprobacion de `shared_expert.down_proj` muestra un error relativo de Frobenius de 0,0939, por lo que puede haber degradacion en tareas sensibles.
- Requiere GPU NVIDIA Blackwell con soporte NVFP4 y un kernel Marlin MoE de `compressed-tensors`; no es ejecutable en GPUs anteriores sin esas condiciones.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- La cuantizacion es weight-only con activaciones en BF16: no reduce el coste de la KV cache, que sigue en precision completa.
- Riesgo de alucinacion estandar en modelos de lenguaje y en sintesis de voz o percepcion multimodal; no se han publicado evaluaciones especificas del modelo cuantizado.
- Al ser un modelo con codigo remoto (`custom_code`), depende de scripts incluidos en el repo (`modeling_minicpmo.py`, `processing_minicpmo.py`, etc.) que deben cargarse con confianza en el codigo.
- Licencia Apache 2.0 permite uso comercial, pero las responsabilidades sobre el comportamiento del modelo y los datos de entrada recaen en el desplegador.
- En la fecha de consulta el modelo tiene 0 descargas y 1 like, por lo que la madurez y validacion comunitaria de esta variante concreta es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/MiniCPM-o-5_5-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio OpenBMB/MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Guia de despliegue vLLM-Omni: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_o5dot5/vllm.md
- Cookbook SGLang-Omni: https://github.com/sgl-project/sglang-omni/blob/main/docs/cookbook/minicpm_o_5_5.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencias arXiv declaradas en las etiquetas: arXiv:2604.27393, arXiv:2509.18154, arXiv:2408.01800
