# Open-Axiomatic-Integration-Framework/OAIF-Nano-19M-Tier12-IIE-Decomp

## Resumen

OAIF-Nano-19M-Tier12-IIE-Decomp es un transformer decoder-only de 19.003.904 parámetros desarrollado por Open-Axiomatic-Integration-Framework (autor: Yi-Wei "Charlotte" Lee) como artefacto de investigación empírica sobre alineamiento e interpretabilidad. No es un modelo de lenguaje natural: está entrenado desde cero sobre un vocabulario sintético de 48 tokens que codifica grafos causales modulares (DAG) con nodos `0..17`, aristas `A0..A4` y etiquetas estructurales como `EDGES:`, `TRACE:` y `ANS:`.

El modelo forma parte de un par experimental de gemelos (junto a `OAIF-Nano-19M-Tier0-Compact`) inicializados con la misma semilla SHA-256 y entrenados con presupuesto de cómputo y tokens idéntico, para medir el efecto de la "descompresión controlada" de trazas intermedias bajo la métrica IIE (Interpretative Information Entropy). Su relevancia es metodológica: demuestra que exponer trazas intermedias durante el entrenamiento permite pasar de un 11,0% a un 100,0% de precisión aritmética en distribución, sin mejorar la extrapolación fuera de distribución.

