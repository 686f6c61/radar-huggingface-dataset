# primitive-ai/Ling-3.2-air-NVFP4A16

## Resumen

Ling-3.2-air-NVFP4A16 es una cuantizacion de 4 bits publicada por primitive-ai sobre el modelo multimodal inclusionAI/Ling-3.2-air. Se trata de un modelo MoE de 124.000 millones de parametros totales y 5.500 millones activos, con torre de vision, 42 capas (35 de atencion lineal KDA y 7 MLA con puerta) y una capa MTP adicional. El problema que resuelve es el de servir un modelo de este tamano en una sola GPU de 96 GB: el repo ocupa 77,88 GB frente a los 129,28 GB de la version FP8 original.

La innovacion concreta de esta build es que solo los pesos de los expertos enrutados (512 por capa MoE, top-8, capa MTP incluida) se almacenan en NVFP4 con activaciones en BF16, mientras que atencion, experto compartido, MLPs densos, routers, torre de vision, embeddings y LM head permanecen en BF16. La deriva frente a la referencia FP8 es de +10,51e-3 nats por token, con un 96,5 % de coincidencia top-1, la mitad de deriva que la build NVFP4 W4A4 del mismo autor.

Es relevante ahora porque inclusionAI no ha publicado pesos BF16 del modelo base: esta build se genero descomprimiendo los bloques FP8 128x128 de la release oficial y recuantizandolos a NVFP4, y permite ejecutar el modelo con vLLM 0.34.0 en una RTX PRO 6000 Blackwell a 552 tok/s con concurrencia 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con atencion hibrida: 35 capas KDA (atencion lineal) + 7 capas MLA con puerta, capa MTP y torre de vision; formato compressed-tensors |
| Parametros totales | 124.000 millones (124 B) |
| Parametros activos | 5.500 millones (5,5 B) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada; no disponible el maximo del modelo base |
| Tipos de cuantizacion | NVFP4 W4A16 en expertos enrutados (E2M1 con escala E4M3 por cada 16 valores y escala global FP32); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 77,88 GB |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air tiene 42 capas con hidden size 2560 y anchura de experto 768. Cada capa MoE dispone de 512 expertos enrutados (top-8) mas un experto compartido, y se anade una capa MTP (multi-token prediction) con su propio conjunto de expertos. Esta build solo cuantiza las proyecciones gate, up y down de los expertos enrutados de las capas 2 a 41 y de la capa MTP; el resto de modulos se mantiene en BF16. Los modulos BF16 (atencion, expertos compartidos, MLPs densos de las capas 0 y 1, routers) se descomprimieron desde el FP8 128x128 de la release oficial, mientras que la torre de vision, embeddings, LM head y normas son identicos byte a byte a la release. El checkpoint es de tipo compressed-tensors y las proyecciones gate y up de cada experto comparten una unica escala global.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO para el modelo base en la informacion disponible. El codigo y la configuracion siguen el commit 3916830 de inclusionAI/Ling-3.2-air (23 de diciembre de 2026). La release recomienda temperature 1.0, top_p 0.95, top_k 20 y activar el modo de razonamiento (etiquetas think) mediante `enable_thinking: true` en `chat_template_kwargs`.

## Capacidades

- Generacion de texto conversacional multimodal con entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento activable, con un presupuesto de 16.384 tokens usado en las evaluaciones del autor.
- Llamada a herramientas y funciones nativa: soporte de `--enable-auto-tool-choice` y `--tool-call-parser ling3` en vLLM.
- Capacidad multimodal mediante torre de vision, necesaria para tareas de comprension de imagenes combinadas con texto.
- Comportamiento de abstencion: el autor evalua explicitamente la capacidad de abstenerse (puntuacion 76,7 sobre 200 items) frente a la release FP8 (79,2).
- Decodificacion especulativa mediante la capa MTP integrada en el checkpoint.
- Comportamiento multilingue: no disponible, no hay datos de idiomas en la ficha.

## Casos de uso

