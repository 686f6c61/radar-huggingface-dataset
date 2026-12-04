# SpaceshipCreative/harrier-oss-v1-0.6b-hindsight-v1

## Resumen

harrier-oss-v1-0.6b-hindsight-v1 es un modelo de embeddings de frases (feature-extraction) publicado por SpaceshipCreative. Se trata de un ajuste fino mediante LoRA del modelo base microsoft/harrier-oss-v1-0.6b, que emplea un backbone Qwen3-0.6B con pooling de último token de 1.024 dimensiones y una ventana de contexto nativa de 32.768 tokens. El objetivo del ajuste es especializar el modelo en la recuperación de memoria de agentes dentro del sistema Hindsight, además de servir directamente con HuggingFace Text Embeddings Inference (TEI).

El problema que aborda es concreto: el modelo base, siendo un embedder multilingüe general competente (69,0 en MTEB v2), presentaba carencias medibles en el pipeline de recall de Hindsight. Entre ellas, una penalización por consultas sin prefijo (que costaba 5,0 puntos de R@1), colapso de vectores en identificadores alfanuméricos exactos y nombres propios poco frecuentes, mal rendimiento en cadenas causales multihop y anclas temporales, y un rendimiento muy bajo en recuperación tipo needle-in-haystack sobre fragmentos largos de 3.000 caracteres.

El modelo resultante mantiene la geometría multilingüe del base gracias a un anclaje de representación, pero corrige esos huecos mediante entrenamiento contrastivo con GradCache, datos sintéticos de escenarios ficticios y entrenamiento en modo dual de consulta (con y sin prefijo). Se distribuye con licencia MIT y un checkpoint fusionado en bfloat16 listo para producción, más un adaptador LoRA ligero de aproximadamente 20 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3Model (28 capas, hidden_size=1024), pooling de ultimo token, normalizacion L2 |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (ventana RoPE nativa) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en bfloat16; el adaptador LoRA en safetensors) |
| Idiomas soportados | en, pt, zh, es, fr, de, ja, ko |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors fusionado en bfloat16; adapter_model.safetensors para LoRA) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3 de 0,6B (28 capas, hidden_size de 1.024) y aplica pooling de último token con normalización L2 para producir embeddings de 1.024 dimensiones. El ajuste fino se realiza con LoRA de rango 16, alpha 32 y dropout 0,05, lo que supone 10,1 millones de parámetros entrenables (1,67% del total), aplicados sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj en las 28 capas.

El entrenamiento usa un objetivo contrastivo con GradCache sobre 2× RTX 3090 en DDP: CachedMultipleNegativesRankingLoss con 64 consultas × 256 documentos por paso, temperatura 0,05, escala 20,0 y max_len de 3.072, más una entropía cruzada de margen local de 0,35× sobre negativos duros. Destacan tres innovaciones: el entrenamiento en modo dual de consulta (50% sin prefijo, 50% con el prefijo web_search_query de Harrier) para eliminar el desajuste con TEI; un anclaje de representación del base Harrier (0,25× de preservación de coseno mediante disable_adapter()) que conserva la geometría multilingüe; y un conjunto de datos de 8.793 ejemplos de entrenamiento y 1.083 de validación, sin datos privados ni fuga de benchmarks, compuesto por datos públicos de train (HotpotQA, SQuAD v2, haystacks needle/passkey de 1,5K–3,5K tokens) y datos sintéticos ficticios (códigos de error con negativos duros mutados, apellidos raros disjuntos, 400 escenarios de cause_chain y temporal_memory, fragmentos beam de 3.000 caracteres y recuperación multilingüe). El mejor checkpoint se seleccionó al final de la época 1 (paso 137, lr=1,5e-4, nDCG@10 dual máximo de 85,98).

## Capacidades

- Generación de embeddings de texto para recuperación semántica (feature-extraction), no generación de texto libre.
- Recuperación de memoria de agentes especializada en el sistema Hindsight.
- Manejo de identificadores alfanuméricos exactos y nombres propios poco frecuentes con separación vectorial reforzada.
- Recuperación de cadenas causales multihop y anclas temporales (memorias con fechas y meses específicos).
- Recuperación en contexto largo: needle-in-haystack y passkey sobre ventanas de hasta 32K tokens y fragmentos de 3.000 caracteres.
- Capacidades multilingües en en, pt, zh (tradicional y simplificado), es, fr, de, ja y ko.
- Funcionamiento idéntico con consultas sin prefijo (llamada directa a TEI /embed) o con el prefijo web_search_query de Harrier.
- Compatibilidad con SentenceTransformers y con HuggingFace Text Embeddings Inference (TEI) como checkpoint drop-in.
- Distribución de un adaptador LoRA ligero para reutilización o ajuste posterior.

## Casos de uso

