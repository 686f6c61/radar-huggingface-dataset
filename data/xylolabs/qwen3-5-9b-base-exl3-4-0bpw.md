# Xylolabs/Qwen3.5-9B-Base-EXL3-4.0bpw

## Resumen

Qwen3.5-9B-Base-EXL3-4.0bpw es una version cuantizada en formato EXL3 (ExLlamaV3) del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs. La cuantizacion emplea una tasa media de 4.0 bits por peso (bpw), con capas de vision habilitadas a 6 bpw cuando el modelo base las incluye. El resultado es un checkpoint de 6,96 GB en un unico `model.safetensors`, frente al rango de los ~18 GB que ocuparia el mismo modelo en BF16.

El modelo resuelve el problema de servir un LLM de la familia Qwen3.5 de 9B (segun nomenclatura del autor) en GPUs con memoria limitada sin perder apenas fidelidad respecto a BF16: el autor reporta una divergencia KL media de 0,0124 y un acuerdo top-1 medio del 94,75% sobre ventanas de WikiText-2 y chat. Es relevante ahora porque permite ejecutar un modelo de 9B con licencia Apache-2.0 en GPUs consumer de 12-16 GB mediante ExLlamaV3 y TabbyAPI, con cuantizacion de 4 bits nativa y aceleracion especifica en GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen/Qwen3.5-9B-Base (detalle no disponible en la informacion proporcionada) |
| Parametros totales | Nominal de 9B segun el nombre del modelo; el Hub reporta 3.480.931.712 parametros en el checkpoint cuantizado |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4.0 bpw de media; 6 bpw en capas de vision elegibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.5-9B-Base (revision `68c46c4b34`), generada con ExLlamaV3 y almacenada en el formato EXL3 de 4.0 bpw. La cuantizacion EXL3 combina cuantizacion de pesos con correccion de errores (estilo GPTQ), y en este caso se aplica de forma heterogenea: las capas de vision del modelo base se mantienen a 6 bpw para preservar su precision, mientras que el resto del modelo se cuantiza a ~4 bpw. El resultado ocupa 6,962 GB en disco.

No se dispone de informacion sobre datos de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de atencion del modelo base en la informacion proporcionada; esos detalles pertenecen a la model card de Qwen/Qwen3.5-9B-Base, no a este repositorio.

## Capacidades

- Generacion de texto en ingles y multilenguaje segun las capacidades del modelo base (idiomas exactos no disponibles en la informacion proporcionada).
- Razonamiento y conversacion multi-turno, segun los tags `conversational` y `text-generation`.
- Capacidades de vision: el autor indica que las "capas de vision elegibles" se cuantizan a 6 bpw, lo que implica que el modelo base soporta entrada de imagenes.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad tecnica destacable: cuantizacion EXL3 de 4 bits con decodificacion acelerada por ExLlamaV3, fidelidad de 94,75% top-1 frente a BF16.

## Casos de uso

- **Chat autohospedado en una GPU consumer**: el modelo cabe en GPUs de 12-16 GB (RTX 3090, 4070 Ti Super, 4080, 4090), lo que permite desplegar un modelo de la familia Qwen3.5 de 9B en una estacion de trabajo; se sirve con TabbyAPI y ExLlamaV3.
- **Asistente de codigo en local para desarrolladores**: con `apache-2.0` y sin requisitos de red, se puede integrar en un IDE (por ejemplo, mediante una API compatible con OpenAI expuesta por TabbyAPI) para autocompletado y generacion de codigo.
- **Aplicaciones con vision de baja latencia**: al conservar las capas de vision a 6 bpw, el modelo es adecuado para tareas de analisis de imagenes (descripcion, extraccion de texto) donde la memoria GPU es limitada.
- **Prototipado de pipelines conversacionales**: el checkpoint permite iterar rapidamente con un modelo base de calidad con una huella de 6,96 GB, util en entornos de investigacion con presupuesto GPU reducido.
- **Evaluacion comparativa de cuantizaciones**: gracias al benchmark de KL publicado, se puede usar como referencia en estudios de degradacion por cuantizacion (comparar 4,0 vs 4,5 o 6,0 bpw).
- **Servicio en el borde o entornos sin GPU de datacenter**: al reducirse a ~7 GB, puede desplegarse en estaciones con A4000, A5000, L4 o incluso Tesla T4 siempre que ExLlamaV3 soporte la GPU (validado en el README sobre H200).

