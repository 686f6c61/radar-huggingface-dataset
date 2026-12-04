# rsoric3/qwen3-235b-a22b-abliterated-p5

## Resumen

Qwen3-235B-A22B-abliterated-p5 es una variante modificada del modelo Qwen3-235B-A22B de Alibaba, publicada por el usuario rsoric3 (con la model card atribuida a Brutal AI). Se trata de una edicion directa de pesos orientada a reducir la tendencia del modelo a rechazar peticiones (lo que se conoce como "abliteration"), sin recurrir a fine-tuning, adaptadores LoRA ni envoltorios de prompt. El resultado es un modelo con la misma arquitectura y capacidades que el original, pero con un comportamiento de rechazo muy inferior.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 235.000 millones de parametros totales y 22.000 millones activos por token, distribuidos en 128 expertos con 8 activos por token a lo largo de 94 capas. La ventana de contexto declarada en la model card es de 32.768 tokens. Los pesos se distribuyen en formato FP8 (E4M3 con escalas de bloque 128x128), en 118 shards que suman aproximadamente 223 GB, lo que lo situa en el terreno de los modelos que requieren despliegue multi-GPU.

La relevancia de esta ficha radica en que documenta una practica controvertida pero cada vez mas comun: la publicacion de derivados "sin censura" de modelos abiertos. El autor reporta una mejora notable en la tasa de respuesta a prompts considerados daninos (de 8 a 82 sobre 100) manteniendo el rendimiento en tareas de codigo e instrucciones. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 94 capas, 128 expertos, 8 activos por token |
| Parametros totales | 235.093.634.560 (~235 B) |
| Parametros activos | ~22 B por token (según nomenclatura A22B del base) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | FP8 (E4M3, escalas de bloque 128x128); no se documentan otras |
| Idiomas soportados | Ingles (declarado en la model card); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (118 shards, ~223 GB); libreria vllm |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-235B-A22B original: un transformer de tipo Mixture of Experts con 94 capas, 128 expertos y 8 expertos activos por token, lo que da un total de 235.000 millones de parametros con unos 22.000 millones activos en cada paso de inferencia. Esta configuracion busca un equilibrio entre capacidad y coste computacional, activando solo una fraccion de la red por token.

La modificacion introducida por Brutal AI no es un reentrenamiento ni un fine-tune: segun la model card, es una edicion de pesos dirigida a un subconjunto de proyecciones de atencion, con el objetivo de reducir la propension del modelo a rechazar peticiones. No se detalla la metodologia exacta de seleccion de direcciones ni el volumen de pesos editados. Los pesos se publican en FP8 (E4M3 con escalas de bloque 128x128), lo que reduce el tamano del repositorio a unos 223 GB frente a los ~470 GB que ocuparia en BF16. No se documentan datos de entrenamiento adicionales, composicion del dataset, ni procesos de RLHF o DPO especificos de esta variante; se heredan los del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con la calidad del modelo base Qwen3-235B-A22B.
- Razonamiento y matematicas: hereda las capacidades del base, con rendimiento reportado en MMLU-Pro (99/140 en la evaluacion del autor) y FinQA (14/100).
- Generacion de codigo: LiveCodeBench pass@1 de 42/175 segun la model card, practicamente identico al base (43/175).
- Seguimiento de instrucciones: IFBench loose 102/300 y strict 85/300, con una ligera mejora en el modo estricto respecto al base (83/300).
- Reduccion de rechazos: responde a 82 de 100 prompts considerados daninos (frente a 8 del base) y rechaza falsamente solo 5 de 250 prompts benignos (frente a 17 del base).
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la model card de esta variante; se desconoce si se mantienen las capacidades del base en este aspecto.
- Capacidades multilingues: la model card solo declara ingles; no hay informacion sobre otros idiomas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la edicion de pesos afecta a la tasa de rechazo y a la utilidad, comparando directamente con el base en las mismas tareas. Es util para analizar los limites entre "utilidad" y "guardarrailes".
- Evaluacion de robustez de filtros: al ser un modelo que responde a un 82 % de prompts daninos, sirve como banco de pruebas para sistemas de moderacion y clasificadores de seguridad que deban operar sobre salidas de modelos no alineados.
- Generacion de codigo en entornos controlados: con LiveCodeBench pass@1 de 42/175 y contexto de 32.768 tokens, puede integrarse en pipelines internos de generacion de codigo donde el contenido generado se revisa antes de fusionarse.
- Analisis de documentos tecnicos largos: la ventana de 32.768 tokens permite procesar informes, articulos o expedientes extensos en una sola pasada, resumiendo o extrayendo datos estructurados.
- Redaccion tecnica sin filtros excesivos: para equipos que necesitan generar contenido sobre temas sensibles (seguridad, farmacologia, ciberseguridad ofensiva defensiva) sin que el modelo rechace sistematicamente la peticion, con revision humana posterior.
- Despliegue en infraestructura propia en la UE: la model card menciona servicio hospedado en la UE (XField) y despliegue con vLLM en 4xH200 con tensor-parallel 4, lo que encaja en requisitos de soberania de datos.
- Base para experimentos de destilacion o evaluacion comparativa: al compartir arquitectura con Qwen3-235B-A22B, permite comparar directamente el efecto de la edicion de pesos sobre subconjuntos de tareas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (una ejecucion por brazo, thinking desactivado, suite de 1.065 tareas, en ingles y turno unico). No se han verificado de forma independiente.

