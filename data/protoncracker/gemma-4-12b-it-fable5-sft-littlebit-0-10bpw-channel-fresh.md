# protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.10bpw-channel-fresh

## Resumen

`protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.10bpw-channel-fresh` es un artefacto de investigacion publicado en Hugging Face: un Gemma 4 12B-it afinado con LoRA (fusionado) sobre tres datasets de trazas de "Fable-5" y despues comprimido con LittleBit-2, un metodo experimental de factorizacion binaria por bloques que lleva el modelo a 0,10 bits por peso. Lo desarrolla el usuario protoncracker y se distribuye bajo licencia Apache 2.0.

El propio autor lo declara explicitamente como un experimento: a 0,10 bits por peso el modelo **no funciona como modelo de lenguaje**. La perplejidad en datos reservados pasa de 86,4 a 12.651,1 (ratio 146,4), la concordancia top-1 con el original cae al 19,15 % y la divergencia KL se dispara a 5,79 nats por token. El modelo se publica unicamente para que el resultado sea inspeccionable, no para ser usado.

Su relevancia es, por tanto, metodologica: documenta con mediciones detalladas (perplejidad, KL, acuerdo top-1, error relativo de estados ocultos por bloque, y comparacion con cuantizaciones Q8_0 y Q4_K_M del original) los limites de la compresion extrema en modelos sensibles al ruido de cuantizacion, y demuestra que la perplejidad aislada es una senal de calidad insuficiente en este regimen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: google/gemma-4-12B-it); pesos empaquetados con factorizacion binaria por bloques LittleBit-2 |
| Parametros totales | 12B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 0,10 bits por peso (LittleBit-2, block-wise, channel); archivos empaquetados `q4_0` y `q6_k` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado, 0,70 GB para q4_0 y 0,96 GB para q6_k); conversion a GGUF denso via `code/lb_dense.py` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer denso de 12B parametros. Sobre el se aplico un ajuste fino con LoRA que se fusiono en los pesos, usando tres datasets de trazas: `PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace` y `armand0e/claude-fable-5-claude-code`. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

Posteriormente se aplico la compresion LittleBit-2 a 0,10 bits por peso, una factorizacion binaria por bloques y canales. El autor reporta el error relativo del estado oculto por bloque: 0,549 tras el bloque 0, 0,465 tras el bloque 47, minimo de 0,321 tras el bloque 2 y maximo de 0,609 tras el bloque 41 (detalle completo en `blocks.jsonl`). No hay datos sobre RLHF, DPO ni decodificacion especulativa. El archivo empaquetado debe convertirse a un checkpoint denso antes de pasar a GGUF, de modo que el peso efectivo vuelve a ser una matriz convencional de 23,83 GB en bf16.

## Capacidades

- El modelo **no produce texto utilizable**; el autor lo describe como artefacto de investigacion sin uso practico.
- Rendimiento al azar en los benchmarks de tarea medidos (HellaSwag y Winogrande).
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingue ni modo de razonamiento (etiquetas think).
- No se documentan capacidades de vision, audio ni multimodalidad, aunque el modelo base Gemma 4 12B-it las pudiera tener; la compresion invalida el comportamiento funcional.

## Casos de uso

- Inspeccion metodologica de LittleBit-2: reproducir las mediciones de perplejidad, KL y concordancia top-1 para estudiar el regimen de 0,10 bits por peso.
- Investigacion sobre sensibilidad a cuantizacion: comparar el comportamiento de Gemma 4 12B-it bajo Q8_0, Q4_K_M y factorizacion binaria extrema.
- Analisis del error relativo de estados ocultos por bloque para identificar que capas toleran mejor la compresion.
- Referencia negativa en estudios de cuantizacion: servir como caso limite documentado de "no utilizable" frente a ratios de perplejidad aceptables (hasta 1,5 cercano al original, hasta 5 claramente degradado).
- Validacion de pipelines de evaluacion en llama.cpp: el repo incluye `code/lb_dense.py` para convertir el archivo empaquetado a GGUF denso y medir con el mismo motor.
- Estudio de la relacion entre perplejidad y calidad: el autor muestra que la perplejidad puede bajar bajo ruido de cuantizacion, por lo que este artefacto sirve para calibrar metricas complementarias (KL, acuerdo top-1).

No se recomienda ningun caso de uso en produccion: el modelo no genera texto utilizable.

## Benchmarks y rendimiento

Evaluacion en datos reservados (32 filas x 1024 tokens):

| Medida | Comprimido | Original |
|---|---|---|
| Perdida next-token | 9,4455 | 4,4594 |
| Perplejidad | 12.651,1 | 86,4 |
| Concordancia top-1 con el token top del original | 0,1915 | 1 |
| KL (original a comprimido), nats por token | 5,7889 | 0 |

Cuantizacion del original afinado en llama.cpp (f4f6f2e, 2026-11-23), perplejidad del original sin cuantizar: 86,27:

