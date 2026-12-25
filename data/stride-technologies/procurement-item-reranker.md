# stride-technologies/procurement-item-reranker

## Resumen

El modelo `procurement-item-reranker` es un cross-encoder entrenado por Stride Technologies que puntúa si una línea de un plan de contratación pública se refiere al mismo artículo que una entrada de catálogo. Se construye mediante ajuste fino del modelo base `BAAI/bge-reranker-base` (revisión `2cfc18c9415c912f9d8155881c133215df768a70`) y se publica con 278.044.417 parámetros en formato safetensors bajo licencia MIT.

El problema que resuelve es el emparejamiento de ítems entre documentos de presupuesto con nombres abreviados y catálogos de proveedores con descripciones técnicas. La salida es una puntuación logit transformada mediante sigmoide, con un umbral sugerido de 0,054, restringida a nombres de una sola línea. El autor subraya explícitamente que el modelo solo ordena candidatos para revisión humana y no sugiere ni fija precios.

Es relevante en el ámbito de la contratación pública porque ofrece una alternativa open source (MIT) a soluciones propietarias de matching semántico, entrenada con datos de documentos públicos (el plan de contratación de una ciudad y el catálogo PS-DBM de Filipinas) y con un conjunto de evaluación provisional de 231 líneas nunca vistas en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en `BAAI/bge-reranker-base` (familia xlm-roberta) |
| Parametros totales | 278.044.417 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de dos entradas que recibe un par de textos: una línea del plan breve (`nombre | unidad | coste unitario típico`) y una entrada candidata de catálogo (`nombre | unidad | precio | especificación`), cada campo unido con ` | ` y con los números formateados como flotantes con dos decimales (por ejemplo `200.0`, `58.9`). El score resultante es la sigmoide del logit único de salida.

El ajuste fino se realizó sobre el checkpoint base `BAAI/bge-reranker-base` con 2570 pares (115 positivos) generados a partir de 257 nombres de líneas de plan, cada uno emparejado con los diez ítems de catálogo más cercanos según `BAAI/bge-small-en-v1.5`. Hiperparámetros: 4 épocas, learning rate 2e-5, tamaño de batch 16, warmup 0,1, pérdida de entropía cruzada binaria y semilla 0. Los datos provienen de documentos públicos de presupuesto (plan de contratación de una ciudad y catálogo PS-DBM de Filipinas) sin datos personales.

## Capacidades

- Puntuación binaria (sí/no mediante logit) de si dos textos describen el mismo artículo.
- Emparejamiento de artículos entre planes de contratación y catálogos de proveedores.
- Generación de un listado ordenado de candidatos por relevancia.
- Funciona con descripciones cortas y estructuradas separadas por ` | `.
- Procesamiento en inglés.
- Integrable como paso de reranking dentro de un pipeline de recuperación (recuperar con un bi-encoder, reordenar con este cross-encoder).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No tiene modo "thinking" ni etiquetas think.

## Casos de uso

- Emparejamiento línea-catálogo en compras públicas: dada una línea del plan de contratación, devuelve una lista ordenada de candidatos del catálogo PS-DBM u otro catálogo oficial para que un técnico seleccione el correcto.
- Detección de duplicados en catálogos de proveedores: introducir pares de descripciones y ordenar por probabilidad de coincidencia para consolidar entradas redundantes.
- Normalización de pedidos internos: clasificar solicitudes de compra redactadas por empleados contra el catálogo de artículos homologados antes de tramitar la orden de compra.
- Auditoría de presupuestos: identificación de líneas que no encajan claramente con ningún artículo del catálogo, marcándolas para revisión manual.
- Integración en flujos de licitación electrónica: como paso de reranking tras una búsqueda inicial con bi-encoder para reducir el número de candidatos a revisar por humano.
- Sistema de recomendación de artículos equivalentes: agrupar automáticamente descriptores de producto con denominaciones diferentes pero equivalentes funcionalmente, previa confirmación humana.

## Benchmarks y rendimiento

Métricas publicadas en la model card (evaluación provisional):

| Métrica | Valor |
|---|---|
| micro-F1 (macro) | 0,738 (IC 95 %: 0,657–0,809) |
| Precisión | 0,775 |
| Recall | 0,705 |
| Baseline de solapamiento de palabras (F1) | 0,505 |

La evaluación se realizó sobre 231 líneas de plan no vistas durante el entrenamiento. El autor advierte que las etiquetas del conjunto de prueba siguen en revisión y que las cifras pueden cambiar.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1 GB en pesos fp16 (278 M parámetros) aproximadamente; depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM en fp16, o CPU con load razonable. Modelos como RTX 3090, RTX 4090, A100 o H100 son sobredimensionados para este modelo.
- Cabe holgadamente en GPU de consumo: RTX 3060 (6 GB), RTX 4060 (8 GB) o inferiores con suficiente VRAM.
- Opciones de despliegue: inferencia estándar con `transformers` (clase de clasificación de texto o `AutoModelForSequenceClassification`), despliegue en servidor con Text Generation Inference (TGI) o vLLM en modo embedding/clasificación, y exportación a otros runtimes compatibles con safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Propósito |
|---|---|---|---|---|
| `procurement-item-reranker` | 278 M | 256 tokens | MIT | Cross-encoder específico para matching en contratación |
| `BAAI/bge-reranker-base` | ~278 M | 512 tokens (aprox.) | MIT (según el original) | Reranker genérico multilingüe |
| `BAAI/bge-small-en-v1.5` | ~33 M | 512 tokens (aprox.) | MIT | Bi-encoder genérico usado como retriever en el pipeline |

Nota: los datos de parámetros y contexto de los modelos comparables son de referencia general y pueden variar según la versión publicada; la comparación de rendimiento específico en tareas de contratación no está disponible más allá de la baseline de solapamiento de palabras reportada por el autor.

## Limitaciones y advertencias

- Uso previsto: el autor indica explícitamente que "sugiere; las personas deciden". El modelo solo ordena candidatos y nunca debe usarse para fijar o sugerir precios.
- Riesgo de falsos positivos con confianza alta: la mayoría de los emparejamientos incorrectos obtienen puntuaciones superiores a 0,9, por lo que ningún score debe interpretarse como verificación automática.
- Conjunto de entrenamiento pequeño: 2570 pares de los cuales solo 115 son positivos, procedentes de dos fuentes concretas (plan municipal y catálogo PS-DBM de Filipinas). La generalización a otros dominios o países no está garantizada.
- Dominio restringido: el modelo se ha entrenado únicamente con nombres de ítems en inglés y con un formato específico (`campo | campo | campo`). Entradas con otro formato o idioma pueden degradar el rendimiento.
- Contexto corto: 256 tokens limitan descripciones largas; las especificaciones se truncan a 60 palabras según la model card.
- Evaluación provisional: las métricas se basan en etiquetas no verificadas del conjunto de prueba, por lo que podrían cambiar.
- Licencia MIT: permite uso comercial, pero conlleva la obligación de incluir el aviso de copyright y la licencia original.
- Sesgos: no se documentan sesgos específicos en la información disponible, aunque los datos de origen geográfico (Filipinas) pueden introducir sesgos regionales en vocabulario de productos.
- Etiquetas "thinking" no aplicables: modelo sin modo razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stride-technologies/procurement-item-reranker
- Modelo base: https://huggingface.co/BAAI/bge-reranker-base
- Modelo retriever mencionado en la model card: https://huggingface.co/BAAI/bge-small-en-v1.5
- Repositorio de autores: no disponible
- Paper o blog técnico: no disponible
- Demo: no disponible