- Servicio de chat multimodal en una sola GPU de 96 GB: con 32.768 tokens de ventana el modelo gestiona conversaciones largas con imagenes y texto usando un pool de KV de 992.402 tokens, algo inviable con la release FP8, que requiere dos tarjetas.
- Asistentes con agentes y llamadas a herramientas: la puntuacion de tool calling es 80,0 frente a 75,8 de la version FP8, asi que es la build adecuada para pipelines de agentes donde las llamadas a funciones son el cuello de botella.
- Analisis de documentos e imagenes en produccion: la torre de vision permanece en BF16 byte a identica a la release, por lo que la calidad de percepcion visual no se degrada por la cuantizacion.
- Razonamiento con presupuesto de tokens controlado: el modo think con presupuesto de 16.384 tokens permite tareas de matematicas o analisis complejo con trazas de razonamiento auditables.
- Despliegue con vLLM y API compatible con OpenAI: el repo se sirve directamente con la imagen vLLM 0.34.0 usando `--trust-remote-code`, con parsers especificos `ling3` para razonamiento y tool calling.
- Evaluacion comparativa de cuantizaciones: el autor publica deriva, acuerdo top-1 y throughput frente a FP8 y NVFP4 W4A4, util para decidir el compromiso calidad/memoria en un despliegue concreto.
- Barreras de absteccion en dominios sensibles: la puntuacion de 76,7 en el conjunto de abstencion permite diseñar politicas de rechazo cuando la ventana de contexto o la evidencia no bastan.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX PRO 6000 Blackwell (96 GB). Conjunto de conocimiento de 1.170 items y de tool calling de 200 items, temperature 0.6, top_p 0.95, top_k 20, modo think activo, presupuesto 16.384 tokens, concurrencia 32, correccion automatica sin juez LLM. La deriva es el NLL adicional por token sobre 400 trazas de razonamiento escritas por la release FP8 (156.720 tokens de completado, error estandar 0,64). El throughput es 8K entrada / 512 salida en una tarjeta, sin prefix cache, dos semillas por celda.

| Build | Formato | Tamano | Deriva (x10-3 nats/token) | Acuerdo top-1 | Conocimiento | Tool call | Abstenerse | Terminado | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ling-3.2-air FP8 (release inclusionAI) | FP8 W8A8, bloques 128x128 | 129,28 GB | 0 (referencia) | 100 % | 90,3 | 75,8 | 79,2 | 98,8 % | n/a (2 tarjetas) | n/a (2 tarjetas) |
| NVFP4 (primitive-ai) | NVFP4 W4A4 en expertos enrutados, resto BF16 | 77,89 GB | +18,85 | 95,9 % | 89,9 | 79,8 | 80,0 | 98,1 % | 100,6 | 593 |
| Esta build | NVFP4 W4A16 en expertos enrutados, resto BF16 | 77,88 GB | +10,51 | 96,5 % | 90,2 | 80,0 | 76,7 | 97,9 % | 104,9 | 555 |

Rendimiento segun version de vLLM, tambien en una RTX PRO 6000 Blackwell:

| vLLM | Deriva (x10-3 nats/token) | Acuerdo top-1 | tok/s @1 | tok/s @32 | Pool KV (tokens) |
|---|---|---|---|---|---|
| nightly `a2bcb565` | +10,51 | 96,5 % | 104,9 | 555 | 994.742 |
| `v0.34.0` | +10,20 | 96,5 % | 103,3 | 552 | 992.402 |

Advertencias del propio autor sobre estas cifras: el forward pass de vLLM para este modelo no es reproducible bit a bit, dos ejecuciones de la misma build coinciden en torno al 96,5 % de tokens top-1 y su deriva media difiere hasta 0,7x10-3, por lo que la columna de acuerdo top-1 esta en el suelo de ruido entre ejecuciones. El tool calling son tres ejecuciones por build y ejecuciones individuales llegan a diferir hasta 5,5 puntos. El conocimiento es una sola ejecucion por build.

## Requisitos de hardware

