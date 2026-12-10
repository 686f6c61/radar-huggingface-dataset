# staccs/lecore-bge-assimilated

## Resumen

lecore-bge-assimilated es un modelo de embeddings de frases (feature extraction) derivado de BAAI/bge-base-en-v1.5, publicado por el usuario staccs dentro de su ecosistema denominado QwenCoin/TensorFold. No es un modelo nuevo entrenado desde cero: los pesos base no se han reentrenado, sino que se han sometido a un proceso de reasignación de precisión por tensor (requantize) con el objetivo de reducir el tamaño del contenedor manteniendo la calidad de recuperación. La arquitectura subyacente es un transformer tipo BERT-base con 109.482.752 parámetros totales y una ventana de contexto de 8.192 tokens según la configuración del repositorio.

El interés del modelo es fundamentalmente metodológico: documenta de forma explícita el efecto de una política de cuantización mixta por tensor (media de 7,62 bits por peso, con tensores entre 3 y 8 bits y 11 tensores mantenidos en fp32) sobre un encoder bien entrenado, y compara la degradación resultante frente al modelo original en varios benchmarks de recuperación. El autor reporta que el encoder "resiste" la compresión agresiva a ~3 bits que su maquinaria sí consigue en decoders de 9B, y que el punto útil de empaquetado es 4 bits uniformes.

El repositorio, sin embargo, no distribuye pesos empaquetados: entrega un contenedor en fp32 de 438 MB ajustado a la rejilla de cuantización, de modo que carga en cualquier runtime compatible con bge-base. La relevancia práctica es limitada para producción (no hay GGUF cuantizado, no hay ganancia de velocidad en CPU y el ecosistema TensorFold aún no ha generado tokens desde ningún checkpoint), pero resulta útil como referencia reproducible de evaluación de cuantización en modelos de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base), pooling para sentence-transformers |
| Parametros totales | 109.482.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (según config del repo) |
| Tipos de cuantizacion | Mixta por tensor, media 7,62 bits/peso (15×3b, 4×4b, 9×5b, 14×6b, 20×8b, 11 tensores en fp32); contenedor distribuido en float32; no hay GGUF en el repo |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), pytorch_model.bin, ONNX |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de BAAI/bge-base-en-v1.5: un encoder BERT-base con 109,48 M de parámetros y pooling sobre el token CLS, orientado a generar embeddings densos de frase para recuperación y similitud semántica. No hay entrenamiento adicional ni ajuste fino: la model card indica explícitamente que el único cambio es la adaptación de precisión ("no retraining of the base weights"). Por tanto, los datos de entrenamiento, el régimen de contrastive learning y cualquier etapa de ajuste del modelo original no se detallan en la información disponible para este checkpoint.

La innovación técnica declarada es el pipeline de "asimilación + requantize con presupuesto" de leCore: primero se aplica un filtro espectral de Marchenko-Pastur para decidir qué capas admiten compresión (resultado medido: 0 capas filtradas, 71 de 73 con cola pesada pasan sin tocar), y después se elige el ancho de bits por tensor maximizando la retención de calidad, medida como coseno medio de embeddings ≥ 0,99 con grupo de 64. El resultado es una asignación no uniforme de precisión que se materializa en un contenedor fp32 "snapped" a la rejilla de cuantización. El autor señala que un runtime empaquetado (por ejemplo GGUF) sería necesario para materializar la reducción de memoria en inferencia, y que la cuantización no aporta velocidad de matmul en CPU: la inferencia corre a ritmo normal de bge-base, con ~27-31 ms por consulta batch-1 en 8 hilos de CPU.

## Capacidades

- Generación de embeddings de frase para búsqueda semántica y recuperación densa (pipeline feature-extraction).
- Similitud semántica entre textos y clustering de documentos.
- Recuperación ante consultas sin solapamiento léxico (zero-lexical-overlap), evaluada con NIAH recall@64.
- Indexación compatible con FAISS (flat y HNSW) según la matriz de evaluación publicada.
- Inferencia en CPU con resultados bit-idénticos a GPU según el autor.
- Exportación a ONNX incluida en el repositorio.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking: es un encoder, no un modelo generativo.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente como inglés.

## Casos de uso

- Búsqueda semántica en documentación técnica en inglés: el modelo indexa chunks y responde a consultas por similitud vectorial; su contexto de 8.192 tokens permite fragmentos largos sin truncado agresivo y su licencia MIT facilita el despliegue interno.
- Motor de recuperación en pipelines RAG: se usa como retriever denso previo a un LLM generativo, con la ventaja de que el checkpoint carga en cualquier stack compatible con bge-base (sentence-transformers, Text Embeddings Inference).
- Deduplicación y clustering de artículos o tickets: los embeddings permiten agrupar textos por proximidad semántica; el autor reporta que ArguAna mantiene nDCG idéntico al modelo completo, lo que respalda este uso.
- Evaluación comparativa de técnicas de cuantización: sirve como caso de referencia reproducible para medir la degradación de un encoder al aplicar precisión mixta, con cifras publicadas de SciFact, NFCorpus, ArguAna y SCIDOCS.
- Despliegue en entornos sin GPU: al ejecutarse en CPU a ritmo de bge-base con salida bit-idéntica a GPU, encaja en servicios de recuperación de bajo volumen donde no se justifica acelerador.
- Filtrado semántico previo en pipelines de CI/CD de documentación: clasificar o recuperar fragmentos relevantes antes de tareas de análisis, aprovechando el tamaño reducido del contenedor (438 MB) frente a alternativas de mayor huella.
- Prototipado de sistemas de recomendación basados en contenido: similitud entre descripciones de ítems y perfiles de usuario mediante embeddings densos.

