# voidash/cotty

## Resumen

Cotty v1 es un adaptador LoRA de estilo de escritura en inglés publicado por el usuario voidash bajo licencia Apache-2.0, entrenado sobre el modelo base Mistral-Nemo-Base-2407 (Mistral AI). No es un modelo completo, sino un adaptador de rango 48 y alpha 96 (342 MB en FP16) que modifica la voz generativa del modelo base para producir ensayos analíticos, explicaciones científicas, textos de historia y no ficción general. Resuelve el problema de redactar con una voz consistente y menos estereotipada a partir de un borrador o fuente delimitada por etiquetas de texto.

Su relevancia reciente se debe a la distribución en dos formatos listos para producción: safetensors PEFT y GGUF v3 LoRA, ambos con la permutación inversa de RoPE aplicada en `q_proj` y `k_proj` para garantizar paridad numérica entre transformers, vLLM, MLX y llama.cpp. El modelo base aporta una ventana de contexto de 128 000 tokens y una arquitectura transformer de 12 000 millones de parámetros, lo que permite transformar documentos extensos sin fragmentarlos.

Por su naturaleza de adaptador (r=48, alpha=96) y su especialización en un único registro estilístico, su peso en disco es mínimo, lo que lo hace atractivo para despliegues con múltiples voces sobre un mismo modelo base y para ejecución local en Apple Silicon mediante MLX o en GPU de consumo con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Mistral-Nemo-Base-2407) |
| Parametros totales | No disponible (el recuento del repo no verifica el tamano de pesos; el adaptador LoRA ocupa 342 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Mistral-Nemo-Base-2407) |
| Tipos de cuantizacion | No disponible para el adaptador (FP16); el base se distribuye en versiones GGUF estándar (p. ej. Q4_K_M) y MLX 4-bit |
| Idiomas soportados | Ingles (.en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) y GGUF v3 LoRA (r=48, alpha=96, FP16) |
| Tamano del repositorio | 0.7 GB |
| Libreria de carga | peft (tambien vLLM, llama.cpp, MLX) |
| Rango / alpha | r=48 / alpha=96 |

## Arquitectura y entrenamiento

Cotty v1 adopta la arquitectura de Mistral-Nemo-Base-2407 (transformer con RoPE y GQA, 12 000 millones de parámetros, contexto nativo de 128 000 tokens) y la modifica mediante un adaptador LoRA de rango 48 y alpha 96 en una combinación de capas no especificada en la ficha. El adaptador se entrenó con delimitadores exactos de fuente y artículo (etiquetas encerrando fuente y artículo tal y como describe la model card) y token de parada de fin de artículo, de modo que la tarea de inferencia es transformar un borrador bruto o fuente verificada en un texto elaborado con la voz objetivo.

No se publican el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF/DPO; la información disponible se limita a la receta alojada en el repositorio de GitHub. La contribución técnica destacable es la paridad de RoPE: el archivo `adapter_model.safetensors` incluye la permutación inversa exacta usada por GGUF aplicada a `q_proj` y `k_proj`, de forma que los pesos producen salidas equivalentes en transformers/PEFT, vLLM, MLX y llama.cpp sin reordenar manualmente matrices.

## Capacidades

- Generacion de texto en ingles con una voz unica orientada a ensayos analiticos, explicaciones cientificas, historia y no ficcion general.
- Reescritura con estilo a partir de una fuente delimitada (etiquetas source/article), con token de parada dedicado para controlar la extension.
- Funcionamiento como adaptador sobre el modelo base: hereda la capacidad general de generacion del transformer de 12 000 millones de parametros y el contexto de 128 000 tokens.
- Compatibilidad con varios motores de inferencia (transformers + peft, vLLM, llama.cpp, MLX) con paridad numerica documentada.
- Uso en configuraciones multi-LoRA en Apple Silicon mediante el servidor `cotty_serve`, con cache KV compartida por prefijo y muestreo DRY disperso.
- No se documentan capacidades de tool calling, razonamiento con modo de pensamiento, vision ni audio en la informacion disponible.

## Casos de uso

