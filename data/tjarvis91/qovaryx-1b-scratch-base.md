# tjarvis91/qovaryx-1b-scratch-base

## Resumen

Qovaryx 1B Scratch Base v1 es un checkpoint de investigacion de la familia Qovaryx, publicado por el usuario tjarvis91 (JE Horizon) en Hugging Face. No es un modelo entrenado: se trata de un sustrato con pesos inicializados aleatoriamente (random-init, n = 0 evaluaciones de tarea) destinado a servir como punto de partida para experimentos de preentrenamiento desde cero ("scratch-training") sobre una arquitectura decoder-only propia denominada `QovaryxForCausalLM`.

El repositorio incluye los pesos en `pytorch_model.bin`, un tokenizador BPE propio y el codigo Python necesario para cargar el wrapper personalizado en Transformers (`configuration_qovaryx.py`, `modeling_qovaryx.py`, `_qovaryx_decoder.py`). La configuracion publicada describe un modelo de 2048 de anchura, 22 capas de decoder, 16 cabezas de atencion, 5504 de anchura en el feed-forward y un vocabulario de 20.242 tokens, con una longitud maxima de secuencia configurada de 4096.

Su relevancia es puramente metodologica: permite reproducir y experimentar con un esqueleto de aproximadamente 1.000 millones de parametros sin partir de un modelo preentrenado de terceros, aunque no genera texto coherente ni supera ninguna tarea sin entrenamiento previo. La familia incluye variantes v1 (wrapper propio), v2 (wrapper estandar `LlamaForCausalLM` en safetensors) y v3 "Elastic", ademas de escalas de 50M, 350M, 1B y 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `QovaryxForCausalLM`, transformer decoder-only |
| Parametros totales | Aproximadamente 1.000 millones (etiqueta de familia; no se publica desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (maximo configurado) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en `pytorch_model.bin`, sin versiones GGUF ni safetensors) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch binario (`pytorch_model.bin`), 2,1 GB de tamano de repo |

Configuracion adicional publicada:

| Campo | Valor |
|---|---|
| Anchura (hidden size) | 2048 |
| Capas de decoder | 22 |
| Cabezas de atencion | 16 |
| Anchura feed-forward | 5504 |
| Tamano de vocabulario | 20.242 |
| Longitud maxima de secuencia | 4.096 |
| Evaluaciones de tarea | n = 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo autorregresivo definido en un wrapper propio de Transformers (`QovaryxForCausalLM`) con implementacion en `_qovaryx_decoder.py`. La configuracion (2048 de anchura, 22 capas, 16 cabezas, 5504 de feed-forward) es consistente con un modelo denso de ~1B de parametros. La model card menciona "mecanismos de arquitectura opcionales" cuya presencia requiere codigo, configuracion y entrenamiento compatibles, pero no detalla cuales son ni aclara si estan activados en esta release.

No ha habido entrenamiento. Los pesos estan inicializados aleatoriamente (random-init) y el autor declara explicitamente que el checkpoint necesita entrenamiento antes de poder realizar cualquier tarea util de lenguaje o clasificacion. No se publican datos de entrenamiento, numero de tokens, composicion del dataset, ni fases de RLHF, DPO o SFT porque no existe proceso de entrenamiento aplicado a esta release concreta. El repositorio incluye `train_quickstart.py` como script de referencia para iniciar el entrenamiento.

## Capacidades

- Generacion de texto: tecnicamente la arquitectura puede ejecutar forward passes y producir logits, pero con pesos aleatorios la salida no tiene coherencia linguistica.
- Razonamiento, codigo, matematicas y vision: no disponibles en este checkpoint (no entrenado).
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Multilinguismo: metadatos limitados a ingles; sin evidencia empirica de ninguna capacidad linguistica.
- Capacidades especiales: ninguno de los mecanismos opcionales mencionados por el autor se documenta como activo o entrenado.

## Casos de uso

- Estudio de inicializacion de modelos: el checkpoint permite comparar esquemas de inicializacion de pesos (Xavier/He, escalado por capa, etc.) a escala 1B antes de invertir en preentrenamiento completo.
- Baseline de preentrenamiento desde cero: sirve como punto de partida reproducible para ejecutar `train_quickstart.py` con un corpus propio y medir curvas de perdida y convergencia.
- Investigacion de tokenizadores: el repositorio incluye un tokenizador BPE propio (vocabulario de 20.242 tokens), util para estudiar el efecto del vocabulario y del pre-tokenizado en modelos pequenos.
- Auditoria de wrappers de Transformers: los archivos `configuration_qovaryx.py` y `modeling_qovaryx.py` permiten revisar y testear como se integra un modelo personalizado con `trust_remote_code`.
- Testing de infraestructura de entrenamiento distribuido: su tamano (~1B) es adecuado para validar pipelines de FSDP/DeepSpeed, checkpointing y monitoreo antes de escalar a modelos mayores.
- Comparativa de familias de escala: junto con las variantes de 50M, 350M y 3B de la misma familia, facilita estudiar escalado de arquitectura, consumo de memoria y estabilidad de entrenamiento.

