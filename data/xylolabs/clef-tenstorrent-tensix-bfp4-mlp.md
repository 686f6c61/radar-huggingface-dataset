# Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Clef-Tenstorrent-Tensix-BFP4-MLP es una version cuantizada del modelo Cloudflare/clef, publicada por Xylolabs, especificamente adaptada para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un decision model orientado a clasificacion de texto: recibe un estado estructurado (por ejemplo, un JSON con datos de una factura) y un conjunto de preguntas tipadas, y devuelve distribuciones de probabilidad sobre las opciones permitidas de cada pregunta. No es un modelo generativo de texto libre, sino un clasificador con esquema conjunto.

La relevancia de esta publicacion es doble. Por un lado, demuestra un pipeline de cuantizacion en formato block-floating-point (BFP) sobre hardware no-GPU: las proyecciones del MLP se almacenan en bfloat4_b (4 bits por bloque) mientras que la atencion y el bloque DeltaNet se mantienen en bfloat8_b, y el resto en bf16. Por otro, ofrece una implementacion funcional en TT-NN con scripts de empaquetado y verificacion, algo poco habitual en el ecosistema de modelos cuantizados para aceleradores de Tenstorrent.

El modelo cuenta con 27.356.728.560 parametros totales (segun los safetensors) y un repositorio de 55 GB, aunque el conjunto empaquetado en BFP4 ocupa 23,59 GB. La model card reporta una divergencia media KL de 0,0093908380 frente a BF16 sobre 44 registros de hasta 16.384 tokens. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y bloque DeltaNet, cuantizado para Tensix; decision model con esquema conjunto (no disponible el detalle completo de capas) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens en los registros de evaluacion reportados; no se especifica el maximo arquitectonico |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLP, BFP8 (bfloat8_b) en atencion y DeltaNet, bf16 en el resto |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e indice de pesos); empaquetado adicional para TT-NN |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un decision model que combina capas de atencion con un bloque DeltaNet, segun se desprende de la descripcion de la cuantizacion (se mencionan explicitamente "attention and DeltaNet bfloat8_b"). La tarea no es generacion libre sino clasificacion condicionada por un esquema: el modelo recibe un estado y una lista de preguntas con opciones tipadas (choice, noul, etc.) y produce logits por pregunta sobre las opciones validas. La cuantizacion de Xylolabs aplica BFP4 solo a las proyecciones del MLP (down_proj y similares) y reserva BFP8 para las partes mas sensibles (atencion y DeltaNet), manteniendo bf16 en el resto de tensores.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card de esta version cuantizada no detalla el proceso de calibracion mas alla de indicar que se uso el pipeline tensix-bfp-gptq v0.1.0 y que la evaluacion de calidad se hizo comparando distribuciones sobre opciones permitidas en 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens. La innovacion tecnica destacable es el uso de block-floating-point de 4 y 8 bits con layout [in, out] de TT-NN y scripts de verificacion round-trip contra torch.

## Capacidades

- Clasificacion de texto condicionada por esquema: devuelve probabilidades sobre opciones predefinidas para cada pregunta.
- Preguntas de tipo eleccion multiple (choice) y de tipo booleano/no-ultimo (noul).
- Procesamiento de estados estructurados (JSON) como entrada, con campos anidados.
- Manejo de contexto largo: los registros evaluados llegan hasta 16.384 tokens.
- Soporte bilingue limitado a ingles y coreano.
- Ejecucion en NPU Tensix mediante TT-NN, con conversion de pesos a bfloat4_b y bfloat8_b.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico.
- No se documenta capacidad generativa de texto libre, vision ni audio.

## Casos de uso

- Clasificacion de documentos financieros: dado un JSON con datos de factura (proveedor, importe, divisa, estado), el modelo responde preguntas como "cual es el estado de la factura" o "el importe supera los 1000 USD", tal como muestra el ejemplo de la model card. Es adecuado porque la salida es una distribucion sobre opciones controladas, facil de auditar.
- Enrutamiento de tickets de soporte: clasificar incidencias en categorias predefinidas a partir de un estado estructurado, aprovechando que el modelo no genera texto libre y por tanto no alucina contenido fuera del esquema.
- Validacion de formularios y extraccion controlada: comprobar condiciones sobre registros largos (hasta 16.384 tokens) sin necesidad de un LLM generativo, reduciendo coste y latencia.
- Moderacion o triaje por reglas: preguntas booleanas sobre contenido estructurado para decidir si un caso requiere revision humana.
- Despliegue en hardware Tenstorrent: escenarios donde se quiere ejecutar inferencia en NPU Wormhole o Blackhole en lugar de GPU, con pesos ya empaquetados en BFP4/BFP8 y scripts de verificacion incluidos.
- Investigacion en cuantizacion BFP: servir como referencia reproducible para medir el impacto de bfloat4_b en MLP frente a bfloat8_b en atencion, con KL media reportada frente a BF16.
- Procesamiento de datos en coreano e ingles: clasificacion bilingue en pipelines documentales donde ambos idiomas esten presentes.

## Benchmarks y rendimiento

La model card solo reporta la divergencia KL media frente a BF16, no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 (44 registros, 55 preguntas, 40 etiquetadas, 152-16.384 tokens) | 0,0093908380 |
| Tamano empaquetado BFP4 | 23,59 GB |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto empaquetado BFP4 ocupa 23,59 GB, por lo que se necesita al menos esa cantidad de memoria; el repo completo en safetensors son 55 GB.
- GPU recomendadas: la model card indica usar Transformers 5.23.0 y PyTorch con CUDA; por el tamano, se requiere una GPU con 24 GB o mas (RTX 4090, A100 40/80 GB, H100).
- Consumer GPU: cabe en RTX 4090 (24 GB) de forma ajustada con el conjunto BFP4; no cabe en GPUs de 16 GB o menos sin recortes adicionales.
- NPU Tenstorrent: soportado en Wormhole y Blackhole mediante TT-NN, con conversion a ttnn.bfloat4_b y ttnn.bfloat8_b y layout TILE_LAYOUT en DRAM.
- Opciones de despliegue: Transformers con CUDA; TT-NN para Tensix; scripts pack_tensix.py y verify_grid.py incluidos; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-Tenstorrent-Tensix-BFP4-MLP (este) | 27,36 B | hasta 16.384 tokens evaluados | safetensors BFP4/BFP8/bf16 | Apache 2.0 | Hugging Face, 145 descargas |
| Cloudflare/clef (base) | no disponible en la informacion | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas de clef | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de clasificacion, no generativo: no debe usarse para generar texto libre ni para tareas fuera del esquema de preguntas y opciones.
- Idiomas limitados a ingles y coreano; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion BFP4 en MLP introduce una divergencia medible (KL media 0,0094 frente a BF16); en dominios sensibles conviene validar contra el modelo base.
- No hay informacion publica sobre sesgos del modelo base ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion acotado por el formato de opciones, pero las probabilidades pueden estar mal calibradas en entradas fuera de distribucion.
- El soporte esta orientado a hardware Tenstorrent y CUDA; no se documentan backends alternativos (CPU, vLLM, llama.cpp).
- Requiere codigo personalizado (custom-code) y Transformers 5.23.0, lo que puede complicar la integracion en pipelines existentes.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el NOTICE con los cambios respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