## Benchmarks y rendimiento

Datos publicados por el autor (2026-08-14), comparando este checkpoint con el bge-base completo:

| Benchmark | lecore-bge-assimilated | BAAI/bge-base-en-v1.5 |
|---|---:|---:|
| SciFact nDCG@10 | 0,7388 | 0,7404 |
| NFCorpus nDCG@10 | 0,3716 | 0,3735 |
| ArguAna nDCG@10 | 0,6375 | 0,6375 |
| SCIDOCS nDCG@10 | 0,2152 | 0,2172 |
| NIAH recall@64 (zero-lexical-overlap) | 0,8464 | 0,8464 |

Datos adicionales reportados en la model card sobre puntos de cuantización alternativos, no distribuidos en este repositorio:

| Configuracion | Tamano estimado | Calidad relativa |
|---|---:|---:|
| Uniforme 4 bits | ~93 MB | 98,4 % |
| Uniforme 3 bits | no disponible | 0,6922 nDCG (degradación visible, no recomendado) |
| Mixta (media 7,62 b/peso) | ~132 MB empaquetado | la de la tabla superior |

No se han publicado cifras de throughput para este checkpoint; el autor indica explícitamente que no hay números de rendimiento publicados.

## Requisitos de hardware

- VRAM estimada: el contenedor fp32 ocupa 0,41 GiB de pesos; con KV en fp16 a 8.192 tokens el total estimado es 0,69 GiB (sin contar estado de atención lineal).
- Cabe holgadamente en cualquier GPU de consumo: 24 GB, 36 GB y el pool HIP medido de 107,87 GiB en Strix Halo se marcan como compatibles.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cualquier GPU consumer reciente es suficiente y también es viable en CPU pura.
- Latencia: ~27-31 ms por consulta batch-1 en 8 hilos de CPU, según medición del autor; sin ganancia respecto a bge-base por la cuantización.
- Opciones de despliegue: transformers, vLLM (safetensors), sentence-transformers, Text Embeddings Inference y ONNX Runtime. No hay GGUF ni soporte Ollama/llama.cpp en este repositorio.
- TensorFold (ROCm, MLX, MPS): anunciado como futuro; los loaders están en PRs abiertos y el autor reconoce que aún no se ha generado ningún token desde ningún checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato distribuido | Notas |
|---|---:|---|---|---|---|
| lecore-bge-assimilated | 109,48 M | 8.192 | MIT | safetensors fp32, ONNX | Cuantización mixta documentada; calidad casi idéntica a bge-base |
| BAAI/bge-base-en-v1.5 | ~109 M | 512 | MIT | safetensors, PyTorch, ONNX | Modelo base; referencia de calidad y ampliamente adoptado |
| BAAI/bge-small-en-v1.5 | ~33 M | 512 | MIT | safetensors, PyTorch, ONNX | Alternativa más ligera para latencia baja; datos de rendimiento comparativo no disponibles en la información proporcionada |
| Alternativas de embeddings en inglés de otros proveedores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Solo inglés: la etiqueta de idioma es "en" y no se declaran capacidades multilingües.
- No es un modelo generativo: no admite tool calling, agentes, razonamiento multi-paso ni modo thinking; cualquier uso en esos escenarios requiere un LLM adicional.
- El repositorio no distribuye pesos empaquetados: el contenedor es fp32 de 438 MB, por lo que la reducción de memoria anunciada (~132 MB) no se materializa en inferencia sin un runtime con soporte de empaquetado.
- Sin ganancia de velocidad: el autor advierte que la cuantización compra tamaño, no velocidad de matmul en CPU.
- La cuantización uniforme a 3 bits degrada la calidad de forma visible (0,6922) y el autor recomienda no distribuirla.
- El ecosistema TensorFold no ha producido tokens desde ningún checkpoint; los loaders para ROCm, MLX y MPS están en PRs abiertos, no en producción.
- Existe un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que introduce ambigüedad sobre el contenido efectivo del repositorio.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones irrelevantes con confianza alta en dominios fuera de distribución; no se han publicado evaluaciones de sesgo.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar los pesos de bge-base, arrastra los sesgos de su corpus de entrenamiento original, no documentados aquí.
- Licencia MIT permite uso comercial, pero conviene verificar la procedencia del modelo base y de los archivos auxiliares antes de integrarlo en producción.
- El modelo declara estado "full-precision only" y "Quant types: none in this repo" en su propia tabla, en contradicción aparente con la descripción de cuantización mixta; conviene tratar las cifras de tamaño empaquetado como estimaciones, no como artefactos verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/lecore-bge-assimilated
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Benchmarks y procedencia de cifras: https://benches.openzoo.fun
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Repositorio QwenCoin: https://github.com/staccDOTsol/qwencoin
- Servicio de inferencia del autor: https://aichat.fyi
- Perfil Hugging Face del autor: https://huggingface.co/staccs
- Perfil GitHub del autor: https://github.com/staccDOTsol
- Espacio de trabajo del autor: https://huggingface.co/spaces/staccs/work
