# ypipe/gliner-neuro-symbolic-extractor

## Resumen

`ypipe/gliner-neuro-symbolic-extractor` es un extractor neuro-simbólico de entidades y relaciones publicado por iunera (bajo el namespace `ypipe`) como prototipo de investigación con pesos abiertos. Se construye como un fine-tuning de los checkpoints Apache-2.0 de GLiNER-RelEx de Knowledgator, que a su vez extienden la arquitectura GLiNER de Urchade Zaratiana et al. basada en DeBERTa-v3. El modelo realiza reconocimiento de entidades nombradas (NER) y extracción de relaciones (RelEx) en una única pasada forward, devolviendo spans tipados con offsets exactos de caracteres, unidades numéricas y relaciones direccionales.

Se distribuye en dos variantes: `base` (~225 M de parámetros, 283 MB en INT8) y `large` (~459 M de parámetros, 655 MB en INT8). Cada carpeta incluye pesos PyTorch, grafos ONNX en FP32 y grafos ONNX cuantizados a INT8 pensados para inferencia en CPU y NPU sin dependencia de PyTorch, ejecutables tanto en Python como en Java 17+ en proceso. Su relevancia actual radica en el enfoque de extracción estructurada de esquemas Schema.org/JSON-LD y valores clínicos con coste computacional O(1) frente a la decodificación autorregresiva de LLM compactos.

