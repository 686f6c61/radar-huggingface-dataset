# ray0rf1re/hyperNix.4.0.1-nano-core

## Resumen
hyperNix.4.0.1-nano-core es un modelo de generacion de texto de 3,48 millones de parametros desarrollado por el usuario ray0rf1re dentro de la familia HyperNix0xV3. Se trata de un small language model entrenado desde cero y continuado por preentrenamiento a partir de ray0rf1re/hyperNix.4-nano-core, con una etapa adicional de 1.460 millones de tokens. La arquitectura HyperNix0xV3 y la libreria homonima (hypernix 0.73.3) no son estandares del ecosistema; el modelo se distribuye en formato safetensors y requiere la libreria propietaria para su carga.

El modelo esta orientado exclusivamente al ingles y a tareas basicas de generacion de texto, con un contexto de 1664 tokens durante el entrenamiento. Por su escala, se posiciona como un artefacto de investigacion y experimentacion mas que como un modelo util en produccion. Su relevancia actual es acotada: demuestra el pipeline completo de entrenamiento en una sola GPU consumer (NVIDIA GTX 1080 de 8 GB) con 64,5 horas de computo y publica curvas de perdida y logs de TensorBoard, lo que lo hace interesante como estudio de caso de entrenamiento from-scratch a escala minima.

