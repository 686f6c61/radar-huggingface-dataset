# Xylolabs/AREX-2-Tensix-BFP4

## Resumen

AREX-2-Tensix-BFP4 es una cuantizacion del modelo BAAI/AREX-2, un fine-tune orientado a agentes desarrollado por el Beijing Academy of Artificial Intelligence (BAAI) a partir de Qwen3.8-27B. La version que nos ocupa la publica Xylolabs y esta especificamente adaptada para ejecutarse en las NPU Tensix de Tenstorrent, empleando formatos de coma flotante por bloques (block floating point) bfloat4_b y bfloat8_b en lugar de los formatos habituales de GPU. El resultado es un modelo de 27.356 millones de parametros con licencia Apache 2.0 que puede desplegarse en hardware de Tenstorrent (Blackhole, TT-QuietBox 2) manteniendo una fidelidad numerica verificada frente a la referencia en BF16.

La relevancia de esta ficha esta en que demuestra un flujo completo de cuantizacion para aceleradores no-GPU: el autor publica no solo los pesos, sino tambien el codigo de empaquetado (`pack_tensix.py`, `verify_grid.py`) y metricas de divergencia KL frente al modelo original. El repositorio ocupa 106 GB e incluye dos carpetas de formatos (bfp4 y bfp8), con tamanos empaquetados de 17.596 GB y 30.963 GB respectivamente. El pipeline declarado es image-text-to-text, lo que indica que el modelo base conserva una torre de vision, aunque en la NPU Blackhole solo se ha validado la generacion de texto.

La ficha se centra en el artefacto cuantizado y su comportamiento en Tensix. Los datos sobre el modelo base (AREX-2) que no aparecen en la informacion proporcionada se marcan como no disponibles, y no se extrapolan cifras de benchmarks del modelo original a esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con atencion, capas DeltaNet y MLP; torre de vision en el modelo base |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion, DeltaNet y MLP; LM head en bfloat8_b; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix; indice `model.safetensors.index.json`, metadatos `quant4.json`) |

## Arquitectura y entrenamiento

El modelo base AREX-2 es un fine-tune de Qwen3.8-27B realizado por BAAI, descrito en la model card como un "agent fine-tune" orientado a tareas de agente de horizonte largo y reflexivas (el titulo de la publicacion citada es "AREX-2: Advancing Self-Improving Agents through Long-Horizon Reflective Tasks"). La arquitectura conserva los componentes de Qwen3.8-27B: capas de atencion, capas DeltaNet y bloques MLP, ademas de una torre de vision que justifica el pipeline image-text-to-text. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de esta version es la cuantizacion para Tensix. Xylolabs aplica block floating point con formatos bfloat4_b y bfloat8_b a las matrices de atencion, DeltaNet y MLP, manteniendo el LM head en bfloat8_b y el resto de tensores en bf16. La fidelidad se mide con divergencia KL sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat: la media KL es 0.03640 para BFP4 y 0.00082 para BFP8. El repositorio incluye scripts de empaquetado y verificacion que hacen round-trip de los valores empaquetados a traves de la DRAM del dispositivo, y se reporta que en Blackhole 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 32 y 63 alcanzan un PCC de al menos 0.99999.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento de agente y tareas reflectivas de horizonte largo, segun el proposito declarado del fine-tune AREX-2.
- Entrada image-text-to-text por herencia del modelo base (torre de vision presente en los pesos), aunque no validada en Tensix.
- Capacidades multilingues: la evaluacion KL incluye ingles y coreano; el conjunto completo de idiomas no esta documentado.
- Ejecucion en NPU Tensix de Tenstorrent con formatos BFP4/BFP8 y verificacion numerica frente a BF16.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Tensix (Blackhole, TT-QuietBox 2) mediante tt-metal y TT-NN, lo que permite servir inferencia de un modelo de 27B en aceleradores no-GPU con un consumo medido de 67 W en decodificacion.
- Generacion de texto en produccion con restricciones de memoria: la carpeta BFP4 ocupa 17.596 GB empaquetados, lo que reduce drasticamente los requisitos de almacenamiento y DRAM frente a los pesos en BF16 para un modelo de este tamano.
- Investigacion en cuantizacion de bajo bit: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la fidelidad numerica, util para estudiar el impacto de BFP4/BFP8 en modelos de 27B.
- Evaluacion de agentes de horizonte largo: al ser un fine-tune orientado a tareas reflectivas y de agente, encaja en pipelines que requieren planificacion multi-paso y reflexion sobre resultados intermedios.
- Prototipado de asistentes conversacionales: el uso de plantilla de chat y la generacion greedy verificada frente a transformers facilitan integrar el modelo en demos de conversacion.
- Analisis de textos en ingles y coreano: la evaluacion KL sobre WikiText-2 y Wikipedia coreana respalda el uso en tareas de procesamiento de lenguaje en esos idiomas con perdida controlada.
- Experimentacion con entrada multimodal: al conservar la torre de vision del modelo base, puede emplearse en pruebas image-text-to-text en GPU (transformers), aunque en Tensix solo se ha validado texto.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, una chip de placa p300c, batch 1, decodificacion sin MTP, trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner sobre TT-NN 0.83.0):

