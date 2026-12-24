# zhyGuGu/Tacit-Qwen3-8B-r128

## Resumen

Tacit-Qwen3-8B-r128 es un conjunto de pesos de tipo LoRA (denominados `TacitWriter`) desarrollado por Xiaohongshu y el Georgia Institute of Technology que implementa el metodo Tacit descrito en el preprint arXiv:2612.23880. Su funcion no es generar texto por si mismo, sino actuar como compilador de documentos *forward-only*: transforma un documento en un estado latente de 37,8 MB (en BF16) que se inyecta como adaptador en el modelo base congelado `Qwen/Qwen3-8B`, de modo que este puede responder preguntas sobre el documento sin retener el texto original ni su cache KV.

Tecnicamente es un adaptador de rango r=128 con K=4 pasadas internas whitenizadas, entrenado mediante meta-aprendizaje y test-time training (sin retropropagacion durante la compilacion). El objetivo del metodo es la internalizacion eficiente de documentacion: una vez compilado, el estado por documento ocupa un tamano constante (37,8 MB) independientemente de que el documento alcance 60.000 tokens o mas, lo que lo hace util para escenarios de contexto largo donde mantener el prompt completo es costoso en memoria.

Es relevante porque propone una alternativa "forward-only" al prompt stuffing y al fine-tuning por documento: los pesos compartidos del escritor son 605 MB en BF16 y se cargan una sola vez, mientras que el pico de memoria de compilacion en una H800 para documentos de hasta 60K tokens es de 19,7 GiB. El modelo esta liberado bajo licencia MIT (el base model Qwen3-8B sigue bajo Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (TacitWriter) de rango r=128 y K=4 pasadas internas whitenizadas sobre un host Qwen3-8B congelado; mecanismo forward-only con test-time training |
| Parametros totales | no disponible (pesos del adaptador: 605,0 MB en BF16; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Documentos de hasta 60K+ tokens reportados en la evaluacion; longitud de contexto nativa del host Qwen3-8B no detallada en la ficha |
| Tipos de cuantizacion | no disponible (pesos del adaptador publicados en BF16) |
| Idiomas soportados | no disponibles (heredados del host Qwen3-8B) |
| Licencia | MIT (base model Qwen/Qwen3-8B bajo Apache-2.0) |
| Formato de pesos | safetensors (`model.safetensors`, 605,0 MB) + `tacit_config.json` (formato `tacit_writer_v1`) |

## Arquitectura y entrenamiento

El adaptador TacitWriter se carga en paralelo a un Qwen3-8B congelado con el modo *thinking* deshabilitado. En lugar de actualizar los pesos del host, el escritor ejecuta K=4 pasadas internas con matrices whitenizadas para transformar el documento de entrada en un estado adaptativo latente de 37,8 MB (BF16) que permanece constante aunque el documento supere los 60.000 tokens. Toda la compilacion es forward-only: no hay retropropagacion en tiempo de inferencia.

El entrenamiento sigue un esquema de meta-aprendizaje y test-time training sobre gradientes pobres, segun el titulo del articulo (*Learning to Learn from a Poor Gradient for Forward-Only Document Internalization*). El articulo es co-autorado por Xiaohongshu y Georgia Institute of Technology. Los detalles sobre composicion del dataset, numero total de tokens de entrenamiento u optimizador no estan disponibles en la informacion proporcionada. Las metricas reportadas en la model card (F1 y una metrica llamada *Binding*) figuran en la seccion de benchmarks.

## Capacidades

- Compilacion de documentos en un estado latente sin retropropagacion, apta para documentos de hasta 60K+ tokens.
- Preguntas y respuestas sobre documentos compilados sin retener el texto ni su cache KV.
- Evaluacion en dominios in-domain, cross-domain y LongBench zero-shot (metricas reportadas en la ficha).
- Integracion con el ecosistema Hugging Face y PyTorch; requiere el paquete `tacit` del repositorio oficial para cargar el adaptador.
- Modo *thinking* de Qwen3 explicitamente deshabilitado en el host durante la inferencia.

## Casos de uso

- Analisis de contratos legales: compilar documentos extensos con `TacitCompiler.compile_document` y responder preguntas puntuales sin mantener el texto completo en el contexto, aprovechando que el estado por documento ocupa 37,8 MB constantes.
- Atencion al cliente sobre bases de conocimiento: pre-compilar manuales o politicas internas y reutilizar el adaptador resultante en turnos sucesivos sin emitir la documentacion en cada peticion.
- Procesamiento de informes financieros anuales: compilar reportes de decenas de miles de tokens en una unica pasada forward y consultar cifras concretas mediante `render_query` en modo `qa_compiled`.
- Analisis de literatura tecnica o papers: compilar articulos large-scale para extraer datos especificos con un estado latente pequeno y persistente.
- Pipelines de auditoria documental: almacenar estados compilados (37,8 MB) como "huellas" consultables de cada documento, lo que reduce el coste de almacenamiento frente a guardar prompts completos.
- Investigacion en internalizacion de contexto: el adaptador sirve como referencia reproducible para estudiar meta-aprendizaje forward-only y test-time training sobre un host Qwen3-8B.
- Escenarios de privacidad: al no conservar ni el texto ni el KV cache, el estado compilado actua como representacion latente que reduce la exposicion de documentos originales en logs.

## Benchmarks y rendimiento

Los resultados reportados en la model card son metricas propias del metodo (F1 y *Binding*); no se han publicado en la informacion disponible resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Evaluacion | F1 | Binding |
|---|---|---|
| In-Domain Val | 53,60 | 35,15 |
| In-Domain Test | 51,01 | 35,44 |
| LongBench Zero-Shot | 24,31 | 8,93 |
| Cross-Domain Zero-Shot | 40,82 | 31,61 |
| Media 4 benchmarks | 42,43 | 27,78 |

## Requisitos de hardware

- VRAM del adaptador: 605,0 MB en BF16 para los pesos compartidos del TacitWriter.
- Estado por documento: 37,8 MB en BF16, constante hasta 60K+ tokens.
- Pico de memoria de compilacion: 19,7 GiB en una H800 para documentos de hasta 60K tokens (dato del autor).
- Requiere adicionalmente cargar el host Qwen3-8B completo en BF16 en GPU, por lo que el total de VRAM excede el pico de compilacion del adaptador.
- GPU recomendadas: H800 (medida por el autor). GPU consumer no verificadas en la informacion disponible; el host Qwen3-8B en BF16 no cabe en GPUs consumer de 24 GB sin cuantizacion, y el adaptador se distribuye en BF16.
- Opciones de despliegue: libreria `tacit` + `transformers` + `torch` segun el quickstart del repositorio oficial. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tacit-Qwen3-8B-r128 | Adaptador 605 MB sobre Qwen3-8B (BF16) | Documentos 60K+ tok | Forward-only compilation | MIT | Hugging Face + repo GitHub |
| Qwen/Qwen3-8B (base) | 8B | No disponible | Prompt stuffing / fine-tuning estandar | Apache-2.0 | Hugging Face |
| no disponible | | | | | |

No se dispone en la informacion proporcionada de modelos comparables especificos para internalizacion forward-only de documentos; la comparativa queda limitada al host de referencia.

## Limitaciones y advertencias

- El resultado LongBench zero-shot es significativamente inferior al in-domain (F1 24,31 frente a 53,60), lo que sugiere degradacion fuera de dominio.
- El modo *thinking* de Qwen3 queda deshabilitado, por lo que se pierde la capacidad de razonamiento explicito del host.
- Requiere cargar el paquete `tacit` del repositorio oficial para la inferencia; no funciona como un adapter LoRA PEFT convencional en el flujo estandar de `transformers`.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM mas alla de lo declarado en la ficha.
- Riesgo de alucinacion inherente al modelo base Qwen3-8B, agravado por la compresion a un estado latente de 37,8 MB: la fidelidad de la respuesta depende de que la informacion superficial del documento quede codificada en el adaptador.
- Licencia MIT en los pesos del adaptador, pero el uso del base model Qwen3-8B queda sujeto a Apache-2.0; revisar condiciones de atribucion en produccion.
- Modelo recien publicado (diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia comunitaria de robustez.
- Idiomas soportados no especificados en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/zhyGuGu/Tacit-Qwen3-8B-r128
- Repositorio de codigo: https://github.com/zhyGuGu/Tacit
- Paper (arXiv): https://arxiv.org/abs/2612.23880
- Paper (PDF): https://arxiv.org/pdf/2612.23880
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
