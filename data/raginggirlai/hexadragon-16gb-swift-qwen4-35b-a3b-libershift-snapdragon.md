# RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon

## Resumen

HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon es una cuantizacion GGUF en formato IQ2_S de la familia Qwen4-35B-A3B, producida por RagingGirlAI a partir del modelo base akumaburn/Swift-Qwen4-35B-A3B-LiberShift, que a su vez deriva de la version "abliterated" (sin censura) de UkisAI. El objetivo declarado es ejecutar un modelo MoE de 55.500 millones de parametros totales (unos 35.000 millones segun la nomenclatura del modelo y 3.000 millones activos) en equipos con solo 16 GB de memoria, incluidos portatiles con SoC Qualcomm Snapdragon X bajo Linux ARM64.

El modelo se distribuye como GGUF compatible con llama.cpp (build b13489 o posterior) y emplea una receta de cuantizacion generada mediante un proceso de mejora recursiva (RSI, recursive self-improvement) en el que un agente construye, mide y ajusta iterativamente la compresion (build denominada RSI16-486). Incluye proyector de vision separado para tareas image-text-to-text, un modelo borrador para decodificacion especulativa y una arquitectura en dos ficheros GGUF, uno de los cuales es una tabla de n-gramas que permanece en SSD y no en RAM.

Es relevante porque demuestra una tecnica practica para bajar un MoE de 55,5B parametros totales a un presupuesto de memoria de 16 GB con calidad descendida, algo que tipicamente exige 2-3 bits por parametro y 24 GB de almacenamiento, y porque incluye un motor propio (HexaDragon) que combina CPU y NPU en Snapdragon X. La licencia es Apache 2.0, aunque el autor declara el modelo sin salvaguardas y destinado solo a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) tipo transformer, nomenclatura Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | 3B (segun denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama-server |
| Tipos de cuantizacion | IQ2_S (2 bits por parametro, tabla de n-gramas complementaria); vision projector en Q8_0; borrador en 2.0 bits |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo principal y tabla de n-gramas), proyector mmproj GGUF, borrador .hd16 |

## Arquitectura y entrenamiento

La arquitectura es un modelo MoE de la familia Qwen4-35B-A3B. Con 55,5B parametros totales y una designacion "A3B" que indica 3B activos por token, sigue un esquema de enrutamiento disperso estandar de expertos, con pesos cuantizados a IQ2_S (~2 bits) para los expertos y especiales. No se detalla en la informacion disponible el numero de expertos, la dimension de la capa oculta, ni el mecanismo de atencion concreto.

El entrenamiento del modelo base corresponde a UkisAI (Swift-Qwen4-35B-A3B) y a su modificacion abliterated (auck nachtur: Swift-Qwen4-35B-A3B-LiberShift de akumaburn), sin que se publiquen detalles sobre volumenes de tokens, composicion del dataset ni fases de RLHF/DPO. El autor de la cuantizacion, RagingGirlAI, aplica una receta derivada de su build RSI16-486 (obtenida con Chiseled), un proceso de mejora recursiva en el que un agente ajusta hiperparametros de compresion y evalua la calidad resultante. El modelo incluye tecnicas adicionales: proyector de vision Qwen4-35B-A3B en Q8_0, modelo borrador de 2.0 bits para decodificacion especulativa (empleado por el motor HexaDragon propio) y una tabla de n-gramas de 11,5 GB que sirve como memoria auxiliar y se carga desde SSD via `--lazy-mode on`.

## Capacidades

- Generacion de texto conversacional multilingue en ingles y chino.
- Entrada de imagenes (pipeline image-text-to-text) gracias al proyector mmproj-Qwen4-35B-A3B-Q8_0.gguf.
- Razonamiento y generacion de codigo implicitas en la familia Qwen4 (no se detalla soporte especifico de tool calling en la informacion disponible).
- Modelo abliterated: sin filtros de seguridad ni rechazo sistematico.
- Compatible con llama.cpp (b13489+), por lo que hereda las capacidades del runtime (streaming, chat template, soporte GGUF).
- Decodificacion especulativa asistida mediante el borrador .hd16 en el motor HexaDragon-16GB.
- Ejecucion on-device en Snapdragon X (CPU+NPU via motor propio) y en cualquier plataforma con llama.cpp.
- Contexto configurable de hasta 32.768 tokens en el ejemplo de despliegue.

## Casos de uso

