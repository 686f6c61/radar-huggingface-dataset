# yashsaxena21/IMRNNs

## Resumen

IMRNNs (Interpretable Modular Retrieval Neural Networks) es un conjunto de adaptadores para recuperación densa (dense retrieval) desarrollado por Yash Saxena (Universidad de Maryland, Baltimore County, KAI² Lab), presentado en Findings of EACL 2026. No es un modelo generativo, sino un sistema de adaptación que se monta sobre un encoder congelado (MiniLM o Qwen3-Embedding-4B) para mejorar la calidad del ranking en tareas de búsqueda semántica y RAG, sin necesidad de reentrenar el encoder base.

La innovación principal es que la adaptación ocurre en dos fases dentro del pipeline de recuperación: un Query Adapter condiciona el embedding de cada documento candidato respecto a la consulta, y un Document Adapter refina el embedding de la consulta usando retroalimentación del conjunto inicial de candidatos. El scoring final es una similitud coseno en el espacio adaptado. Al mantener el encoder congelado y operar sobre los candidatos top-k, el sistema es ligero y, según el autor, inspeccionable: se puede trazar cómo cambian representaciones y puntuaciones.

El modelo es relevante para equipos que ya tienen un retriever denso en producción y quieren mejorar la precisión en dominios especializados (legal, científico, consultas lógicas) sin reentrenar el backbone ni añadir una etapa de cross-encoder. Los adaptadores publicados cubren SciFact, CUAD, ContractNLI y ComLQ, con ganancias de nDCG@10 reportadas por el autor en splits held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores modulares (Query Adapter + Document Adapter) sobre encoder transformer congelado; scoring por similitud coseno |
| Parametros totales | no disponible (depende del encoder base: MiniLM o Qwen3-Embedding-4B; el repo ocupa 8,8 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del encoder base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | checkpoints .pt (PyTorch); paquete Python `imrnns` en PyPI |

## Arquitectura y entrenamiento

IMRNNs no entrena un transformer desde cero: congela el encoder (sentence-transformers/all-MiniLM-L6-v2 o Qwen/Qwen3-Embedding-4B) y aprende adaptadores que modifican las representaciones en el espacio de recuperación. En inferencia, el Query Adapter condiciona el embedding de cada documento candidato en función de la consulta, y el Document Adapter usa la información del conjunto inicial de candidatos para refinar el embedding de la consulta. La puntuación se calcula por similitud coseno en ese espacio adaptado, sin una etapa separada de cross-encoder. El autor enfatiza que la adaptación es inspeccionable: se pueden comparar representaciones y scores antes y después.

Los datos de entrenamiento no se detallan en la información disponible (número de tokens, composición exacta del dataset, uso de RLHF/DPO). Los datasets citados en la model card son BeIR/scifact y theatticusproject/cuad, y los adaptadores validados se evalúan sobre SciFact (test oficial) y sobre splits held-out específicos para CUAD, ContractNLI y ComLQ. No se especifican innovaciones como decodificación especulativa o atención lineal; la contribución técnica es el esquema de adaptación bidireccional dentro del pipeline de retrieval.

## Capacidades

- Recuperación densa de documentos y pasajes: ranking por similitud semántica en el espacio adaptado.
- Búsqueda semántica sobre corpus científicos (SciFact) y legales (CUAD, ContractNLI).
- Recuperación para consultas lógicas complejas (ComLQ), incluyendo consultas con exclusión.
- Integración en pipelines de RAG como etapa de retrieval, manteniendo el encoder base congelado.
- Interpretabilidad: permite inspeccionar deltas de score (`base_score`, `adapted_score`, `score_delta`) y cambios de ranking por candidato.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-step: no disponible como tal; su rol es la recuperación dentro de un agente.
- Capacidades multilingües: no; la model card declara únicamente inglés.
- Capacidades especiales: adaptadores específicos por dominio y por tarea, con checkpoints separados por dataset.

## Casos de uso

- RAG legal sobre contratos: usar el adaptador CUAD para localizar cláusulas relevantes (por ejemplo, cesión o co-branding) dentro de contratos largos; el adaptador reordena candidatos del encoder congelado y sube la cláusula correcta en el ranking.
- Revisión de acuerdos de confidencialidad: con el adaptador ContractNLI, recuperar la cláusula que responde a preguntas sobre derechos del receptor o divulgación de información confidencial en NDAs.
- Búsqueda científica: con el adaptador SciFact sobre MiniLM, recuperar evidencia para afirmaciones científicas en corpus biomédicos, con despliegue en CPU para prototipos.
- Consultas lógicas en bases documentales: con el adaptador ComLQ, manejar consultas con negación o exclusión ("qué hace funcionar internetworking, excluyendo los dispositivos que conectan redes") donde la similitud coseno simple falla.
- Mejora incremental de un retriever existente: si ya hay un índice con Qwen3-Embedding-4B, aplicar el adaptador sobre los top-100 candidatos para reordenar sin reindexar ni reentrenar el encoder.
- Auditoría de sistemas de recuperación: usar los deltas de score y los cambios de ranking para explicar por qué un documento sube o baja, útil en entornos regulados que exigen trazabilidad del retrieval.
- Prototipado rápido en CPU: el checkpoint SciFact con MiniLM se ejecuta en CPU con el paquete `imrnns`, adecuado para pruebas de concepto antes de escalar a GPU.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (nDCG@10, mismo conjunto de candidatos top-100 del encoder congelado):

| Tarea | Encoder congelado | Base → adaptado | Conjunto de evaluación |
|---|---|---:|---|
| SciFact (recuperación de afirmaciones científicas) | MiniLM | 0,6451 → 0,6917 | Test oficial |
| CUAD (recuperación de cláusulas contractuales) | Qwen3-Embedding-4B | 0,4049 → 0,5630 | Split held-out |
| ContractNLI (evidencia contractual) | Qwen3-Embedding-4B | 0,3528 → 0,4045 | Split held-out |
| ComLQ (consultas lógicas complejas) | Qwen3-Embedding-4B | 0,7064 → 0,8111 | Split held-out |

El autor advierte que los tres adaptadores Qwen3 usan splits held-out específicos del dataset, no puntuaciones oficiales de benchmark. No se han publicado resultados de MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint SciFact con MiniLM funciona en CPU (ejemplo oficial con `device="cpu"`). Los adaptadores sobre Qwen3-Embedding-4B requieren cargar el encoder de 4B parámetros, lo que implica varios GB de VRAM según precisión (no cuantificados en la información disponible).
- GPU recomendadas: no especificadas en la model card. Por tamaño del encoder base, Qwen3-Embedding-4B encaja en GPUs de 16-24 GB (RTX 4090, A10, L4) en FP16/BF16; MiniLM cabe en cualquier GPU consumer.
- Cabe en GPU consumer: sí para el adaptador SciFact con MiniLM; para Qwen3-Embedding-4B, previsiblemente en RTX 4090 y superiores, aunque no se confirma en la documentación.
- Opciones de despliegue: paquete Python `imrnns` (PyPI) con `IMRNNAdapter.from_pretrained`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un adaptador de retrieval).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | nDCG@10 relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IMRNNs (SciFact, MiniLM) | Adaptador de retrieval | no disponible (encoder MiniLM) | no disponible | 0,6917 (test oficial) | cc-by-4.0 | Hugging Face + PyPI |
| Qwen3-Embedding-4B (sin adaptar) | Encoder de embeddings | 4B | no disponible en esta ficha | 0,6451 en SciFact con MiniLM; 0,7064 en ComLQ | según Qwen3 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | Encoder de embeddings | ~22M | 256 tokens (típico de MiniLM) | 0,6451 en SciFact | Apache 2.0 | Hugging Face |
| Cross-encoder reranker (genérico) | Reranker | variable | variable | no comparable directamente | variable | Hugging Face |

