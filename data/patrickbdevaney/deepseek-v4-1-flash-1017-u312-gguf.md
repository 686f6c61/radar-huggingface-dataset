# patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-U312-GGUF es una cuantizacion en formato GGUF del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario patrickbdevaney. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por DeepSeek, con 449.944.496.952 parametros totales (aproximadamente 450 mil millones) y 384 expertos enrutados por capa, de los cuales se conservan 312 tras un proceso de poda de expertos (expert pruning). Esta version concreta aplica una cuantizacion agresiva de aproximadamente 1,77 bits por peso sobre los expertos enrutados, lo que reduce el peso total a unos 104,8 GB.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de casi 450 mil millones de parametros en hardware de borde con memoria unificada, concretamente una NVIDIA Jetson AGX Thor de 128 GB. Para lograrlo, el autor recurre a un fork propio de llama.cpp que anade soporte para tensores de expertos por pool, cuantizacion NVFP4 con escala por tensor y un almacen de filas Engram leido desde NVMe. No es, por tanto, un GGUF convencional cargable con llama.cpp estandar.

Se trata de un artefacto muy especializado y experimental: cero descargas y cero likes en el momento de la consulta, creado en diciembre de 2026, y con requisitos de despliegue poco habituales (fork de llama.cpp, ficheros de filas Engram de aproximadamente 101 GB cada uno en NVMe). Es util para investigadores que quieran reproducir inferencia de un MoE de gran escala en un dispositivo Thor, no como sustituto general del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con poda de expertos, capas Engram y ruta densa NVFP4 |
| Parametros totales | 449.944.496.952 (aproximadamente 450 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de ejecucion con `-c 16384`) |
| Tipos de cuantizacion | IQ1_M (mayoritario en expertos), MXFP4, IQ2_XXS, IQ2_XS, Q3_K; NVFP4 en atencion, indexer y experto compartido; BF16 en router, embeddings, output, normas y compresor; F32 en hiperconexiones y sinks; media de 1,767 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards de maximo 20 GB, 104.842.865.344 bytes en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 384 expertos enrutados por capa. Esta version aplica una poda que conserva 312 de esos 384 expertos por capa, manteniendo el router en BF16 con 312 filas por capa (solo los expertos conservados). La ruta densa (atencion, indexer y experto compartido) proviene de un overlay GPTQ NVFP4 con escala F32 por tensor, reempaquetado de forma bit-exacta. Los expertos enrutados se almacenan como pools por capa, mayoritariamente en IQ1_M, con algunos slots en MXFP4, IQ2_XXS, IQ2_XS y Q3_K, lo que da una media de 1,767 bits por peso. Embeddings, salida, normas y compresor estan en BF16; las hiperconexiones y los sinks en F32.

La innovacion tecnica mas destacable es el mecanismo Engram: un almacen de filas (`wkv` en BF16, decodificado de forma exacta desde FP8 en el origen) cuyas tablas no se incluyen en el GGUF y deben construirse localmente a partir de los shards 47 y 48 del checkpoint base sin podar. Estas filas se leen por token con `O_DIRECT` (24 filas por capa Engram y token) desde NVMe, por lo que requieren almacenamiento rapido y no RAM. Los tensores se escribieron directamente desde el layout `thor-v1`, sin recuantizar desde otro GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional: la model card confirma que el chat simple se completa correctamente a traves de `llama-server`.
- Tool calling / function calling: se valido que una peticion con prompt de herramienta devuelve una respuesta `tool_calls` bien formada.
- Razonamiento multi-turno: soporta ambas condiciones de parada de turno en el servidor.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: no incluida en este GGUF (no hay mmproj).
- Decodificacion especulativa / MTP / DSpark: no incluida en este GGUF.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de 450 mil millones de parametros en hardware de borde: sobre una Jetson AGX Thor de 128 GB, este GGUF permite ejecutar el modelo con 312 expertos por capa a unos 9 tok/s de decodificacion, adecuado para prototipos y demostraciones en dispositivo.
- Investigacion sobre poda de expertos: el artefacto permite estudiar el impacto de conservar 312 de 384 expertos por capa comparando la divergencia KL frente al modelo profesor sin podar (0,7648 nats top-32 en la validacion).
- Evaluacion de cuantizacion extrema: con 1,767 bits por peso de media, sirve para medir la degradacion de calidad de esquemas IQ1_M e IQ2 en un modelo de gran escala frente a la ruta densa NVFP4.
- Despliegue con llama.cpp en entornos con restricciones de memoria: para equipos que ya usan llama.cpp y necesitan un servidor compatible con endpoints, el fork permite servir el modelo con `llama-server` y `--jinja`.
- Pruebas de agentes con tool calling: la validacion de respuestas `tool_calls` bien formadas permite integrar el modelo en flujos de agente que requieran invocacion de funciones.
- Reproduccion de la validacion pre-registrada: investigadores pueden replicar la comparacion GGUF frente a motor CUDA sobre las 12 filas retenidas (86.547 tokens) y verificar la divergencia KL y el acuerdo top-1 con el profesor.
- Experimentacion con almacenamiento Engram: el diseno de ficheros de filas leidos por `O_DIRECT` desde NVMe es un caso practico para estudiar arquitecturas con memoria externa en inferencia.