## Benchmarks y rendimiento

El autor publica un unico conjunto de resultados de fidelidad frente a BF16, medido con ExLlamaV3 1.7.5 sobre NVIDIA H200 en 80 ventanas de WikiText-2, 40 de chat y 40 held-out:

| Metrica | Valor |
|---|---|
| Tamano del archivo | 6,962117 GB |
| WikiText-2 KL | 0,009458132 |
| Chat KL | 0,013891715 |
| Held-out KL | 0,013894033 |
| Mean KL | 0,012414627 |
| Mean top-1 | 94,7469% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- **VRAM de inferencia**: ~7 GB para los pesos (6,96 GB) mas KV cache; se recomienda reservar 1-2 GB adicionales para el contexto y buffers de ExLlamaV3, por lo que 8-10 GB de VRAM minima practica.
- **GPU validada**: NVIDIA H200 (utilizada por el autor para el benchmark de accuracy).
- **Cabe en GPU consumer**: si, en RTX 3090, 4070 Ti Super, 4080, 4080 Super y 4090 (todas con 16 GB o mas de VRAM); en tarjetas de 12 GB como RTX 3060 12GB/4070 puede funcionar con contextos cortos, dependiendo del KV cache.
- **GPU recomendadas**: H200/H100/A100 para produccion con alto throughput; L4, L40S, A4000, RTX 4090 para despliegues de estaciones de trabajo.
- **Opciones de despliegue**: TabbyAPI (flujo documentado en el README) y ExLlamaV3 nativo. No es compatible con llama.cpp, Ollama ni GGUF, porque el formato es EXL3/safetensors.
- **Latencia y throughput**: no disponibles en la informacion proporcionada (no se publican numeros de tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-EXL3-4.0bpw | 9B nominales (3,48B metadatos Hub) | no disponible | Apache-2.0 | safetensors (EXL3) | KL media 0,0124; top-1 94,75% vs BF16 |
| Qwen/Qwen3.5-9B-Base (BF16) | 9B nominales | no disponible | Apache-2.0 | safetensors | Modelo base sin cuantizar, ~18 GB |
| GGUF de Qwen3.5-9B-Base (Q4_K_M) | 9B nominales | no disponible | Apache-2.0 | GGUF | Compatible con llama.cpp/Ollama; no comparable en KL publicado |
| Otras cuantizaciones EXL3 del mismo modelo (bpw distintos) | 9B nominales | no disponible | Apache-2.0 | safetensors (EXL3) | El repositorio incluye `accuracy-by-size.csv`, no consultado en la informacion proporcionada |

No hay disponibles en la informacion proporcionada datos comparativos de rendimiento (benchmarks de tarea) con modelos alternativos; la unica comparativa cuantificada es la divergencia KL frente a BF16 del propio modelo base.

## Limitaciones y advertencias

- **Sesgos**: no se publican analisis de sesgos en la model card; al derivar de Qwen/Qwen3.5-9B-Base, hereda los sesgos del modelo base, que no se documentan aqui.
- **Riesgo de alucinacion**: no se ha evaluado ni cuantificado; la cuantizacion a 4 bpw introduce un 5,25% de desacuerdo top-1 frente a BF16, lo que puede trasladarse a respuestas algo distintas del modelo original.
- **Contexto y idiomas**: no disponibles; no hay informacion sobre la longitud de ventana ni sobre los idiomas cubiertos.
- **Licencia**: Apache-2.0, permisiva para uso comercial; hay que conservar los avisos de `LICENSE` y `NOTICE` (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- **Compatibilidad de herramientas**: solo funciona con ExLlamaV3 y TabbyAPI; no es utilizable con llama.cpp, Ollama, TGI ni framing GGUF.
- **Hardware**: EXL3 depende de kernels CUDA de ExLlamaV3; no hay soporte documentado para CPU ni para aceleradores no NVIDIA.
- **Validacion**: el benchmark se ha medido unicamente sobre NVIDIA H200; el comportamiento en GPUs consumer no esta verificado en la informacion proporcionada.
- **Modelo base no incluido**: los detalles de arquitectura, contexto e idiomas hay que consultarlos en la model card de Qwen/Qwen3.5-9B-Base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base (revision 68c46c4b34)
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Detalles de benchmark (referenciado en el README): `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio
- Logotipo de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
