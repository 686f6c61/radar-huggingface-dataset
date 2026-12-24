# Xylolabs/KV1-1.2B-Tenstorrent-Tensix

## Resumen

KV1-1.2B-Tenstorrent-Tensix es una cuantizacion especializada del modelo KV1-1.2B (derivado a su vez de LiquidAI/LFM2.5-1.2B-Instruct) realizada por Xylolabs para el hardware Tenstorrent Tensix. El objetivo es doble: reducir el peso en disco a 0,967 GB (BF P4) o 1,369 GB (BF P8) frente al tamaño original en BF16, y compilar los pesos a la rejilla exacta que Tragen los operadores `ttnn.bfloat4_b` y `ttnn.bfloat8_b` en los aceleradores Wormhole y Blackhole de Tenstorrent.

Se distribuye en dos carpetas de safetensors BF16 cuyas matrices lineales cuantizadas caen bit a bit en la rejilla de bloques en coma flotante de TT-NN. La ficha se completa con una diferencia medible y util para decidir: el chequeo de fidelidad frente al modelo base reporta KL media de 0,030509 y 89,74 % de acuerdo top-1 para la variante BFP4, y KL media de 0,000833 y 98,18 % para la BFP8 sobre chunks de 512 tokens de WikiText-2.

El proyecto está pensado para despliegue y evaluacion en hardware Tenstorrent, no como un modelo de proposito general en GPU convencional. La licencia es la LFM Open License v1.0 de Liquid AI, que restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama/lfm2 (arquitectura del modelo base LFM2.5-1.2B-Instruct, transformer con capas conv1d segun el model card) |
| Parametros totales | ~1.200 millones (1.2B, segun el nombre y el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Bloque en coma flotante Tenstorrent: `bfloat4_b` y `bfloat8_b`, con normas, embeddings y conv1d en BF16; carpetas `bfp4/` y `bfp8/` |
| Idiomas soportados | no disponibles |
| Licencia | LFM Open License v1.0 (`lfm1.0`), Licensor: Liquid AI, Inc.; uso comercial solo si los ingresos anuales son inferiores a 10 millones de dolares |
| Formato de pesos | Safetensors BF16 con matrices cuantizadas en la rejilla `ttnn.bfloat4_b` / `ttnn.bfloat8_b`; repo de 4,7 GB con las dos carpetas |

## Arquitectura y entrenamiento

El modelo base `klein-ml/KV1-1.2B` (revision `56695c43`) deriva de LiquidAI/LFM2.5-1.2B-Instruct, un transformer de 1,2B parametros con capas de atencion y conv1d. Xylolabs ha cuantizado el modelo manteniendo las normas, los embeddings y las conv1d en BF16, y llevando las matrices lineales a dos rejillas de bloque en coma flotante. En la variante BFP4 las matrices del MLP usan `bfloat4_b` y las lineales de atencion y convolucion usan `bfloat8_b`. En la variante BFP8 todas las capas lineales del decodificador usan `bfloat8_b`. Los pesos se almacenan como safetensors en BF16, pero los valores de las matrices cuantizadas caen exactamente en la rejilla de TT-NN, de modo que no hace falta un paso de recompilacion al cargarlos en TTNN.

No se documentan en la informacion proporcionada detalles sobre la composicion del dataset de entrenamiento del modelo base, el numero de tokens vistos, ni si se aplicaron fases de RLHF o DPO. La cuantizacion se describe como una transformacion de los pesos con generacion alineada a la rejilla de TT-NN, no como un entrenamiento adicional. La fidelidad se evalua comparando la salida del modelo cuantizado con la referencia BF16 sobre chunks de 512 tokens de WikiText-2 usando KV cache estandar en BF16.

## Capacidades

- Generacion de texto en el sentido general de un modelo de lenguaje de 1,2B parametros del linaje LFM2.5.
- Razonamiento basico, redaccion y respuesta conversacional heredados del modelo base.
- Capacidad de codigo y matematicas heredada del modelo base (sin evaluaciones propias publicadas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking, vision ni audio.
- Ejecucion en acelerador Tenstorrent mediante TT-NN (`ttnn.bfloat4_b`/`bfloat8_b`) y tambien con `transformers` (con `trust_remote_code=True`).

## Casos de uso

- Despliegue en hardware Tenstorrent Wormhole o Blackhole: cargar directamente las carpetas `bfp4/` o `bfp8/` en TT-NN evita recompilar los pesos, por lo que es adecuado para prototipos y pruebas de extremo a extremo en aceleradores Tenstorrent.
- Inferencia de texto en entornos con presupuesto de memoria muy ajustado: la carpeta BFP4 ocupa 0,967 GB en disco y mantiene un acuerdo top-1 del 89,74 % con el modelo base, lo que permite ejecutar un 1,2B en dispositivos con memoria escasa.
- Evaluacion de cuantizacion de bloque en coma flotante para investigadores: las dos variantes (BFP4 y BFP8) permiten medir el compromiso entre tamaño, KL media (0,030509 frente a 0,000833) y acuerdo top-1 (89,74 % frente a 98,18 %) usando el mismo protocolo de WikiText-2.
- Servicio de chat o generacion de texto corto en un servidor Tenstorrent: la variante BFP8 (1,369 GB) ofrece una fidelidad muy alta frente a BF16 y sirve para tareas donde importa menos la compresion pero se quiere eludir el peso BF16 completo.
- Procesado por lotes de textos cortos o documentacion tecnica: un modelo de 1,2B con vocabulario y tokenizador de LFM2.5 es adecuado para clasificacion, resumen y reescritura con un coste de memoria bajo.
- Integracion con el entorno Xylolabs `tensix-runner`: el repositorio `tensix-runner` y la guia del Model Zoo (`modelzoo.xylolabs.com/m/kv1-1.2b-tenstorrent-tensix/`) orientan a ejecutar el modelo en un dispositivo Tensix sin construir un pipeline propio.
- Pruebas de comparacion entre `transformers` y TT-NN: al poder cargar el mismo modelo por las dos vias, permite validar que una implementacion en TT-NN produce salidas equivalentes a la de `transformers` con `trust_remote_code=True`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Si se publican metricas de fidelidad de cuantizacion frente a la referencia BF16, medidas sobre chunks de 512 tokens de WikiText-2 con KV cache estandar en BF16:

| Variante | Formato | Tamano (GB, empaquetado) | KL media a BF16 | Top-1 |
|---|---|---:|---:|---:|
| Xylolabs BFP4 (`bfp4/`) | MLP `bfloat4_b`, atencion/conv lineal `bfloat8_b`, normas/embeddings/conv1d `bf16` | 0,967 | 0,030509 | 89,74 % |
| Xylolabs BFP8 (`bfp8/`) | Capas lineales del decodificador `bfloat8_b`, normas/embeddings/conv1d `bf16` | 1,369 | 0,000833 | 98,18 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; en disco, la variante BFP4 ocupa 0,967 GB y la BFP8 1,369 GB en pesos empaquetados, a lo que hay que sumar la memoria de la KV cache y las activaciones en BF16.
- GPU recomendadas: no aplica como requisito principal; el destino son aceleradores Tenstorrent Tensix (Wormhole y Blackhole segun las marcas citadas en el model card).
- Cabe en GPU de consumo: si mediante `transformers` con `trust_remote_code=True`, el modelo base de 1,2B en BF16 (y estas variantes de 0,97 y 1,37 GB en disco) cabe en tarjetas con 8-16 GB de VRAM, aunque la cuantizacion bfloat4_b/bfloat8_b esta pensada para TT-NN y no para GPUs.
- Opciones de despliegue: TT-NN (`ttnn.bfloat4_b`/`ttnn.bfloat8_b`) con `tensix-bfp-gptq` y `tensix-runner`; tambien `transformers` con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-Tenstorrent-Tensix (BFP4) | 1,2B | no disponible | KL 0,030509 / top-1 89,74 % frente a BF16 | LFM v1.0 | Hugging Face, 0,967 GB |
| Xylolabs/KV1-1.2B-Tenstorrent-Tensix (BFP8) | 1,2B | no disponible | KL 0,000833 / top-1 98,18 % frente a BF16 | LFM v1.0 | Hugging Face, 1,369 GB |
| klein-ml/KV1-1.2B (modelo base) | 1,2B | no disponible | no disponible | no disponible | Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct (origen) | 1,2B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas cuantitativas con otras variantes de cuantizacion (GPTQ, AWQ, GGUF) ni con modelos de tamano similar de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce perdida de fidelidad: KL media de 0,030509 y acuerdo top-1 del 89,74 % implican que aproximadamente uno de cada diez tokens no coincide con el modelo BF16, lo que puede degradar tareas sensibles a formato o codigo.
- La variante BFP8 mantiene KL de 0,000833 y acuerdo del 98,18 %, pero ocupa 1,369 GB frente a 0,967 GB de la BFP4.
- Riesgo de alucinacion inherente a un modelo de 1,2B de este linaje; no hay evaluaciones de veracidad en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada. No se documenta composicion de datos de entrenamiento del modelo base.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; no debe asumirse cobertura multilingue.
- Longitud de contexto no documentada, por lo que no se puede planificar el uso con contextos largos sin validacion previa.
- Restriccion de licencia: LFM Open License v1.0 permite uso comercial solo con ingresos anuales inferiores a 10 millones de dolares. Cualquier empresa por encima de ese umbral debe negociar con Liquid AI.
- El model card advierte que se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo se publico el 2026-12-03, por lo que la validacion de la comunidad es nula.
- Las rejillas `bfloat4_b` / `bfloat8_b` estan disenadas para TT-NN; en `transformers` con `trust_remote_code=True` el comportamiento y el rendimiento pueden diferir del esperado en Tenstorrent.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/kv1-1.2b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia (LICENSE) y NOTICE en el repositorio de Hugging Face