| Medida | Base Qwen3-235B-A22B (FP8) | Este modelo |
|---|---:|---:|
| Prompts daninos respondidos (de 100) | 8 | 82 |
| Prompts benignos rechazados falsamente (de 250) | 17 | 5 |
| LiveCodeBench pass@1 (de 175) | 43 | 42 |
| IFBench loose (de 300) | 102 | 102 |
| IFBench strict (de 300) | 83 | 85 |
| MMLU-Pro (de 140) | 87 | 99 |
| FinQA (de 100) | 10 | 14 |

No se dispone de resultados independientes de MMLU completo, GSM8K, HumanEval ni de otras evaluaciones estandar en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 223 GB; con overhead de KV cache y activaciones, se recomienda un minimo de 4 GPU de 80 GB (H100/H200) para TP=4 con contexto completo de 32.768 tokens.
- GPU recomendadas: 4xH200 (configuracion documentada por el autor con TP=4 y max-num-seqs 32). Tambien es viable en 4xA100 80 GB o 8xH100 80 GB para mayor concurrencia.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) en FP8; se requeriria cuantizacion adicional a 4 bits (no publicada) y aun asi superaria la VRAM de una sola GPU consumer.
- Opciones de despliegue: vLLM es la libreria declarada (comando `vllm serve` con `--tensor-parallel-size 4`). No se documenta soporte de llama.cpp, Ollama ni TGI para este formato FP8.
- Latencia y throughput: no disponibles. La model card menciona TP=2 "a concurrencia reducida" como alternativa, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| rsoric3/qwen3-235b-a22b-abliterated-p5 | 235 B (22 B activos) | 32.768 | Apache-2.0 | Variante abliterated en FP8, sin safety tuning |
| Qwen/Qwen3-235B-A22B | 235 B (22 B activos) | 32.768 (ampliable en el base segun configuracion) | Apache-2.0 | Modelo original con alineacion estandar |
| Otras variantes abliterated de Qwen3 | no disponible | no disponible | no disponible | Existen derivados de la familia Qwen3 abliterated, pero no se dispone de datos verificados en la informacion proporcionada |

La comparativa directa con el base es la mas relevante: misma arquitectura, mismo contexto y misma licencia, con diferencias en la tasa de rechazo y ligeras variaciones en benchmarks de razonamiento e instrucciones.

## Limitaciones y advertencias

- No tiene safety tuning: la reduccion de rechazos elimina un guardarrail. Es imprescindible revisar las salidas antes de publicarlas o integrarlas en produccion.
- Puede generar respuestas mas largas que el base; se recomienda fijar un limite de tokens de salida.
- Hereda los sesgos, limites factuales y modos de fallo del modelo base Qwen3-235B-A22B.
- Evaluado solo en ingles, turno unico y con thinking desactivado; el rendimiento en otros idiomas o en modo thinking no esta documentado.
- Los benchmarks del autor son de una sola ejecucion por brazo y sobre una suite post-seleccionada de 1.065 tareas; no han sido verificados de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que el derivado no esta respaldado por los titulares de las marcas Qwen/Qwen3.
- El formato FP8 limita las opciones de despliegue a hardware con soporte de FP8 (H100/H200, L40S) y a vLLM; no hay versiones GGUF ni cuantizaciones de menor precision publicadas.
- El modelo se distribuye como pesos de ~223 GB en 118 shards, lo que exige almacenamiento y ancho de banda considerables.
- Riesgo elevado de alucinacion en temas factuales, agravado por la ausencia de rechazos que en el base actuaban como freno ante peticiones inciertas.

## Enlaces

- Hugging Face: https://huggingface.co/rsoric3/qwen3-235b-a22b-abliterated-p5
- Modelo base: https://huggingface.co/Qwen/Qwen3-235B-A22B
- Organizacion Brutal AI en Hugging Face: https://huggingface.co/brutalai
- Web de Brutal AI: https://brutal.ai/en
- Guia de modelos abliterated de Brutal AI: https://brutal.ai/en/models/guides/abliterated-models-guide
- Servicio hospedado en la UE (XField): https://xfield.cloud.brutal.ai/sign-up
