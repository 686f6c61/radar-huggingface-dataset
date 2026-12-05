# Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tensix-BFP4 es una cuantizacion del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs, orientada especificamente a la ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole) mediante los stacks tt-metal, ttnn y tt-forge. No se trata de un modelo nuevo ni de un fine-tune: es una conversion de pesos a formatos de bloque en coma flotante (block floating point, BFP) que aprovechan el hardware de Tenstorrent, con dos variantes empaquetadas en carpetas separadas, bfp4 y bfp8.

El modelo subyacente es un transformer de aproximadamente 9.653 millones de parametros (9,65 B) con licencia Apache 2.0, que combina atencion, capas MLP y modulos DeltaNet, y que segun el pipeline declarado en Hugging Face se etiqueta como image-text-to-text, lo que sugiere capacidades multimodales en el modelo base. La ficha se centra en la version cuantizada, que reduce el peso empaquetado de 17,91 GB en BF16 a 7,965 GB en bfp4 y 11,422 GB en bfp8.

La relevancia de esta publicacion es doble: por un lado, demuestra una ruta practica para llevar modelos de ~10 B a NPUs de Tenstorrent con perdida de calidad controlada (KL media de 0,02453 en bfp4 frente a 0,02644 de la referencia Q4_K_M de llama.cpp); por otro, unifica en un solo repositorio los formatos BFP4 y BFP8, que antes vivian en repos separados. Es una pieza pensada para desarrolladores que despliegan inferencia en hardware no-GPU y necesitan pesos ya empaquetados para el layout TILE de ttnn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion, capas MLP y modulos DeltaNet (modelo base Qwen3.5-9B-Base) |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); referencia BF16 y Q4_K_M |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion block floating point; carpetas bfp4/ y bfp8/; scripts pack_tensix.py y verify_grid.py |
| Tamano empaquetado | bfp4: 7,965 GB; bfp8: 11,422 GB; BF16: 17,91 GB; Q4_K_M: 5,780 GB |
| KL media a BF16 | bfp4: 0,02453; bfp8: 0,00064; Q4_K_M: 0,02644 |
| Hardware objetivo | NPUs Tenstorrent Tensix (Wormhole, Blackhole) |
| Libreria | transformers (carga en bfloat16 con device_map auto) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un transformer de unos 9,65 B de parametros que, segun los nombres de pesos referenciados en la model card (por ejemplo, model.language_model.layers.0.mlp.down_proj.weight), incluye una torre de lenguaje con capas MLP y modulos DeltaNet ademas de la atencion. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la conversion. Se aplica cuantizacion de bloque en coma flotante: en bfp4, atencion, MLP y DeltaNet se guardan en bfloat4_b excepto los parametros a/b de DeltaNet, que se mantienen en bfloat8_b, y el resto en bf16/float32; en bfp8, atencion, DeltaNet y MLP van en bfloat8_b y el resto en bf16/float32. La calidad se mide como divergencia KL frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M. Los pesos se empaquetan para el layout TILE de ttnn y se verifican con los scripts incluidos, que permiten round-trip de los valores empaquetados contra el tensor original.

## Capacidades

- Generacion de texto y continuacion de texto: es un modelo base (pretrained), no instruction-tuned; su uso natural es la continuacion, no el dialogo.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5-9B-Base.
- Capacidades multimodales segun el pipeline declarado image-text-to-text, aunque la model card no detalla el uso de vision en esta version cuantizada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta ajustado por instrucciones.
- Capacidades multilingues: no se declaran idiomas; la evaluacion KL cubre ingles y coreano.
- Capacidad especial: ejecucion nativa en NPUs Tenstorrent mediante ttnn con dtypes bfloat4_b y bfloat8_b y layout TILE.

## Casos de uso

- Despliegue en NPUs Tenstorrent: empaquetar los pesos bfp4 en ttnn y ejecutar inferencia en Wormhole o Blackhole, aprovechando el formato de bloque nativo del hardware para reducir el uso de DRAM.
- Prototipado de inferencia de bajo coste en memoria: con 7,965 GB en bfp4, el modelo cabe en tarjetas con 8 GB o mas y permite experimentar con un modelo de ~10 B sin recurrir a BF16.
- Continuacion de texto y generacion de documentacion tecnica: al ser un modelo base, encaja en tareas de autocompletado y generacion de texto a partir de un prompt, sin esperar formato conversacional.
- Investigacion sobre cuantizacion BFP: el repositorio incluye metricas de KL y scripts de verificacion que sirven para comparar bfp4, bfp8, BF16 y Q4_K_M en un mismo conjunto de evaluacion.
- Evaluacion de calidad de cuantizacion en produccion: usar la KL media frente a BF16 como criterio de aceptacion antes de desplegar una variante en un pipeline de inferencia.
- Integracion en pipelines de transformers: cargar la carpeta bfp4 con AutoModelForCausalLM en bfloat16 y device_map auto para pruebas funcionales antes de pasar al empaquetado en ttnn.
- Benchmarking de hardware: comparar throughput y latencia entre NPU Tensix y GPU usando los mismos pesos cuantizados como referencia comun.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). La unica metrica publicada es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 7,965 | 0,02453 |
| bfp8 | 11,422 | 0,00064 |
| BF16 (base) | 17,91 | 0 |
| Q4_K_M (llama.cpp) | 5,780 | 0,02644 |

La KL se calcula sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano, con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfp4, unos 8 GB de pesos empaquetados; en bfp8, unos 11,4 GB; en BF16, unos 17,9 GB. Hay que anadir memoria para activaciones y cache KV, no cuantificada en la informacion disponible.
- GPU recomendadas: no se especifican; el objetivo declarado son NPUs Tenstorrent Tensix (Wormhole, Blackhole). Para pruebas en GPU, una RTX 4090 (24 GB) o A100/H100 cubren BF16 con holgura.
- Cabe en GPU consumer: si, en bfp4 con 8 GB o mas; en bfp8 con 12 GB o mas; en BF16 con 24 GB o mas.
- Opciones de despliegue: transformers con device_map auto; ttnn/tt-metal para empaquetado y ejecucion en Tensix; scripts pack_tensix.py y verify_grid.py del propio repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-Tensix-BFP4 (esta ficha) | 9,65 B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 174 descargas |
| Qwen/Qwen3.5-9B-Base | 9,65 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Base en Q4_K_M (llama.cpp) | 9,65 B | no disponible | GGUF Q4_K_M, 5,780 GB | Apache 2.0 | conversion de referencia |
| Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP8 (repos original) | 9,65 B | no disponible | BFP8 para Tensix | Apache 2.0 | fusionado en este repositorio desde 2026-11-27 |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento frente a otros modelos de tamano similar.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado por instrucciones, por lo que no debe usarse como asistente conversacional sin un fine-tune posterior.
- La model card no documenta sesgos; al heredar el modelo base, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluacion de factualidad publicada.
- Idiomas soportados no declarados; la evaluacion KL solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- La cuantizacion BFP4 introduce una perdida de calidad medible (KL media 0,02453 frente a BF16), aceptable segun el criterio del autor pero no despreciable en tareas sensibles.
- El formato esta pensado para NPUs Tenstorrent; en GPU requiere cargar en bfloat16, lo que anula la mayor parte del ahorro de memoria.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE por los cambios introducidos por Xylolabs.
- El repositorio pesa 33,2 GB porque incluye ambas carpetas; descargar solo la variante necesaria con el flag --include.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
