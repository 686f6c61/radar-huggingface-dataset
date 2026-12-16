# Xylolabs/e5-large-QC

## Resumen

e5-large-QC es una versión cuantizada y compilada para NPU Qualcomm Hexagon del modelo de embeddings densos `intfloat/e5-large`. Lo publica Xylolabs como proyecto comunitario independiente, sin vinculación con Qualcomm Incorporated, y distribuye los binarios de contexto QNN (QNN context binaries) necesarios para ejecutar el encoder en aceleradores Hexagon HTP (v68) mediante `onnxruntime-qnn`.

El modelo base es un encoder BERT de 24 capas, orientado a inglés, que produce embeddings densos de 1024 dimensiones mediante mean pooling con una longitud de secuencia fija de 256 tokens. La versión QC se compila en precisión W8A16 y se reparte en 2 shards, con un tamaño de binario de 372,8 MB (repo de 0,4 GB). Su relevancia radica en que permite llevar un encoder de recuperación de calidad a dispositivos con NPU Qualcomm (por ejemplo, plataformas Dragonwing como QCS6490) sin depender exclusivamente de CPU o GPU.

El modelo está pensado para tareas de feature extraction y búsqueda semántica en el borde (edge), no para generación de texto. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT de 24 capas (transformer bidireccional) |
| Parametros totales | no disponible (modelo base e5-large, ~335M en su versión original; no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len fija en la compilación QC) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (repo de 0,4 GB, 2 shards, binario de 372,8 MB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al encoder BERT de 24 capas del modelo base `intfloat/e5-large` (revisión `4dc6d853a804`), especializado en generar representaciones vectoriales densas para recuperación y similitud semántica. La salida se obtiene mediante mean pooling sobre las representaciones de token, dando lugar a vectores de 1024 dimensiones. En esta versión QC, el grafo se ha compilado para el Hexagon Tensor Processor (HTP v68) en modo `burst`, con cuantización W8A16 y división en 2 shards para ajustarse a las restricciones de memoria del acelerador.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el número de tokens vistos, ni si hubo fases de ajuste con RLHF/DPO. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal; se trata de un encoder transformer estándar compilado para NPU.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para textos en inglés (feature extraction).
- Búsqueda semántica y recuperación de información mediante similitud coseno entre vectores.
- Clustering y deduplicación de documentos a partir de representaciones vectoriales.
- Clasificación de texto por similitud con prototipos o ejemplos etiquetados.
- Ejecución en NPU Qualcomm Hexagon HTP v68 a través de ONNX Runtime QNN.
- Procesamiento por lotes con latencia medida en hardware QCS6490 DragonWing.
- No soporta generación de texto, tool calling, agentes, visión ni audio (es un encoder, no un modelo generativo).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica en dispositivos de borde: el modelo genera embeddings de consultas y documentos en la NPU local, permitiendo recuperación offline en dispositivos con Qualcomm Hexagon sin enviar datos a la nube.
- Sistemas de recomendación en tiempo real en hardware embebido: con 4,36 embeddings por segundo en QCS6490, se pueden vectorizar catálogos pequeños y calcular similitudes localmente.
- Deduplicación y agrupación de contenidos en aplicaciones móviles o industriales: los vectores de 1024 dimensiones permiten detectar documentos casi idénticos mediante umbrales de similitud coseno.
- Moderación y filtrado semántico en el borde: comparar entradas de usuario contra una lista de prototipos de contenido no deseado sin salir del dispositivo.
- Indexación de documentación técnica en entornos con conectividad limitada: el encoder procesa fragmentos de hasta 256 tokens para construir índices vectoriales locales.
- Clasificación zero-shot de tickets o mensajes: usar embeddings de descripciones de categorías como prototipos y asignar la clase más cercana por similitud coseno.
- Integración en pipelines ONNX Runtime existentes: al distribuirse como binarios QNN, se puede cargar con `onnxruntime-qnn` junto al script de ejemplo `run_bge_m3_qc.py` para validación y benchmarking.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`, 2 shards) | QCS6490 DragonWing | W8A16 | 372,8 MB | 229,57 ms (4,36 emb/s) | cos 0,9967 |

La paridad de similitud coseno de 0,9967 frente al modelo original indica una degradación mínima en la calidad de los embeddings tras la cuantización W8A16. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, MTEB, etc.) para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: el binario compilado ocupa 372,8 MB repartido en 2 shards; el repo completo pesa 0,4 GB.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing validada). No está confirmado el soporte en otras versiones de HTP.
- No está pensado para GPU de consumo (RTX 4090, etc.); para esas plataformas conviene usar el modelo base `intfloat/e5-large` en formato estándar.
- Despliegue: ONNX Runtime con el proveedor `onnxruntime-qnn`; dependencias `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`.
- Latencia medida: 229,57 ms por inferencia con `seq=256` y 2 shards en QCS6490, equivalente a 4,36 embeddings por segundo.
- Throughput y latencia en otros hardwares: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/e5-large-QC | no disponible (~335M en base) | 256 tokens | Binarios QNN (W8A16) para Hexagon NPU | MIT | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| intfloat/e5-large (base) | ~335M (no confirmado en la información) | 512 tokens en el modelo original (no confirmado) | Safetensors / PyTorch | MIT | Hugging Face, ampliamente usado |
| Alternativas de embeddings en inglés de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada en la información proporcionada es frente al modelo base `intfloat/e5-large`, del que deriva por cuantización y compilación. No se han encontrado en la información disponible comparativas con otros modelos de embeddings cuantizados para NPU.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni validado para otros idiomas.
- Longitud de contexto fija de 256 tokens en esta compilación, inferior a la del modelo base; textos más largos deben truncarse o dividirse.
- Es un encoder de embeddings, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La cuantización W8A16 introduce una pequeña pérdida de calidad (paridad coseno 0,9967), aceptable para recuperación pero a considerar en tareas sensibles.
- Dependencia de hardware específico: los binarios QNN están compilados para Hexagon HTP v68; no son portables a CPU, GPU ni a otras NPUs sin recompilación.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- Licencia MIT heredada del modelo base; se recomienda revisar el archivo NOTICE del repositorio para condiciones adicionales.
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones erróneas en dominios muy alejados de los datos de entrenamiento del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/e5-large-QC
- Modelo base: https://huggingface.co/intfloat/e5-large/tree/4dc6d853a804
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencia (referenciado en la model card): NOTICE dentro del repositorio de Hugging Face