## Benchmarks y rendimiento

La model card publica `results: []` en el bloque `model-index`, y el autor declara explicitamente n = 0 evaluaciones de tarea, aclarando que el tamano en el nombre del repositorio es una etiqueta de familia y no un resultado de benchmark.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB solo para los pesos en peso completo (FP32) y alrededor de 1-2 GB adicionales para estado de activaciones segun longitud de secuencia y batch; el autor no certifica ajuste a ninguna GPU concreta.
- GPU recomendadas: no disponible en la documentacion proporcionada. Por tamano de parametros, un modelo denso de ~1B encaja con margen en GPUs consumer tipo RTX 3090/4090 (24 GB) en precision FP16/BF16.
- Ajuste en GPU consumer: previsiblemente si en GPU con 8 GB o mas en FP16, aunque no hay cifra oficial certificada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la unica interfaz documentada. No se publican conversiones a GGUF, ni soporte declarado de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de entrenamiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qovaryx 1B Scratch Base v1 | ~1B (denso) | 4.096 | No entrenado (random-init) | Apache-2.0 | `pytorch_model.bin` |
| Qovaryx 1B Scratch Base v2 | ~1B (denso) | No disponible | No entrenado (random-init) | Apache-2.0 | Safetensors, `LlamaForCausalLM` |
| Qovaryx 350M Scratch Base v1 | ~350M (denso) | No disponible | No entrenado | Apache-2.0 | `pytorch_model.bin` |
| Qovaryx 3B Scratch Base v1 | ~3B (denso) | No disponible | No entrenado | Apache-2.0 | `pytorch_model.bin` |

No se identifican modelos comparables publicados y entrenados en la informacion disponible: el resto de la familia Qovaryx comparte el mismo estado de sustrato sin entrenamiento. La comparacion directa con alternativas tipo Llama 3.2 1B, Qwen2.5 1.5B o Gemma 2 2B no es relevante porque aquellos son modelos entrenados y este no.

## Limitaciones y advertencias

- Pesos sin entrenar: el modelo no produce texto coherente ni resuelve tareas; cualquier salida es funcionalmente ruido. No debe desplegarse en produccion.
- Sesgos conocidos: no se han documentado sesgos porque no se ha realizado entrenamiento; no puede evaluarse el comportamiento diferencial del modelo.
- Riesgo de alucinacion: no aplica en sentido estricto (no hay conocimiento adquirido), pero no existe ninguna garantia de factualidad.
- Contexto: aunque la configuracion declara 4.096 tokens, no hay evidencia empirica de que la atencion se comporte de forma util a esa longitud sin entrenamiento.
- Idioma: los metadatos solo declaran ingles; no hay soporte verificado para castellano ni otros idiomas.
- Codigo personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar Python del repositorio; conviene auditar `configuration_qovaryx.py`, `modeling_qovaryx.py` y `_qovaryx_decoder.py` antes de cargar el modelo.
- Licencia: Apache-2.0 permite uso comercial, pero el autor remite a revisar por separado el codigo y las dependencias o datos de terceros.
- Confusion de identidad: la model card advierte explicitamente de que este repositorio no debe confundirse con el producto Qovaryx 3.1.22.0 de Microsoft Store, que es un rebalanceador de cartera ETF no basado en IA; la clasificacion con modelos derivados de esta arquitectura no constituye una senal de trading.
- Linaje: los modelos especialistas Q-* entrenados son checkpoints separados; no hay evidencia de que se entrenaran directamente a partir de estos pesos concretos.

## Enlaces

- [Hugging Face: tjarvis91/qovaryx-1b-scratch-base](https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base)
- [Revision archivada 59d51c49e5f0](https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base/tree/59d51c49e5f01d262db37a1763280041b230e631)
- [Qovaryx 1B Scratch Base v2 (Safetensors)](https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2)
- [Qovaryx 1B v3 Elastic (experimental)](https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental)
- [Qovaryx 50M v1](https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base)
- [Qovaryx 350M v1](https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base)
- [Qovaryx 3B v1](https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base)
- [Qovaryx 3B v3 Elastic](https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental)
- [Coleccion JE Horizon Research en Hugging Face](https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48)
- [JE Horizon Research Papers](https://jehorizon.com/research/)
- [GitHub summaries and citations](https://github.com/jarvist0254/research)
- [Qovaryx en jehorizon.com](https://jehorizon.com/qovaryx/)
- [Metodologia Qovaryx](https://jehorizon.com/qovaryx/methodology/)
- [Trading readiness bar](https://jehorizon.com/research/trading-readiness-bar/)
- [JE Horizon Discord](https://jehorizon.com/discord)
