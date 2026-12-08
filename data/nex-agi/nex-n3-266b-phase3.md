# nex-agi/Nex-N3-266B-Phase3

## Resumen

Nex N3-266B-Phase3 es un checkpoint base de tipo pre-annealing perteneciente a la familia Nex N3-266B-Base, desarrollada por el Shanghai Innovation Institute (SII). Se trata de un modelo de lenguaje de arquitectura transformer con mezcla de expertos (MoE) de 265.400 millones de parametros totales y 13.800 millones de parametros activos por token. El checkpoint se captura al final de la Fase 3 de preentrenamiento, tras 15,4 billones de tokens con tasa de aprendizaje constante (7,5T a 64K de contexto, 4,9T a 256K y 3,0T a 1M).

Su relevancia reside en que no se ha aplicado la decaida de la tasa de aprendizaje (se mantiene constante en 5e-4), lo que lo hace especialmente adecuado para preentrenamiento continuado con annealing personalizado sobre dominios concretos: los datos de dominio mezclados en la fase de decaida reciben el mayor peso efectivo. Para post-entrenamiento directo (SFT o RL) o evaluacion sin CPT de dominio, el autor recomienda usar el checkpoint post-annealing `nex-agi/Nex-N3-266B-Base` (15,8T tokens).

El modelo soporta una ventana de contexto de 1.048.576 tokens (1M) y emplea atencion dispersa con un indexador aprendido, lo que lo situa en la categoria de modelos de contexto ultralargo con eficiencia computacional. Los idiomas declarados son ingles y chino, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`NexN3ForCausalLM`, `model_type` `nex_n3`) con atencion dispersa (CSA/HCA) e indexador aprendido |
| Parametros totales | 265.432.180.897 (265,4B) |
| Parametros activos | 13,8B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con `custom_code` (`trust_remote_code=True`) |

Otras especificaciones tecnicas:

| Parametro | Valor |
|---|---|
| Etapa del checkpoint | Final de Fase 3 (pre-annealing, LR constante 5e-4) |
| Tokens de preentrenamiento acumulados | 15,4T (7,5T @ 64K + 4,9T @ 256K + 3,0T @ 1M) |
| Capas del transformer | 43 (3 densas SwiGLU + 40 MoE) |
| Hidden size | 4.096 |
| FFN intermedio (densa / experto) | 14.336 / 2.048 |
| Expertos por capa MoE | 256 enrutados (6 activos) + 1 compartido |
| Patron de atencion | 2 SWA (ventana 128), luego alternancia de 21 CSA / 20 HCA |
| Cabezas de atencion / dim de cabeza | 64 / 512 (Q LoRA rank 1.024, 8 grupos de salida / LoRA rank 1.024) |
| Indexador aprendido | 64 cabezas, dim de cabeza 128, top-512 |
| Conexion residual | Identity HC (tasa de expansion 4) |
| Activacion / normalizacion | SwiGLU / RMSNorm |
| Tamano de vocabulario | 129.280 |
| Dtype de pesos | BF16 |
| Tamano del repo | 531,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 43 capas: 3 capas densas con SwiGLU y 40 capas de mezcla de expertos. Cada capa MoE contiene 256 expertos enrutados de los que se activan 6 por token, mas 1 experto compartido, con un tamano intermedio de experto de 2.048 y hidden size de 4.096. El mecanismo de atencion combina dos capas iniciales de atencion de ventana deslizante (SWA, ventana de 128) seguidas de una alternancia de 21 capas CSA y 20 capas HCA, apoyadas en un indexador aprendido de 64 cabezas (dim de cabeza 128, seleccion top-512). Esta combinacion de atencion dispersa con indexador aprendido es la innovacion tecnica central para sostener contexto de 1M tokens con coste subcuadratico. La conexion residual usa Identity HC con tasa de expansion 4, y la normalizacion es RMSNorm.

