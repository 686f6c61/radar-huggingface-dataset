# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix es una cuantizacion del modelo Mistral Ministral-3-14B-Instruct-2512-BF16, adaptada especificamente para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, microarquitectura Tensix). La publica Xylolabs, un tercero independiente de Mistral, y su objetivo es ofrecer pesos ya empaquetados en formatos de bloque de coma flotante (BFP4 y BFP8) que las NPU de Tenstorrent pueden consumir directamente a traves de tt-metal, ttnn y tt-forge.

El modelo base es un transformer denso de 14.000 millones de parametros, afinado para instrucciones, con una ventana de contexto larga y soporte multilingue en once idiomas. Esta version elimina la torre de vision y su proyector: solo conserva la parte de texto, por lo que no es multimodal. Se distribuye en dos carpetas de pesos cuantizados (text-bfp4 y text-bfp8) mas los scripts de empaquetado y verificacion.

Su relevancia es practica: permite desplegar un modelo de 14B en hardware de inferencia no convencional (NPU) con perdida de calidad medida y controlada. La model card reporta divergencias KL frente a BF16 de 0,01849 para BFP4 y 0,00046 para BFP8, referenciadas contra una cuantizacion Q4_K_M de llama.cpp (KL 0,01473).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), derivado de Ministral-3-14B-Instruct-2512 |
| Parametros totales | 14.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de formato en quant4.json y modelo indexado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Ministral-3-14B-Instruct-2512 base: un transformer decoder-only denso con atencion multi-cabeza estandar y capas MLP. La intervencion de Xylolabs no modifica la topologia de la red, sino que aplica una cuantizacion de post-entrenamiento basada en bloques de coma flotante (block floating point, BFP) compatible con las unidades Tensix. El proceso se implementa en el repositorio tensix-bfp-gptq, que combina empaquetado de matrices (pack_tensix.py) y verificacion de rejilla (verify_grid.py).

La cuantizacion es selectiva por tipo de capa: en BFP4, las capas MLP usan bfloat4_b mientras que la atencion se mantiene en bfloat8_b y el resto en bf16; en BFP8, atencion y MLP van en bfloat8_b. La model card reporta la divergencia KL frente al BF16 original sobre 12.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), tanto en texto plano como aplicando la plantilla de chat, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. No se proporciona informacion sobre el dataset de entrenamiento original ni sobre las fases de RLHF o DPO del modelo base, mas alla de lo que consta en la model card de Mistral.

## Capacidades

- Generacion de texto e instrucciones en once idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe).
- Razonamiento y respuesta a instrucciones multi-turno mediante plantilla de chat.
- Generacion de codigo y matematicas, heredadas del modelo base de Mistral (no se detallan capacidades especificas adicionales en la informacion disponible).
- Ejecucion sobre NPU Tenstorrent Wormhole y Blackhole mediante tt-metal v0.81.1 y tt-transformers con la opcion `--use_hf_rope`.
- Compatibilidad con el ecosistema Hugging Face Transformers para cargar los pesos en bfloat16 en GPU/CPU (carpeta text-bfp4 o text-bfp8).
- No incluye vision: la torre de vision y su proyector fueron eliminados en esta exportacion.
- Soporte de tool calling y agentes: no confirmado en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Wormhole o Blackhole usando tt-metal y tt-transformers, lo que permite servir inferencia de un modelo de 14B en hardware no GPU con un consumo energetico potencialmente menor.
- Inferencia de texto en produccion con presupuesto de memoria ajustado: la variante BFP4 ocupa 10,576 GB empaquetados, lo que facilita su residencia en memoria de dispositivo de NPU con capacidad limitada.
- Evaluacion de calidad de cuantizacion: los scripts pack_tensix.py y verify_grid.py permiten verificar el round-trip de los pesos empaquetados y comparar la divergencia KL frente a BF16, util para validar despliegues antes de produccion.
- Asistentes multilingues: al cubrir once idiomas, puede emplearse en atencion al cliente o generacion de contenido en entornos con usuarios de habla espanola, francesa, alemana, italiana, portuguesa, neerlandesa, china, japonesa, coreana o arabe.
- Generacion de codigo en pipelines: la carpeta text-bfp8 conserva mayor fidelidad (KL 0,00046) y es adecuada para tareas donde la exactitud del texto generado es critica, como autocompletado de codigo o generacion de documentacion tecnica.
- Prototipado en investigacion: permite comparar el comportamiento de un mismo modelo bajo cuantizaciones BFP4, BFP8, BF16 y Q4_K_M, con una metrica comun de divergencia KL sobre corpus bilingue.
- Fine-tuning o evaluacion con Transformers: los pesos pueden cargarse con AutoModelForCausalLM en bfloat16 para tareas de evaluacion o generacion en GPU convencional, sin necesidad de la NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta metricas de divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| text-bfp4 | 10,576 | 0,01849 |
| text-bfp8 | 15,609 | 0,00046 |
| BF16 (base) | 27,01 | 0 |
| Q4_K_M (llama.cpp) | 8,239 | 0,01473 |

La medicion cubre 12.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/memoria de dispositivo estimada: 10,576 GB para text-bfp4 y 15,609 GB para text-bfp8 (tamanos empaquetados reportados).
- Aceleradores objetivo: NPU Tenstorrent Wormhole y Blackhole (microarquitectura Tensix).
- Requiere tt-metal v0.81.1 y tt-transformers con la opcion `--use_hf_rope` para ejecucion en Tensix.
- En GPU convencional, los pesos pueden cargarse en bfloat16 con Transformers (device_map="auto"), aunque el consumo de memoria sera el del modelo base en bf16 (no reportado en la informacion disponible).
- Opciones de despliegue: tt-metal/tt-transformers sobre Tensix; Transformers (AutoModelForCausalLM) para carga en GPU/CPU; el modelo base admite Q4_K_M via llama.cpp como referencia de cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/licencia | Disponibilidad |
|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (este) | 14B | no disponible | BFP4/BFP8, Apache 2.0 | Hugging Face, Xylolabs |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 14B | no disponible | BF16, Apache 2.0 | Hugging Face, Mistral |
| Q4_K_M de llama.cpp (referencia de cuantizacion) | 14B | no disponible | GGUF Q4_K_M, Apache 2.0 | llama.cpp |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada; la unica comparacion cuantitativa disponible es la divergencia KL recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- La torre de vision y su proyector han sido eliminados: el modelo no procesa imagenes.
- La calidad se degrada respecto a BF16; la variante BFP4 presenta una KL media de 0,01849, superior a la de Q4_K_M (0,01473), aunque dentro del limite declarado de 1,5 veces la referencia.
- Requiere hardware Tenstorrent especifico (Wormhole, Blackhole) y la version exacta de tt-metal v0.81.1 para su ejecucion nativa; no es un formato portable a GPU sin conversion.
- No se han publicado benchmarks estandar, por lo que el rendimiento en tareas concretas (razonamiento, codigo, matematicas) no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales en esta exportacion.
- Sesgos: no se detallan sesgos especificos en la informacion proporcionada; se heredan los del modelo base de Mistral.
- Licencia Apache 2.0, pero la model card del modelo base anade la restriccion de no usar el modelo de forma que infrinja derechos de terceros, incluida propiedad intelectual.
- Los cambios respecto al modelo base se documentan en el archivo NOTICE; conviene revisarlo antes de un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix/blob/main/LICENSE
