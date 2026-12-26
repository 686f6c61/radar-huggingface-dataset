# Xylolabs/Ling-3.2-flash-NVFP4

## Resumen

Ling-3.2-flash-NVFP4 es una version cuantizada a NVFP4 del modelo multimodal inclusionAI/Ling-3.2-flash, preparada por Xylolabs. Se trata de un modelo MoE multimodal (texto e imagen) con arquitectura `bailing_moe_v3_vl`, publicado en formato `compressed-tensors` con cuantizacion FP4 E2M1 en grupos de 16 y cuantizada mediante OBS/GPTQ a partir del checkpoint FP8 original.

El modelo resuelve el problema de desplegar un modelo MoE multimodal de gran tamano en GPUs NVIDIA con soporte nativo para FP4 (H100, H200 y arquitecturas posteriores), reduciendo el peso del repositorio a 346,5 GB frente a las alternativas en BF16/FP8. Mantiene en BF16 el codificador de vision, el proyector, las capas densas 0 a 3, la atencion, los expertos compartidos, los routers, las normas, los embeddings y el `lm_head`, cuantizando unicamente las proyecciones de expertos MoE enrutados (capas 4 a 71 y capa MTP 72) para W4A16 y W4A4.

Es relevante ahora porque la cuantizacion NVFP4 con GPTQ reduce de forma medible la degradacion frente a RTN en el mismo tamano (KL medio de 0,034972 frente a 0,042511 en W4A16), y porque el modelo base pertenece a la familia Ling 3.2 flash, orientada a tareas conversacionales multimodales con licencia MIT. El contexto maximo no se documenta en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal `bailing_moe_v3_vl` (MoE enrutado con codificador de vision) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, `nvfp4-pack-quantized`), group-16 FP4 E2M1, esquemas W4A16 y W4A4; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors`, `transformers`); existe variante GGUF publicada por separado |

## Arquitectura y entrenamiento

Ling-3.2-flash es un modelo base de inclusionAI con arquitectura MoE multimodal identificada como `bailing_moe_v3_vl`. El modelo original se distribuye en FP8; esta version cuantizada conserva en BF16 333 tensores del codificador de vision y del proyector, las capas densas 0 a 3, los modulos de atencion, los expertos compartidos, los routers, las normas, los embeddings y el `lm_head`. Las proyecciones de expertos MoE enrutados de las capas 4 a 71 y de la capa MTP 72 se cuantizan a NVFP4 mediante OBS/GPTQ, con soporte para W4A16 y W4A4.

El proceso de cuantizacion se realizo sobre la revision `e3042e5f03c6` del modelo base y se evaluo en NVIDIA H200 con PyTorch y `transformers`, cargando los fragmentos de expertos desde la RAM del host y con W4A4 emulado por software en SM90, comparando contra el checkpoint FP8 upstream de-cuantizado a BF16 sobre WikiText-2, datos de chat y texto retenido. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con codificador de vision y proyector en BF16.
- Razonamiento y generacion de codigo (capacidades propias del modelo base; no se documentan evaluaciones especificas).
- Soporte de ejecucion en vLLM con backend `--moe-backend marlin` en H100 y H200.
- Cuantizacion NVFP4 optimizada para el kernel de vLLM, con ajuste especifico del limite de activacion de expertos en las ultimas capas.
- Disponibilidad de variante GGUF para despliegue con llama.cpp.
- Capacidades de tool calling, agentes o modo thinking: no documentadas en la informacion disponible.

## Casos de uso

- Asistentes conversacionales multimodales en produccion: el modelo acepta imagen y texto y genera respuestas conversacionales; su cuantizacion NVFP4 permite servirlo en GPUs H100/H200 con vLLM y el backend marlin.
- Atencion al cliente con soporte de imagenes: permite que el usuario adjunte capturas o fotografias y el modelo mantenga la conversacion en varios turnos, con el codificador de vision en BF16 para preservar calidad.
- Analisis de documentos escaneados o capturas de pantalla: extraccion de informacion de imagenes combinada con generacion de texto estructurado.
- Inferencia multimodal de bajo coste relativo: el esquema W4A16 reduce el ancho de banda de memoria de los expertos MoE, adecuado para cargas de trabajo con muchos usuarios concurrentes en H100/H200.
- Evaluacion comparativa de cuantizacion en pipelines de investigacion: los ficheros de benchmark (KL y tasa de acierto top-1) permiten comparar NVFP4 GPTQ frente a RTN en las mismas condiciones y tamano de fichero.
- Despliegue alternativo en entornos sin GPUs de datacenter: la variante GGUF del mismo autor permite ejecutar el modelo con llama.cpp en hardware con menos requisitos de FP4 nativo.
- Investigacion sobre MoE multimodal cuantizado: el reparto explicito entre tensores cuantizados y tensores en BF16 facilita experimentos de ablacion por capas o modulos.

## Benchmarks y rendimiento

Resultados publicados por el autor de la ficha, medidos en NVIDIA H200 (PyTorch, `transformers`, fragmentos de expertos en streaming desde RAM del host, W4A4 emulado por software en SM90) frente al checkpoint FP8 upstream de-cuantizado a BF16:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 346,44 GB | 0,050570 | 94,22 % | 0,022749 | 94,79 % | 0,031596 | 93,62 % | 0,034972 | 40/40 (33/33 + 7/7) |
| Xylolabs NVFP4 (W4A4) | 346,44 GB | 0,098348 | 91,97 % | 0,038394 | 93,67 % | 0,058078 | 91,32 % | 0,064940 | 40/40 (33/33 + 7/7) |
| RTN NVFP4 (W4A16), mismo tamano | 346,44 GB | 0,058840 | 93,81 % | 0,030728 | 93,99 % | 0,037964 | 93,26 % | 0,042511 | no disponible |
| RTN NVFP4 (W4A4), mismo tamano | 346,44 GB | 0,107260 | 91,63 % | 0,045659 | 92,23 % | 0,060534 | 91,14 % | 0,071151 | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no debe inferirse a partir del recuento de parametros del repositorio. El checkpoint publicado ocupa 346,5 GB en disco, y el autor indica que la evaluacion se realizo cargando fragmentos de expertos en streaming desde la RAM del host.
- GPUs recomendadas por el autor: NVIDIA H100 y NVIDIA H200, con vLLM arrancado con `--moe-backend marlin`.
- En las ultimas capas del modelo, el kernel por defecto de vLLM limita las activaciones de los expertos a 7, mientras que el limite propio del modelo es 10; usar el backend marlin evita esa restriccion.
- Ejecucion en GPU de consumo: no disponible; el tamano del checkpoint (346,5 GB) lo hace inviable en GPUs individuales de consumo sin tecnicas de offload.
- Opciones de despliegue: vLLM (documentado por el autor), carga con `transformers`/`compressed-tensors`, y variante GGUF del mismo autor para llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-flash-NVFP4 | no disponible | no disponible | NVFP4 (`compressed-tensors`) + BF16 parcial | MIT | Cuantizacion GPTQ/OBS de Ling-3.2-flash, 346,44 GB |
| inclusionAI/Ling-3.2-flash (base) | no disponible | no disponible | FP8 | no disponible en la informacion proporcionada | Modelo base no cuantizado |
| Xylolabs/Ling-3.2-flash-GGUF | no disponible | no disponible | GGUF | MIT (heredada del proyecto) | Misma fuente, orientada a llama.cpp |
| Alternativas de terceros de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se documentan en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el modelo es un modelo generativo de texto conversacional, por lo que cabe esperar el riesgo habitual.
- Limitaciones de idioma: los idiomas soportados figuran como no disponibles.
- Limitacion de contexto: no se especifica la longitud de contexto maxima.
- Licencia MIT, con uso comercial permitido segun la licencia; el autor remite a los ficheros LICENSE y NOTICE del repositorio.
- La cuantizacion degrada la salida frente al checkpoint FP8 de-cuantizado: KL medio de 0,034972 en W4A16 y de 0,064940 en W4A4, con top-1 medio de 94,22 % y 91,97 % respectivamente.
- W4A4 presenta mayor degradacion que W4A16 en todas las metricas publicadas.
- El recuento de parametros del repositorio no esta verificado; el tamano real de pesos y los requisitos de VRAM no deben derivarse de el.
- Requiere configuracion especifica de backend en vLLM (`--moe-backend marlin` en H100/H200) para respetar el limite de activacion de 10 de los expertos en las ultimas capas.
- No se documenta soporte de tool calling, agentes, audio ni modo de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Revision upstream cuantizada: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- Variante GGUF: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/ling-3.2-flash-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de detalle en el repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `NOTICE`