- Asistente conversacional on-device en portatiles Snapdragon X de 16 GB: el modelo cabe en memoria gracias a IQ2_S y tabla de n-gramas en SSD, permitiendo un chatbot privado sin envio de datos a la nube, operando en Linux ARM64 con el motor HexaDragon.
- Analisis de imagenes y documentos en local: combinando el proyector mmproj Q8_0 con la ventana de 32.768 tokens, se pueden procesar capturas, figuras o paginas despues de someterlas a OCR, manteniendo el flujo completamente en el dispositivo.
- Generacion de codigo sin conexion en entornos ARM64: el MoE de 3B activos por token ofrece buen throughput en CPU/NPU y se puede integrar en scripts de desarrollo (lint, resumen de diffs, generacion de tests) aunque el rendimiento de calidad en coding a 2 bits debe validarse.
- Investigacion sobre cuantizacion extrema y metodos RSI: el repositorio documenta el proceso de compresion recursiva y proporciona dos variantes (16 GB y 32 GB) para comparar calidad entre presupuestos de memoria.
- Prototipos de agentes conversacionales sin censura en laboratorio: para estudiar comportamiento de modelos sin salvaguardas en tareas de red teaming o analisis de contenido sensible, bajo uso de investigacion.
- Evaluacion de decodificacion especulativa en arquitecturas Snapdragon: el borrador .hd16 y el motor propio permiten medir incrementos de velocidad frente a llama.cpp estandar en el mismo hardware.
- Inferencia hibrida CPU+NPU en Windows o Android tras portabilidad: el autor pide contribuciones para el puerto Windows (engine-windows), los casos de uso seran los mismos que en Linux una vez exista implementacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona mediciones internas de memoria (3,1 GB de RAM fijos bajo Linux) y la existencia de "full measurements" realizados con la build Chiseled, pero no proporciona valores numericos de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM/RAM estimada: 16 GB minimo segun el nombre del modelo y el autor; 3,1 GB fijos de RAM medidos bajo Linux para el runtime; el fichero principal (11,6 GB) reside en RAM hasta donde haya espacio y el resto se lee de SSD.
- Almacenamiento: 24,0 GB de repositorio (11,6 GB modelo + 11,5 GB tabla de n-gramas + 0,6 GB proyector vision + 0,2 GB borrador). La tabla de n-gramas debe permanecer en SSD con `--lazy-mode on`.
- GPU recomendadas: no disponible especificamente; el motor HexaDragon esta disenado para CPU+NPU de Snapdragon X. Con llama.cpp puede ejecutarse en GPUs consumer con >= 12 GB libres en cuantizaciones mayores o mediante offload parcial.
- Cabida en consumer GPU: el modelo en IQ2_S (11,6 GB) cabe en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070 Ti 12 GB) o 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 5080) si se evita cargar la tabla de n-gramas en VRAM; en 24 GB (RTX 4090, RTX 5090) con mayor margen.
- Opciones de despliegue: llama.cpp (b13489+), llama-server, motor HexaDragon-16GB (engine-omarchy-v2/v1) y, por compatibilidad GGUF, runners habituales tipo Ollama con importacion manual o vLLM en su soporte GGUF (no verificado en la informacion disponible).
- Latencia y throughput: no disponibles numericamente; el autor indica que la tabla de n-gramas desde SSD es mas lenta que en RAM, y que el borrador acelera la escritura al emplear decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift (este) | 55,5B totales / ~3B activos | 32.768 (ejemplo) | Apache 2.0 | Hugging Face, GGUF | IQ2_S, abliterated, proyector vision, motor Snapdragon propio |
| Swift-Qwen4-35B-A3B-LiberShift (akumaburn) | familia Qwen4-35B-A3B (~55B) | no disponible | no disponible | Hugging Face | Versiones sin cuantizar; base del presente modelo |
| Qwen4-35B-A3B (familia original) | ~35B-55B MoE | no disponible | no disponible en la informacion | Hugging Face / repos oficiales | Modelo no abliterated, con salvaguardas |
| HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon | misma arquitectura | 32.768 probable | Apache 2.0 | Hugging Face | Version para 32 GB de memoria, mayor calidad de cuantizacion |

No se dispone de comparativas con otros modelos de 3B activos en el mismo presupuesto de cuantizacion (por ejemplo, variantes IQ2 de MoEs Qwen o DeepSeek), por lo que no es posible incluir metricas comparadas.

## Limitaciones y advertencias

- Cuantizacion extrema IQ2_S: degradacion sustancial de calidad frente a originales en FP16/BF16, especialmente en razonamiento y codigo; el autor lo admite al calificar el uso para investigacion.
- Modelo abliterated y sin salvaguardas: puede generar contenido ofensivo, erroneo o danino; el autor recomienda explicitamente uso solo de investigacion.
- Sesgos de los datos de entrenamiento originales de Qwen4 (en, zh) no mitigados por la cuantizacion; el modelo no cubre idiomas distintos del ingles y chino.
- Contexto funcional: aunque la configuracion de llama-server admite 32.768 tokens, el rendimiento efectivo a 2 bits en ventanas largas no esta medido.
- Dependencia de hardware: el motor HexaDragon solo funciona en Linux ARM64 sobre Snapdragon X; el puerto Windows (engine-windows) esta vacio y abierto a contribuciones.
- La tabla de n-gramas de 11,5 GB debe permanecer en SSD; intentar cargarla en RAM invalida el presupuesto de 16 GB y degrada el rendimiento.
- Fichero de borrador .hd16: solo util en el motor propio, no en llama.cpp estandar; la decodificacion especulativa no esta disponible fuera de HexaDragon.
- Sin datos publicados de benchmarks: no es posible comparar objetivamente con modelos similares ni garantizar rendimiento en produccion.
- Licencia Apache 2.0 heredada, pero el autor declara el modelo para investigacion; para uso comercial se recomienda evaluar la procedencia del modelo base (akumaburn y Qwen original).
- Proyecto con 0 descargas y creado el mismo dia de la consulta: sin validacion comunitaria ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon
- Modelo base (Swift-Qwen4-35B-A3B-LiberShift): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo antecesor (Swift-Qwen4-35B-A3B): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Build Chiseled (RSI): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Version 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon
- Motor engine-omarchy-v2: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/tree/main/engine-omarchy-v2
- Motor engine-omarchy-v1: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/tree/main/engine-omarchy-v1
- Directorio reservado para puerto Windows: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/tree/main/engine-windows
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/LICENSE
- Creditos / NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/NOTICE
- Tabla de discusiones: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/discussions
- Omarchy (Linux ARM64): https://omarchy.org
- llama.cpp: no enlazado en la model card; repositorio oficial en github.com/ggml-org/llama.cpp