| Metrica | BFP8 |
|---|---:|
| Prefill pp512 (tok/s) | 1.165 |
| Primer token con prompt de 512 tokens (ms) | 439,5 |
| Decodificacion tg128 (tok/s) | 8,7 |
| Decodificacion a profundidad 4096 (tok/s) | 8,6 |
| Potencia en decodificacion (W) | 67,0 |

Fidelidad frente a BF16 (divergencia KL media sobre 16.240 posiciones, ingles y coreano):

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 | 17,596 | 0,03640 |
| BFP8 | 30,963 | 0,00082 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de rendimiento y fidelidad de cuantizacion, no de capacidad del modelo.

## Requisitos de hardware

- VRAM/DRAM: los pesos empaquetados ocupan 17,596 GB (BFP4) y 30,963 GB (BFP8); el repositorio completo son 106 GB.
- Aceleradores objetivo: NPU Tenstorrent Tensix, validado en una chip Blackhole de placa p300c (TT-QuietBox 2) con TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- GPU consumer: no se documenta soporte; la carga en transformers con `dtype="bfloat16"` y `device_map="auto"` requiere memoria suficiente para los pesos en BF16, no cubierta en la informacion disponible.
- Despliegue: tt-metal (checkout v0.81.1 para la demo `models/demos/qwen38_27b_qb2`), TT-NN, tensix-runner; tambien carga via transformers para generacion solo texto.
- Throughput y latencia: prefill 1.165 tok/s (pp512), decodificacion 8,7 tok/s (tg128) y 8,6 tok/s a profundidad 4096 en Blackhole BFP8; 67 W en decodificacion.
- Limitacion de hardware: la torre de vision no se ejecuta todavia en el dispositivo; solo se validan prompts de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AREX-2-Tensix-BFP4 (esta ficha) | 27,36 B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 202 descargas |
| BAAI/AREX-2 (base) | 27,36 B (derivado de Qwen3.8-27B) | no disponible | BF16, GPU | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (origen) | 27 B aprox. | no disponible | BF16 y cuantizaciones de la comunidad | no disponible en esta ficha | Hugging Face |

La comparativa de rendimiento de calidad entre estos modelos no esta disponible en la informacion proporcionada; solo se dispone de la fidelidad KL de la cuantizacion frente al base en BF16.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, muy superior a la de BFP8 (0,00082); para tareas sensibles a la precision conviene usar BFP8.
- La torre de vision no funciona en Tensix: el pipeline image-text-to-text solo es viable fuera del dispositivo, y no se han publicado validaciones multimodales.
- Solo se ha verificado la generacion de texto en Blackhole; el rendimiento en otras configuraciones de Tenstorrent no esta documentado.
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base ni de esta cuantizacion.
- El conjunto de idiomas soportados no esta documentado; la evaluacion KL se limita a ingles y coreano.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base BAAI/AREX-2 y los avisos del archivo NOTICE.
- El modelo base es un fine-tune de agente; su comportamiento en tareas generales fuera de ese dominio no esta caracterizado en la informacion disponible.
- El repositorio ocupa 106 GB y requiere descargar carpetas completas por formato; el uso en GPU exige memoria para pesos BF16, no cuantificada aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo de origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Codigo de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de evaluacion: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/AREX-2-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper citado (arXiv): 2609.38288
