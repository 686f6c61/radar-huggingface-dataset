# ridloabelian/nusarag-qwen3-reranker-0.6b

## Resumen

NusaRAG-Qwen3-Reranker-0.6B es un modelo de reranking (cross-encoder) especializado en recuperacion aumentada por generacion (RAG) para indonesio y lenguas regionales de Indonesia. Lo desarrolla el usuario ridloabelian y parte del modelo base Qwen/Qwen3-Reranker-0.6B de Alibaba, sobre el que aplica un ajuste fino con LoRA en FP16. Su proposito es reordenar candidatos recuperados por un bi-encoder de primera etapa en pipelines RAG asimetricos, donde las consultas son coloquiales (slang de WhatsApp, mezcla de codigos, jerga regional) y los documentos son formales (textos regulatorios, articulos administrativos).

El modelo resuelve un problema concreto: los rerankers genericos y los modelos multilingues no ajustados rinden mal ante la brecha de registro entre consulta y documento en indonesio. Con 595 millones de parametros, contexto de hasta 32K tokens y licencia Apache-2.0, se posiciona como una alternativa ligera y desplegable en infraestructura modesta frente a rerankers de mayor tamano.

La relevancia actual radica en que el ecosistema RAG en indonesio carece de rerankers ajustados a dominios regulatorios y a lenguaje coloquial. Este modelo cubre ese hueco con pesos fusionados en FP16, un adaptador LoRA independiente y un script de inferencia de referencia en dos modos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) adaptado como cross-encoder con cabeza de clasificacion yes/no |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (presupuesto de evaluacion de 1.536 tokens para los modelos Qwen3) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; el modelo base admite cuantizacion estandar GGUF/AWQ pero no se documenta en esta ficha) |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), ms (malayo), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 1,19 GB) y adaptador LoRA en formato peft (lora_adapter, ~40,4 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Reranker-0.6B, un transformer decoder-only de Qwen convertido en cross-encoder: recibe un par consulta-documento y produce una puntuacion de relevancia mediante una cabeza de clasificacion binaria yes/no. El ajuste fino se realiza con LoRA nativo en FP16 con r=16 y lora_alpha=32 sobre todas las proyecciones lineales de atencion y MLP. La perdida combina Pairwise Margin con Cross-Entropy calibrada sobre las probabilidades yes/no. El entrenamiento usa 3.200 pares con negativos duros: 2.200 del dataset ridloabelian/nusarag-bench (que incluye trampas regulatorias de contexto largo) y 1.000 de TyDiQA-ID sin fuga de datos. Los adaptadores se fusionan sin perdida en FP32 sobre CPU mediante merge_and_unload().

Una innovacion destacable es el diseno instruction-aware: el modelo acepta una instruccion en el prompt (incluida una variante en indonesio con etiqueta Instruct) que condiciona el reranking segun la tarea. Ademas, el repositorio incluye un modo de inferencia con logits_to_keep=1 y use_cache=False que reduce a la mitad la memoria de activaciones y la latencia. Se verifico que la diferencia maxima absoluta entre la salida del CrossEncoder y las probabilidades softmax crudas del CausalLM es de 0,001239, lo que garantiza consistencia entre ambos modos de uso.

## Capacidades

- Reranking de pares consulta-documento en modo cross-encoder, con puntuacion calibrada mediante sigmoide.
- Manejo de contexto largo: ventana de hasta 32K tokens, con evaluacion especifica en trampas de aguja en documentos de 800 palabras.
- Soporte de instrucciones (instruction-aware): el prompt puede incluir una directiva que modifica el criterio de relevancia.
- Multilingue en indonesio, javanés, sundanés, malayo e ingles.
- Robustez ante lenguaje coloquial: slang de WhatsApp, mezcla de codigos y jerga regional.
- Integracion con SentenceTransformers v5 mediante LogitScore y con la clase CrossEncoder.
- Compatibilidad con transformers puro usando logits_to_keep=1.
- Adaptador LoRA independiente cargable con peft sobre el modelo base.
- No soporta tool calling, agentes ni vision; su unica funcion es el ranking de texto.

## Casos de uso

- Atencion al cliente automatizada sobre normativa de seguros de salud: el modelo reordena fragmentos de polizas y reglamentos ante consultas coloquiales de usuarios (por ejemplo, sobre urgencias con afiliacion inactiva), gracias a su entrenamiento con trampas regulatorias y jerga de WhatsApp.
- Busqueda en bases de conocimiento regulatorias: en pipelines RAG de entidades publicas o aseguradoras, reordena los 20 candidatos recuperados por el bi-encoder de primera etapa para que el LLM generador reciba los pasajes mas relevantes.
- Asistencia legal y administrativa en indonesio: consultas de ciudadanos redactadas en lenguaje informal contra articulos formales, donde el modelo aprovecha su capacidad de manejar la asimetria de registro.
- Soporte multilingue regional: consultas en javanés, sundanés o malayo contra documentos en indonesio estandar, con cobertura de las cinco lenguas declaradas.
- RAG sobre documentacion tecnica extensa: con contexto de 32K tokens, puede puntuar pasajes largos dentro de manuales o contratos, aunque el autor recomienda fusionar Stage-1 y Stage-2 (Reciprocal Rank Fusion o interpolacion ponderada) para documentos muy largos.
- Filtrado de resultados en motores de busqueda internos: reduccion de falsos positivos en la recuperacion de articulos normativos, elevando el Recall@10 del 63,0 % al 91,4 % frente al reranker indonesio popular madebyaris/rerank-indonesia.
- Evaluacion y monitorizacion de pipelines RAG: al publicar el autor un benchmark reproducible (nusarag-bench) con pools de candidatos fijos, sirve como componente de referencia para comparar configuraciones de recuperacion.

## Benchmarks y rendimiento

Evaluacion Stage-2 retrieve-then-rerank sobre los mismos pools Top-20 de Stage-1 (bi-encoder nusarag-mmbert-embed-onnx INT8 ONNX 384d), presupuesto de 1.536 tokens para modelos Qwen3 y techo de 512 tokens para madebyaris/rerank-indonesia. Se muestra nDCG@10 y, entre parentesis, Recall@1 / Recall@10 cuando esta disponible.

| Reranker | test_asymmetric_slang (n=500, techo R@20=0,968) | test_regional_codemix (n=500, techo R@20=0,968) | test_long_context_traps (n=300, techo R@20=0,8667) | tydiqa_id_validation (n=565, techo R@20=0,9841) |
|---|---|---|---|---|
| Stage-1 ONNX 384d (sin rerank) | 0,8190 (0,6820 R@1) | 0,8240 (0,6840 R@1) | 0,6952 (0,7163 d256) | 0,9396 (0,8903 R@1) |
| madebyaris/rerank-indonesia (512) | 0,5774 (0,4220 R@1) | 0,3599 (0,2000 R@1) | 0,4465 (0,1600 R@1 / 0,8000 R@10) | 0,9703 (0,9522 R@1) |
| Qwen3-Reranker-0.6B sin ajustar | 0,9039 (0,8420 R@1 / 0,9540 R@10) | 0,8921 (0,8180 R@1 / 0,9560 R@10) | 0,3644 (0,0833 R@1 / 0,7367 R@10) | 0,9757 (0,9664 R@1 / 0,9823 R@10) |
| NusaRAG-Qwen3-Reranker-0.6B (FP16 fusionado) | 0,8534 (0,7980 R@1 / 0,9140 R@10) | 0,8553 (0,8000 R@1 / 0,9140 R@10) | 0,4433 (0,8433 R@10) | 0,9759 (0,9646 R@1 / 0,9841 R@10 = 100 % del techo) |

El autor documenta explicitamente el compromiso: frente al Qwen3 sin ajustar, el modelo gana +0,0789 nDCG@10 en trampas de contexto largo y alcanza el 100 % del techo de recuperacion en TyDiQA-ID, pero pierde entre 0,0368 y 0,0505 nDCG@10 en pares coloquiales cortos con la instruccion por defecto en ingles. Frente a madebyaris/rerank-indonesia gana +0,2760 nDCG@10 en slang de WhatsApp y +0,4954 en consultas regionales con mezcla de codigos, elevando el Recall@10 del 63,0 % al 91,4 %.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,2 GB para los pesos, mas activaciones; con logits_to_keep=1 y use_cache=False el consumo total se mantiene por debajo de 3-4 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en entornos de servidor, A100, H100 o L4 para alto throughput.
- Cabe en GPU consumer: si, en todas las tarjetas con 6 GB o mas; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: sentence-transformers CrossEncoder, transformers puro, peft para el adaptador LoRA, y servidores de inferencia compatibles con transformers (vLLM y TGI no estan documentados para este modelo en la informacion disponible).
- Latencia y throughput: no se publican cifras concretas; el autor indica que logits_to_keep=1 con use_cache=False reduce a la mitad la memoria de activaciones y la latencia respecto al modo estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 slang / regional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaRAG-Qwen3-Reranker-0.6B | 595,8 M | 32K (evaluado a 1.536) | 0,8534 / 0,8553 | Apache-2.0 | Hugging Face |
| Qwen3-Reranker-0.6B (sin ajustar) | 595,8 M | 32K | 0,9039 / 0,8921 | Apache-2.0 | Hugging Face |
| madebyaris/rerank-indonesia | no disponible | 512 tokens | 0,5774 / 0,3599 | no disponible | Hugging Face |
| Stage-1 nusarag-mmbert-embed-onnx (bi-encoder) | no disponible | no disponible | 0,8190 / 0,8240 | no disponible | Hugging Face |

El modelo sin ajustar supera al ajustado en pares coloquiales cortos, mientras que el ajustado gana en contexto largo y en TyDiQA-ID. La eleccion depende del dominio de despliegue.

## Limitaciones y advertencias

- El ajuste fino degrada el rendimiento en pares coloquiales cortos frente al Qwen3 sin ajustar (entre 0,0368 y 0,0505 nDCG@10 menos), por lo que en dominios de slang puro puede convenir el modelo base.
- En documentos largos, el cross-encoder puede sobrescribir la senal del bi-encoder de primera etapa; el autor recomienda fusionar puntuaciones (Reciprocal Rank Fusion o interpolacion) en lugar de confiar solo en el reranker.
- La evaluacion usa un presupuesto de 1.536 tokens, muy por debajo de los 32K declarados; el rendimiento real a contextos muy largos no esta validado en la informacion disponible.
- El modelo esta especializado en indonesio y lenguas regionales; su rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero las puntuaciones de relevancia pueden ser erroneas ante dominios muy alejados del entrenamiento (regulatorio y TyDiQA).
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3 puede heredar sesgos del corpus de entrenamiento original.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets tienen sus propias condiciones que deben verificarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay validacion comunitaria independiente.
- No soporta generacion, tool calling, agentes ni vision; su uso esta limitado al ranking de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Dataset TyDiQA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Bi-encoder de primera etapa: https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx
- Reranker indonesio comparado: https://huggingface.co/madebyaris/rerank-indonesia
