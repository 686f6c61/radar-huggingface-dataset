# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus realizada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base es un transformer denso de 14.660 millones de parametros (14,66 B) orientado a razonamiento de multiples pasos, desarrollado originalmente por Microsoft. Esta version no modifica la arquitectura ni el entrenamiento: solo altera la representacion numerica de los pesos para adaptarlos al formato de coma flotante en bloques (block floating point) nativo de los tensores Tensix.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion especifico para hardware no-GPU (tt-metal y ttnn), con cuantizacion selectiva: las capas MLP se almacenan en bfloat4_b (4 bits por valor con escala compartida por bloque) mientras que la atencion permanece en bfloat8_b y el resto de tensores en bf16. El paquete completo ocupa 11,03 GB empaquetado, frente a los 29,3 GB del repositorio completo, lo que reduce aproximadamente un 62 % el espacio respecto al checkpoint original en BF16.

El modelo conserva el modo de razonamiento del original: genera un bloque de pensamiento (etiquetas think) antes de la respuesta final. Esta pensado para despliegues en infraestructura Tenstorrent (por ejemplo, tarjetas Grayskull, Wormhole o Blackhole), no para inferencia convencional en GPU, aunque los pesos pueden cargarse en transformers con `dtype="bfloat16"` para validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Phi-4-reasoning-plus) |
| Parametros totales | 14.659.507.200 (14,66 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLP en bfloat4_b (BFP4), atencion en bfloat8_b (BFP8), resto en bf16 |
| Idiomas soportados | en (ingles; la evaluacion KL usa referencia ingles/coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json e index) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Phi-4-reasoning-plus de Microsoft, un transformer denso de 14,66 B de parametros afinado para razonamiento con cadenas de pensamiento largas. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo GPTQ adaptada al formato block floating point de Tenstorrent (proyecto tensix-bfp-gptq v0.1.0). La innovacion tecnica es la cuantizacion por capas: solo las proyecciones MLP se comprimen a bfloat4_b, mientras que las capas de atencion se mantienen en bfloat8_b y el resto en bf16, buscando un equilibrio entre tamano y fidelidad.

El autor reporta una divergencia KL media respecto al checkpoint BF16 original de 0,0211821 sobre 14.528 posiciones de una referencia en ingles y coreano. Como termino de comparacion, un Q4_K_M del mismo checkpoint original presenta una KL de 0,014722, es decir, ligeramente mejor fidelidad que esta cuantizacion BFP4 en la metrica reportada. No se detalla la composicion del dataset de calibracion ni el numero de tokens usados en el proceso de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo de pensamiento explicito (etiquetas think antes de la respuesta).
- Razonamiento matematico y resolucion de problemas tipo GSM8K/MATH, heredado del modelo base Phi-4-reasoning-plus.
- Generacion y comprension de codigo, incluyendo tareas de depuracion y explicacion.
- Soporte de conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidad de seguir instrucciones complejas y descomponer problemas.
- Inferencia sobre hardware Tenstorrent Tensix mediante ttnn (bfloat4_b y bfloat8_b).
- Compatibilidad de carga en transformers para validacion en bf16.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible (heredado del modelo base, pero no documentado en esta ficha).

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal. Permite ejecutar un modelo de razonamiento de 14,66 B en NPUs Tensix usando los formatos nativos bfloat4_b/bfloat8_b, reduciendo el footprint de memoria a 11,03 GB empaquetados.
- Validacion de pipelines de cuantizacion: util para ingenieros que quieran reproducir el flujo tensix-bfp-gptq (pack_tensix.py, verify_grid.py) y comparar la KL frente a BF16 y Q4_K_M.
- Razonamiento asistido en entornos con restricciones de memoria: al ocupar ~11 GB, cabe en aceleradores con DRAM limitada donde un BF16 de 29 GB no entraria.
- Investigacion en formatos block floating point: sirve como referencia empirica de como afecta BFP4 en MLP frente a BFP8 en atencion a la calidad del modelo.
- Generacion de cadenas de razonamiento para tareas de matematicas y logica en ingles, aprovechando el modo de pensamiento del modelo base.
- Prototipado de asistentes tecnicos en ingles con contexto conversacional, cargando los pesos en transformers en bf16 para pruebas previas al despliegue en Tensix.
- Evaluacion comparativa de cuantizaciones: comparar esta BFP4 con Q4_K_M u otras variantes del mismo checkpoint para decidir el formato de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato cuantitativo reportado es la divergencia KL respecto a BF16:

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Esta ficha (bfp4/) | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 11,03 | 0,0211821047483 |
| Original BF16 | bf16 | no disponible (repo 29,3 GB) | 0 |
| Q4_K_M (mismo checkpoint) | Q4_K_M | no disponible | 0,014722 |

La KL se calcula sobre 14.528 posiciones de una referencia de 16 secuencias en ingles y coreano.

## Requisitos de hardware

- VRAM/DRAM estimada: ~11 GB para los pesos empaquetados en bfp4; el checkpoint BF16 completo ocupa 29,3 GB en repositorio.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (tt-metal, ttnn). No esta pensado para GPU convencional.
- GPU consumer: no aplica como destino principal; para validacion en bf16 haria falta una GPU con al menos ~30 GB de memoria (A100 40 GB, H100, o varias consumer en paralelo), ya que el modelo tiene 14,66 B de parametros.
- Despliegue: ttnn para Tensix (funciones `ttnn.as_tensor`, `ttnn.bfloat4_b`, `ttnn.bfloat8_b`); transformers para carga en bf16; scripts `pack_tensix.py` y `verify_grid.py` del repo tensix-bfp-gptq.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Destino | Notas |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP (esta ficha) | 14,66 B | no disponible | MIT | NPU Tenstorrent Tensix | Cuantizacion BFP4/BFP8, KL 0,0212 |
| microsoft/Phi-4-reasoning-plus | 14,66 B | no disponible | MIT | GPU/CPU | Modelo base en BF16, referencia de calidad |
| Q4_K_M del mismo checkpoint | 14,66 B | no disponible | MIT | GPU/CPU (llama.cpp) | KL 0,014722, mejor fidelidad reportada que esta BFP4 |
| Phi-4 (base) | 14,7 B | no disponible | MIT | GPU/CPU | Sin modo de razonamiento extendido |

## Limitaciones y advertencias

- Solo documentado para ingles (tag `en`); el rendimiento en castellano no esta verificado y la referencia KL usa ingles y coreano.
- La cuantizacion BFP4 en MLP introduce una divergencia KL de 0,0212, superior a la de Q4_K_M (0,0147) del mismo checkpoint; puede degradar tareas sensibles a precision numerica.
- Riesgo de alucinacion inherente al modelo base, agravado potencialmente por la cuantizacion de 4 bits en las capas MLP.
- Requiere hardware Tenstorrent para su uso previsto; no es un artefacto listo para vLLM, llama.cpp u Ollama en GPU.
- La licencia MIT permite uso comercial, pero el autor remite a la licencia del modelo original y a `NOTICE` para los cambios; conviene revisar ambos.
- El modo de razonamiento genera bloques de pensamiento largos (hasta 4.096 tokens nuevos en el ejemplo), lo que incrementa latencia y coste de inferencia.
- No se han publicado benchmarks de tareas ni datos de calibracion; la evaluacion de calidad se limita a la metrica KL.
- El repositorio fue renombrado el 2026-11-27 y los ficheros se movieron a `bfp4/`; scripts o rutas antiguas pueden fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas (pack_tensix.py, verify_grid.py): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix/blob/main/LICENSE