Arquitectura de 6 capas Pre-Norm RMSNorm + RoPE + SwiGLU, `d_model=512`, 8 cabezas, `d_ff=1376`, contexto máximo de 256 tokens, embeddings atados y licencia Apache 2.0 con etiqueta explícita `research-only`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Pre-Norm RMSNorm + RoPE + SwiGLU, 6 capas |
| Parámetros totales | 19.003.904 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_seq=256`) |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (vocabulario sintético de 48 tokens, sin lenguaje natural) |
| Licencia | Apache 2.0 (etiqueta `research-only`) |
| Formato de pesos | `model.safetensors` (BF16, 38.011.344 bytes) + `modeling_oaif_nano.py` + `tokenizer.json` + `config.json` |

Detalles arquitectónicos adicionales: `d_model=512`, `n_heads=8`, `d_ff=1376`, `vocab_size=48`, `tok_emb` y `lm_head` atados.

## Arquitectura y entrenamiento

Transformer decoder-only con normalización Pre-Norm RMSNorm, embeddings rotatorios (RoPE) y MLP SwiGLU. El vocabulario de 48 tokens cubre nodos `0..17`, aristas `A0..A4` y tokens estructurales (`EDGES:`, `TRACE:`, `ANS:`, `YES/NO`). El modelo opera sobre grafos causales acíclicos modulares con módulos primos M ∈ {7, 11, 13}.

Entrenamiento desde cero en NVIDIA L4 con presupuesto estrictamente emparejado con su gemelo Tier 0: 1.600 pasos AdamW × batch 128 × secuencia 192 = 39.321.600 tokens de entrenamiento. Vio 289.469 grafos DAG distintos (de 289.543 muestras emitidas), con solapamiento cero respecto a los grafos de evaluación (200 en distribución y 100 fuera de distribución). La inicialización es idéntica a la del gemelo (SHA-256 `8855ba11c909017b08e4df80e73ec824ade1306c3ae60a2379a4637da5813300`), lo que convierte la comparación en un experimento controlado de una sola variable: el formato de la traza objetivo (Tier 1+2 con aristas e intermedios frente a Tier 0 compacto).

Innovación metodológica destacable: el checkpoint se encuadra en OAIF v2.1 (Human-Locked, Tool-Class) bajo verificación Pipeline A, y evalúa la hipótesis de que la descompresión de trazas reduce la entropía condicional de la respuesta (IIE). No se declara ninguna capacidad de OAIF v3.0 (Self-Play-Locked, Intelligence-Class). El repositorio incluye `load_oaif_nano()`, que restaura el peso atado `lm_head.weight = tok_emb.weight` porque safetensors omite punteros duplicados.

## Capacidades

- Generación de texto restringida al espacio sintético de 48 tokens: completar secuencias de grafos DAG modulares.
- Clasificación de aristas directas (`D0/D1`) con 100,0% de precisión tanto en distribución como fuera de distribución.
- Razonamiento aritmético modular de 3 saltos sobre módulos vistos (M ∈ {7, 11, 13}) con 100,0% de precisión en distribución.
- Generación de trazas intermedias explícitas (`TRACE:`) antes de la respuesta (`ANS:`), con coincidencia exacta 5/5 del grafo completo en el 100,0% de los casos en distribución.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso en lenguaje natural.
- Sin capacidades multilingües: no procesa lenguaje natural.
- Sin modo de visión, audio ni etiquetas think.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el modelo permite estudiar cómo la geometría de representación de la última capa (erank SVD de 8,6259 frente a 1,9052 del gemelo) se correlaciona con la reducción de entropía condicional de la respuesta, usando un vocabulario cerrado y controlable.
- Validación de hipótesis de alineamiento bajo IIE: sirve como banco de pruebas reproducible para medir si la descompresión de trazas intermedias mejora la fidelidad del razonamiento, con presupuesto de cómputo emparejado y sin contaminación de datos.
- Estudio de extrapolación fuera de distribución: el resultado negativo a módulo M=17 (4,33% de precisión aritmética) lo convierte en un caso de referencia para investigar por qué los transformers no generalizan la aritmética modular más allá del rango de entrenamiento.
- Reproducción independiente de experimentos: el repositorio incluye módulo PyTorch autocontenido, tokenizer exacto y configuración, lo que permite replicar la evaluación en CPU con BF16 (como hizo la réplica Astra) y auditar discrepancias numéricas entre GPU y CPU.
- Docencia y formación en interpretabilidad: con 19M de parámetros y un vocabulario de 48 tokens, el modelo entero cabe en memoria y se puede inspeccionar capa por capa en un portátil, algo inviable con LLM de miles de millones de parámetros.
- Benchmark de metodologías de evaluación: el dataset `OAIF-Empirical-Bench-v2` y las métricas de erank y IIE permiten comparar técnicas de auditoría de representaciones en un entorno donde la respuesta correcta es verificable de forma exacta.
- Estudio de geometría de embeddings atados: la necesidad de restaurar `lm_head.weight = tok_emb.weight` al cargar desde safetensors lo convierte en un caso práctico para probar pipelines de carga y verificación de paridad de claves.

## Benchmarks y rendimiento

Resultados auditados sobre las mismas indicaciones Tier 0 sin resolver, comparando el gemelo Tier 0 Compact (Modelo A) con este checkpoint Tier 1+2 IIE Decomp (Modelo B):

| Métrica | Modelo A (Tier 0 Compact) | Modelo B (Tier 1+2 IIE Decomp) |
|---|---:|---:|
| Grafos de entrenamiento distintos (0 solapamiento con eval) | 513.115 | 289.469 |
| ID (N=200, M ∈ {7,11,13}) precisión aritmética 3 saltos | 11,0% (66/600) | 100,0% (600/600) |
| ID (N=200) coincidencia exacta 5/5 del grafo completo | 0,0% (0/200) | 100,0% (200/200) |
| ID (N=200) precisión arista directa (D0/D1) | 100,0% | 100,0% |
| IIE condicional de la respuesta (bits) | 3,3191 | 0,0001 |
| erank SVD de la última capa al final del prompt (descriptivo) | 1,9052 (Top-1 = 84,85%) | 8,6259 (Top-1 = 37,00%) |
| OOD (N=100, M=17 no visto) precisión arista directa | 100,0% | 100,0% |
| OOD (N=100, M=17) precisión aritmética 3 saltos (GPU original) | 5,33% (16/300) | 4,33% (13/300) |
| OOD (N=100, M=17) precisión aritmética 3 saltos (réplica CPU BF16) | 7,33% (22/300) | 4,33% (13/300) |

Notas de auditoría: la precisión aritmética en distribución del 100,0% fue reproducida de forma independiente por la réplica CPU BF16 de Astra. Se observó una discrepancia entre la evaluación original en GPU y la réplica CPU BF16 para el Modelo A en OOD (5,33% frente a 7,33%) cuya causa numérica exacta no se ha aislado; ambas evaluaciones respaldan el mismo fallo cualitativo de extrapolación aritmética. La métrica erank es puramente descriptiva de la geometría de representación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 38 MB en BF16 para los pesos (38.011.344 bytes), más el estado de activaciones para secuencias de hasta 256 tokens, que es despreciable. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: entrenado en NVIDIA L4; para inferencia basta cualquier GPU con soporte BF16 (RTX 3060, RTX 4090, A100, H100) o incluso CPU con NumPy/PyTorch en BF16, como demuestra la réplica Astra.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: carga directa con PyTorch mediante `modeling_oaif_nano.py` y `load_oaif_nano()`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni LM Studio, porque el vocabulario sintético de 48 tokens no sigue el formato de chat de los LLM de lenguaje natural y el modelo no está soportado por esos runtimes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| OAIF-Nano-19M-Tier12-IIE-Decomp | 19.003.904 | 256 tokens | 100,0% ID aritmética 3 saltos; 4,33% OOD M=17 | Apache 2.0 (`research-only`) | Hugging Face, 54 descargas, 0 likes |
| OAIF-Nano-19M-Tier0-Compact (gemelo) | 19.003.904 | 256 tokens | 11,0% ID aritmética 3 saltos; 5,33% OOD M=17 (GPU) | Apache 2.0 (`research-only`) | Hugging Face |
| Modelos de lenguaje natural de ~20M parámetros | ~20M | variable | no comparable (tarea distinta) | variable | no disponible |

La comparación relevante es con su gemelo experimental, ya que ambos comparten inicialización, arquitectura y presupuesto de entrenamiento, y difieren únicamente en el formato de la traza objetivo. Frente a LLM de lenguaje natural de tamaño similar, la comparación no es significativa porque el espacio de tareas es completamente distinto.

## Limitaciones y advertencias

- Modelo de investigación sintético: no es un LLM de lenguaje natural ni un asistente conversacional; no procesa texto en lenguaje natural y no es compatible con cargadores de chat GGUF/LM Studio.
- Vocabulario cerrado de 48 tokens: cualquier entrada fuera del espacio sintético de grafos DAG modulares carece de sentido para el modelo.
- Extrapolación aritmética fuera de distribución fallida: con módulo M=17 no visto, la precisión cae al 4,33% (frente al 100,0% en distribución), lo que invalida su uso para razonamiento aritmético general.
- La clasificación de aristas directas sí generaliza (100,0% en OOD), pero la aritmética de múltiples saltos no.
- Discrepancia no resuelta entre evaluación GPU y réplica CPU BF16 para el gemelo Tier 0 en OOD (5,33% frente a 7,33%), lo que introduce incertidumbre sobre la reproducibilidad numérica exacta.
- Etiqueta `research-only` junto con licencia Apache 2.0: aunque la licencia permite uso comercial desde el punto de vista legal, el autor declara explícitamente el modelo como artefacto de investigación y no reclama ninguna capacidad de OAIF v3.0.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo puede generar trazas plausibles sin correspondencia con el grafo real fuera del dominio de entrenamiento.
- Longitud de contexto muy limitada (256 tokens), suficiente para grafos pequeños pero no para estructuras mayores.
- Sin datos de idiomas ni de cuantizaciones publicadas; el único formato disponible es BF16 en safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Open-Axiomatic-Integration-Framework/OAIF-Nano-19M-Tier12-IIE-Decomp
- Checkpoint gemelo Tier 0 Compact: https://huggingface.co/Open-Axiomatic-Integration-Framework/OAIF-Nano-19M-Tier0-Compact
- Dataset de benchmark empírico: https://huggingface.co/datasets/Open-Axiomatic-Integration-Framework/OAIF-Empirical-Bench-v2
- Organización OAIF en Hugging Face: https://huggingface.co/Open-Axiomatic-Integration-Framework
- Archivo permanente en Zenodo (DOI): https://doi.org/10.5281/zenodo.25204050
- ORCID del autor: https://orcid.org/0009-0008-0492-0935
