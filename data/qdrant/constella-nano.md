# Qdrant/constella-nano

## Resumen

Constella Nano es un codificador de consultas (query encoder) en ingles de 34,5 millones de parametros desarrollado por Qdrant, disenado para busqueda semantica asimetrica sobre indices de documentos generados con Stella 400M. Forma parte de la familia Constella, que permite intercambiar el codificador de consultas en cada peticion sin reindexar los documentos ni reconstruir el indice vectorial.

El modelo resuelve un problema concreto de coste en recuperacion densa: la codificacion de consultas en CPU es el cuello de botella cuando el indice ya esta construido con un modelo grande. Nano retiene el 90,5 % de la puntuacion BEIR-15 de Stella y codifica consultas 14 veces mas rapido en CPU, con una mediana de 2,25 ms frente a 31,6 ms de Stella en un Apple M5 Pro con cuatro hilos.

Esta construido sobre BAAI/bge-small-en-v1.5, con arquitectura BERT, salida de 1.024 dimensiones y ventana maxima de 512 tokens. Se distribuye en formato ONNX y safetensors para FastEmbed, con licencia MIT, lo que lo hace adecuado para despliegues en produccion sobre CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), dual encoder asimetrico |
| Parametros totales | 34.392.832 (34,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | ONNX (modelo cuantizado derivado de BAAI/bge-small-en-v1.5); no se detallan otros formatos |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |
| Dimension de embedding | 1.024 |
| Metrica recomendada | Similitud coseno (vectores normalizados) |
| Modelo base | BAAI/bge-small-en-v1.5 |
| Libreria | FastEmbed (>= 0.10.0) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

Constella Nano es un encoder BERT de 34,5 M de parametros derivado de BAAI/bge-small-en-v1.5, configurado como dual encoder asimetrico: los documentos se indexan con Stella 400M (Qdrant/stella-en-400M-v5-doc-onnx) y las consultas se codifican con Nano. Ambos producen vectores normalizados de 1.024 dimensiones comparables mediante producto escalar, lo que equivale a similitud coseno.

El modelo no requiere prefijos en las consultas, a diferencia de otros encoders de recuperacion. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; esos datos figuran como no disponibles. La innovacion principal es de diseno de sistema mas que de arquitectura: la intercambiabilidad de codificadores de consulta sobre un unico indice, que permite elegir entre Zero (0,044 ms), Nano (2,25 ms) y Stella (31,6 ms) segun el compromiso entre latencia y calidad de recuperacion.

## Capacidades

- Generacion de embeddings de consulta para recuperacion densa en ingles.
- Recuperacion semantica asimetrica: consultas cortas contra documentos indexados con un modelo distinto (Stella 400M).
- Interoperabilidad con Qdrant como base de datos vectorial (colecciones de 1.024 dimensiones, distancia coseno).
- Integracion nativa con FastEmbed mediante `TextEmbedding` y `query_embed`.
- Intercambio en caliente del codificador de consultas por peticion sin reindexar.
- Procesamiento en CPU con latencias de milisegundos.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un modelo de extraccion de caracteristicas (feature-extraction).

## Casos de uso

- Busqueda semantica en CPU para aplicaciones web: con una mediana de 2,25 ms por consulta en CPU, Nano permite atender busquedas en tiempo real en servidores sin GPU, manteniendo el indice construido con Stella 400M.
- Recuperacion aumentada (RAG) con presupuesto de latencia ajustado: se indexan los documentos una sola vez con Stella y se codifican las consultas con Nano para reducir el coste por peticion en pipelines de generacion aumentada.
- Atencion al cliente y bases de conocimiento: la ventana de 512 tokens y la salida de 1.024 dimensiones permiten indexar pasajes de documentacion y recuperar respuestas relevantes ante consultas cortas de usuarios.
- Enrutamiento por calidad en produccion: al compartir indice, se puede usar Zero para consultas de baja criticidad, Nano por defecto y Stella para consultas que requieran maxima precision, cambiando el codificador en cada peticion.
- Busqueda en corpus cientificos y biomedicos: Nano obtiene 78,71 nDCG@10 en TREC-COVID y 72,11 en SciFact, lo que lo hace viable para recuperacion sobre literatura tecnica en ingles.
- Despliegue en dispositivos de borde o entornos sin GPU: el modelo ONNX de 34,5 M de parametros cabe en memoria reducida y se ejecuta con FastEmbed en portatiles y contenedores ligeros.
- Evaluacion comparativa de recuperacion: sirve como referencia intermedia entre un encoder ultrarrapido (Zero, 45,72 nDCG@10) y uno de alta calidad (Stella, 56,14) sobre el mismo indice.

## Benchmarks y rendimiento

Resultados BEIR-15 (media exacta de 15 datasets, escala 0-100, nDCG@10) y tiempo mediano de codificacion de consulta en Apple M5 Pro, cuatro hilos de CPU, batch size 1, 100 consultas de 5-12 palabras tras calentamiento:

| Sistema | BEIR-15 nDCG@10 | Mediana de codificacion |
|---|---:|---:|
| Stella | 56,14 | 31,582 ms |
| LEAF-IR Asym | 54,02 | 1,388 ms |
| BGE-small-en-v1.5 | 51,71 | 2,567 ms |
| **Nano** | **50,81** | **2,254 ms** |
| Zero | 45,72 | 0,044 ms |
| BM25 | 40,06 | no disponible |

Resultados por dataset (dense retrieval, nDCG@10):

| Dataset | Nano | BGE-small | LEAF | Stella | Zero |
|---|---:|---:|---:|---:|---:|
| SciFact | 72,11 | 71,27 | 69,90 | 77,96 | 61,01 |
| NFCorpus | 36,31 | 34,30 | 36,08 | 41,34 | 31,24 |
| SCIDOCS | 21,77 | 20,52 | 20,34 | 23,95 | 16,77 |
| TREC-COVID | 78,71 | 75,75 | 83,01 | 82,34 | 54,90 |
| FiQA | 47,78 | 40,35 | 41,65 | 55,36 | 37,28 |
| ArguAna | 62,33 | 60,34 | 58,33 | 63,69 | 59,16 |
| FEVER | 62,31 | 86,62 | 86,71 | 82,07 | 69,78 |
| DBpedia-entity | 41,90 | 40,03 | 45,20 | 46,03 | 39,00 |
| CQADupStack | 38,59 | 39,05 | 42,69 | 44,48 | 34,16 |
| MS MARCO | 40,63 | 40,82 | 41,36 | 43,73 | 33,71 |
| NQ | 58,38 | 50,18 | 61,64 | 63,71 | 51,73 |
| HotpotQA | 61,02 | 69,no disponible | no disponible | no disponible | no disponible |

Notas de la model card: Nano supera a BGE-small en 9 de 15 datasets, aunque BGE-small lidera por 0,90 puntos de media. Nano gana 23,8 puntos nDCG@10 sobre Zero en TREC-COVID y 3,0 en Quora. La tabla por dataset esta truncada en la informacion disponible (HotpotQA y siguientes no aparecen completos).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con 34,5 M de parametros en ONNX, la huella en memoria es de decenas de MB, aunque la model card no publica cifras exactas.
- GPU recomendadas: no aplica; el caso de uso declarado es CPU. Cualquier GPU consumer (RTX 4090, RTX 3060) podria ejecutarlo, pero no es el escenario objetivo.
- Cabe en GPU consumer: si, con margen amplio, aunque el beneficio principal es en CPU.
- Opciones de despliegue: FastEmbed (>= 0.10.0) como via principal; el formato ONNX permite otros runtimes ONNX Runtime; integracion con Qdrant como base vectorial. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a un encoder de este tipo.
- Latencia y throughput: mediana de 2,254 ms por consulta en Apple M5 Pro con cuatro hilos de CPU, batch size 1, consultas de 5-12 palabras. No se publica throughput agregado.
- Compatibilidad con Sentence Transformers: la model card indica que para los vectores de documento con Stella se puede usar el checkpoint original con `trust_remote_code`; Nano se usa via FastEmbed.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-15 nDCG@10 | Codificacion (CPU) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Constella Nano | 34,5 M | 512 | 50,81 | 2,254 ms | MIT | Hugging Face, FastEmbed |
| Constella Zero | no disponible | 512 | 45,72 | 0,044 ms | no disponible | Hugging Face |
| Stella 400M | 400 M (aprox., segun nombre) | 512 | 56,14 | 31,582 ms | no disponible | Hugging Face |
| BGE-small-en-v1.5 | 34,5 M (modelo base) | 512 | 51,71 | 2,567 ms | MIT (segun base) | Hugging Face |
| LEAF-IR Asym | no disponible | no disponible | 54,02 | 1,388 ms | no disponible | no disponible |

La comparativa relevante es interna a la familia Constella: Nano ocupa el punto intermedio entre Zero (mas rapido, menor calidad) y Stella (mayor calidad, 14 veces mas lento). Frente a BGE-small, Nano pierde 0,90 puntos de media pero es ligeramente mas rapido y, sobre todo, es compatible con indices ya construidos con Stella.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue declarado.
- Ventana de 512 tokens: los documentos largos deben dividirse en pasajes antes de la indexacion.
- Dependencia del indice: Nano esta disenado para consultas contra documentos indexados con Stella 400M; usarlo con otro indice invalida las comparativas de calidad publicadas.
- Calidad inferior a BGE-small en 6 de 15 datasets, con una diferencia notable en FEVER (62,31 frente a 86,62), lo que puede penalizar tareas de verificacion de hechos.
- LEAF-IR Asym obtiene mejor calidad y menor latencia que Nano en el benchmark publicado; Nano se justifica por la compatibilidad con indices Stella existentes.
- Riesgo de alucinacion no aplica directamente (es un encoder, no genera texto), pero la recuperacion puede devolver pasajes irrelevantes en dominios fuera de BEIR.
- Licencia MIT: permite uso comercial sin restricciones declaradas, aunque la model card no detalla condiciones adicionales sobre el modelo base.
- La model card advierte de que el ejemplo con Sentence Transformers y el repositorio de Stella ejecuta codigo Python personalizado; revisar antes de habilitar `trust_remote_code`.
- No se publican datos de entrenamiento ni de sesgos; no hay evaluacion de robustez fuera de BEIR-15.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qdrant/constella-nano
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Constella Zero: https://huggingface.co/Qdrant/constella-zero
- Stella 400M (documentos): https://huggingface.co/Qdrant/stella-en-400M-v5-doc-onnx
- Stella 400M (checkpoint original): https://huggingface.co/NovaSearch/stella_en_400M_v5
- Metodologia y puntuaciones por dataset: https://github.com/Dylancouzon/asymmetric-dual-encoders/blob/main/m15/EVIDENCE.md
- FastEmbed: https://github.com/qdrant/fastembed
- Qdrant (motor de busqueda vectorial): https://qdrant.tech/
- Repositorio de Qdrant en GitHub: https://github.com/qdrant/qdrant
- Documentacion de instalacion de Qdrant: https://qdrant.tech/documentation/installation/
- Qdrant Cloud: https://cloud.qdrant.io/
