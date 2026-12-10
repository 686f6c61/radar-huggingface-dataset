# yashsaxena21/IMRNNs

## Resumen

IMRNNs (Interpretable Modular Retrieval Neural Networks) es un conjunto de adaptadores interpretables para recuperación densa (*dense retrieval*), desarrollado por Yash Saxena en el laboratorio KAI² de la University of Maryland, Baltimore County, y publicado en Findings of EACL 2026. No es un modelo generativo ni un encoder independiente: es una capa de adaptación que se acopla a un encoder congelado (MiniLM o Qwen3-Embedding-4B) para modular las representaciones de consulta y documento dentro del propio pipeline de recuperación, sin recurrir a una etapa separada de cross-encoder.

El problema que aborda es la falta de interpretabilidad y la rigidez de los retrievers densos estándar: un encoder congelado produce puntuaciones de similitud coseno opacas y difíciles de ajustar a dominios especializados. IMRNNs introduce dos adaptadores modulares —uno de consulta, que condiciona cada embedding de documento candidato sobre la consulta, y otro de documento, que refina el embedding de consulta usando realimentación del conjunto inicial de candidatos— y permite inspeccionar cómo cambian las representaciones y las puntuaciones.

Es relevante ahora por su enfoque en RAG legal (CUAD, ContractNLI) y en consultas lógicas complejas (ComLQ), donde las ganancias reportadas sobre el encoder congelado son sustanciales (por ejemplo, nDCG@10 de 0,4049 a 0,5630 en CUAD). El repositorio ocupa 8,8 GB e incluye varios checkpoints validados sobre Qwen3-Embedding-4B y MiniLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores modulares sobre encoder transformer congelado (MiniLM o Qwen3-Embedding-4B); recuperación densa con similitud coseno en espacio adaptado |
| Parámetros totales | No disponible (depende del encoder base; el adaptador es ligero y el encoder permanece congelado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del encoder base; no especificada en la información) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en` en la model card) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (`.pt`) para los adaptadores; paquete Python `imrnns` en PyPI |

## Arquitectura y entrenamiento

IMRNNs opera en dos fases dentro de la recuperación densa. En inferencia, el Query Adapter condiciona cada embedding de documento candidato sobre la consulta, y el Document Adapter utiliza la realimentación del conjunto inicial de candidatos para refinar el embedding de consulta. Los candidatos se puntúan por similitud coseno en el espacio de embeddings adaptado. El encoder base permanece congelado y la adaptación ocurre dentro de la recuperación densa, no en una etapa de cross-encoder separada, lo que permite inspeccionar cómo cambian las representaciones y las puntuaciones.

El modelo se distribuye como checkpoints específicos por tarea sobre encoders congelados distintos: SciFact con MiniLM, y CUAD, ContractNLI y ComLQ con Qwen3-Embedding-4B. Cada comparación utiliza los mismos 100 candidatos superiores del encoder congelado para su conjunto de datos. SciFact emplea el conjunto de test oficial; los tres adaptadores Qwen3 usan particiones reservadas específicas de cada dataset, no puntuaciones oficiales de benchmark. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Recuperación densa interpretable: adapta ambos lados de la recuperación y permite inspeccionar conceptos a nivel de vocabulario y vectores de modulación consulta/documento.
- Búsqueda semántica sobre encoders congelados sin reentrenar el encoder base.
- Recuperación de afirmaciones científicas (SciFact).
- Recuperación de cláusulas contractuales (CUAD) y de evidencia en contratos (ContractNLI).
- Recuperación para consultas lógicas complejas (ComLQ).
- Soporte para RAG (retrieval-augmented generation), incluido RAG legal.
- Explicabilidad de decisiones de recuperación mediante inspección de cambios de puntuación y reordenación de candidatos.
- Integración vía paquete Python (`pip install imrnns`) con API `IMRNNAdapter`.
- No se documentan en la información disponible capacidades de generación de texto, tool calling, agentes, visión ni audio; es un componente de recuperación, no un modelo generativo.

## Casos de uso

- RAG legal sobre contratos: usar el adaptador CUAD con Qwen3-Embedding-4B para localizar la cláusula relevante ante preguntas sobre acuerdos de co-branding o cesión, donde el ejemplo reportado mueve la cláusula correcta del puesto 66 al 2.
- Revisión de acuerdos de confidencialidad: el adaptador ContractNLI recupera la cláusula que responde a si un NDA concede derechos sobre la información confidencial, con mejora de nDCG@10 de 0,3528 a 0,4045 en la partición reservada.
- Verificación de afirmaciones científicas: el adaptador SciFact con MiniLM permite, en CPU, clasificar documentos candidatos para una afirmación y devolver puntuación base, adaptada y delta por documento.
- Búsqueda semántica en dominios especializados: adaptar un encoder congelado a un corpus concreto sin reentrenarlo, manteniendo coste computacional bajo.
- Consultas lógicas complejas: el adaptador ComLQ mejora la recuperación de pasajes que distinguen conceptos relacionados (por ejemplo, direccionamiento y protocolos frente a dispositivos de red), con nDCG@10 de 0,7064 a 0,8111.
- Auditoría y explicabilidad de sistemas de recuperación: inspeccionar qué documentos suben o bajan de puesto y por qué, útil para depurar pipelines RAG en producción.
- Prototipado rápido en CPU: el ejemplo SciFact se ejecuta en `device="cpu"`, adecuado para entornos sin GPU.

## Benchmarks y rendimiento

Resultados reportados en la model card (nDCG@10, encoder congelado → adaptado). SciFact usa el test oficial; los adaptadores Qwen3 usan particiones reservadas, no puntuaciones oficiales de benchmark.

| Tarea | Encoder congelado | nDCG@10 base → adaptado |
|---|---|---|
| SciFact (recuperación de afirmaciones científicas) | MiniLM | 0,6451 → 0,6917 |
| CUAD (recuperación de cláusulas contractuales) | Qwen3-Embedding-4B | 0,4049 → 0,5630 |
| ContractNLI (recuperación de evidencia en contratos) | Qwen3-Embedding-4B | 0,3528 → 0,4045 |
| ComLQ (consultas lógicas complejas) | Qwen3-Embedding-4B | 0,7064 → 0,8111 |

Ejemplos cualitativos de reordenación sobre los mismos 100 candidatos (posición del primer ítem relevante, congelado → IMRNNs): SciFact 12 → 2; CUAD 66 → 2; ContractNLI 34 → 2; ComLQ 4 → 1. Son casos individuales, no medias de ganancia.

## Requisitos de hardware

- El adaptador es ligero y el encoder permanece congelado; el coste depende del encoder base elegido.
- SciFact con MiniLM: ejecutable en CPU, según el ejemplo oficial con `device="cpu"`.
- CUAD, ContractNLI y ComLQ con Qwen3-Embedding-4B: requieren cargar un encoder de 4B parámetros; se recomienda GPU con VRAM suficiente para el encoder (no se especifica cifra exacta en la información disponible).
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del encoder Qwen3-Embedding-4B, se necesitará una GPU de gama alta o profesional, aunque no se detalla en la información.
- Despliegue: paquete Python `imrnns` (`pip install imrnns`), con API `IMRNNAdapter.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| IMRNNs | Adaptadores de recuperación densa sobre encoder congelado | No disponible (encoder base MiniLM o Qwen3-Embedding-4B) | No disponible | CC-BY-4.0 | Interpretable; checkpoints por tarea; nDCG@10 reportado por dataset |
| Qwen3-Embedding-4B (encoder base) | Encoder de embeddings | 4B | No disponible en esta ficha | No disponible en esta ficha | Es el encoder congelado sobre el que operan tres de los adaptadores |
| MiniLM (encoder base) | Encoder de embeddings | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Encoder congelado del adaptador SciFact |
| Cross-encoders de reranking | Reranking supervisado | Variable | Variable | Variable | IMRNNs evita esta etapa separada al adaptar dentro de la recuperación densa |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (adaptadores de recuperación interpretables) más allá de los encoders base.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no hay información sobre otros idiomas.
- Los resultados de CUAD, ContractNLI y ComLQ provienen de particiones reservadas específicas, no de benchmarks oficiales; no deben compararse directamente con puntuaciones publicadas de otros sistemas.
- Los ejemplos de reordenación son casos individuales, no medias de ganancia; no generalizar a partir de ellos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por sí mismo; es un componente de recuperación.
- Depende del encoder base congelado; su rendimiento está acotado por la calidad de dicho encoder.
- Riesgo de sesgo y alucinación heredado del encoder y de los datos de entrenamiento de los adaptadores; no se documentan análisis de sesgo en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución; conviene verificar los términos de los encoders base (MiniLM y Qwen3-Embedding-4B) por separado.
- No se detallan requisitos de VRAM, latencia ni throughput, lo que dificulta planificar producción.
- El repositorio tiene pocas descargas (138) y likes (2); madurez de ecosistema limitada.

