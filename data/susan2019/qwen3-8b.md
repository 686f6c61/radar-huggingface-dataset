# Susan2019/Qwen3-8B

## Resumen

Qwen3-8B es un modelo de lenguaje causal denso de 8.190.735.360 parametros (8,2B en total, 6,95B sin embeddings) desarrollado por el equipo Qwen de Alibaba y publicado bajo licencia Apache 2.0. Se distribuye en el Hub de Hugging Face a traves del repositorio Susan2019/Qwen3-8B, un espejo o derivado del modelo oficial Qwen/Qwen3-8B que mantiene la configuracion `qwen3` de `transformers`. Resuelve el problema de disponer de un modelo de talla media que combine razonamiento explicito, instrucciones y uso de herramientas en un mismo conjunto de pesos.

Su rasgo diferencial es la conmutacion entre modo de razonamiento (thinking mode) y modo directo (non-thinking mode) por peticion mediante el parametro `enable_thinking` de `apply_chat_template`, sin cambiar de modelo. La arquitectura es un transformer causal con 36 capas y atencion con GQA (32 cabezas de consulta y 8 de clave/valor), con 32.768 tokens de contexto nativos y 131.072 tokens mediante escalado YaRN.

Es relevante ahora porque ofrece capacidades de agente y razonamiento en un tamano que cabe en GPU de consumo con cuantizacion, en un ecosistema ya soportado por vLLM (>=0.8.5), SGLang (>=0.4.6.post1), Ollama, llama.cpp, LM Studio y MLX-LM. El repositorio concreto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que conviene verificar su integridad frente al repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (GQA, 32 cabezas Q / 8 KV, 36 capas) |
| Parametros totales | 8.190.735.360 (8,2B; 6,95B sin embeddings) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el ecosistema cite soporte FP8/INT4/GGUF en vLLM, llama.cpp, Ollama y MLX-LM |
| Idiomas soportados | 100+ idiomas y dialectos segun la model card (no disponibles como lista cerrada en los metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16,4 GB de repositorio) |

## Arquitectura y entrenamiento

Se trata de un modelo de lenguaje causal de tipo transformer denso con codificacion rotacional y atencion agrupada (GQA): 32 cabezas para las consultas y 8 para clave/valor, repartidas en 36 capas, con 8,2B de parametros totales y 6,95B excluyendo las matrices de embedding. El contexto nativo es de 32.768 tokens y se extiende hasta 131.072 tokens activando YaRN. El modelo soporta dos regimenes de generacion en los mismos pesos: thinking mode, que produce un razonamiento previo delimitado por etiquetas think antes de la respuesta final, y non-thinking mode, para dialogos de proposito general con menor coste de inferencia.

