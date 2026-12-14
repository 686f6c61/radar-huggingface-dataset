# ypipe/gliner-neuro-symbolic-extractor

## Resumen

`ypipe/gliner-neuro-symbolic-extractor` es un prototipo de investigación publicado por iunera que implementa extracción conjunta de entidades y relaciones (NER + RelEx) en un único paso de codificación, orientado a pipelines neuro-simbólicos. Se construye mediante fine-tuning sobre los checkpoints Apache-2.0 `knowledgator/gliner-relex-base-v1.0` y `knowledgator/gliner-relex-large-v1.0`, que a su vez derivan de la arquitectura GLiNER de Urchade Zaratiana et al. sobre un backbone DeBERTa-v3. El modelo está pensado para ejecutarse en CPU y NPUs de borde con grafos ONNX INT8, sin necesidad de PyTorch en tiempo de inferencia.

La propuesta diferencial es el rendimiento en extracción estructurada: un solo forward pass del encoder produce spans de entidad tipados, offsets de caracteres exactos, unidades numéricas y relaciones direccionales, incluyendo grafos Schema.org y JSON-LD, así como valores estructurados de fichas clínicas. Frente a LLMs generativos compactos, el autor reporta en sus micro-benchmarks preliminares latencias de decenas de milisegundos por documento frente a varios segundos en `llama.cpp` con modelos de 0,8B y 2B.

El repositorio incluye pesos PyTorch, ONNX FP32 y ONNX INT8 cuantizado, con dos variantes: `base` (~225M parámetros, 283 MB INT8) y `large` (~459M parámetros, 655 MB INT8). El ámbito lingüístico validado es exclusivamente inglés; el comportamiento en otros idiomas es experimental. Se distribuye bajo licencia Apache-2.0 y está etiquetado como prototipo de investigación sin garantías.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3) con cabecera GLiNER-RelEx para NER y extracción de relaciones en un solo paso |
| Parámetros totales | ~225M (`base`) / ~459M (`large`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (ONNX cuantizado), FP32 (ONNX), pesos PyTorch nativos |
| Idiomas soportados | Inglés (`en`) validado; otros idiomas experimentales y no validados |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PyTorch), ONNX FP32, ONNX INT8 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER-RelEx: un encoder DeBERTa-v3 que procesa el texto y, en un único forward pass, alimenta cabeceras de clasificación de spans para entidades y de relaciones direccionales. La extracción es de vocabulario abierto (zero-shot): las clases de entidad y los tipos de relación se especifican en tiempo de inferencia, lo que permite adaptar el esquema sin reentrenar. La salida incluye offsets de caracteres exactos, lo que habilita el slicing directo del texto original en lugar de la síntesis generativa de tokens.

Según la model card, el fine-tuning se realizó sobre clases y propiedades de Schema.org, dosificaciones y unidades clínicas, parámetros técnicos y negativos duros interrogativos, con el objetivo de demostrar transferibilidad a esquemas de finanzas, logística, IoT y legal. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es la ejecución sin PyTorch mediante grafos ONNX INT8 estáticos, aptos para NPUs (AMD XDNA, Intel AI Boost, Apple ANE, Qualcomm Hexagon) y para streaming in-process en Java 17+.

## Capacidades

- Extracción conjunta de entidades nombradas y relaciones en un solo paso de inferencia, con tipado zero-shot definido en tiempo de ejecución.
- Extracción de spans con offsets de caracteres exactos y unidades numéricas (dosificaciones, parámetros técnicos).
- Generación de grafos Schema.org y JSON-LD a partir de texto no estructurado.
- Extracción de valores estructurados de fichas clínicas (dosificación, unidades, relaciones entre entidades clínicas).
- Clasificación zero-shot de entidades y relaciones mediante esquemas declarativos.
- Inferencia en CPU y NPUs de borde con grafos ONNX INT8, sin dependencia de PyTorch.
- Integración en streaming de big data sobre JVM (Java 17+) mediante ONNX Runtime in-process.
- Exposición como servidor MCP (Model Context Protocol) para conectar con Claude, ChatGPT, Cursor o VS Code a través de la plataforma YPipe.
- Capacidades multilingües: no validadas; solo inglés está entrenado y evaluado.

## Casos de uso

- Extracción de datos estructurados de páginas web y documentos: el modelo puede generar grafos Schema.org/JSON-LD directamente desde texto, con offsets exactos, para alimentar índices de búsqueda o motores de recomendación sin un LLM generativo.
- Procesamiento de fichas clínicas: extracción de dosificaciones, unidades y relaciones entre fármacos y pacientes en un solo paso, adecuado para pipelines de normalización de datos clínicos siempre que se trate como prototipo y no como dispositivo médico.
- Enriquecimiento de knowledge graphs en streaming: integración in-process en Java 17+ para procesar flujos de big data con ONNX Runtime, evitando la serialización a Python y reduciendo la latencia por documento.
- Procesamiento en el borde (edge AI): despliegue en NPUs de portátiles y dispositivos con grafos INT8 de 283 MB (`base`) o 655 MB (`large`), sin GPU dedicada.
- Extracción de parámetros técnicos en dominios de industria e IoT: definición de esquemas zero-shot para entidades como medidas, componentes y relaciones de dependencia, sin reentrenamiento.
- Automatización de pipelines de información financiera o legal: extracción de entidades y relaciones tipadas (contrapartes, importes, obligaciones) mediante esquemas declarativos adaptados por el usuario.
- Servidor de herramientas para agentes: exposición vía MCP para que asistentes como Claude o ChatGPT invoquen la extracción estructurada como herramienta externa en flujos multi-paso.

