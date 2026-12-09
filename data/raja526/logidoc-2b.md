# Raja526/LogiDoc-2B

## Resumen

LogiDoc-2B es un modelo de visión-lenguaje (VLM) de 2.274 millones de parámetros especializado en la extracción estructurada de documentos logísticos multipágina: facturas comerciales, conocimientos de embarque (bills of lading) y listas de empaque (packing lists). Lo desarrolla el usuario Raja526 y parte del modelo base Qwen/Qwen3.5-2B, sobre el que se aplica un ajuste fino supervisado (SFT) seguido de aprendizaje por refuerzo con recompensas verificables (RLVR/GRPO).

Su propuesta diferencial es el procesamiento con estado (stateful map-reduce) de documentos de una a cuatro o más páginas: el modelo arrastra un estado compacto entre páginas (número de documento, número de orden de compra, último número de línea, contenedor activo) para reconstruir relaciones que cruzan los límites de página, como subtotales heredados o claves foráneas de contenedores ISO 6346. El resultado se emite como JSON relacional estricto.

Es relevante porque demuestra que una tarea documental de producción puede resolverse con un modelo de 2B parámetros ejecutado localmente en 4 GB de VRAM (el autor cita una NVIDIA Quadro P1000 con llama.cpp en cuantización Q8_0), sin depender de APIs externas. La model card reporta un 97,78 % de tasa de JSON válido sobre 45 documentos multipágina no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model transformer sobre Qwen3.5-2B (image-text-to-text) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (backbone) + mmproj F16; bfloat16 en transformers |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-2B, un transformer multimodal de tipo image-text-to-text que combina un codificador visual con un decodificador de lenguaje. Sobre esa base, el autor aplica dos fases: un ajuste fino supervisado (SFT) sobre el dataset Raja526/LogiDoc-2B-Dataset y una posterior optimización con RLVR mediante GRPO, donde la recompensa es verificable de forma determinista (esquema JSON válido, coincidencia exacta de identificadores críticos, F1 de tuplas de líneas de pedido y consistencia aritmética).

La innovación técnica principal es el esquema de extracción con estado tipo map-reduce: cada página se procesa secuencialmente y el modelo recibe como entrada un estado compacto de las páginas anteriores, lo que permite resolver tablas con descripciones de SKU partidas en varias líneas, banners de grupo de contenedores, subtotales heredados y claves foráneas de manifiesto. El autor acompaña el modelo con una puerta de verificación determinista (`logidoc_audit.py`) que comprueba a nivel de fila que cantidad × precio unitario = total de línea, la continuidad de subtotales entre páginas, la reconciliación del total del documento y la integridad referencial de contenedores, marcando cada documento como AUTO_APPROVED o NEEDS_HUMAN_REVIEW. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Extracción de documentos logísticos multipágina a JSON relacional estricto (facturas comerciales, bills of lading, packing lists).
- Procesamiento con estado entre páginas: arrastra document_number, po_number, last_line_no y active_container.
- Parseo de tablas complejas: descripciones de SKU partidas en varias líneas, banners de grupo de contenedores, subtotales heredados.
- Validación de claves foráneas de contenedores ISO 6346 en manifiestos.
- Generación determinista (do_sample=False en el ejemplo de la model card).
- Verificación determinista externa mediante `logidoc_audit.py` (aritmética por fila, continuidad de subtotales, reconciliación de totales, integridad referencial).
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de cuentas por pagar: el modelo extrae facturas comerciales multipágina a JSON estructurado, de modo que un ERP puede conciliar líneas de pedido y totales sin intervención manual; la puerta de auditoría marca los documentos dudosos para revisión.
- Digitalización de conocimientos de embarque: convierte bills of lading con manifiestos de contenedores en registros relacionales, validando las claves foráneas ISO 6346 contra el manifiesto del documento.
- Reconciliación de listas de empaque: procesa packing lists con descripciones de SKU partidas en varias líneas y subtotales heredados entre páginas, generando una tabla de líneas consistente.
- Validación previa a la carga en sistemas aduaneros: el JSON de salida y la auditoría determinista permiten descartar documentos con aritmética inconsistente antes de enviarlos a la declaración.
- Despliegue en edge o en equipos de oficina sin GPU dedicada: al ejecutarse en 4 GB de VRAM con llama.cpp, puede correr en estaciones de trabajo modestas o en portátiles con GPU de gama de entrada.
- Procesamiento por lotes de archivos históricos: el esquema map-reduce con estado permite recorrer secuencialmente documentos de varias páginas y reconstruir relaciones entre ellas en pipelines nocturnos.
- Extracción asistida con revisión humana: la clasificación AUTO_APPROVED / NEEDS_HUMAN_REVIEW permite enrutar solo los casos dudosos a un operador, reduciendo el coste de revisión.

## Benchmarks y rendimiento

Evaluación sobre 45 documentos logísticos multipágina no vistos, con GGUF Q8_0 y mmproj F16, ejecutada localmente en una NVIDIA Quadro P1000 (4 GB VRAM) con `llama-mtmd-cli`:

| Metrica | LogiDoc-2B (Q8_0 GGUF) |
|---|---|
| Tasa de JSON de esquema valido | 97,78 % (44/45) |
| Coincidencia exacta de ID critico (document_number + po_number) | 97,78 % (44/45) |
| F1 medio de tuplas de lineas de pedido | 95,33 % (36/45 documentos con F1 del 100 %) |
| Tasa de aprobacion de auditoria determinista (AUTO_APPROVED) | 84,44 % (cero aprobaciones falsas de aritmetica o claves foraneas) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en cuantización Q8_0 GGUF con mmproj F16, según la model card; en bfloat16 el peso del modelo ronda los 4,5 GB, por lo que la inferencia en transformers requiere más memoria que la versión cuantizada.
- GPU recomendadas: el autor valida una NVIDIA Quadro P1000 (4 GB). Cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) debería ser suficiente; para bfloat16 se recomienda al menos 8 GB.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más usando llama.cpp con Q8_0.
- Opciones de despliegue: transformers (AutoModelForImageTextToText con bfloat16), llama.cpp (`llama-mtmd-cli`), y en general herramientas compatibles con GGUF multimodal. No se documenta soporte explícito de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. A continuación se compara únicamente con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| LogiDoc-2B | 2.274 M | No disponible | Extraccion documental logistica multipagina | No disponible | safetensors, GGUF |
| Qwen3.5-2B (base) | ~2.000 M | No disponible | VLM generalista | No disponible | safetensors |

No se dispone de información sobre otros modelos comparables de extracción documental en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en documentos logísticos (facturas, bills of lading, packing lists); su rendimiento fuera de ese dominio no está documentado.
- El benchmark se realizó sobre solo 45 documentos, una muestra pequeña que limita la confianza estadística de las métricas reportadas.
- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Qwen3.5-2B antes de desplegarlo en producción.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación inherente a los VLM: la puerta de auditoría determinista mitiga errores aritméticos y de integridad referencial, pero no cubre todos los campos extraídos.
- Un 15,56 % de los documentos del benchmark no pasaron la auditoría automática, lo que exige un flujo de revisión humana en producción.
- El procesamiento es secuencial página a página (map-reduce con estado), lo que limita el paralelismo y aumenta la latencia en documentos largos.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento.
- El repositorio tiene muy pocas descargas y likes, y fue creado recientemente; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raja526/LogiDoc-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/Raja526/LogiDoc-2B-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
