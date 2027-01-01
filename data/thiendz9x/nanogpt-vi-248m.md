# ThienDz9x/nanogpt-vi-248m

## Resumen

nanoGPT-vi-248m es un modelo de lenguaje causal de 248 millones de parametros entrenado desde cero con la implementacion nanoGPT, orientado a vietnamita e ingles y con un ajuste especifico para resumen de noticias en vietnamita. Lo publica el usuario ThienDz9x en Hugging Face bajo la etiqueta de tarea `summarization`, con pesos en formato PyTorch (`bfloat16`) y un tokenizador Byte-Level BPE propio de 32.768 entradas. Su arquitectura es un transformer decodificador clasico con 17 capas, 16 cabezas de atencion, dimension de embedding de 1.024 y una longitud de contexto de 512 tokens. El repositorio, de 1,7 GB, incluye tres checkpoints listos para inferencia: uno preentrenado, uno con SFT general y otro con SFT especifico de resumen.

El interes practico del modelo radica en su caracter reproducible y ligero: al ser un nanoGPT de 248M, se puede ejecutar en GPU de consumo y sirve como base para experimentacion con lenguas de bajos recursos como el vietnamita. No obstante, la ficha publica muy poca informacion sobre composicion del dataset, licencia y evaluacion, por lo que debe tratarse como un modelo experimental y no como un sistema listo para produccion.

No es un modelo MoE ni emplea tecnicas avanzadas como atencion lineal o decodificacion especulativa segun la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador causal (nanoGPT) |
| Parametros totales | 248M (n_layer=17, n_head=16, n_embd=1024) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (block_size=512) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en `bfloat16`) |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`ckpt_infer.pt`, `bfloat16`); tokenizer en `tokenizer.json` y `meta.pkl` |
| Vocabulario | 32.768 tokens (Byte-Level BPE, `<|endoftext|>` = ID 0) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT estandar implementada por nanoGPT: 17 bloques transformadores con atencion causal, 16 cabezas por bloque y embeddings de 1.024 dimensiones. El tokenizador es un Byte-Level BPE entrenado ad hoc con 32.768 entradas, lo que da al modelo una representacion razonablemente compacta para vietnamita (escritura latina con diacriticos) e ingles. La ventana de contexto es de 512 tokens, lo cual limita tareas que requieran documentos largos.

El autor indica entrenamiento desde cero sobre datos de Wikipedia en vietnamita e ingles, articulos de noticias y datasets de SFT, pero no especifica el numero total de tokens, la mezcla exacta de los datasets, ni el detalle del proceso de SFT. Se han liberado tres checkpoints: el preentrenado (`out-250m-v1`, 49.000 iteraciones, `best_val_loss=2.2000`), uno con SFT general (`out-250m-sft-v1`, `best_val_loss=1.6743`) y uno con SFT de resumen de noticias en vietnamita (`out-250m-sft-summary`, `best_val_loss=1.9081`). No hay informacion sobre RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto causal en vietnamita e ingles.
- Resumen de texto, especialmente resumen de noticias en vietnamita segun el checkpoint `sft-summary`.
- Continuacion de texto y generacion de articulos a partir de un prompt.
- Conversacion basica tras el SFT general (no hay documentacion detallada de formato de instrucciones).
- No hay soporte documentado de tool calling / function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- No hay capacidades de vision, audio ni modo "thinking".
- El autor publica 8.805 resumenes generados sobre el conjunto de test en `exports/summaries_jsonl/`, que pueden servir como referencia de salida.

## Casos de uso

- Resumen de noticias en vietnamita: usar el checkpoint `sft-summary` para abreviar articulos individuales de hasta 512 tokens; es el caso para el que fue ajustado explicitamente y el que mayor calidad relativa deberia ofrecer.
- Experimentacion academica con lenguas de bajos recursos: base ligera (248M) para estudiar el efecto de la cantidad de datos y del SFT en vietnamita, sin requerir un cluster grande.
- Fine-tuning propio: reentrenar el checkpoint preentrenado sobre dominios concretos (legal, sanitario, e-commerce) dado que el modelo cabe en GPU de consumo.
- Prototipado de pipelines de generacion de texto bilingue vi/en en entornos de desarrollo con presupuesto bajo.
- Evaluacion comparativa de tokenizadores BPE sobre vietnamita frente a otros modelos, reutilizando el tokenizer liberado.
- Generacion de resumenes cortos en un sistema de agregacion de noticias donde cada noticia se procesa de forma independiente y la ventana de 512 tokens es suficiente.
- Demo educativa: reproducir el pipeline completo de nanoGPT (preentrenamiento, SFT, exportacion a `bfloat16`) y usar los checkpoints como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se proporcionan perdidas de validacion del proceso de entrenamiento (`best_val_loss` de 2,2000 en preentrenamiento, 1,6743 en SFT general y 1,9081 en SFT de resumen), que no son directamente comparables con metricas estandar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-0,6 GB en `bfloat16` (248M x 2 bytes) para pesos, mas el overhead de KV cache y activaciones; alrededor de 1-1,5 GB para el proceso completo a 512 tokens de contexto.
- En cuantizacion de 4 bits el peso cae aproximadamente a 150-200 MB, aunque el repositorio solo distribuye pesos en `bfloat16` y no documenta recetas de cuantizacion.
- GPU recomendadas: cualquier GPU moderna con 2 GB o mas de VRAM; cabe holgadamente en RTX 3060, RTX 4070, RTX 4090, A100, H100 entre otras.
- Cabe en GPU de consumo: si, y tambien en CPU para inferencia puntual (latencia mayor).
- Opciones de despliegue: PyTorch directo es lo documentado; al distribuir `tokenizer.json` y pesos `bfloat16`, se puede adaptar a `llama.cpp` o `vLLM` mediante conversion, aunque no hay conversiones oficiales publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThienDz9x/nanogpt-vi-248m | 248M | 512 tokens | vi, en | No disponible | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| GPT-2 124M / 355M | 124M / 355M | 1.024 tokens | principalmente en | MIT / abierta | Ampliamente disponible |
| VinAI PhoGPT | 4B | 2.048 tokens | vi, en | Restringida (PhoGPT License) | Hugging Face |
| VietAI / otros modelos vi pequenos | diverso | diverso | vi | diverso | diverso |

Los comparables directos no estan bien documentados en la informacion disponible; se listan como referencia general de la categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede usar comercialmente con seguridad juridica hasta que el autor la explicite.
- Ventana de contexto muy limitada (512 tokens), insuficiente para documentos largos o conversaciones extensas.
- Modelo de 248M entrenado desde cero: calidad linguistica y factual por debajo de modelos preentrenados de mayor escala; riesgo alto de alucinacion.
- No se documenta la composicion del dataset ni el proceso de filtrado, por lo que los sesgos de Wikipedia y noticias no estan caracterizados.
- No hay evaluacion publicada con benchmarks; no se recomienda su uso en produccion sin evaluacion propia.
- No hay soporte documentado de tool calling ni de agentes.
- El checkpoint de resumen esta especializado en noticias en vietnamita; su rendimiento en otros dominios o en ingles es desconocido.
- El autor publica 8.805 resumenes generados en `exports/summaries_jsonl/` sin verificar, lo que conviene auditar antes de reutilizarlos.

## Enlaces

- Hugging Face: https://huggingface.co/ThienDz9x/nanogpt-vi-248m
- NanoGPT (repo de referencia): https://github.com/karpathy/nanoGPT
