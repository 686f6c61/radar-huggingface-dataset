# Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit

## Resumen

Llama-3.1-8B-Instruct-MLX-6bit es una cuantizacion de los pesos de instruccion de meta-llama/Llama-3.1-8B-Instruct realizada por Xylolabs para ejecutarse con el ecosistema MLX de Apple, orientado al chip unificado de los Apple Silicon. El modelo base es un transformer autorregresivo de 8.000 millones de parametros desarrollado por Meta (version del 23 de julio de 2024), disenado para dialogos multilingues de caracter general.

La version publicada aplica una cuantizacion de 6 bits por peso mediante el metodo OBS/GPTQ con un tamano de grupo de 64, alcanzando 6,50 bits efectivos por peso y un repositorio de 6,5 GB. Frente a los pesos BF16 originales (unos 16 GB), reduce el espacio en disco y la memoria necesaria para inferencia manteniendo un acuerdo top-1 frente a la referencia del 98,00 % en WikiText-2 y del 97,57 % en un conjunto held-out.

Su relevancia radica en que permite desplegar un modelo de 8B con contexto de 128.000 tokens en equipos Apple Silicon con memoria unificada moderada, evitando la dependencia de aceleradores NVIDIA. Esta orientado exclusivamente a generacion de texto y conversacion; no incluye vision ni audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (familia Llama 3.1) con Grouped-Query Attention (GQA) |
| Parametros totales | ~8B (familia Llama 3.1 8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | 6-bit afin con group size 64 (6,50 bits efectivos/peso); otras versiones del mismo autor en 8, 4 y 3 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (shards `model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`), disenados para MLX |
| Tamano del repositorio | 6,5 GB |
| Libreria | mlx-lm |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-05 |
| Descargas | 744 |

## Arquitectura y entrenamiento

El modelo base, Llama 3.1 8B Instruct, es un transformer autorregresivo con Grouped-Query Attention (GQA), entrenado sobre mas de 15 billones de tokens procedentes de mezclas publicas de datos en linea hasta junio de 2024, con fecha de corte de conocimiento en diciembre de 2023. La version instruct se alinea mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF).

Sobre esa base, Xylolabs convirtio los pesos a MLX y los cuantizo con un esquema de cuantizacion afin (OBS/GPTQ) de 6 bits y tamano de grupo 64, aplicado a `embed_tokens`, `lm_head`, las proyecciones `self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj` en las 32 capas; las `norms` permanecen en float16. Segun la model card, la evaluacion frente a la referencia BF16 (`bos=128000`, `step=256`) da un KL de 0,002071 en WikiText-2 y un top-1 del 98,00 %, con un 6/7 en la comprobacion de respuestas, lo que situa la degradacion respecto a la referencia en un nivel bajo.

## Capacidades

- Generacion de texto y dialogo conversacional multilingue (8 idiomas).
- Razonamiento, matematicas y generacion de codigo en texto, heredado del modelo base de Meta.
- Soporte nativo de contexto largo de hasta 128.000 tokens, util para resumenes, RAG y documentos extensos.
- Compatibilidad con tool calling / function calling del modelo instruct (no documentado especificamente en esta model card).
- Capacidades de agente y razonamiento multi-paso segun el comportamiento del modelo base instruct.
- Cuantizacion optimizada para Apple Silicon mediante MLX (`mlx_lm.generate`).
- No incluye vision, audio ni modalidades no textuales.

## Casos de uso

- Asistentes conversacionales en macOS: usar `mlx-lm` para servir el modelo localmente con 128.000 tokens de contexto, ideal para aplicaciones de escritorio privadas.
- Procesado de documentos extensos: resumir o responder preguntas sobre contratos, manuales o informes gracias a la ventana de 128k tokens.
- RAG local en portatiles: indexar documentacion y consultarla con un modelo de 8B cuantizado que cabe en memoria unificada de 16-24 GB.
- Generacion de codigo integrada en editores sobre Apple Silicon: autocompletado y explicacion de fragmentos en un IDE, sin salir de la maquina.
- Traduccion y redaccion multilingue (espanol, frances, italiano, portugues, alemán, etc.) en herramientas ofimaticas locales.
- Prototipado rapido de aplicaciones: ejecutar `mlx_lm.generate` para pruebas de prompts sin provisionar GPUs dedicadas.
- Sistemas multi-paso con tool calling en entornos de escritorio, aunque sin valoracion especifica de este esquema en la documentacion disponible.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto a la referencia BF16 (no benchmarks estandar como MMLU o HumanEval):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| **Xylolabs MLX 6-bit** | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

La referencia utilizada es `meta-llama/Llama-3.1-8B-Instruct` en BF16 con `bos=128000` y `step=256`. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 6,5 GB; la memoria unificada necesaria para cargar los pesos en 6 bits ronda los 7-8 GB, mas el espacio del KV cache para el contexto elegido.
- Requiere Apple Silicon (M1/M2/M3/M4) con memoria unificada; el despliegue esta diseñado para la libreria MLX, no para CUDA.
- Cabe en configuraciones consumer de 16 GB o superiores; con contexto largo (128k) conviene 24 GB o mas por el KV cache.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit --prompt "..."`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-MLX-6bit | ~8B | 128k | Llama 3.1 Community | MLX safetensors 6-bit | 6,5 GB, top-1 98,00 % |
| Xylolabs Llama-3.1-8B-Instruct-MLX-4-bit | ~8B | 128k | Llama 3.1 Community | MLX safetensors 4-bit | 4,6 GB, top-1 88,53 % |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | ~8B | 128k | Llama 3.1 Community | safetensors BF16 | Referencia original (~16 GB) |
| Otros cuantizados comunitarios | ~8B | 128k o menos | variable | GGUF / MLX | No evaluados aqui |

Las versiones 8, 4 y 3 bits del mismo autor permiten intercambiar memoria por fidelidad segun las cifras de la tabla anterior.

## Limitaciones y advertencias

- Al ser una cuantizacion de 6 bits, existe una perdida medible respecto a BF16 (KL de 0,002071 en WikiText-2; top-1 del 98 %), que puede afectar a tareas muy sensibles.
- El modelo esta optimizado para MLX, por lo que no es directamente utilizable en entornos CUDA sin reconversion.
- Hereda la licencia Llama 3.1 Community License, con restricciones de uso comercial y la Acceptable Use Policy asociada.
- El contenido de la model card es en su mayoria material de referencia; la ficha no valida el rendimiento en tareas especificas.
- Riesgo de alucinacion y sesgos propios del modelo base instruct de Meta; la cuantizacion puede ampliar estos efectos en contexts complejos.
- Los idiomas oficialmente soportados son los ocho indicados; el rendimiento fuera de ellos puede degradarse.
- No hay soporte multimodal ni de herramientas documentado especificamente para esta version cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de referencia etiquetado en los tags: https://arxiv.org/abs/2204.05149
- Licencia Llama 3.1 Community: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- README de Meta Llama 3: https://github.com/meta-llama/llama3
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
