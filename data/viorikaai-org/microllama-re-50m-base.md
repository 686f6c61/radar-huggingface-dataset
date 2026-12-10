# ViorikaAI-org/microllama-re-50m-base

## Resumen

microllama-re-50m-base es un modelo de lenguaje causal de tipo Llama entrenado desde cero por ViorikaAI-org, con 49.299.968 parametros totales. Se trata de un modelo base (no instruido) disenado como punto de partida para el modelo conversacional `microllama-re-50m-chat`, y su publicacion es relevante porque documenta de forma transparente una receta de preentrenamiento completa y reproducible con un presupuesto minimo de computo (750M tokens), algo util para investigacion educativa y experimentacion de bajo coste.

La arquitectura es un transformer decoder-only con la configuracion estandar de `LlamaForCausalLM`: 16 capas, hidden size de 512, 8 cabezas de atencion con 2 cabezas KV (GQA), vocabulario de 8192 tokens con ByteLevel BPE y embeddings atados. La ventana de contexto maxima es de solo 512 tokens, coherente con el entrenamiento en secuencias empaquetadas de esa longitud.

El modelo se entrena exclusivamente en ingles sobre una muestra de `HuggingFaceFW/fineweb-edu` (sample-10BT) y se distribuye con licencia MIT en formato safetensors, con un tamano de repositorio de 0.2 GB. No incorpora alineacion por RLHF ni DPO, ni capacidades de instruccion, tool calling o vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`) |
| Parametros totales | 49.299.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de transformers/llama.cpp, sin variantes oficiales publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Detalles adicionales de configuracion: `vocab_size` 8192 (ByteLevel BPE), `tie_word_embeddings` true, `hidden_size` 512, `intermediate_size` 1408, `num_hidden_layers` 16, `num_attention_heads` 8, `num_key_value_heads` 2.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama clasica con atencion de tipo grouped-query attention (8 cabezas de consulta y 2 de clave/valor), normalizacion previa a la atencion y al MLP, y embeddings de entrada y salida atados para reducir el numero de parametros. Con 16 capas y un hidden size de 512, se situa en la gama de modelos "tiny" orientados a experimentacion y prototipado rapido.

El preentrenamiento se realizo desde cero sobre 750M tokens (aproximadamente 15,2 tokens por parametro) extraidos de `HuggingFaceFW/fineweb-edu` (subconjunto sample-10BT), con secuencias empaquetadas a longitud 512 y un batch efectivo de 131.072 tokens. Se uso el optimizador AdamW con `lr=7e-4`, `betas=(0.9, 0.95)` y `weight_decay=0.1`. No se documenta ninguna fase de ajuste supervisado, RLHF ni DPO en el modelo base; la model card indica explicitamente que no hay formato de chat ni seguimiento de instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles, con continuacion de prompts cortos.
- Modelo base sin instrucciones: no sigue ordenes ni mantiene formato conversacional.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Sin capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think ausentes).
- Multilingue limitado al ingles; el vocabulario ByteLevel BPE de 8192 tokens esta optimizado para ese idioma.
- Contexto corto (512 tokens), adecuado solo para tareas de continuacion local.

## Casos de uso

- Investigacion educativa sobre preentrenamiento: sirve para reproducir y estudiar el efecto de hiperparametros (learning rate, batch efectivo, tokens por parametro) en un modelo que cabe en una sola GPU consumer.
- Pruebas de infraestructura de inferencia: util para validar pipelines con transformers, text-generation-inference o endpoints compatibles antes de escalar a modelos mayores.
- Generacion de texto de relleno y prototipos: permite probar interfaces de autocompletado o demos de generacion sin coste de computo relevante.
- Base para fine-tuning ligero: al ser un checkpoint base de 49M parametros, es un punto de partida barato para experimentos de ajuste supervisado o LoRA en tareas concretas en ingles.
- Benchmarking de tecnicas de cuantizacion y optimizacion: su tamano reducido facilita medir latencia y throughput en CPU y GPU con distintas precisiones.
- Experimentos de destilacion o comparacion de tokenizadores: el vocabulario de 8192 tokens permite estudiar el impacto del tamano de vocabulario en modelos pequenos.
- Docencia sobre arquitecturas transformer: la configuracion explicita y el entrenamiento documentado lo hacen util como ejemplo didactico de un Llama a escala minima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los pesos ocupan aproximadamente 0,2 GB; en fp16/bf16 unos 0,1 GB; en cuantizacion de 8 bits o 4 bits, por debajo de 0,1 GB. El cuello de botella es el contexto (512 tokens), no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GPU integrada con suficiente memoria puede ejecutarlo. Tambien funciona en CPU.
- Cabe holgadamente en cualquier GPU consumer, incluidas las de gama baja y entornos con poca VRAM.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles, y conversion a GGUF para llama.cpp u Ollama si se desea, aunque no se publican variantes GGUF oficiales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| microllama-re-50m-base | 49,3M | 512 | Ingles | MIT | Entrenado desde cero, base sin instrucciones |
| Modelos tipo SmolLM-135M | ~135M | 2048 | Multilingue | Apache 2.0 | Mayor tamano y contexto; no disponible en la informacion proporcionada para comparacion directa de rendimiento |
| Modelos tipo TinyLlama-1.1B | ~1,1B | 2048 | Ingles/multilingue | Apache 2.0 | Mucho mayor; no comparable en presupuesto de computo |
| GPT-2 small | 124M | 1024 | Ingles | MIT | Referencia historica de modelo pequeno; mayor contexto y parametros |

No se dispone de resultados de benchmarks del modelo que permitan una comparacion cuantitativa con estas alternativas; la comparativa es estructural.

## Limitaciones y advertencias

- No sigue instrucciones ni mantiene formato de chat; es un modelo exclusivamente base.
- No tiene recall factual fiable: la model card advierte explicitamente de que no se debe confiar en la precision de los hechos generados.
- Riesgo alto de alucinacion y de texto incoherente en generaciones largas, dado el bajo presupuesto de entrenamiento (750M tokens) y el contexto de 512 tokens.
- Solo entrenado en ingles; el rendimiento en castellano u otros idiomas sera deficiente.
- Ventana de contexto muy corta (512 tokens), lo que limita tareas que requieran documentos largos o conversaciones multi-turno.
- Sesgos potenciales heredados de `fineweb-edu`, sin filtrado ni alineacion adicional documentada.
- Licencia MIT permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en produccion sin un fine-tuning especifico y evaluacion previa.
- Sin garantias de soporte ni mantenimiento por parte del autor; solo 86 descargas y 1 like en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViorikaAI-org/microllama-re-50m-base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo conversacional derivado: https://huggingface.co/ViorikaAI-org/microllama-re-50m-chat (referenciado en la model card; no se ha verificado su disponibilidad)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