La licencia MITNC-1.0, variante MIT con partes excluidas explicitamente (Anthropic, PBC y afiliados) y reserva de derechos de text and data mining frente a esas entidades, condiciona el uso y la redistribucion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (transformer; detalles de capas y atencion no disponibles) |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1664 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en float32; no se documenta GGUF, INT8 ni INT4) |
| Idiomas soportados | en (ingles) |
| Licencia | mitnc-1.0 (MITNC-1.0, LicenseRef-MITNC-1.0) |
| Formato de pesos | safetensors (copia en formato Transformers en ray0rf1re/hyperNix.4.0.1-nano-core-hf, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura denominada HyperNix0xV3, definida dentro del ecosistema hypernix, y se ha obtenido mediante preentrenamiento continuado del modelo base ray0rf1re/hyperNix.4-nano-core. La etapa documentada en esta model card consume 1.460.060.160 tokens en 6.855 pasos, con 212.992 tokens por paso y una ventana de 1664 tokens. El optimizador empleado es PressureCookerV7 balanced con momento en fp32 y un learning rate pico de 0,0002. La perdida en validacion pasa de 3,603 a 2,817 tras el entrenamiento.

La composicion de datos de esta etapa combina 510 millones de tokens de wikimedia/wikipedia, 450 millones de openbmb/UltraData-Math, 300 millones de nvidia/Nemotron-Math-v2 y 200 millones de QuixiAI/open-instruct-uncensored. El dataset Abirate/english_quotes figura en la configuracion con un presupuesto de 10 millones de tokens pero finalmente no aporto tokens (0 consumidos). El modelo base se entreno ademas con fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1, segun la model card del progenitor. No se documenta el uso de RLHF, DPO ni preferencias humanas en esta etapa.

Todo el entrenamiento se ejecuto en una NVIDIA GeForce GTX 1080 de 8 GB con un Intel Core i7-7700 a 3,60 GHz, 32 GB de RAM, Linux, PyTorch 2.14.1+cu126, CUDA 12.6 y hypernix 0.73.3 en precision fp32. Los logs de TensorBoard se incluyen en el repositorio bajo el directorio runs/.

## Capacidades
- Generacion de texto autoregresiva en ingles a partir de prompts.
- Continuacion de texto y texto libre con muestreo configurable (temperatura, max_new_tokens).
- Exposicion de una API Python mediante from_pretrained de hypernix.wrap y la clase generate.
- Evaluacion zero-shot con lm-evaluation-harness integrada en el flujo del proyecto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- No se documenta capacidad de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al ingles, segun los metadatos.
- Los ejemplos de la model card muestran razonamiento y aritmetica muy degradados (respuestas repetitivas o incoherentes incluso en sumas sencillas).

## Casos de uso
- Estudio de pipelines de entrenamiento a escala minima: sirve para reproducir un ciclo completo de preentrenamiento continuado (tokenizacion, optimizador, evaluacion zero-shot, logs de TensorBoard) en una unica GPU consumer de 8 GB.
- Docencia y formacion en preentrenamiento de LLM: su tamano (3,48M parametros) y su documentacion de hiperparametros permiten ensenar el impacto de la tasa de aprendizaje, el momento fp32 y la composicion de datos sin infraestructura de cluster.
- Base para experimentos de investigacion sobre arquitecturas propias: al estar implementado sobre hypernix 0.73.3, resulta util como referencia para validar modificaciones de la arquitectura HyperNix0xV3 y comparar perdidas en validacion.
- Evaluacion comparativa de tecnicas de continuacion: la tabla de resultados publicada (HellaSwag, ARC-E, ARC-C, PIQA y ArithMark-3) permite medir si una tecnica de continuacion concreta mejora o degrada el modelo base en tareas zero-shot.
- Generacion de texto exploratoria en ingles: util para pruebas de concepto sobre completado de frases cortas cuando la precision factual no sea un requisito, sistema deseado y no se espere coherencia en cadenas largas (las muestras publicadas muestran degradacion marcada a partir de unas pocas lineas).
- Base para entrenamiento posterior con instrucciones: el dataset QuixiAI/open-instruct-uncensored en la mezcla sugiere que puede usarse como punto de partida para ajustes de seguimiento de instrucciones, aunque no se documenta ningun ajuste supervisado en esta version.

## Benchmarks y rendimiento
Resultados zero-shot en float32 con lm-evaluation-harness (acc_norm) y scripts ArithMark de AxiomicLabs, ejecutados localmente con hypernix.wrap:

| Modelo | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-4 | AM-3 | AM-2 |
|---|---|---|---|---|---|---|---|---|
| hyperNix.4.0.1-nano-core | n/a | 26,83 | 31,36 | 21,42 | 53,70 | n/a | 27,80 | n/a |
| hyperNix.4.0.1-nano | n/a | 26,99 | 33,46 | 22,10 | 53,70 | n/a | 28,70 | n/a |
| hyperNix.4-nano-core | n/a | 26,75 | 32,49 | 20,73 | 55,66 | n/a | 28,40 | n/a |
| hyperNix.4-nano | n/a | 26,41 | 31,99 | 22,10 | 55,06 | n/a | 29,20 | n/a |

Las cifras se sitúan en el rango de azar o cerca de el en varias tareas (por ejemplo, HellaSwag en torno al 26 % y ARC-C en torno al 21-22 %), lo que es coherente con un modelo de 3,48M parametros. Los campos Int Index, ArithMark-4 y AM-2 figuran como n/a en todos los casos.

## Requisitos de hardware
- VRAM estimada para inferencia: por debajo de 100 MB en fp32 para los 3,48M de parametros, mas overhead de activaciones y la ventana de 1664 tokens; no se publican cifras exactas de VRAM.
- GPU recomendadas: originalmente se entreno en una NVIDIA GeForce GTX 1080 (8 GB); el modelo cabe sin dificultad en cualquier GPU consumer moderna.
- Cabe en cualquier GPU consumer con al menos 1 GB de VRAM (GTX 1080, RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: la ruta documentada es la libreria hypernix 0.73.3 (pip install "hypernix[wrap]==0.73.3") mediante from_pretrained; existe una copia en formato Transformers (ray0rf1re/hyperNix.4.0.1-nano-core-hf) que requiere trust_remote_code=True. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni cuantizaciones GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyperNix.4.0.1-nano-core | 3,48M | 1664 | HellaSwag 26,83; ARC-E 31,36; ARC-C 21,42; PIQA 53,70; AM-3 27,80 | MITNC-1.0 | Hugging Face (ray0rf1re), dependiente de hypernix |
| hyperNix.4.0.1-nano | no disponible (familia HyperNix0xV3) | no disponible | HellaSwag 26,99; ARC-E 33,46; ARC-C 22,10; PIQA 53,70; AM-3 28,70 | MITNC-1.0 | Hugging Face (ray0rf1re) |
| hyperNix.4-nano-core | no disponible (familia HyperNix0xV3) | no disponible | HellaSwag 26,75; ARC-E 32,49; ARC-C 20,73; PIQA 55,66; AM-3 28,40 | MITNC-1.0 | Hugging Face (ray0rf1re) |
| hyperNix.4-nano | no disponible (familia HyperNix0xV3) | no disponible | HellaSwag 26,41; ARC-E 31,99; ARC-C 22,10; PIQA 55,06; AM-3 29,20 | MITNC-1.0 | Hugging Face (ray0rf1re) |

No se dispone de datos de modelos comparables de otros autores de la misma categoria (small language models de 3-4M de parametros): no disponible.

## Limitaciones y advertencias
- Tamano muy reducido (3,48M de parametros): la model card advierte explicitamente de datos incorrectos, codigo roto y aritmetica deficiente.
- Sin ajuste de seguridad: no se ha aplicado RLHF, DPO ni filtros de alineamiento; la mezcla incluye QuixiAI/open-instruct-uncensored.
- Riesgo alto de alucinacion: los ejemplos publicados del autor muestran texto repetitivo y respuestas sin sentido en tareas de generacion de codigo y de aritmetica.
- Ventana de contexto muy limitada (1664 tokens), que afecta a la coherencia en conversaciones o textos largos.
- Solo ingles: no se soportan otras lenguas con garantias.
- Licencia MITNC-1.0: es source-available y no una licencia aprobada por la OSI; excluye a Anthropic, PBC, sus afiliados, representantes y sistemas, y reserva derechos de text and data mining frente a esas partes. Es necesario revisar el archivo LICENSE completo antes de cualquier uso comercial.
- Dependencia de la libreria hypernix 0.73.3: no es un formato estandar del ecosistema Transformers; el port al formato Transformers exige trust_remote_code=True y la propia libreria.
- Las metricas publicadas proceden de scripts propios (AxiomicLabs ArithMark) y de lm-evaluation-harness en configuracion zero-shot; no hay validacion independiente.
- El repositorio figura con un tamano de 0.0 GB y 93 descargas y 0 likes, lo que indica un uso practicamente nulo y una fase muy temprana del proyecto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-core
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Copia en formato Transformers: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-core-hf
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset openbmb/UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset nvidia/Nemotron-Math-v2: https://huggingface.co/datasets/nvidia/Nemotron-Math-v2
- Dataset QuixiAI/open-instruct-uncensored: https://huggingface.co/datasets/QuixiAI/open-instruct-uncensored
- Dataset Abirate/english_quotes: https://huggingface.co/datasets/Abirate/english_quotes