## Enlaces

- Hugging Face: https://huggingface.co/yashsaxena21/IMRNNs
- Paquete PyPI: https://pypi.org/project/imrnns/
- Documentación GitHub: https://github.com/YashSaxena21/IMRNNs#readme
- Sitio del proyecto: https://yashsaxena21.github.io/IMRNNs-web/
- Paper (Findings of EACL 2026): https://aclanthology.org/2026.findings-eacl.333/
- Hugging Face Papers: https://huggingface.co/papers/2601.20084
- Guía del adaptador legal: https://huggingface.co/yashsaxena21/IMRNNs/blob/main/checkpoints/validated/IMRNNS-LEGAL-ADAPTERS.md
- Pesos ContractNLI: https://huggingface.co/yashsaxena21/IMRNNs/blob/main/checkpoints/validated/imrnns-qwen3-embedding-4b-contractnli.pt
- Guía del adaptador de consultas lógicas: https://huggingface.co/yashsaxena21/IMRNNs/blob/main/checkpoints/validated/IMRNNS-LOGICAL-QUERIES-ADAPTER.md
- Ejemplo reproducible SciFact: https://github.com/YashSaxena21/IMRNNs/blob/main/examples/scifact_rank_changes.py
- Dataset BeIR SciFact: https://huggingface.co/datasets/BeIR/scifact
- Dataset BeIR SciFact qrels: https://huggingface.co/datasets/BeIR/scifact-qrels
