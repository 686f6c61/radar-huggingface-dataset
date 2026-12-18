# veripazari/Mecellem-Qwen3-1.7B-TR

## Resumen

Mecellem-Qwen3-1.7B-TR es un modelo de lenguaje decoder-only de 1.7 mil millones de parámetros especializado en turco jurídico, desarrollado originalmente por newmindai y archivado/redocumentado en turco por VeriPazarı. Parte del modelo base Qwen/Qwen3-1.7B y se ha adaptado mediante preentrenamiento continuado (continual pretraining, CPT) sobre unos 225 mil millones de tokens de textos jurídicos y oficiales en turco, con una estrategia de aprendizaje curricular en cuatro fases.

El problema que resuelve es la falta de modelos abiertos con competencia real en terminología y estructuras del derecho turco (sentencias del Yargıtay y del Danıştay, tesis académicas de YÖKTEZ, normativa). Según la model card, el CPT reduce la perplejidad en textos jurídicos turcos un 36,2 % respecto al Qwen3-1.7B original, manteniendo capacidades generales de turco e inglés.

Es relevante ahora porque demuestra que un modelo pequeño (1.7B) puede especializarse con CPT a gran escala usando infraestructura pública (MareNostrum 5, H100) y publicarse con licencia Apache 2.0, lo que lo hace desplegable en hardware modesto para tareas de dominio legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con GQA, SwiGLU, RoPE y RMSNorm |
| Parametros totales | 2.031.739.904 (1.7B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens de posición máxima; entrenamiento con secuencias de 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16; cuantizaciones GGUF/otros no documentadas) |
| Idiomas soportados | tr, en (con datos adicionales de es, ar, ru, zh en el entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Datos arquitectónicos adicionales: 28 capas transformer, hidden size 2.048, FFN hidden size 6.144, 16 cabezas de atención y 8 cabezas KV (GQA).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 decoder-only: atención con grouped-query attention (16 cabezas de consulta, 8 de clave/valor), activación SwiGLU, codificación posicional RoPE y normalización RMSNorm, con 28 capas y dimensión oculta de 2.048. No es MoE ni híbrido; es un transformer denso estándar.

El entrenamiento consistió en preentrenamiento continuado en cuatro fases con un total de 250.739.476.454 tokens (~225 mil millones), ejecutado con Megatron-Core sobre NVIDIA NeMo en BF16 en el superordenador MareNostrum 5 (BSC), con nodos de 4× H100 64GB SXM, 80 núcleos CPU y 512 GB DDR5, interconectados por InfiniBand a 800 Gb/s. Las fases fueron: (1) ~3,7 mil millones de tokens de turco general corto; (2) ~57 mil millones de tokens de contenido jurídico con terminología de dominio; (3) ~165 mil millones de tokens de textos normativos largos y estructuralmente complejos (sentencias completas, legislación, tesis); (4) ~24,9 mil millones de tokens de refinamiento de dominio. El dataset combinó fuentes jurídicas (Yargıtay: 10,3 M secuencias / ~3,43 B tokens; Danıştay: 151 K secuencias / ~0,11 B tokens; YÖKTEZ: 21,1 M secuencias / ~9,61 B tokens tras DocsOCR) y turco general (FineWeb2, CulturaX: 212 M secuencias / ~96,17 B tokens), más inglés, matemáticas, código Python y contenido multilingüe. Hiperparámetros: Adam con schedule coseno, LR máximo 5×10⁻⁵, LR mínimo 5×10⁻⁶, weight decay 0,01, warmup de 200 a 2.340 pasos según fase, secuencias de 4.096 tokens. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en turco e inglés, con especialización en registro jurídico y administrativo turco.
- Comprensión y generación de textos legales: sentencias, normativa, tesis académicas, documentos oficiales.
- Razonamiento sobre estructuras normativas largas (hasta ~40.960 tokens de posición máxima).
- Capacidades generales de turco preservadas del modelo base (no solo dominio legal).
- Soporte limitado de otros idiomas vistos en entrenamiento (español, árabe, ruso, chino) como datos auxiliares, no como idiomas declarados.
- Capacidades de código Python y matemáticas heredadas del Qwen3-1.7B base, no reforzadas específicamente.
- No se documenta soporte explícito de tool calling, function calling, modo agente ni modo de razonamiento extendido en la información disponible.
- No se documenta capacidad de visión ni audio.

## Casos de uso

- Asistencia en redacción de escritos jurídicos: el modelo puede generar borradores de demandas, recursos o informes con terminología turca correcta gracias al CPT sobre sentencias del Yargıtay y Danıştay.
- Búsqueda y resumen de jurisprudencia: con contexto de hasta ~40.960 tokens puede procesar sentencias completas y resumirlas, extrayendo ratio decidendi y hechos relevantes.
- Clasificación y etiquetado de documentos legales: categorizar expedientes, tipos de recurso o materias a partir de texto normativo, aprovechando el vocabulario especializado adquirido.
- Extracción de información estructurada de contratos y normativa: identificar partes, plazos, obligaciones y cláusulas en documentos turcos.
- Soporte a estudiantes e investigadores de derecho: resúmenes de tesis de YÖKTEZ y explicación de conceptos jurídicos en turco.
- Atención al ciudadano en trámites administrativos: respuestas en turco sobre procedimientos legales, con la cautela de que no sustituye asesoramiento profesional.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1.7B con licencia Apache 2.0, puede ejecutarse en una sola GPU consumer para prototipos de dominio legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una reducción del 36,2 % en perplejidad sobre textos jurídicos turcos respecto al Qwen3-1.7B base, sin cifras absolutas ni comparación con otros modelos en tareas estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~4 GB de pesos (2.03B parámetros × 2 bytes) más overhead de KV cache; alrededor de 5-6 GB en práctica.
- En cuantización de 8 bits: ~2,5 GB de pesos; en 4 bits: ~1,5 GB (cuantizaciones no documentadas oficialmente, pero aplicables con herramientas estándar).
- GPU recomendadas para producción: A100, H100, L40S o similares con ≥8 GB de VRAM para BF16.
- Cabe en GPU consumer: sí, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070/4080/4090 y similares; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no publicados oficialmente).
- Latencia y throughput estimados: no disponibles. El entrenamiento reporta 3,77 M tokens/s en la fase 1 con 200 GPU H100, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mecellem-Qwen3-1.7B-TR | 1.7B (2.03B reales) | 40.960 posiciones (entrenado a 4.096) | Turco jurídico | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1.7B | 32.768 (según Qwen3) | Generalista multilingüe | Apache 2.0 | Hugging Face |
| Modelos jurídicos turcos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su propio modelo base Qwen3-1.7B: Mecellem reduce la perplejidad jurídica un 36,2 % a cambio de una posible pérdida de generalidad fuera del dominio. No se dispone de datos de benchmarks comparativos con otros modelos jurídicos turcos.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre fuentes jurídicas oficiales turcas (Yargıtay, Danıştay, YÖKTEZ), puede reproducir sesgos presentes en esas instituciones y en el lenguaje administrativo.
- Riesgo de alucinación: como todo modelo de 1.7B, puede inventar referencias legales, números de sentencia o artículos; no debe usarse como fuente de verdad jurídica sin verificación humana.
- Limitaciones de contexto: aunque la posición máxima es de 40.960 tokens, el entrenamiento se hizo con secuencias de 4.096, por lo que el rendimiento en contextos muy largos no está garantizado.
- Idioma: el modelo está optimizado para turco; su rendimiento en inglés y otros idiomas es secundario y no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero el modelo no incluye garantías ni asesoramiento legal.
- Caveat de producción: es un modelo de 1.7B, con capacidad de razonamiento limitada frente a modelos de mayor tamaño; para tareas jurídicas críticas se recomienda supervisión humana y, si se requiere tool calling o agentes, verificar compatibilidad (no documentada).
- Nota de procedencia: esta ficha corresponde a un repositorio archivado por VeriPazarı a partir del original de newmindai; conviene consultar el repositorio original para actualizaciones.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/veripazari/Mecellem-Qwen3-1.7B-TR
- Repositorio original: https://huggingface.co/newmindai/Mecellem-Qwen3-1.7B-TR
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Artículo (arXiv): https://arxiv.org/abs/2601.16018
- Página del paper en Hugging Face: https://huggingface.co/papers/2601.16018
- Código (GitHub): https://github.com/newmindai/mecellem-models
- Plataforma VeriPazarı: https://veripazari.com.tr
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