- Redaccion de ensayos analiticos: dado un borrador factual delimitado, el adaptador produce texto con una voz consistente y se corta en la etiqueta de fin de articulo; adecuado para boletines o blogs con publicacion periodica.
- Explicaciones cientificas divulgativas: transformar notas tecnicas o resumenes de papers en textos accesibles en ingles manteniendo la fuente como referencia explicita.
- Cronicas e historia de divulgacion: reescribir cronologias o apuntes historicos en un registro uniforme sin cambiar el contenido de los hechos; el contexto de 128 000 tokens permite procesar capitulos completos.
- Multiples voces sobre un mismo modelo base: desplegar varios adaptadores LoRA con vLLM o MLX (8-bit mergeado en GPU con memoria compartida) para servir varias "plumas" con un solo modelo en memoria.
- Ejecucion local en portatiles Apple Silicon: en Macs de 16-24 GB con el runtime MLX de bajo consumo y el base en 4-bit, o en Macs de 32 GB o mas con el mergeado en GPU y cache de prefijo compartida.
- Servicio HTTP de generacion con llama.cpp: cargar un GGUF Q4_K_M del base y el LoRA v3 via `--lora` en un `llama-server` para integrarlo tras una API interna de redaccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha no incluye MMLU, HumanEval, GSM8K ni evaluaciones de calidad de escritura; tampoco se reportan latencias ni throughput medidos.

## Requisitos de hardware

- VRAM para inferencia: el adaptador es de 342 MB en FP16, pero el peso real esta en el modelo base Mistral-Nemo (12 000 millones de parametros). En bfloat16 el base ocupa aproximadamente 24 GB de pesos; en cuantizacion Q4_K_M o MLX 4-bit, alrededor de 6-7 GB de pesos mas cache KV.
- GPU recomendadas: A100 40/80 GB o H100 para precision completa en produccion; RTX 4090 (24 GB) con cuantizacion 4/8-bit para el base; no cabe en bruto en tarjetas de 8-12 GB sin cuantizacion agresiva.
- Compatible con GPU de consumo: si, en RTX 3090/4090 o GPUs de 16-24 GB usando llamacpp o vLLM con cuantizacion; en Apple Silicon con 16-24 GB mediante el servidor MLX de bajo consumo y 32+ GB para el servidor con mergeado en GPU.
- Opciones de despliegue: `transformers` con `peft`, vLLM, llama.cpp (`llama-server --lora`), MLX (`cotty_serve.mlx_gen_server` y `mlx_gen_server_lowmem`).
- Latencia y throughput: no disponibles; el repositorio menciona cache KV compartida y muestreo DRY, pero no cifras medidas.

## Comparativa con modelos similares

No se dispone de datos publicados que permitan comparar Cotty v1 con otros adaptadores de estilo LoRA con rigor. A efectos orientativos:

| Modelo | Base | Tamano/adapter | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cotty v1 | Mistral-Nemo-Base-2407 | LoRA r=48, 342 MB | 128 000 tokens | Apache-2.0 | Hugging Face y GitHub |
| Adaptador LoRA de estilo sobre Mistral-Nemo | Mistral-Nemo-Base-2407 | Variable | 128 000 tokens | Segun autor | Busqueda en HF; no se citan candidatos concretos |
| Modelos de reescritura/humanizer completos | Distintos | 7B-70B | No disponible | Variadas | Existen en HF, sin comparativa oficial |

La informacion disponible no permite una comparacion cuantitativa con alternativas, por lo que no se ofrecen resultados de rendimiento comparados.

## Limitaciones y advertencias

- Adaptador de una sola voz: el estilo fijo intercambia precision factual por calidad de fraseo en pasajes densos (cuantitativos, legales o tecnicos); el autor advierte de ello en la model card.
- Riesgo de alucinacion: el propio autor indica que deben verificarse cifras, entidades y afirmaciones antes de publicar textos en contextos de alto impacto.
- Idiomas: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Dominio: rinde mejor en ensayos, explicaciones y no ficcion general; no esta orientado a ficcion corta, codigo conciso ni generacion conversacional con tool calling.
- Licencia: Apache-2.0, permite uso comercial, pero debe respetarse la licencia del modelo base Mistral-Nemo y cualquier condicion asociada a su distribucion; el adaptador por si solo no funciona sin cargar el base.
- Formato de prompt: debe respetarse el formato de etiquetas source/article y el token de parada; usarlo fuera de ese patron puede degradar la calidad.
- Paridad RoPE: la documentacion advierte de que el safetensors aplica la permutacion inversa para igualar a GGUF; usar copias manipuladas del adaptador sin esa permutacion rompera la correspondencia numerica.
- Que el base no sea instruct complica el seguimiento de instrucciones fuera del formato de reescritura.

## Enlaces

- Hugging Face: https://huggingface.co/voidash/cotty
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Repositorio GitHub (codigo, receta y servidor MLX): https://github.com/voidash/cotty
- Base en formato MLX 4-bit mencionado en la model card: https://huggingface.co/mlx-community/Mistral-Nemo-Base-2407-4bit
