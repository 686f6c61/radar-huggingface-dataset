# Withermen/Qwen4-35B-A3B-brasa

## Resumen

Withermen/Qwen4-35B-A3B-brasa es una version cuantizada del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. La cuantizacion, denominada BRASA-VQ-2.31bit + Q4_G32, reduce el peso del modelo de unos 70 GB en BF16 a 23,5 GB, empaquetados en 12 shards `.bcp` de 2,0 GB o menos cada uno.

El objetivo del autor es hacer viable la ejecucion local de un MoE de 35B en GPUs de consumo con tan solo 4 GB de VRAM y 8 GB de RAM, mediante streaming de shards desde SSD y cacheo LRU de expertos. El modelo base emplea una arquitectura hibrida 3:1 de atencion lineal y atencion completa, 256 expertos con enrutamiento Top-8 mas experto compartido, y una ventana de contexto de hasta 1.048.576 tokens.

Su relevancia radica en que demuestra que tecnicas agresivas de cuantizacion vectorial (2,31 bits en las capas de enrutamiento MoE) combinadas con precision mixta Q4_G32 en proyecciones sensibles permiten conservar buena parte de la calidad del modelo original (delta medio de -4,0 puntos en una evaluacion de 5 suites de 100 preguntas) a una fraccion del coste de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (3:1 linear_attention + full_attention), 40 capas |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | BRASA-VQ 2.31-bit (Hadamard + cuantizacion vectorial 4D) + Q4_G32 mixto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bcp` (12 shards de <= 2,0 GB + `model.bcp.index.json`), libreria brasa-cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que alternan atencion lineal y atencion completa en proporcion 3:1. La configuracion MoE consta de 256 expertos con enrutamiento Top-8 mas un experto compartido, con `moe_intermediate_size = 512`. El tamano oculto es 2048, con 16 cabezas Q y 2 cabezas KV de dimension 256, y un vocabulario de 248.320 tokens.

La cuantizacion aplicada por Withermen combina dos esquemas: BRASA-VQ 2.31-bit, que usa transformada de Hadamard y cuantizacion vectorial 4D para los tensores de enrutamiento de los 256 expertos y las capas lineales, y Q4_G32 en precision mixta (con instruccion CUDA `__dp4a` nativa) para las proyecciones sensibles de atencion, gate y cabezas. El resultado son 22.540 tensores distribuidos en 12 shards `.bcp` de 2,0 GB o menos, disenados para streaming HTTP por rangos y ejecucion con memoria mapeada y cache LRU de expertos. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens de preentrenamiento ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modo base (`text-generation`).
- Razonamiento con cuatro modos configurables: xhigh, high, low y off.
- Soporte de contexto largo de hasta 1M tokens gracias a la combinacion de atencion lineal y completa.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible.
- Ejecucion en hardware de consumo mediante streaming de shards y cache LRU de expertos.

## Casos de uso

- Asistente local en estacion de trabajo con GPU de 4 GB: el modelo puede cargarse en una RTX 3050 de 4 GB con 8 GB de RAM y SSD NVMe, manteniendo 33,97 tok/s en muestreo y hasta 61,5 tok/s en el kernel pico. Es adecuado para prototipado y uso personal sin depender de la nube.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada, aprovechando la atencion lineal para reducir el coste cuadratico en las capas 3:1.
- Generacion de codigo asistida en entornos con VRAM limitada: el modelo puede integrarse en editores o scripts locales donde no hay acceso a GPU de datacenter, con la advertencia de que la cuantizacion introduce una perdida de calidad medible.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden reproducir la evaluacion de 5 suites (100 preguntas) frente al modelo BF16 original para medir el impacto de BRASA-VQ 2.31-bit en tareas de sentido comun y conocimiento.
- Despliegue de servidor compatible con OpenAI: `brasa.serve()` expone una API HTTP local en `127.0.0.1:8000`, adecuada para entornos de desarrollo o demos internas.
- Ejecucion en notebooks (Colab, Kaggle): el autor marca el modelo como listo para estas plataformas, lo que permite probar un MoE de 35B en entornos con VRAM limitada y disco persistente.
- Razonamiento con presupuesto de computo variable: los modos xhigh/high/low/off permiten ajustar la profundidad de razonamiento segun la latencia disponible.

## Benchmarks y rendimiento

Evaluacion de 6 suites (20 preguntas por suite, 100 en total para las 5 primeras) comparando el modelo BF16 original via API frente a BRASA-VQ 2.31-bit en 4 GB VRAM + 8 GB RAM:

| Benchmark | Subset | Original BF16 | BRASA-VQ 2.31-bit | Delta |
|---|---|---|---|---|
| ARC-Easy | 20Q | 95,0% (19/20) | 90,0% (18/20) | -5,0% |
| ARC-Challenge | 20Q | 85,0% (17/20) | 80,0% (16/20) | -5,0% |
| MMLU (CS+Phys) | 20Q | 80,0% (16/20) | 75,0% (15/20) | -5,0% |
| HellaSwag | 20Q | 95,0% (19/20) | 95,0% (19/20) | 0,0% |
| BoolQ | 20Q | 80,0% (16/20) | 75,0% (15/20) | -5,0% |
| Media 5 suites | 100Q | 87,0% (87/100) | 83,0% (83/100) | -4,0% |
| GSM8K (`decode_bonus=0.15`) | 12Q | 50,0% (6/12) | 8,3% (1/12) | -41,7% |

Metricas de despliegue en RTX 3050 4GB:

| Metrica | Original BF16 API | BRASA-VQ 2.31-bit |
|---|---|---|
| Huella de hardware | ~70 GB BF16 (80 GB+ VRAM) | <= 4,0 GB VRAM + <= 8,0 GB RAM + SSD (23,44 GB disco) |
| Velocidad de decodificacion | API en la nube | 33,97 tok/s (muestreo), 43,26 tok/s (CUDA Graph), 61,5 tok/s (pico) |

Nota: los conjuntos de evaluacion son muy pequenos (20 preguntas por suite), por lo que los deltas tienen alta varianza. La caida en GSM8K (de 50,0% a 8,3%) es notable y el autor la atribuye al enrutamiento de decodificacion rapida (`decode_bonus=0.15`).

## Requisitos de hardware

- VRAM estimada para inferencia: <= 4,0 GB VRAM en el esquema BRASA-VQ 2.31-bit, con <= 8,0 GB de RAM del sistema y 23,44 GB de disco SSD para los shards.
- GPU recomendadas: RTX 3050 4GB (medida por el autor); cualquier GPU consumer con 4 GB o mas de VRAM y soporte CUDA `__dp4a`.
- Cabe en GPU consumer: si, en GPUs de 4 GB en adelante, con streaming de shards desde SSD.
- Opciones de despliegue: libreria `brasa-cpp` (`brasa.load`, `brasa.serve`), interfaz Fuego (selector multi-modelo con cacheo de VRAM residente y streaming de RAM), y ejecucion en Colab y Kaggle. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,97 tok/s en muestreo, 43,26 tok/s con CUDA Graph y 61,5 tok/s en el kernel pico, medidos en RTX 3050 4GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Withermen/Qwen4-35B-A3B-brasa | 35B totales / ~3B activos | 1M | BRASA-VQ 2.31-bit + Q4_G32 | Apache 2.0 | Hugging Face (brasa-cpp) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | 1M | BF16 | Apache 2.0 | Hugging Face |
| Modelos MoE de 30B-40B con cuantizacion GGUF Q4 | ~30-40B | variable | GGUF Q4 | variable | Hugging Face / Ollama |

El modelo base BF16 requiere ~70 GB de almacenamiento y 80 GB+ de VRAM, frente a los 23,5 GB y 4 GB de VRAM de la version BRASA-VQ. Frente a cuantizaciones GGUF Q4 convencionales, BRASA-VQ 2.31-bit reduce aun mas el peso, aunque con una perdida de calidad documentada de -4,0 puntos en la media de 5 suites. No se dispone de datos comparativos con otros modelos MoE concretos en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se realizo con conjuntos muy pequenos (20 preguntas por suite, 12 en GSM8K), por lo que los resultados tienen alta incertidumbre estadistica y no son extrapolables a benchmarks completos.
- Caida severa en GSM8K (de 50,0% a 8,3%) con `decode_bonus=0.15`; el modelo cuantizado no es fiable para tareas matematicas en esa configuracion.
- Perdida media de -4,0 puntos en las 5 suites de sentido comun y conocimiento respecto al BF16 original.
- La cuantizacion a 2,31 bits en tensores de enrutamiento MoE puede introducir sesgos y artefactos no medidos en las suites evaluadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion deben verificarse por separado en cuanto a terminos de atribucion.
- Dependencia de la libreria `brasa-cpp` y del formato `.bcp`: no hay soporte documentado en ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad en produccion.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta, lo que indica una adopcion muy baja y ausencia de validacion comunitaria.
- El modelo fue creado en diciembre de 2026; no se dispone de informacion sobre mantenimiento o actualizaciones posteriores.
- El rendimiento de 33,97-61,5 tok/s se midio en una RTX 3050 4GB; en GPUs con menos VRAM o sin SSD NVMe el streaming de shards puede degradar la latencia de forma significativa.

## Enlaces

- Hugging Face: https://huggingface.co/Withermen/Qwen4-35B-A3B-brasa
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/withermen/brasa-cpp
- Paquete PyPI: https://pypi.org/project/brasa-cpp/
- Google Colab: https://colab.research.google.com/
- Kaggle: https://www.kaggle.com/