El modelo está orientado a investigación neuro-simbólica, evaluación arquitectónica y prototipado; el autor declara explícitamente que no es un dispositivo médico certificado ni un producto diagnóstico autónomo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (GLiNER / GLiNER-RelEx), extracción conjunta de spans y relaciones en una pasada |
| Parámetros totales | ~225 M (`base`) / ~459 M (`large`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32 (ONNX) e INT8 (ONNX cuantizado) |
| Idiomas soportados | Inglés (`en`); comportamiento en alemán u otros idiomas declarado experimental y no validado |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (safetensors), ONNX FP32, ONNX INT8 |
| Tarea | Token classification / zero-shot classification, NER + RelEx |
| Librería | `gliner` |
| Tamaño del repositorio | 6.5 GB |
| Modelos base | `knowledgator/gliner-relex-base-v1.0`, `knowledgator/gliner-relex-large-v1.0` |
| Versión de pesos base cuantizados | También referenciados `base-v1.0` y `large-v1.0` en INT8 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER-RelEx: un encoder DeBERTa-v3 que, en un único forward pass, proyecta representaciones de tokens contra representaciones de etiquetas de entidad y de tipos de relación, permitiendo clasificación zero-shot de tipos definidos en tiempo de inferencia. Esta formulación conjunta evita las dos pasadas separadas típicas de los pipelines NER + RelEx y evita la generación autorregresiva de esquemas estructurados.

El fine-tuning se realizó sobre checkpoints Apache-2.0 de GLiNER-RelEx e incorpora datos de clases y propiedades de Schema.org, dosis y unidades clínicas, parámetros técnicos y negativos duros interrogativos. El autor indica que el entrenamiento demuestra transferibilidad potencial a dominios como finanzas, logística, IoT y legal, aunque los detalles exactos de composición del dataset, número de tokens y si hubo RLHF o DPO no están especificados en la información disponible. La cuantización INT8 se distribuye como grafos ONNX estáticos, lo que habilita ejecución en NPUs con grafos densos estáticos (AMD XDNA, Intel AI Boost, Apple ANE, Qualcomm Hexagon).

## Capacidades

- Extracción conjunta de entidades nombradas y relaciones direccionales en una única pasada forward.
- Generación de spans tipados con offsets exactos de caracteres (`text[startChar:endChar]`).
- Extracción de unidades numéricas y dosis clínicas con fidelidad de subcadena (sin síntesis de tokens).
- Extracción zero-shot de entidades y relaciones definidas mediante esquemas Schema.org / W3C JSON-LD.
- Clasificación zero-shot de tipos de entidad y relación sin reentrenamiento.
- Ejecución sin PyTorch mediante grafos ONNX FP32 o INT8.
- Inferencia en CPU, NPU y JVM (Java 17+ en proceso) sin IPC.
- Integración con Model Context Protocol (MCP) a través del servidor neuro-simbólico de YPipe.
- Soporte para procesamiento de streams en big data Java.

## Casos de uso

- Extracción de grafos de conocimiento desde documentos técnicos: el modelo devuelve entidades y relaciones direccionales con offsets exactos, lo que permite construir grafos con trazabilidad a la fuente sin postprocesado adicional.
- Generación de JSON-LD Schema.org en pipelines de publicación web: clasificación zero-shot contra clases y propiedades de Schema.org directamente sobre texto de producto o artículo.
- Procesamiento de expedientes clínicos para valores estructurados: extracción de dosis, unidades y relaciones con fidelidad de subcadena, lo que evita errores introducidos por síntesis de tokens en valores numéricos críticos.
- Ingesta en streams big data Java: los grafos ONNX INT8 corren en proceso dentro de JVM 17+ vía onnxruntime, con lo que se evita IPC y se alcanza un throughput ×5,8 según el autor.
- Extracción sobre documentos masivos en CPU: el coste O(1) de una pasada forward (6,1 horas-CPU por 1 M de documentos según el autor) habría que contrastarlo frente a la decodificación serial de un LLM.
- Prototipado de asistentes con MCP: conectar un servidor MCP a Claude, ChatGPT, Cursor o VS Code para consultar extracción simbólica de entidades y relaciones sobre fuentes documentales.
- Evaluación arquitectónica de atención neuro-simbólica: el par de variantes base/large permite estudiar el compromiso precisión/coste en distintos entornos (CPU de borde, NPU, servidor).

## Benchmarks y rendimiento

El autor publica micro-benchmarks preliminares (no son evaluaciones estandarizadas ni comparaciones controladas):

| Estudio | Configuración | Resultado |
|---|---|---|
| Estudio 1 — Schema.org JSON-LD (N=8 pasajes multi-entidad) | `base` INT8 | 22,0 ms/doc |
| Estudio 1 — Schema.org JSON-LD (N=8 pasajes) | `large` INT8 | 82,1% Relation F1 |
| Estudio 1 — referencia `llama.cpp` (0,8B / 2B) | C++ nativo | 3,21–8,75 s/doc (×398 más lento) |
| Estudio 2 — Dosage & numeric fidelity (N=20 frases) | INT8 | 0% de mutación de subcadena (slicing directo frente a síntesis de tokens) |
| Estudio 3 — Escalado computacional | 1M docs | 6,1 horas-CPU (1 pasada paralela) frente a 101,2 días-CPU (~130 pasadas seriales) |
| Estudio 4 — Streaming Java/Big Data | En proceso JVM | ×5,8 throughput, sin IPC |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- `base` INT8 (283 MB): inferencia viable en CPU doméstica y NPUs de borde.
- `large` INT8 (655 MB): requiere al menos ~1–2 GB de RAM/VRAM disponibles; viable en CPU moderna y en GPU consumer con holgura.
- `base` FP32 ONNX (~900 MB) y `large` FP32 ONNX (~1,8 GB, estimado a partir del tamaño de parámetros): caben en cualquier GPU consumer con 8 GB o más.
- GPU recomendadas: cualquiera con 4–8 GB de VRAM para FP32; A100/H100 no son necesarias para este tamaño de modelo.
- Despliegue: `gliner` (PyTorch), `onnxruntime` (CPU/NPU), ejecución en proceso en Java 17+; opciones de servidor con Triton/ONNX Runtime si se estandariza el grafo.
- Latencia y throughput declarados por el autor para INT8: 22,0 ms/doc (`base`) en micro-benchmark N=8; no hay cifras de `large` fuera de relación F1.
- El modelo no está pensado para servicio con GGUF/llama.cpp ni Ollama, al ser encoder discriminativo y no generativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ypipe/gliner-neuro-symbolic-extractor` (base) | ~225 M | No disponible | NER + RelEx zero-shot, ONNX INT8 | Apache-2.0 | Hugging Face, ONNX, JVM |
| `ypipe/gliner-neuro-symbolic-extractor` (large) | ~459 M | No disponible | NER + RelEx zero-shot, ONNX INT8 | Apache-2.0 | Hugging Face, ONNX, JVM |
| `knowledgator/gliner-relex-base-v1.0` | ~225 M | No disponible | NER + RelEx zero-shot (upstream) | Apache-2.0 | Hugging Face, PyTorch |
| `knowledgator/gliner-relex-large-v1.0` | ~459 M | No disponible | NER + RelEx zero-shot (upstream) | Apache-2.0 | Hugging Face, PyTorch |
| LLM compactos vía `llama.cpp` (0,8B–2B) | 0,8–2 B | No disponible | Generación estructurada de esquemas | Variable | C++ nativo, GGUF |

La diferencia clave frente a los checkpoints de GLiNER-RelEx originales es la distribución con grafos ONNX cuantizados a INT8 y la orientación explícita a extracción de esquemas Schema.org y datos clínicos. Frente a LLM compactos, el compromiso es latencia muy baja (según el autor, ×398 en el micro-benchmark) frente a menor recall en casos difíciles, tal como reconoce el autor.

## Limitaciones y advertencias

- Prototipo de investigación sin garantías; el autor indica uso bajo responsabilidad del usuario.
- No es un dispositivo médico certificado ni un producto diagnóstico autónomo; no usarlo como sustituto de validación clínica.
- Alcance lingüístico: entrenado y evaluado principalmente en inglés; comportamiento en alemán y otros idiomas declarado experimental y no validado.
- Los benchmarks publicados son micro-benchmarks preliminares con N=8 y N=20; no sustituyen una evaluación estandarizada.
- El autor reconoce que LLM más grandes (2B–70B+) son claramente superiores en recall bruto, con el coste computacional que ello implica.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo discriminativo, los errores se manifiestan como spans o relaciones espurias más que como texto generado.
- No se especifican sesgos conocidos, composición del dataset ni distribución de dominios de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el aviso de prototipo de investigación debe considerarse al integrar el modelo en producción.
- No se especifican longitudes máximas de secuencia; textos largos deberán fragmentarse y reconstruir las relaciones entre chunks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor
- Space de demostración en el navegador: https://huggingface.co/spaces/ypipe/gliner-neuro-symbolic-space
- Estudio de ingeniería y benchmarks (iunera): https://www.iunera.com/kraken/machine-learning-ai/gliner-neuro-symbolic-extractor-int8-onnx-schema-org-json-ld-java-python/
- Plataforma YPipe: https://ypipe.com
- Descarga de YPipe: https://ypipe.com/download
- Servidor MCP neuro-simbólico: https://ypipe.com/mcp/
- Knowledge modules de razonamiento: https://ypipe.com/reasoning/
- Repositorio `neurosymbolic-ai/open-medical-reasoning`: https://github.com/neurosymbolic-ai/open-medical-reasoning
- Repositorio GLiNER (arquitectura base): https://github.com/urchade/GLiNER
- Referencia arXiv indicada en tags: arxiv:2612.11826