La comparación con cross-encoders no es directa: IMRNNs opera dentro del pipeline de retrieval sin una etapa separada de reranking. No se dispone de comparativas publicadas con otros adaptadores de retrieval en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; no hay soporte multilingüe verificado.
- Los resultados de CUAD, ContractNLI y ComLQ provienen de splits held-out del autor, no de benchmarks oficiales; pueden no ser comparables con cifras publicadas de terceros.
- Los ejemplos de cambios de ranking de la model card son casos individuales seleccionados, no ganancias medias; el autor lo advierte explícitamente.
- Depende del encoder base: el rendimiento y los requisitos de hardware varían según se use MiniLM o Qwen3-Embedding-4B; los adaptadores no son intercambiables entre encoders.
- No es un modelo generativo: no hace tool calling, agentes ni razonamiento multi-step por sí mismo; su función es exclusivamente la recuperación.
- Riesgo de sobreajuste al dominio: cada adaptador está entrenado para un dataset concreto (SciFact, CUAD, ContractNLI, ComLQ); su transferencia a otros dominios no está documentada.
- Licencia cc-by-4.0: permite uso comercial con atribución; conviene revisar las condiciones del encoder base (Qwen3 y MiniLM tienen sus propias licencias).
- No se documentan sesgos, tasas de alucinación ni latencias; al ser un retriever, el riesgo de alucinación recae en el generador que consuma los documentos recuperados.

## Enlaces

- Hugging Face: https://huggingface.co/yashsaxena21/IMRNNs
- Paquete PyPI: https://pypi.org/project/imrnns/
- Documentación GitHub: https://github.com/YashSaxena21/IMRNNs#readme
- Web del proyecto: https://yashsaxena21.github.io/IMRNNs-web/
- Paper (Findings of EACL 2026): https://aclanthology.org/2026.findings-eacl.333/
- Guía del adaptador legal: https://huggingface.co/yashsaxena21/IMRNNs/blob/main/checkpoints/validated/IMRNNS-LEGAL-ADAPTERS.md
- Pesos ContractNLI: https://huggingface.co/yashsaxena21/IMRNNs/blob/main/checkpoints/validated/imrnns-qwen3-embedding-4b-contractnli.pt
- Guía del adaptador de consultas lógicas: https://huggingface.co/yashsaxena21/IMRNNs/blob/main/checkpoints/validated/IMRNNS-LOGICAL-QUERIES-ADAPTER.md
- Ejemplo reproducible SciFact: https://github.com/YashSaxena21/IMRNNs/blob/main/examples/scifact_rank_changes.py
- Dataset BeIR SciFact: https://huggingface.co/datasets/BeIR/scifact
- Dataset BeIR SciFact qrels: https://huggingface.co/datasets/BeIR/scifact-qrels
