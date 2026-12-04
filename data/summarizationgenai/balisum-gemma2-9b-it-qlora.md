# SummarizationGenAI/balisum-gemma2-9b-it-qlora

## Resumen

balisum-gemma2-9b-it-qlora es un adaptador QLoRA desarrollado por SummarizationGenAI para realizar peringkasan abstractivo (summarization) de textos en lengua balinesa. Se construye sobre el modelo base google/gemma-2-9b-it, un transformer decoder-only de 9.300 millones de parametros en su variante instruct, y anade un adaptador LoRA de rango 16 entrenado sobre una version del base cuantizada a 4 bits NF4.

El modelo resuelve un problema concreto y poco cubierto: la escasez de herramientas de procesamiento del lenguaje natural para el balines (codigo ISO `ban`), una lengua austronesia con recursos digitales limitados. El adaptador forma parte de una investigacion comparativa mas amplia que evalua varios modelos (IndoBART, IndoGPT, mT5-Small, Qwen2.5-1.5B, Llama-3.2-1B) sobre el mismo corpus de peringkasan en balines.

Es relevante para investigadores y desarrolladores que trabajen con lenguas de bajos recursos del archipielago indonesio, ya que demuestra que un ajuste fino parametro-eficiente sobre un modelo grande multilingue puede adaptarse a una tarea de generacion especifica con un coste de entrenamiento reducido (82,5 minutos en una Tesla T4). El repositorio solo contiene los pesos del adaptador (0,3 GB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal LM (Gemma 2), con adaptador LoRA |
| Parametros totales | 9.300 millones (modelo base); 54.018.048 parametros entrenables en el adaptador (0,58%) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia de entrenamiento (ringkasan maximo de 256 tokens); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | 4-bit NF4 con double quantization y compute dtype float16 (configuracion de entrenamiento y de carga recomendada) |
| Idiomas soportados | balines (`ban`), indonesio (`id`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base google/gemma-2-9b-it por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 2 9B Instruct, un transformer decoder-only. El ajuste se realizo con QLoRA: el base se carga en 4 bits NF4 con double quantization y compute dtype float16, y sobre el se entrenan modulos LoRA de rango 16, alpha 32 y dropout 0,05 en las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La perdida se calcula unicamente sobre los tokens del resumen, no sobre el prompt. Se usaron 3 epocas con early stopping (patience 2), batch efectivo de 16 (batch 1 con acumulacion de gradiente 16), learning rate 2e-4 con scheduler cosine y warmup del 5%, weight decay 0,01 y optimizador `paged_adamw_8bit`. El mejor checkpoint fue `checkpoint-44`, con eval loss de 2,3095.

El entrenamiento se ejecuto en una GPU Tesla T4 (15,6 GB, sin bf16 nativo, por lo que se uso fp16) durante aproximadamente 82,5 minutos. La longitud maxima de secuencia fue de 1024 tokens, con resumenes de hasta 256 tokens; los documentos mas largos se truncaron con una estrategia head+tail (70% de tokens del inicio y el resto del final). El corpus de entrenamiento contiene 339 documentos del BaliSummarization Dataset, con generos de folclore (176), noticias (155) y discursos (8); la validacion usa 49 documentos con 3 referencias cada uno (147 pares) y el test 29 documentos con 3 resumenes de referencia humanos. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de resumenes abstractivos en balines a partir de documentos de entrada.
- Procesamiento de texto en indonesio y balines, con prompt en indonesio segun el formato de chat del modelo base.
- Generacion de texto causal general heredada del base Gemma 2 9B Instruct (no especificamente evaluada en esta ficha).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.
- Generacion determinista recomendada (greedy, `num_beams=1`, `max_new_tokens=200`) para reproducir la evaluacion.

## Casos de uso

- Resumen automatico de noticias en balines: el adaptador puede condensar articulos periodisticos del corpus (genero Article_News) en resumenes de hasta 256 tokens, aprovechando el ajuste especifico sobre este dominio y el formato de prompt de entrenamiento.
- Sintesis de relatos folcloricos: para digitalizacion y catalogacion de patrimonio oral balines (genero Folklore), el modelo genera resumenes abstractivos que conservan el contenido narrativo, util en archivos y bibliotecas digitales.
- Resumen de discursos y transcripciones: aunque el corpus de discursos es reducido (8 documentos), el adaptador puede emplearse para condensar intervenciones publicas en balines, con la cautela de la baja representacion de este genero.
- Preservacion linguistica y educacion: generacion de resumenes de material didactico o literario en balines para plataformas de aprendizaje de la lengua, apoyandose en la capacidad multilingue del base.
- Investigacion en PLN de bajos recursos: el adaptador sirve como linea base reproducible para experimentos de peringkasan en balines, con hiperparametros y protocolo de evaluacion documentados.
- Prototipado de sistemas de resumen en produccion con recursos limitados: al ser un adaptador de 0,3 GB sobre un base cuantizado a 4 bits, puede desplegarse en GPUs de gama media, aunque con las limitaciones de contexto descritas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de test del BaliSummarization Dataset (29 documentos x 3 referencias), con ROUGE F1 tomando el maximo sobre las 3 referencias y promediado por documento:

| Metrica | Valor |
|---|---|
| ROUGE-1 (F1) | 0,4384 |
| ROUGE-2 (F1) | 0,2326 |
| ROUGE-L (F1) | 0,3500 |

No se han publicado en la informacion disponible resultados comparativos con los otros modelos de la investigacion (IndoBART, IndoGPT, mT5-Small, Qwen2.5-1.5B, Llama-3.2-1B) ni metricas de BLEU, chrF++, METEOR o BERTScore, aunque el protocolo de evaluacion las menciona.

## Requisitos de hardware

- VRAM estimada: el base de 9B en 4-bit NF4 ocupa aproximadamente 5-6 GB de pesos; con overhead de activaciones y cache KV para secuencias de 1024 tokens, se estima un consumo de 8-12 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 de 15,6 GB; para inferencia son adecuadas GPUs con al menos 12-16 GB de VRAM (RTX 4090, A100, H100, L4).
- Cabe en GPUs de consumo: si, en modelos con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) usando cuantizacion 4-bit.
- Opciones de despliegue: la model card documenta transformers + peft + bitsandbytes + accelerate. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; la carga via llama.cpp/Ollama requeriria conversion del adaptador, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: no se debe fusionar (merge) el adaptador sobre un base cuantizado a 4 bits; para una version fusionada hay que hacerlo sobre el base en precision completa.

## Comparativa con modelos similares

La informacion disponible menciona que el adaptador forma parte de un estudio comparativo con IndoBART, IndoGPT, mT5-Small, Qwen2.5-1.5B y Llama-3.2-1B, pero no se publican sus resultados ni especificaciones en la informacion proporcionada.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balisum-gemma2-9b-it-qlora | 9,3B (base) + 54M (adaptador) | 1024 tokens (entrenamiento) | Resumen abstractivo en balines | Gemma Terms of Use | Hugging Face (adaptador) |
| IndoBART | no disponible | no disponible | Resumen/generacion en indonesio | no disponible | no disponible |
| IndoGPT | no disponible | no disponible | Generacion en indonesio | no disponible | no disponible |
| mT5-Small | no disponible | no disponible | Multilingue | no disponible | no disponible |
| Qwen2.5-1.5B | no disponible | no disponible | Generacion general | no disponible | no disponible |
| Llama-3.2-1B | no disponible | no disponible | Generacion general | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador; es imprescindible cargar el base google/gemma-2-9b-it, que esta sujeto a aprobacion de los Gemma Terms of Use (modelo gated).
- El contexto de entrenamiento esta limitado a 1024 tokens; los documentos mas largos deben truncarse con estrategia head+tail (70% inicio, 30% final) para reproducir el comportamiento de entrenamiento.
- El corpus de entrenamiento es muy pequeno (339 documentos) y desequilibrado por genero (solo 8 discursos), lo que puede degradar el rendimiento en generos poco representados.
- Riesgo de alucinacion: al ser un modelo generativo ajustado sobre pocos datos, puede introducir contenido no presente en el documento original.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el base Gemma 2, puede arrastrar sesgos del corpus de preentrenamiento.
- Restricciones de licencia: uso comercial sujeto a los Gemma Terms of Use; la licencia del dataset BaliSummarization no esta especificada en la model card (campo vacio).
- No fusionar el adaptador sobre un base cuantizado a 4 bits; hacerlo sobre precision completa si se desea una version combinada.
- Los resultados de ROUGE son declarados por el autor y no estan verificados (`verified: false`).
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SummarizationGenAI/balisum-gemma2-9b-it-qlora
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Paper de referencia (arxiv:2408.00118): https://arxiv.org/abs/2408.00118
- No se han encontrado en la informacion disponible enlaces a repositorios de codigo, demos o blogs adicionales.