## Benchmarks y rendimiento

Los datos disponibles son micro-benchmarks preliminares publicados por el autor, no evaluaciones estándar sobre conjuntos como MMLU o HumanEval.

| Estudio | Métrica | Resultado reportado |
|---|---|---|
| Estudio 1 (Schema.org JSON-LD, N=8) | Latencia `base` INT8 | 22,0 ms/doc |
| Estudio 1 (Schema.org JSON-LD, N=8) | Relation F1 `large` INT8 | 82,1 % |
| Estudio 1 (comparativa) | Latencia `llama.cpp` 0,8B–2B | 3,21–8,75 s/doc |
| Estudio 2 (dosificación, N=20) | Mutación por substring | 0 % |
| Estudio 3 | Cómputo por 1M docs (encoder) | 6,1 CPU-horas (1 pass paralelo) |
| Estudio 3 | Cómputo por 1M docs (decodificación) | ~101,2 CPU-días (~130 passes seriales) |
| Estudio 4 | Throughput Java in-process | 5,8x frente a sidecar Python |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son micro-benchmarks del autor y deben interpretarse como indicativas, no como evaluación independiente.

## Requisitos de hardware

- VRAM/RAM estimada: 283 MB para `base` INT8 y 655 MB para `large` INT8 en memoria; los grafos FP32 y los pesos PyTorch requieren más espacio (tamaño total del repo: 6,5 GB).
- GPU: no es necesaria; el diseño está optimizado para CPU y NPU. Puede ejecutarse en cualquier GPU con ONNX Runtime o PyTorch, pero no se publican cifras de rendimiento en GPU.
- Consumer GPU: cabe holgadamente en cualquier GPU de consumo, aunque el caso de uso previsto es CPU/NPU.
- NPUs soportadas según la model card: AMD XDNA, Intel AI Boost, Apple ANE, Qualcomm Hexagon.
- Opciones de despliegue: ONNX Runtime (Python y Java 17+ in-process), pesos PyTorch con la librería `gliner`, plataforma YPipe y servidor MCP.
- Latencia y throughput: 22,0 ms/doc para `base` INT8 en el micro-benchmark del Estudio 1; 5,8x de throughput en Java in-process frente a sidecar Python (Estudio 4). No se publican cifras absolutas de throughput por hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ypipe/gliner-neuro-symbolic-extractor` | ~225M / ~459M | No disponible | NER + RelEx zero-shot en un paso, ONNX INT8 | Apache-2.0 | Hugging Face, demo en Spaces, plataforma YPipe |
| `knowledgator/gliner-relex-base-v1.0` | ~225M | No disponible | NER + RelEx zero-shot (modelo base del fine-tuning) | Apache-2.0 | Hugging Face |
| `knowledgator/gliner-relex-large-v1.0` | ~459M | No disponible | NER + RelEx zero-shot (modelo base del fine-tuning) | Apache-2.0 | Hugging Face |
| LLMs generativos compactos (p. ej. 0,8B–2B vía `llama.cpp`) | 0,8B–2B | No disponible | Extracción mediante generación de tokens | Variable | Hugging Face, `llama.cpp` |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de benchmarks comunes que permitan una comparación cuantitativa homogénea más allá de los micro-benchmarks del autor.

## Limitaciones y advertencias

- Prototipo de investigación sin garantías: el autor lo declara explícitamente como prueba de concepto, no como producto certificado ni dispositivo médico.
- Ámbito lingüístico limitado al inglés; el comportamiento en alemán u otros idiomas es experimental y no validado.
- Riesgo de alucinación estructural: al ser un extractor de spans, puede producir entidades o relaciones espurias si el esquema de entrada es ambiguo o el texto es ruidoso; no se publican tasas de error sistemáticas.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el entrenamiento sobre esquemas Schema.org y clínicos puede introducir sesgos de dominio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el estado de prototipo y la ausencia de garantías desaconsejan su uso en producción sin validación propia.
- Contexto máximo no documentado: se desconoce la longitud máxima de entrada soportada, lo que limita la planificación de pipelines con documentos largos.
- Dependencia de esquemas: la calidad de extracción depende de la definición de clases y relaciones proporcionada en tiempo de inferencia; esquemas mal diseñados degradan el resultado.
- Cifras de rendimiento procedentes de micro-benchmarks del autor con muestras pequeñas (N=8, N=20), no de evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor
- Demo en Spaces: https://huggingface.co/spaces/ypipe/gliner-neuro-symbolic-space
- Estudio técnico y benchmarks (iunera): https://www.iunera.com/kraken/machine-learning-ai/gliner-neuro-symbolic-extractor-int8-onnx-schema-org-json-ld-java-python/
- Plataforma YPipe (descarga): https://ypipe.com/download
- KnowledgeModules y razonamiento: https://ypipe.com/reasoning/
- Repositorio open-medical-reasoning: https://github.com/neurosymbolic-ai/open-medical-reasoning
- Servidor MCP de YPipe: https://ypipe.com/mcp/
- GLiNER (arquitectura original): https://github.com/urchade/GLiNER
- Schema.org: https://schema.org/
- W3C JSON-LD 1.1: https://www.w3.org/TR/json-ld11/
- iunera: https://www.iunera.com
