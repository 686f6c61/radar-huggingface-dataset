# ViorikaAI-org/microllama-re-3m-base

## Resumen

microllama-re-3m-base es un modelo de lenguaje causal en ingles de 3,15 millones de parametros entrenado desde cero por ViorikaAI-org. Se presenta como el checkpoint de preentrenamiento del futuro modelo `microllama-re-3m-1t`, es decir, sirve como base sobre la que se planea un ajuste posterior. Su interes no reside en capacidades de produccion, sino en ser un banco de pruebas reproducible de un pipeline completo de preentrenamiento con arquitectura Llama.

El modelo emplea `LlamaForCausalLM` con 6 capas, hidden size de 192, 6 cabezas de atencion y 2 cabezas KV (GQA), un vocabulario propio de 4096 tokens ByteLevel BPE y embeddings atados. La longitud maxima de posicion es de solo 256 tokens. Se entreno con aproximadamente 63 millones de tokens del corpus TinyStories, con un presupuesto de unas 20 tokens por parametro.

Es relevante ahora por su caracter didactico y de investigacion: demuestra como entrenar un transformer pequeno desde cero con un presupuesto minimo de computo, y establece una linea base para experimentos de escalado o de ajuste conversacional. No es un asistente general ni esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 3.148.224 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con 6 capas de transformer decoder-only, hidden size de 192, intermediate size de 512 en la MLP, 6 cabezas de atencion con 2 cabezas KV (grouped-query attention) y embeddings de entrada/salida atados (`tie_word_embeddings=true`). El vocabulario es un ByteLevel BPE personalizado de 4096 tokens, con tokens especiales reservados `<|pad|>`, `<|u|>`, `<|a|>` y `<|end|>` que en este checkpoint no se entrenaron como turnos de conversacion.

El entrenamiento consistio en un preentrenamiento de aproximadamente 63 millones de tokens (unas 20 tokens por parametro) sobre el corpus `roneneldan/TinyStories` en ingles, con empaquetado de secuencias a longitud 256. Se uso AdamW con `lr=1.5e-3`, `betas=(0.9, 0.95)`, `weight_decay=0.1` y schedule coseno. La perdida final registrada a 62,3 millones de tokens fue de 2,348. No se mencionan fases de RLHF, DPO ni ajuste por instrucciones en este checkpoint; el autor lo describe explicitamente como base de preentrenamiento.

## Capacidades

- Generacion de texto narrativo en ingles, condicionada por el estilo de TinyStories (cuentos infantiles simples).
- Continuacion de prompts cortos con decodificacion por muestreo (temperature, top-p, repetition penalty).
- No dispone de modo de razonamiento, vision, audio ni tool calling.
- No soporta function calling ni uso como agente multi-paso.
- Multilingue: solo ingles; el vocabulario de 4096 tokens esta optimizado para el corpus de entrenamiento.
- No hay memoria multi-turno ni recuperacion fiable de hechos; los tokens de turno estan reservados pero no entrenados como conversacion.
- Capacidad de modelado de lenguaje de juguete: util para estudiar dinamica de entrenamiento, no para tareas reales.

## Casos de uso

- Reproduccion de pipelines de preentrenamiento: sirve como referencia ejecutable para validar scripts de entrenamiento, tokenizacion y empaquetado de secuencias con arquitectura Llama a escala minima.
- Docencia y divulgacion: permite ilustrar en un portatil como se comporta un transformer pequeno antes y despues del ajuste, con perdidas y curvas concretas.
- Linea base para experimentos de escalado: comparar perdida y calidad de generacion al aumentar tokens de entrenamiento o tamano del modelo.
- Pruebas de infraestructura de inferencia: validar integracion con `transformers`, vLLM o llama.cpp en entornos con recursos muy limitados.
- Generacion de cuentos cortos de estilo infantil: dado su sesgo narrativo de TinyStories, puede producir continuaciones coherentes a nivel local en ese dominio.
- Semilla para ajuste conversacional: el autor lo plantea como base del checkpoint `microllama-re-3m-1t`, por lo que sirve como punto de partida para fine-tuning supervisado con los tokens de turno reservados.
- Pruebas de cuantizacion y benchmarking de latencia: al ser minusculo, permite medir overhead de herramientas sin coste de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de entrenamiento final de 2,348 a 62,3 millones de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 13 MB de pesos) y aun menor en fp16 o cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna; tambien funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, integradas) y en Raspberry Pi o telefonos via llama.cpp.
- Opciones de despliegue: `transformers` (referencia del autor), llama.cpp, Ollama, vLLM y TGI, aunque el contexto de 256 tokens limita el batching util.
- Latencia y throughput: no disponibles; por tamano, la generacion es practicamente instantanea en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microllama-re-3m-base | 3,15 M | 256 | ~63 M tokens TinyStories | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | ~3 T tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2048 | ~600 B tokens | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 | ~40 GB WebText | MIT | Hugging Face |

La comparativa muestra que microllama-re-3m-base esta dos ordenes de magnitud por debajo de los modelos pequenos habituales en parametros y tokens, y su contexto es 8 veces menor que el de TinyLlama. No es un competidor funcional de estos modelos; su valor es metodologico.

## Limitaciones y advertencias

- Sesgo narrativo fuerte hacia TinyStories: genera cuentos infantiles, no texto informativo ni conversacional.
- Riesgo alto de alucinacion y de incoherencia a partir de pocas decenas de tokens; sin recall factual fiable.
- Contexto de solo 256 tokens, insuficiente para documentos o dialogos largos.
- Solo ingles; el vocabulario de 4096 tokens no cubre bien otros idiomas.
- Licencia MIT permite uso comercial, pero el modelo no es apto para produccion ni para tareas de usuario final.
- Los tokens de chat (`<|u|>`, `<|a|>`) estan reservados pero no entrenados; usarlo como asistente conversacional dara resultados pobres.
- No se han publicado evaluaciones de sesgo, seguridad ni toxicidad; se desconoce el comportamiento fuera del dominio de entrenamiento.
- El checkpoint se presenta como base para un ajuste posterior no publicado; su utilidad futura depende de ese trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViorikaAI-org/microllama-re-3m-base
- Corpus de entrenamiento TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Documentacion de LlamaForCausalLM en transformers: https://huggingface.co/docs/transformers/model_doc/llama
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Repositorio de vLLM: https://github.com/vllm-project/vllm