El entrenamiento se realizo en tres fases de contexto creciente con tasa de aprendizaje constante de 5e-4: 7,5T tokens a 64K, 4,9T a 256K y 3,0T a 1M, sumando 15,4T tokens. La receta de CPT y annealing recomendada por el autor emplea precision mixta BF16 (reducciones de gradiente y router en FP32), estado de optimizador fresco, batch global de 64 secuencias empaquetadas de 1M tokens por paso (~64M tokens/paso) con enmascaramiento de atencion inter-documento y empaquetado consciente de longitud (ventana 32). El optimizador es Muon (5 iteraciones Newton-Schulz, momento Nesterov 0,95) sobre pesos FFN/expertos y proyecciones de atencion seleccionadas (wq_a, wq_b, wkv, compressor.wkv, wo_a), y AdamW (β1=0,9, β2=0,95) sobre el resto (wo_b, indexador, embeddings, router, normas). La tasa de aprendizaje pico del modelo principal es 5e-5 (hasta 5e-4 al replicar el annealing completo desde Fase 3), con 10% de warmup y decaida coseno hasta el 10% del pico; weight decay 0,1 y clipping de gradiente separado a 1,0. Las perdidas auxiliares incluyen KL del indexador con coeficiente 1,0 (entrada y objetivo detachados), perdida de balanceo de carga 0 y `z`-loss del router 0.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento de contexto ultralargo: ventana de 1M tokens apta para documentos extensos, repositorios de codigo o historiales completos.
- Capacidad base de codigo, matematicas y razonamiento general (heredada del preentrenamiento; el autor remite al checkpoint post-annealing para resultados completos de evaluacion).
- Soporte de preentrenamiento continuado y annealing personalizado sobre dominios (recipe documentada).
- No es un modelo instruido: no incluye SFT ni RLHF aplicados, por lo que no soporta de forma nativa tool calling, function calling ni comportamiento de agente multi-paso.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Preentrenamiento continuado en dominio: el caso de uso principal del checkpoint. Se parte de los pesos pre-annealing y se aplica annealing con corpus propio (legal, medico, financiero, codigo interno), aprovechando que los datos de dominio en la fase de decaida reciben el mayor peso efectivo. El autor documenta la receta completa de optimizadores y tasas.
- Modelo base para investigacion en atencion dispersa: permite estudiar el comportamiento del indexador aprendido y de las capas CSA/HCA a 1M de contexto sin partir de cero, con 15,4T tokens ya consumidos.
- Base para SFT y RL propios: equipos que quieran controlar el post-entrenamiento pueden aplicar su propio annealing y luego SFT/RL sobre el resultado, en lugar de partir del checkpoint post-annealing del autor.
- Analisis de documentos de contexto ultralargo: clasificacion, resumen o extraccion sobre libros completos, expedientes o bases de codigo de hasta 1M tokens en una sola pasada.
- Generacion y completado de codigo en pipelines internos: el modelo base puede adaptarse con SFT a tareas de autocompletado o generacion de tests sobre repositorios que quepan en contexto.
- Investigacion comparativa de recetas de annealing: el par Phase3/Base permite aislar el efecto del annealing (400B tokens adicionales a 1M de contexto) manteniendo el resto de la receta fija.
- Entrenamiento de modelos derivados con licencia permisiva: la licencia Apache 2.0 facilita la distribucion de derivados en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card de `nex-agi/Nex-N3-266B-Base` y a las secciones 5 y 6 del informe tecnico para los resultados completos de evaluacion y los protocolos de cribado de contaminacion. Al ser un checkpoint pre-annealing, sus resultados no serian directamente comparables con los del modelo post-annealing.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 531 GB solo para pesos (265,4B parametros x 2 bytes), mas cache KV para contexto de 1M, que puede ser muy elevado pese a la atencion dispersa. No cabe en ninguna GPU consumer.
- Cuantizacion: no se publican pesos GGUF ni AWQ/GPTQ oficiales; la conversion a 8 bits o 4 bits requeriria herramientas externas y verificacion de compatibilidad con `custom_code`.
- GPU recomendadas: para BF16 se requiere un nodo multi-GPU (varias H100 80GB o A100 80GB, del orden de 8 unidades solo para pesos, mas margen para cache y activaciones). Para contexto corto y cuantizacion agresiva, teoricamente posible en configuraciones multi-GPU de gama alta, no verificado.
- Cabe en GPU consumer: no en BF16; con cuantizacion a 4 bits el peso rondaria los 130-140 GB, aun fuera de una sola RTX 4090 (24 GB) y solo viable en configuraciones multi-GPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y un build que soporte `NexN3ForCausalLM`. Soporte en vLLM, TGI, llama.cpp u Ollama: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nex N3-266B-Phase3 | 265,4B / 13,8B | 1M | Apache 2.0 | Pre-annealing, para CPT con annealing propio |
| Nex N3-266B-Base | 265,4B / 13,8B | 1M | Apache 2.0 | Post-annealing (15,8T tokens), recomendado para SFT/RL y evaluacion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la informacion proporcionada |

La unica comparacion directa disponible es con el propio checkpoint post-annealing de la familia, que anade 400B tokens de annealing a 1M de contexto sobre la misma arquitectura.

## Limitaciones y advertencias

- No es un modelo instruido: no ha recibido SFT ni RLHF, por lo que no responde de forma fiable a instrucciones ni sigue formatos de chat sin post-entrenamiento adicional.
- No apto para uso directo en produccion conversacional: el autor lo posiciona explicitamente como base para CPT/annealing, no para despliegue final.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente con datos en ingles y chino, es previsible un sesgo hacia ambas culturas y una cobertura limitada de otras lenguas.
- Riesgo de alucinacion: inherente a un modelo base sin alineacion; no se han publicado evaluaciones de factualidad.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y derivados, pero el modelo depende de `custom_code` (`trust_remote_code=True`), lo que implica ejecutar codigo del autor en el entorno de carga.
- Requisito de runtime: la carga completa exige un build de `transformers` o runtime que soporte `NexN3ForCausalLM`; no hay garantia de soporte en frameworks de inferencia habituales.
- Coste de contexto: aunque la atencion es dispersa, el cache KV a 1M de tokens sigue siendo muy elevado y condiciona el hardware.
- Fecha de publicacion: el repositorio figura creado el 2026-12-06, sin descargas ni likes registrados en el momento de la consulta.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/nex-agi/Nex-N3-266B-Phase3
- Hugging Face (checkpoint post-annealing): https://huggingface.co/nex-agi/Nex-N3-266B-Base
- GitHub del proyecto: https://github.com/sii-nex/Nex-N3-266B-Base
- Informe tecnico (PDF): https://github.com/sii-nex/Nex-N3-266B-Base/tree/main/report.pdf
- Dataset de preentrenamiento: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-PretrainData
- Dataset Tiny-SFT de evaluacion: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-Tiny-SFT
- Space interactivo (L0 a L5 Evolution Explorer): https://huggingface.co/spaces/nex-agi/Nex-N3-266B-Base-PretrainData
