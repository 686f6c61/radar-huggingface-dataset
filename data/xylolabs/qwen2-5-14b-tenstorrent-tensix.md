# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix es una redistribucion cuantizada del modelo base Qwen/Qwen2.5-14B, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El paquete incluye dos variantes de cuantizacion en formato block floating point (BFP4 y BFP8) empaquetadas en carpetas separadas dentro del mismo repositorio, junto con utilidades Python (`pack_tensix.py`, `verify_grid.py`) para empaquetar y verificar matrices en el formato nativo de TT-Metal/ttnn.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-14B, con aproximadamente 14.700 millones de parametros, pero los pesos se han transformado para que los tensores puedan cargarse directamente en memoria DRAM del dispositivo Tensix con los tipos `ttnn.bfloat8_b` y `ttnn.bfloat4_b`. La cuantizacion afecta selectivamente a capas de atencion y MLP, dejando el resto de tensores en bf16, lo que reduce el tamano empaquetado a 13,76 GB (BFP4) y 17,15 GB (BFP8) frente a los ~28 GB del modelo en bf16.

Es relevante para quienes despliegan LLMs en hardware alternativo a GPU: Tenstorrent esta posicionando sus NPU Tensix como plataforma de inferencia de coste competitivo, y este repositorio es uno de los pocos ejemplos publicos de un modelo de 14B empaquetado y verificado para ese stack. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado para NPU Tensix |
| Parametros totales | ~14.700 millones (heredados de Qwen2.5-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-14B) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en gate/up del MLP), BFP8 (bfloat8_b en atencion y MLP), resto bf16 |
| Idiomas soportados | en (segun model card; el base Qwen2.5 soporta multilingue, pero esta ficha declara solo ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos `quant4.json` / `quant8.json` e index de shards; empaquetado adicional para ttnn |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B: un transformer decoder-only con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU en el MLP, entrenado originalmente por el equipo Qwen sobre un corpus multilingue de varios billones de tokens (los detalles exactos no se incluyen en la informacion proporcionada). Sobre ese modelo base, Xylolabs no reentrena: aplica una cuantizacion post-entrenamiento de tipo block floating point, donde cada bloque de valores comparte un exponente y mantiene una mantisa reducida (4 u 8 bits), en lugar de una escala por tensor o por canal. Esto encaja con el formato nativo de los tensores Tensix y evita conversiones costosas en tiempo de ejecucion.

La innovacion tecnica principal es el empaquetado selectivo por capa: en la variante BFP4 solo se cuantizan a 4 bits las proyecciones gate y up del MLP, mientras que atencion y down_proj del MLP van a 8 bits y el resto permanece en bf16. La calidad se mide con divergencia KL frente a la referencia bf16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), obteniendo 0,08835 de KL medio para BFP4 y 0,00178 para BFP8. El repositorio incluye scripts de verificacion que comprueban la ida y vuelta de los valores empaquetados contra el tensor original.

## Capacidades

- Generacion de texto autoregresiva (modelo preentrenado, no ajustado por instrucciones).
- Razonamiento y conocimiento general heredados de Qwen2.5-14B (matematicas, codigo, comprension lectora), aunque la cuantizacion introduce cierta degradacion medible via KL.
- Capacidad multilingue limitada en la practica: la model card declara solo ingles, pese a que el base soporta mas idiomas.
- No incluye modo de razonamiento explicito ni etiquetas think.
- No soporta tool calling ni function calling de forma nativa (no es instruction-tuned).
- No soporta vision, audio ni modalidades adicionales.
- No esta pensado para uso agentico multi-paso sin un ajuste posterior.
- Compatible con el tokenizer y la plantilla de chat del modelo base, aunque la generacion es de continuacion de texto.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar los pesos en una NPU Tensix usando `ttnn.as_tensor` con `ttnn.bfloat8_b` o `ttnn.bfloat4_b` para ejecutar inferencia sin GPU, aprovechando el empaquetado nativo y los scripts de verificacion incluidos.
- Investigacion en cuantizacion BFP: usar las dos variantes (BFP4 y BFP8) como referencia para medir el impacto de la cuantizacion block floating point en tareas downstream, partiendo de las metricas KL publicadas.
- Generacion de texto en lote: al ser un modelo preentrenado, encaja en pipelines de continuacion de texto, resumen extractivo o generacion de datos sinteticos donde no se requiere seguir instrucciones.
- Prototipado de stacks alternativos a CUDA: sirve para validar toolchains como tt-metal y tt-forge en un modelo de 14B, un tamano representativo para pruebas de rendimiento y memoria.
- Fine-tuning posterior: los pesos cuantizados pueden servir como punto de partida para experimentos de adaptacion (LoRA) sobre el base Qwen2.5-14B, aunque la cuantizacion complica el entrenamiento directo.
- Educacion y divulgacion: ejemplo publico y reproducible de como empaquetar un LLM para una NPU concreta, util en cursos sobre aceleradores de IA y cuantizacion.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL medio vs BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 | 13,756 | 0,08835 | 8.184 (WikiText-2 test + Wikipedia coreana) |
| BFP8 | 17,154 | 0,00178 | 8.184 (WikiText-2 test + Wikipedia coreana) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a BENCHMARKS.md para la comparacion completa, no incluida aqui.

## Requisitos de hardware

- VRAM/DRAM estimada: la variante BFP8 ocupa 17,15 GB empaquetada y la BFP4 13,76 GB; en el dispositivo Tensix deben caber en DRAM junto con activaciones y cache KV.
- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix (no GPU). No se especifica que tarjetas concretas (Wormhole, Grayskull, Blackhole) estan validadas en la informacion proporcionada.
- GPU consumer: no es el destino del modelo; los pesos pueden cargarse en GPU via Transformers en bf16 (requiere ~28 GB, por encima de una RTX 4090 de 24 GB, viable en A100/H100 o en consumer con cuantizacion adicional).
- Opciones de despliegue: tt-metal/ttnn para Tensix; Transformers con `device_map="auto"` para inspeccion en GPU/CPU; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B (base) | ~14,7B | no disponible aqui | bf16 safetensors | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Tenstorrent-Tensix (este) | ~14,7B | no disponible aqui | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-14B (GPTQ/AWQ/GGUF) | ~14,7B | no disponible aqui | 4-8 bits enteros | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoria en hardware Tensix no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo ajustado por instrucciones: responde por continuacion de texto, no sigue ordenes ni plantillas de chat de forma fiable.
- La variante BFP4 introduce una divergencia KL de 0,08835 frente a bf16, que puede degradar tareas sensibles a la precision (matematicas, codigo, hechos concretos).
- La model card declara solo ingles; el rendimiento en castellano no esta validado y puede ser inferior al del base Qwen2.5.
- Riesgo de alucinacion inherente al modelo preentrenado, sin mitigaciones especificas.
- Sesgos heredados del corpus de entrenamiento de Qwen2.5, no evaluados en esta redistribucion.
- Dependencia de un stack propietario/especifico (tt-metal, ttnn) para el uso previsto; fuera de Tensix el modelo solo es utilizable como pesos bf16 parcialmente cuantizados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar NOTICE y las condiciones del modelo base.
- No se documentan validaciones en todas las generaciones de hardware Tensix.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