## Benchmarks y rendimiento

| Metrica | GGUF (fork llama.cpp) | Motor CUDA (U312, overlay GPTQ) |
|---|---|---|
| KL top-32 frente al profesor (nats, menor es mejor) | 0,7648 | 0,7824 |
| Acuerdo top-1 con el profesor | 0,7339 | 0,7327 |

La diferencia de KL entre GGUF y motor es de -0,0176 (IC 95% por cluster de filas [-0,0337, -0,0050]); la puerta de validacion permitia hasta +0,03 y el KL del GGUF es inferior en todos los paneles.

Rendimiento en Jetson AGX Thor (medido con `llama-bench -ngl 99 -r 3`, GGUF y ficheros Engram en NVMe):

| Metrica | tok/s |
|---|---|
| Prefill, 512 tokens | 114,0 ± 1,1 |
| Prefill, 2048 tokens | 114,0 ± 0,4 |
| Decodificacion, 128 tokens | 9,0 ± 0,0 |

El motor CUDA del repositorio Thor es mas rapido: 24,9 tok/s en decodificacion simple con contexto de 8K y 29,0 tok/s con decodificacion especulativa.

## Requisitos de hardware

- VRAM / memoria: el GGUF ocupa 104.842.865.344 bytes (aproximadamente 104,8 GB) repartidos en 6 shards; se necesita memoria unificada o VRAM suficiente para cargarlo completo, como los 128 GB de la Jetson AGX Thor.
- Almacenamiento adicional: los ficheros de filas Engram ocupan aproximadamente 101 GB cada uno (2 en total) y deben residir en NVMe rapido, ya que se leen por token con `O_DIRECT`.
- GPU recomendadas: NVIDIA Jetson AGX Thor (128 GB) es el hardware validado. No se dispone de datos para A100, H100 o RTX 4090 en la informacion proporcionada.
- GPU de consumo: no hay evidencia de que quepa en GPUs de consumo convencionales; el modelo completo supera ampliamente la VRAM de una RTX 4090.
- Opciones de despliegue: exclusivamente el fork `patrickbdevaney/llama.cpp`, rama `deepseek-v4.1-reap-thor`, commit `9d19db67f` o posterior. llama.cpp upstream no puede cargarlo. Ejemplo: `LLAMA_ENGRAM_ROWFILE_DIR=/nvme/engram_rows ./build/bin/llama-server -m ...-00001-of-00006.gguf -ngl 999 -c 16384 -np 1 --jinja`.
- Latencia y throughput: prefill de 114 tok/s y decodificacion de 9 tok/s en Jetson AGX Thor; el motor CUDA alcanza 24,9-29,0 tok/s de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-U312-GGUF (este) | 449.944.496.952 | 16.384 tokens (ejemplo) | 1,767 bpw media (IQ1_M, NVFP4, etc.) | MIT | GGUF en HF, requiere fork de llama.cpp |
| DeepSeek-V4.1-Flash-1017-U312-Thor | mismo modelo base, 312 expertos | no disponible | NVFP4 / GPTQ overlay | MIT | Repositorio Thor con motor CUDA |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | safetensors (sin cuantizar) | MIT | Modelo base en HF |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: no hay mmproj ni capas de borrador MTP/DSpark, por lo que no soporta vision ni decodificacion especulativa.
- Requiere un fork especifico de llama.cpp; versiones anteriores del commit `9d19db67f` de la rama tienen un bug en la ruta CUDA `mul_mat_id` MMQ que produce salidas incorrectas (el prompt de tool calling entraba en bucle con `<` hasta el limite de tokens).
- Dependencia de NVMe: las tablas Engram no estan en el GGUF y deben construirse localmente; se leen por token con `O_DIRECT`, lo que exige almacenamiento rapido y no RAM.
- Calidad degradada por cuantizacion extrema: 1,767 bits por peso de media implica perdida frente al modelo profesor (KL top-32 de 0,7648 nats, acuerdo top-1 de 0,7339).
- Rendimiento limitado: 9 tok/s de decodificacion en Jetson AGX Thor, muy por debajo del motor CUDA (24,9-29,0 tok/s).
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el artefacto depende de un fork no estandar y de ficheros auxiliares generados localmente, lo que anade complejidad operativa para produccion.
- Artefacto experimental: cero descargas y cero likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio Thor relacionado: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Script de construccion de filas Engram: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/ops/s09_engram_rowfile.py
- Formato de ficheros Engram: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/llamacpp/ENGRAM_ROWFILE.md