| Cuantizacion del original | Perplejidad | KL al original sin cuantizar (nats/token) | Concordancia top-1 |
|---|---|---|---|
| Q8_0 | 84,80 | 0,089 | 0,909 |
| Q4_K_M | 81,22 | 0,643 | 0,687 |

Resultados en motor (llama.cpp, A100 80 GB, GGUF denso de 23,83 GB):

| Archivo enviado | Dispositivo | GGUF denso | Archivo empaquetado | Perplejidad (original) | Concordancia top-1 | KL (nats/token) | Prompt tok/s (pp512) | Generacion tok/s (tg128) |
|---|---|---|---|---|---|---|---|---|
| q4_0 | A100 80 GB | 23,83 GB | 0,70 GB | 12.900,4 (86,27) | 0,1899 | 5,8181 | 5.790,22 | 55,74 |
| q6_k | A100 80 GB | 23,83 GB | 0,96 GB | 12.768,3 (86,27) | 0,1902 | 5,7960 | 6.258,19 | 55,81 |

Velocidad frente al original en el mismo motor: el GGUF bf16 original (23,83 GB) en llama.cpp f4f6f2e 2026-11-23 alcanza 6.015,25 tok/s en prompt y 55,75 tok/s en generacion en A100 80 GB, es decir, practicamente identico porque la ruta densa no esta comprimida. En CPU (44 nucleos, llama.cpp 44d5087 2026-11-22) el original bf16 alcanza 78,90 tok/s en prompt y 3,23 tok/s en generacion; no se reporta medicion de este modelo en CPU, pero se espera la misma velocidad por tener las mismas formas y tamano.

## Requisitos de hardware

- VRAM para inferencia: el archivo empaquetado ocupa 0,70 GB (q4_0) o 0,96 GB (q6_k), pero el autor aclara que **no existe motor que ejecute el archivo empaquetado directamente**; hay que convertirlo a GGUF denso de 23,83 GB en bf16.
- GPU recomendadas: A100 80 GB es el dispositivo de referencia en el que se midieron los resultados.
- Cabe en GPU de consumo: no disponible como medicion; por tamano del GGUF denso (23,83 GB) no cabria en GPUs de consumo de 24 GB en bf16 completo sin cuantizacion adicional, y no se reportan pruebas en RTX 4090 u otras.
- Opciones de despliegue: llama.cpp (unico motor evaluado, builds f4f6f2e 2026-11-23 y 44d5087 2026-11-22); conversion a GGUF via `code/lb_dense.py`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en A100 80 GB, 5.790-6.258 tok/s en prompt y ~55,8 tok/s en generacion; en CPU de 44 nucleos no hay medicion de este modelo (se espera ~78,9 tok/s prompt y ~3,23 tok/s generacion por equivalencia con el original).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad reservada | Licencia | Uso |
|---|---|---|---|---|---|
| Este modelo (0,10 bpw) | 12B | No disponible | 12.651,1 (original 86,4) | Apache 2.0 | No utilizable |
| gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel | 12B | No disponible | 1.911,4 (original 86,5) | Apache 2.0 | No utilizable como LM |
| google/gemma-4-12B-it (original) | 12B | No disponible | 86,27 | Apache 2.0 | Utilizable |

La serie del mismo autor a 0,55 bpw tiene la perplejidad mas baja del conjunto, pero el propio autor indica que tampoco es utilizable como modelo de lenguaje. El original sin comprimir es la referencia funcional.

## Limitaciones y advertencias

- El modelo **no produce texto utilizable**; el autor lo declara explicitamente como artefacto de investigacion.
- Perplejidad 146 veces superior a la del original en datos reservados; ratio muy por encima del umbral de 5 que el propio autor considera "no utilizable".
- Rendimiento al azar en HellaSwag y Winogrande.
- No existe motor que ejecute el archivo empaquetado directamente; el GGUF denso resultante no es mas pequeno ni mas rapido que el original (23,83 GB en bf16).
- Gemma 4 12B-it es sensible al ruido de cuantizacion: incluso Q8_0 y Q4_K_M alteran la distribucion de salida, y la perplejidad puede bajar bajo ruido de cuantizacion, por lo que la perplejidad aislada es una senal de calidad deficiente.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0, pero el uso comercial del modelo es inviable por su falta de funcionalidad.
- 0 descargas y 0 likes en el momento de la consulta; creado el 2026-11-23 y actualizado el 2026-11-24.

## Enlaces

- [Hugging Face: protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.10bpw-channel-fresh](https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.10bpw-channel-fresh)
- Modelo base: google/gemma-4-12B-it (no se proporciona URL directa en la informacion disponible)
- Datasets citados: PawanKrd/claude-fable-5-code, victor/fable-5-boeing-747-trace, armand0e/claude-fable-5-claude-code (sin URLs directas en la informacion disponible)
- Motor evaluado: llama.cpp (builds f4f6f2e 2026-11-23 y 44d5087 2026-11-22; sin URL directa en la informacion disponible)
- Script de conversion: `code/lb_dense.py` incluido en el repositorio del modelo
- Resultados por bloque: `blocks.jsonl` incluido en el repositorio del modelo
