# Xylolabs/Nanbeige4.3-33B-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tensix-BFP4 es una cuantizacion del modelo de lenguaje Nanbeige4.3-33B, desarrollado por Nanbeige, publicada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer denso de 33.118.977.024 parametros (33,1 mil millones) entrenado para generacion de texto y conversacion en ingles y chino. Esta version concreta aplica cuantizacion de bloque de coma flotante (block floating point) en formato bfloat4_b a las capas de atencion y MLP, manteniendo el resto de pesos en bf16.

La relevancia de esta ficha no reside en el modelo base, sino en el pipeline de cuantizacion para hardware no-GPU: el repositorio incluye utilidades para empaquetar matrices en el formato nativo de Tenstorrent (ttnn.bfloat4_b) y verificar la ida y vuelta de los valores. El resultado es un paquete de 22,07 GB (frente a los 66,3 GB del repo completo) con una divergencia media de KL de 0,0702 respecto al modelo en BF16, medida sobre 16.220 posiciones de texto en ingles y coreano.

El modelo esta publicado bajo licencia Apache 2.0 y requiere Transformers 5.22.2 o superior para el arranque rapido. Su interes practico esta en desplegar un LLM de 33B en hardware Tensix con un consumo de memoria reducido a un tercio del original, a costa de una perdida de calidad medible pero acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia llama segun tags) |
| Parametros totales | 33.118.977.024 (33,1 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado Tensix en `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer denso de 33,1 mil millones de parametros, etiquetado en el repositorio dentro de la familia llama. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta la longitud de contexto nativa del modelo base.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion: se aplica formato block floating point de 4 bits (bfloat4_b) a las matrices de atencion y MLP, dejando el resto de tensores en bf16. El repositorio incluye un fichero `quant4.json` que describe el formato por capa y submodulo, un `model.safetensors.index.json` con el mapa de pesos, y dos scripts (`pack_tensix.py` y `verify_grid.py`) para empaquetar las matrices en el layout TILE de ttnn y verificar la reconstruccion exacta. La perdida de calidad se cuantifica con una divergencia media de KL de 0,0702 frente a BF16 sobre 16.220 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a instrucciones mediante plantilla de chat (`apply_chat_template`).
- Inferencia sobre NPUs Tenstorrent Tensix mediante ttnn, con empaquetado nativo en bfloat4_b.
- Ejecucion alternativa en GPU/CPU mediante Transformers cargando los pesos en bfloat16.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue en hardware Tenstorrent: el paquete `bfp4/` esta pensado para cargarse directamente en NPUs Tensix mediante ttnn, reduciendo la huella de memoria a 22,07 GB frente a los 66,3 GB del repo completo. Adecuado para entornos con aceleradores Tenstorrent y sin GPUs dedicadas.
- Servicio de chat bilingue ingles-chino: el modelo soporta conversacion multi-turno mediante plantilla de chat, util para asistentes en organizaciones con usuarios en ambos idiomas.
- Prototipado en Transformers: los pesos pueden cargarse con `AutoModelForCausalLM` en bfloat16 y `device_map="auto"`, lo que permite validar el comportamiento del modelo cuantizado antes de portarlo a Tensix.
- Verificacion de pipelines de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten auditar la fidelidad del empaquetado BFP4 frente a los pesos originales, util para equipos que evaluan la viabilidad de cuantizacion 4 bits en produccion.
- Investigacion sobre cuantizacion block floating point: la metrica de KL publicada (0,0702) sirve como referencia para comparar esquemas de cuantizacion alternativos sobre el mismo modelo base.
- Generacion de texto en entornos con restricciones de memoria: al reducir el peso a un tercio, permite ejecutar un modelo de 33B en nodos con menos VRAM o DRAM que los necesarios para la version BF16.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 22,070 GB |
| Tamano del repo completo | 66,3 GB |
| Divergencia media KL a BF16 | 0,0702 |
| Corpus de evaluacion KL | 16.220 posiciones (WikiText-2 test, Wikipedia coreana) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria para inferencia en BFP4: aproximadamente 22,07 GB de pesos empaquetados, mas overhead de activaciones y cache KV.
- Memoria para inferencia en BF16: el repo completo ocupa 66,3 GB, por lo que requiere al menos 80 GB de VRAM para cargar en una sola GPU.
- GPU recomendadas para la ruta Transformers: A100 80 GB o H100 para BF16; en BFP4 empaquetado no se ejecuta de forma nativa en GPU, solo en Tensix.
- Consumer GPU: la version BF16 no cabe en GPUs de 24 GB (RTX 4090) sin cuantizacion adicional; la ruta BFP4 esta limitada a NPUs Tenstorrent.
- Opciones de despliegue: ttnn sobre Tenstorrent Tensix (ruta principal), Transformers 5.22.2 o superior para la ruta bf16. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-33B-Tensix-BFP4 | 33,1 B | no disponible | Apache 2.0 | Hugging Face, formato Tensix |
| Nanbeige4.3-33B (base) | 33,1 B | no disponible | Apache 2.0 | Hugging Face, safetensors BF16 |
| Alternativas de 33B en formato GGUF/AWQ | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0702 respecto a BF16; no es una copia exacta del modelo base y puede degradar tareas sensibles a precision.
- El formato esta disenado para NPUs Tenstorrent Tensix; fuera de ese hardware debe usarse la ruta bf16, que anula la ventaja de memoria.
- Solo se declaran idiomas en y zh; el rendimiento en castellano no esta documentado.
- No se documentan capacidades de tool calling, agentes ni contexto largo, lo que limita su uso en pipelines agenticos.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se publican evaluaciones de factualidad.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE por los cambios respecto al modelo base.
- El repositorio tiene 203 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tensix-BFP4/blob/main/BENCHMARKS.md