- Tamano en disco: 77,88 GB de pesos, frente a 129,28 GB de la release FP8 y 77,89 GB de la build NVFP4 W4A4.
- Cabe en una unica GPU de 96 GB, con capa de KV de 992.402 tokens a ventana de 32.768 y `--gpu-memory-utilization 0.92`.
- GPU recomendada: RTX PRO 6000 Blackwell (96 GB) es el hardware donde el autor midio todo; la release FP8 necesita dos tarjetas en tensor parallel 2.
- GPU de consumo (24-48 GB): no disponible, no hay mediciones publicadas para estas builds en hardware minorista y el tamano de pesos lo impide sin offloading.
- Motores de despliegue: vLLM, imagen `vllm/vllm-openai:v0.34.0`; el autor exige `--trust-remote-code`, `--max-model-len 32768`, `--max-num-seqs 64` y los parsers `ling3` de razonamiento y tool calling.
- Latencia y throughput: 104,9 tok/s con flujo unico y 555 tok/s con concurrencia 32 en el nightly probado; con v0.34.0, 103,3 y 552 tok/s sobre el mismo hardware.

Comando de despliegue publicado por el autor:

```bash
hf download primitive-ai/Ling-3.2-air-NVFP4A16 --local-dir ./Ling-3.2-air-NVFP4A16

docker run --gpus '"device=0"' --ipc=host -p 8000:8000 -v $PWD:/models \
  vllm/vllm-openai:v0.34.0 \
  --model /models/Ling-3.2-air-NVFP4A16 --trust-remote-code \
  --max-model-len 32768 --max-num-seqs 64 --gpu-memory-utilization 0.92 \
  --reasoning-parser ling3 --enable-auto-tool-choice --tool-call-parser ling3
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Puntuacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.2-air FP8 (inclusionAI) | 124 B totales / 5,5 B activos | no disponible | FP8 W8A8, 129,28 GB | Conocimiento 90,3; call 75,8; abstenerse 79,2 | MIT | Publico en Hugging Face |
| Ling-3.2-air NVFP4 (primitive-ai) | 124 B totales / 5,5 B activos | no disponible | NVFP4 W4A4, 77,89 GB | Conocimiento 89,9; call 79,8; abstenerse 80,0 | MIT | Publico en Hugging Face |
| Ling-3.2-air-NVFP4A16 (esta build) | 124 B totales / 5,5 B activos | 32.768 (servicio recomendado) | NVFP4 W4A16, 77,88 GB | Conocimiento 90,2; call 80,0; abstenerse 76,7 | MIT | Publico en Hugging Face |

No se dispone de comparaciones con modelos de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- La build se genero desde los pesos FP8 de inclusionAI y no desde BF16, porque la release BF16 no existe: la deriva acumulada frente al modelo original no es medible.
- Deriva de +10,51x10-3 nats por token frente a FP8 y 96,5 % de acuerdo top-1: no es una replica exacta, aunque las puntuaciones de conocimiento y tool calling publicadas estan dentro del ruido.
- Los resultados miden una sola ejecucion de conocimiento y tres de tool calling, con diferencias de hasta 5,5 puntos entre ejecuciones; no deben leerse como diferencias reales de unos pocos puntos.
- vLLM no produce un forward pass reproducible bit a bit para este modelo; la comparacion entra en el suelo de ruido entre ejecuciones.
- El modo think y el tool calling requieren parsers especificos (`ling3`) y `--trust-remote-code`; un despliegue sin ellos puede romper el formato de la respuesta.
- No hay datos de idiomas soportados ni de sesgos conocidos en la ficha; no deben asumirse capacidades multilingues sin evaluacion propia.
- Licencia MIT, permisiva para uso comercial, pero condicionada a mantener el aviso de copyright; los pesos derivan de un modelo cuya licencia original es MIT.
- El modelo depende de un hardware Blackwell con soporte NVFP4; en GPUs sin ella no esta claro que el formato sea utilizable y no hay mediciones publicadas.
- La seccion de expertos cuantizados incluye la capa MTP, asi que la decodificacion especulativa tambien opera sobre pesos NVFP4 y no se ha medido una version con MTP en BF16.

## Enlaces

- Repo de esta build: https://huggingface.co/primitive-ai/Ling-3.2-air-NVFP4A16
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Commit de referencia del modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air/tree/3916830cb103
- Build NVFP4 W4A4 del mismo autor: https://huggingface.co/primitive-ai/Ling-3.2-air-NVFP4
- Sitio del autor: https://primitive.com
- Imagen de despliegue: `vllm/vllm-openai:v0.34.0` (Docker Hub)