- Memoria de agentes en producción: el modelo está optimizado para el pipeline de recall de Hindsight, de modo que un agente puede almacenar y recuperar recuerdos de interacciones previas con separación fiable entre hechos similares, gracias a su ventana de 32K tokens y al entrenamiento específico en recuperación de memoria.
- Búsqueda semántica en documentación técnica: la mejora en identificadores alfanuméricos exactos (códigos de error como ERR-9142 frente a ERR-9147) lo hace adecuado para indexar manuales, logs y bases de conocimiento donde los códigos importan.
- Recuperación multilingüe: con soporte para ocho idiomas y mejoras medidas en MIRACL y Belebele (portugués y chino tradicional), sirve para sistemas de búsqueda que cruzan consultas y documentos en distintos idiomas.
- Análisis de causa raíz en soporte técnico: su entrenamiento en cause_chain permite recuperar el hecho causal raíz aunque no comparta superficie léxica con la consulta del síntoma, útil en asistentes de diagnóstico.
- Recuperación sobre documentos largos: con 32K de contexto y mejoras de +9,1 puntos en LongEmbed, es apto para indexar informes extensos, contratos o transcripciones y recuperar pasajes relevantes.
- Despliegue con TEI en infraestructura existente: al funcionar igual con consultas sin prefijo, se puede montar directamente en un servicio text-embeddings-inference sin cambiar el código de cliente ni añadir instrucciones de consulta.
- Búsqueda de entidades y personas: la separación reforzada de apellidos poco frecuentes lo hace útil en sistemas de gestión de contactos o directorios donde los nombres comparten subpalabras.
- Memoria temporal de asistentes: el entrenamiento en anclas temporales permite recuperar recuerdos asociados a fechas o meses concretos en asistentes personales o de seguimiento de proyectos.

## Benchmarks y rendimiento

Resultados de la suite de embeddings de Hindsight (benchmarks.hindsight.ai/models/embeddings), evaluados sin prefijo:

| Benchmark | Metrica | hs-embed-1 (112M) | harrier-oss-v1-0.6b-hindsight-v1 | Delta |
|---|---|---|---|---|
| NanoBEIR (13 tareas) | nDCG@10 | 61,3 | 63,1 | +1,8 |
| MTEB English v2 retrieval (10 tareas) | nDCG@10 | 50,8 | 52,0 | +1,2 |
| MIRACL (7 idiomas) | nDCG@10 | 52,0 | 54,2 | +2,2 |
| Belebele portugues | nDCG@10 | 91,6 | 94,6 | +3,0 |
| Belebele chino tradicional | nDCG@10 | 91,5 | 95,0 | +3,5 |
| LongEmbed documentos largos (4 tareas, 32K) | nDCG@10 | 58,6 | 67,7 | +9,1 |
| LongEmbed needle & passkey (256–32K) | nDCG@1 | no disponible | no disponible | no disponible |

El dato de la ultima fila (LongEmbed needle & passkey) aparece truncado en la informacion disponible. El modelo base Harrier obtenia un 4,5% de R@1 en recuperacion needle-in-haystack de 3K tokens, segun la model card. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K, ya que se trata de un modelo de embeddings y no de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16 para el checkpoint fusionado completo (596M parametros); el adaptador LoRA ocupa unos 20 MB adicionales si se sirve por separado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3090, RTX 4090, A100 y H100 son sobredimensionadas para este tamano. El entrenamiento documentado se realizo en 2× RTX 3090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: HuggingFace Text Embeddings Inference (TEI) como opcion principal, SentenceTransformers (SentenceTransformer(...)), y llama.cpp u Ollama si se convierte a GGUF (no documentado en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| harrier-oss-v1-0.6b-hindsight-v1 | 596M | 32.768 | NanoBEIR 63,1; LongEmbed 67,7 | MIT | Hugging Face |
| microsoft/harrier-oss-v1-0.6b (base) | 0,6B | 32.768 | MTEB v2 69,0; penalizacion de -5,0 R@1 sin prefijo | no disponible en la informacion | Hugging Face |
| hs-embed-1 | 112M | no disponible | NanoBEIR 61,3; LongEmbed 58,6 | no disponible en la informacion | referencia de Hindsight |
| SpaceshipCreative/GLiDE-2B-hindsight-v2 | 2B (aproximado por el nombre) | no disponible | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros embedders de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no de generacion: no produce texto, razonamiento ni codigo; su uso esta acotado a representaciones vectoriales y recuperacion.
- Riesgo de alucinacion no aplica directamente, pero la recuperacion puede devolver pasajes irrelevantes si el dominio difiere del entrenamiento (datos publicos y sinteticos).
- El ajuste se centro en el pipeline de Hindsight; el rendimiento fuera de ese ecosistema puede diferir de los benchmarks publicados.
- La evaluacion de benchmarks se realizo sin prefijo; usar el prefijo web_search_query no esta penalizado, pero el comportamiento optimo esta calibrado para consultas sin prefijo.
- El conjunto de datos de entrenamiento es pequeno (8.793 ejemplos) y mayoritariamente sintetico en la parte especializada, lo que puede limitar la generalizacion a dominios muy alejados.
- La cobertura de idiomas se limita a los ocho declarados; otros idiomas no estan garantizados.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene verificar las obligaciones de atribucion del modelo base microsoft/harrier-oss-v1-0.6b, cuya licencia no se detalla en la informacion disponible.
- El checkpoint esta en bfloat16; para despliegues con cuantizacion habria que convertir los pesos, y no se documentan recetas de cuantizacion.
- El modelo tiene muy poca traccion (2 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/SpaceshipCreative/harrier-oss-v1-0.6b-hindsight-v1
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Repositorio de recetas, Dockerfiles, benchmarks y codigo de entrenamiento: https://github.com/SpaceshipCreative/hindsight-models
- Modelo de decision complementario: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v2
- Version anterior del modelo de decision: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v1
- Proyecto Hindsight: https://github.com/hindsightai/hindsight
- Benchmarks de embeddings de Hindsight: https://benchmarks.hindsight.ai/models/embeddings
- Script de evaluacion MTEB: https://github.com/SpaceshipCreative/hindsight-models/blob/main/benchmarks/eval_embed_mteb.py
- Script de evaluacion de memoria larga: https://github.com/SpaceshipCreative/hindsight-models/blob/main/benchmarks/eval_embed_long_memory.py
