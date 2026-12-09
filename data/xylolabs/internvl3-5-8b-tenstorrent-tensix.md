# Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix

## Resumen

InternVL3.5-8B-Tenstorrent-Tensix es una version cuantizada del modelo InternVL3.5-8B de OpenGVLab, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal y la libreria ttnn. El modelo original es un modelo multimodal de 8B parametros construido sobre el backbone de lenguaje Qwen3; esta variante conserva unicamente la torre de texto y descarta la torre de vision, el proyector y las entradas de imagen o video, por lo que se distribuye como un modelo de generacion de texto.

La contribucion principal es la cuantizacion en formato block-floating-point bfloat4_b (BFP4) aplicada a las capas de atencion y MLP, manteniendo el resto de pesos en bf16. El paquete ocupa 6,397 GB empaquetado y presenta una divergencia media de KL de 0,04864 frente al modelo en BF16, medida sobre 15.976 posiciones de texto en ingles y coreano, en formato plano y de chat. Se ofrece tambien una variante Q4_K_M en GGUF para llama.cpp.

Es relevante para desarrolladores que despliegan inferencia en hardware Tenstorrent (por ejemplo, tarjetas Grayskull o Wormhole) y necesitan un modelo de 8B con licencia Apache 2.0 y pesos ya empaquetados para el formato nativo del acelerador. El modelo carga como `Qwen3ForCausalLM` sin codigo remoto, lo que simplifica su integracion en pipelines existentes de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) como backbone de texto del modelo multimodal InternVL3.5 |
| Parametros totales | 8B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16; variante Q4_K_M en GGUF |
| Idiomas soportados | multilingue (evaluacion KL sobre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (text-bfp4/), GGUF (variante Q4_K_M en repo separado) |

## Arquitectura y entrenamiento

El modelo base InternVL3.5-8B emplea una arquitectura transformer decoder-only para la rama de lenguaje, heredada de Qwen3, combinada con una torre de vision y un proyector en su version multimodal completa. Esta variante de Xylolabs elimina la torre de vision, el proyector y el manejo de imagenes o video, de modo que el resultado es un modelo puramente de texto que conserva los pesos del backbone Qwen3. El modelo se carga mediante `AutoModelForCausalLM` como `Qwen3ForCausalLM` sin necesidad de codigo remoto, y reutiliza el tokenizer y la plantilla de chat del repositorio base.

El proceso de cuantizacion aplica block-floating-point de 4 bits (bfloat4_b) a las matrices de atencion y MLP, dejando el resto de tensores en bf16. La model card reporta una divergencia media de KL de 0,04864 frente a BF16 sobre 15.976 posiciones de texto en ingles y coreano, tanto en formato plano como de chat. Se incluyen scripts `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices en el formato nativo de Tensix y verificar el round-trip de los valores empaquetados. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multilingue, con evaluacion explicita sobre ingles y coreano.
- Razonamiento y respuesta conversacional mediante plantilla de chat compatible con el modelo base.
- Carga directa como `Qwen3ForCausalLM` en transformers, sin codigo remoto.
- Ejecucion sobre hardware Tenstorrent Tensix mediante ttnn y tt-metal.
- Empaquetado y verificacion de matrices en formato BFP4 para el acelerador.
- No incluye vision, audio ni entrada multimodal (la torre de vision y el proyector fueron eliminados).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada para esta variante.

## Casos de uso

- Despliegue de inferencia de texto en hardware Tenstorrent: el paquete BFP4 esta pensado para cargarse directamente en Tensix mediante ttnn, lo que permite ejecutar un modelo de 8B en aceleradores que no son GPU convencionales y aprovechar el formato block-floating-point nativo.
- Servicio de chat multilingue en produccion: al conservar la plantilla de chat y el tokenizer del modelo base, puede integrarse en backends de conversacion multi-turno con soporte para ingles y coreano, usando la variante BFP4 para reducir huella de memoria.
- Prototipado en entornos con memoria limitada: el paquete BFP4 de 6,397 GB empaquetado reduce el espacio frente a BF16, lo que facilita el despliegue en nodos con DRAM ajustada en tarjetas Tenstorrent.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de una variante Q4_K_M en GGUF y una BFP4 en safetensors permite medir el impacto de la cuantizacion (KL de 0,04864 frente a 0,05391) y elegir el formato segun el backend.
- Integracion en pipelines de transformers existentes: al cargar como `Qwen3ForCausalLM` sin codigo remoto, puede incorporarse a servicios Python que ya usan `AutoModelForCausalLM` y `apply_chat_template`.
- Investigacion en compilacion para aceleradores: los scripts `pack_tensix.py` y `verify_grid.py` sirven como referencia para empaquetar otras matrices en BFP4 y validar la precision del grid en Tensix.
- Generacion de texto en lote para tareas de clasificacion o resumen: el modelo admite generacion determinista (`do_sample=False`) y puede usarse en procesos batch sobre hardware Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la divergencia media de KL frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs text-BFP4 | 6,397 | 0,04864 |
| Xylolabs Q4_K_M (llama.cpp) | 5,03 | 0,05391 |

La KL se calcula sobre 15.976 posiciones de texto en ingles y coreano, en formato plano y de chat.

## Requisitos de hardware

- VRAM/DRAM estimada: el paquete BFP4 ocupa 6,397 GB empaquetado; en ejecucion sobre Tensix se carga en DRAM del dispositivo, por lo que se requiere al menos esa capacidad mas overhead de activaciones y cache.
- GPU recomendadas: no aplica de forma nativa; el modelo esta orientado a aceleradores Tenstorrent Tensix (tt-metal, ttnn). Para ejecucion en GPU convencional habria que usar la variante GGUF Q4_K_M con llama.cpp.
- Cabe en consumer GPU: no disponible para la variante BFP4; la variante Q4_K_M (5,03 GB) es compatible con llama.cpp y podria caber en GPUs consumer con al menos 6-8 GB de VRAM, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (variante BFP4), ttnn/tt-metal sobre Tensix, llama.cpp (variante GGUF Q4_K_M).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix | 8B | no disponible | Apache 2.0 | safetensors BFP4 | Solo texto, orientado a Tensix |
| OpenGVLab/InternVL3_5-8B | 8B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base multimodal completo |
| Xylolabs/InternVL3.5-8B-GGUF | 8B | no disponible | Apache 2.0 | GGUF Q4_K_M | Variante para llama.cpp |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No incluye la torre de vision, el proyector ni entradas de imagen o video; no puede procesar contenido multimodal.
- La cuantizacion BFP4 introduce divergencia frente a BF16 (KL media de 0,04864), lo que puede degradar la calidad en tareas sensibles a la precision numerica.
- La evaluacion de la cuantizacion se limita a ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- No se detalla la longitud de contexto soportada, lo que impide garantizar ventanas largas en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se reportan mitigaciones especificas en esta variante.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero `NOTICE` por los cambios respecto al modelo base.
- El modelo esta optimizado para hardware Tenstorrent; en GPU convencional requiere la variante GGUF y llama.cpp.
- El modelo base usa Qwen3 como componente, tambien bajo Apache 2.0; verificar compatibilidad de licencias en despliegues derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper InternVL3.5: https://arxiv.org/abs/2508.18265
- Benchmarks completos: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix/blob/main/LICENSE