El autor del repositorio lo declara como fine-tuning de Qwen/Qwen3-8B-Base. La model card, copiada de la familia Qwen3, indica un proceso en dos fases de preentrenamiento y postentrenamiento, pero no publica el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO o aprendizaje por refuerzo verificable. Tampoco enumera innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat oficial y soporte de separacion del contenido de razonamiento.
- Razonamiento explicito en modo thinking para matematicas, logica y generacion de codigo, y conmutacion a modo directo para dialogo general.
- Generacion y finalizacion de codigo, con mejoras declaradas frente a QwQ-32B (en thinking) y Qwen2.5 instruct (en non-thinking).
- Uso de herramientas y function calling en ambos modos.
- Capacidades de agente y tareas de varios pasos con integracion de herramientas externas.
- Multilingue: 100+ idiomas y dialectos con instruccion y traduccion segun la model card.
- Alineacion con preferencias humanas orientada a escritura creativa, juegos de rol e instrucciones complejas.
- No se declara soporte de vision ni de audio.

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens nativos (131.072 con YaRN) el modelo puede mantener hilos multi-turno con historial extenso y cambiar a modo directo (`enable_thinking=False`) para reducir latencia en consultas simples.
- Razonamiento matematico asistido: en thinking mode el modelo descompone problemas paso a paso antes de responder, util para tutoria y verificacion de ejercicios con trazabilidad del razonamiento.
- Generacion de codigo en produccion: la generacion de codigo y el function calling permiten integrarlo en pipelines de CI/CD como generador de parches o de tests, y el modo directo acelera las tareas de completado sencillo.
- Agentes con herramientas externas: el soporte de tool calling en ambos modos permite construir agentes que consultan APIs, buscan informacion y encadenan varias llamadas antes de responder.
- Traduccion y atencion multilingue: los 100+ idiomas declarados lo hacen util en plataformas de soporte o e-commerce con usuarios en varios idiomas.
- Despliegue local en escritorio o estacion de trabajo: con cuantizacion de 4 bits y 131.072 tokens de contexto opcionales puede sostener asistentes de documentos largos (contratos, informes) en hardware de consumo.
- Generacion de contenido y juegos de rol: la model card destaca la alineacion para escritura creativa y conversaciones inmersivas, aplicable a generacion de narrativa y personajes.
- Analisis de documentos largos: con YaRN activado, resumen y extraccion de informacion sobre textos de hasta 128K tokens en un solo paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluacion publicada por el equipo Qwen en su blog, GitHub y documentacion, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de otras tareas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,4 GB en BF16/FP16 con los pesos completos (repo de 16,4 GB) mas la cache KV; aproximadamente 8-10 GB con cuantizacion a 8 bits y 5-6 GB con cuantizacion a 4 bits, cifras estimadas a partir del numero de parametros y no publicadas por el autor.
- GPU recomendadas: para BF16 completo, A100 40/80 GB, H100 o L40S; para cuantizacion 8 bits, una RTX 4090 de 24 GB o A6000; para 4 bits, tarjetas de 8-12 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion 4 u 8 bits; con BF16 completo necesita 24 GB o mas de VRAM mas overhead de activaciones y cache KV.
- Opciones de despliegue: `transformers` >= 4.51.0, vLLM >= 0.8.5 con `--enable-reasoning --reasoning-parser deepseek_r1`, SGLang >= 0.4.6.post1 con `--reasoning-parser qwen3`, Text Generation Inference (tag en el Hub), Ollama, llama.cpp, LM Studio, MLX-LM y KTransformers.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones de tokens por segundo ni de latencia.
- Nota de ajuste: en thinking mode conviene usar Temperature=0.6, TopP=0.95, TopK=20 y MinP=0 (configuracion por defecto de `generation_config.json`); la model card advierte contra la decodificacion greedy por riesgo de degradacion y repeticion infinita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modos de razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B (este repositorio) | 8,2B densos | 32K nativos / 131K YaRN | Thinking y non-thinking en el mismo modelo | Apache 2.0 | Hub de HF (espejo Susan2019/Qwen3-8B) |
| Qwen3-8B (oficial) | 8,2B densos | 32K nativos / 131K YaRN | Thinking y non-thinking | Apache 2.0 | Hub de HF (Qwen/Qwen3-8B) |
| QwQ-32B | 32B densos | no disponible en el material | Solo razonamiento (thinking) | Apache 2.0 segun la comparacion de la model card | Hub de HF |
| Qwen2.5 instruct (7B-14B) | 7B-14B densos | no disponible en el material | Sin modo thinking dedicado | Apache 2.0 | Hub de HF |

La model card solo establece comparaciones cualitativas: Qwen3-8B supera a QwQ-32B en thinking mode y a Qwen2.5 instruct en non-thinking mode en matematicas, codigo y razonamiento logico. No se ofrecen cifras comparativas en la informacion disponible.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes y creado el 2026-12-30: es un espejo o derivado no verificado del modelo oficial; conviene comparar checksums con Qwen/Qwen3-8B antes de usarlo en produccion.
- La model card no detalla el proceso de fine-tuning aplicado por el autor del repositorio (datos, epocas, hiperparametros), por lo que el comportamiento frente al modelo base puede diferir de lo descrito en la documentacion oficial.
- Riesgo de alucinacion inherente a modelos de 8B en tareas de conocimiento factual; el modo thinking reduce pero no elimina este riesgo.
- En thinking mode la model card desaconseja explicitamente la decodificacion greedy por degradacion de rendimiento y repeticiones infinitas.
- El autor no publica la lista cerrada de idiomas ni evaluaciones por idioma; el soporte multilingue de 100+ idiomas es una declaracion de la model card no verificada en el repositorio.
- Licencia Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia del repositorio oficial Qwen/Qwen3-8B, no a un fichero propio; conviene revisar la licencia en el repositorio destino.
- Riesgo de sesgos sociales y culturales heredados de los datos de preentrenamiento; no se publica informacion sobre mitigaciones.
- Para contexto de 131.072 tokens es necesario activar YaRN manualmente; el contexto nativo sin configuracion adicional es de 32.768 tokens.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Susan2019/Qwen3-8B
- Modelo oficial de referencia: https://huggingface.co/Qwen/Qwen3-8B
- Licencia enlazada por la model card: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Documentacion de despliegue en SGLang: https://qwen.readthedocs.io/en/latest/deployment/sglang.html#thinking-non-thinking-modes
- Documentacion de despliegue en vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html#thinking-non-thinking-modes
- Chat web: https://chat.qwen.ai/
- Papers referenciados en los tags del Hub: arXiv:2309.00071 y arXiv:2505.09388
