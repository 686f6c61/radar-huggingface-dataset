# Veltn/VELTN-Qwen3.5-397B-A17B-W2Lloyd

## Resumen

VELTN-Qwen3.5-397B-A17B-W2Lloyd es una cuantizacion de 2 bits del modelo Qwen/Qwen3.5-397B-A17B-FP8, un transformer de arquitectura MoE (Mixture of Experts) con 397.000 millones de parametros totales y 17.000 millones activos por token. La cuantizacion ha sido desarrollada por el usuario Veltn mediante su metodo propietario W2-Lloyd ULTRA, que combina cuantizacion de 2 bits con transformadas de Hadamard y una politica de guardrail automatico que eleva a W4 las capas con menor fidelidad (coseno inferior a 0,935), mantiene los expertos compartidos en W4 y los routers en FP16.

El resultado ocupa 144,60 GB (134,67 GiB) distribuidos en 94 shards, lo que supone una reduccion de 5,58x frente a FP16. La similitud coseno media global reportada es de 0,9486, con una mejora de 0,9466 a 0,9476 tras el proceso de "healing". El modelo conserva la pipeline image-text-to-text del modelo base y declara soporte para ingles, chino y persa.

Su relevancia radica en hacer viable el despliegue de un MoE de casi 400.000 millones de parametros en infraestructura mucho mas modesta que la requerida por el modelo en FP8 o FP16, a costa de una perdida de fidelidad medible pero acotada. La libreria de carga (`veltn`) y el runtime VELTN-BioMind se encuentran en fase de vista previa privada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_5_moe`) |
| Parametros totales | 397B |
| Parametros activos | 17B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (W2-Lloyd ULTRA) con capas en W4 y routers en FP16 |
| Idiomas soportados | en, zh, fa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (94 shards, 144,60 GB / 134,67 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3.5-397B-A17B-FP8, que a su vez es una version en FP8 de un MoE de 397B parametros totales con 17B activos. La arquitectura subyacente es un transformer con capas de mezcla de expertos, donde cada token activa solo una fraccion de los parametros, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano.

La cuantizacion W2-Lloyd ULTRA aplica transformadas de Hadamard para reducir la varianza de los pesos antes de cuantizar a 2 bits, una tecnica habitual para mitigar el error de cuantizacion en regimenes de muy baja precision. El proceso incorpora un guardrail automatico: las capas cuya similitud coseno cae por debajo de 0,935 se promocionan a W4, los expertos compartidos se mantienen en W4 y los routers permanecen en FP16 para preservar la precision del enrutamiento. La similitud coseno media global reportada es de 0,9486, y el proceso de healing mejora la base de 0,9466 a 0,9476. No se dispone de informacion sobre los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text, segun la pipeline declarada.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-397B-A17B-FP8.
- Soporte multilingue limitado a ingles, chino y persa segun los metadatos de la model card.
- Capacidad de procesamiento de imagenes junto con texto (pipeline `image-text-to-text`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido; estas capacidades dependerian del modelo base y no estan verificadas en la cuantizacion.

## Casos de uso

- Despliegue de un MoE de gran escala en infraestructura con VRAM limitada: la cuantizacion de 2 bits reduce el peso a 144,60 GB, lo que permite cargar el modelo en configuraciones multi-GPU de gama alta donde el checkpoint FP8 o FP16 no cabria.
- Investigacion sobre cuantizacion extrema: el modelo sirve como caso de estudio reproducible para evaluar el impacto de W2 con Hadamard y guardrails automaticos en un MoE de 397B, con metricas de coseno publicadas.
- Procesamiento multimodal de documentos: la pipeline image-text-to-text permite extraer y resumir informacion de imagenes combinadas con texto en ingles, chino o persa.
- Evaluacion comparativa de fidelidad: el attestation SHA3-256 y las metricas de coseno permiten auditar la integridad de los pesos y comparar la degradacion frente al modelo base.
- Prototipado de asistentes conversacionales multilingues en entornos con restricciones de memoria, aprovechando la licencia Apache 2.0 para uso comercial.
- Experimentacion con enrutamiento de expertos en produccion: al mantener los routers en FP16, el modelo conserva la precision del enrutamiento y es adecuado para estudiar el comportamiento de MoE cuantizados en cargas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| W2 base -> healed cosine | 0,9466 -> 0,9476 |
| Overall mean cosine | 0,9486 |
| Ratio vs. FP16 | 5,58x |
| Tamano total | 144,60 GB (134,67 GiB) |
| Shards | 94 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 144,60 GB en disco; en memoria se requiere al menos esa cantidad mas el overhead de activaciones y KV cache, por lo que no cabe en una unica GPU consumer.
- GPU recomendadas: configuraciones multi-GPU con A100 80GB, H100 80GB o H200; se necesitan al menos 2-3 GPUs de 80GB para cargar los pesos, y mas para contexto largo.
- No cabe en GPU consumer (RTX 4090 de 24GB, RTX 3090 de 24GB) ni en una unica GPU profesional de 80GB.
- Opciones de despliegue: la model card solo documenta la libreria propietaria `veltN_loader` (`VeltnShardLoader`) y el runtime VELTN-BioMind, este ultimo en vista previa privada. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELTN-Qwen3.5-397B-A17B-W2Lloyd | 397B totales / 17B activos | no disponible | 2 bits (W2-Lloyd ULTRA) | Apache 2.0 | Hugging Face, libreria `veltN` |
| Qwen/Qwen3.5-397B-A17B-FP8 (base) | 397B totales / 17B activos | no disponible | FP8 | Apache 2.0 | Hugging Face |
| Qwen3.5-397B-A17B en FP16 | 397B totales / 17B activos | no disponible | FP16 | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su version FP16, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. Frente al base en FP8, la cuantizacion W2 reduce el tamano en 5,58x respecto a FP16 con una similitud coseno media de 0,9486.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce una perdida de fidelidad medible (coseno medio 0,9486); no se han publicado benchmarks de tareas que cuantifiquen el impacto real en calidad generativa.
- El modelo solo declara soporte para ingles, chino y persa; el rendimiento en otros idiomas, incluido el castellano, no esta verificado.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas que requieran ventanas largas.
- La carga depende de la libreria propietaria `veltN` y de un runtime (VELTN-BioMind) en vista previa privada; no se confirma compatibilidad con ecosistemas estandar de inferencia, lo que supone un riesgo para produccion.
- El modelo base es Qwen3.5-397B-A17B-FP8, por lo que hereda los sesgos y riesgos de alucinacion del modelo original; no se han publicado evaluaciones especificas de seguridad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la dependencia de una libreria de carga propietaria puede condicionar el despliegue real.
- El attestation SHA3-256 permite verificar integridad, pero no se documenta un proceso de validacion independiente de las metricas de coseno reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/Veltn/VELTN-Qwen3.5-397B-A17B-W2Lloyd
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
