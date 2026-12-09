# Raja526/LogiDoc-2B-GGUF

## Resumen

LogiDoc-2B es un modelo de lenguaje y visión (VLM) de 2.000 millones de parámetros especializado en la extracción estructurada de documentos de la cadena de suministro. Lo desarrolla el usuario Raja526 y parte de una base Qwen3.5-2B, sobre la que se aplicó un ajuste supervisado (SFT) seguido de aprendizaje por refuerzo con recompensas verificables (RLVR/GRPO). Su objetivo concreto es convertir facturas comerciales, conocimientos de embarque (bills of lading) y listas de empaque (packing lists) en JSON estricto, manteniendo el estado entre páginas de un mismo documento.

La versión publicada en este repositorio es una cuantización GGUF pensada para ejecutarse en llama.cpp sobre hardware muy modesto: incluye el backbone de lenguaje en Q8_0 (1,98 GB) y un proyector multimodal en F16 (637 MB), lo que permite inferencia en GPUs con 4 GB de VRAM. El autor reporta métricas de extracción sobre 45 documentos no vistos, con una tasa de JSON válido del 97,78 % y un F1 medio de tuplas de línea de pedido del 95,33 %.

Es relevante ahora porque demuestra que un modelo pequeño, entrenado específicamente con verificación programática de recompensas, puede alcanzar fiabilidad de esquema en tareas documentales donde los modelos generalistas suelen fallar, y hacerlo en hardware de gama baja. No obstante, la información pública disponible es escasa: no hay licencia declarada, ni idiomas, ni detalles del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-2B; backbone de lenguaje + proyector visual |
| Parámetros totales | 1.942.653.248 (backbone de lenguaje, safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el ejemplo de uso del autor (valor recomendado en el quickstart) |
| Tipos de cuantización | Q8_0 (backbone, 1,98 GB) y F16 (mmproj, 637 MB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el modelo base |
| Modelo base | Raja526/LogiDoc-2B (a su vez basado en Qwen3.5-2B) |
| Tamaño del repositorio | 2,7 GB |
| Entrenamiento | SFT + RLVR/GRPO |
| Compatibilidad | endpoints_compatible, conversacional |

## Arquitectura y entrenamiento

LogiDoc-2B es un modelo visión-lenguaje con un backbone de lenguaje de 2B parámetros (Qwen3.5-2B) y un proyector multimodal separado que se distribuye en F16. El pipeline de entrenamiento combina un ajuste supervisado sobre pares documento-JSON y una fase de RLVR (Reinforcement Learning with Verifiable Rewards) implementada con GRPO, donde las recompensas se derivan de comprobaciones verificables: validez del esquema JSON, coincidencia exacta de identificadores críticos (document_number, po_number), F1 de tuplas de línea de pedido y consistencia aritmética (subtotales, totales).

La innovación destacable no está en la arquitectura sino en el enfoque de entrenamiento: usar recompensas programáticas verificables en lugar de preferencias humanas permite optimizar directamente métricas de negocio medibles, como la tasa de aprobación automática en auditoría. El modelo está diseñado para extracción con estado entre páginas: el prompt incluye el estado acumulado de páginas anteriores, de modo que los campos que abarcan varias páginas se consolidan correctamente.

## Capacidades

- Extracción de documentos a JSON estricto: facturas comerciales, conocimientos de embarque y listas de empaque.
- Procesamiento multimodal de imágenes de página (documentos escaneados o renderizados).
- Extracción con estado multi-página: recibe y actualiza un estado JSON acumulado entre páginas.
- Extracción de campos críticos: número de documento, número de orden de compra (PO), líneas de pedido con SKU, cantidades, precios unitarios y subtotales.
- Verificación aritmética implícita: el modelo produce totales y subtotales coherentes, lo que permite auditoría automática.
- Salida determinista con temperatura 0,0, adecuada para pipelines de extracción.
- Capacidad conversacional (tag conversational) y compatibilidad con endpoints.
- Razonamiento general, código o matemáticas avanzadas: no documentado; el modelo está especializado y no se declaran capacidades generalistas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Digitalización de facturas comerciales: el modelo recibe la imagen de cada página y devuelve un JSON con cabecera y líneas de detalle; su Q8_0 preserva la precisión numérica en cantidades y precios, lo que reduce errores de redondeo en la contabilidad.
- Procesamiento de conocimientos de embarque multi-página: gracias al estado acumulado entre páginas, puede consolidar campos que se reparten entre varias hojas (puerto de origen, transportista, número de contenedor) en un único registro.
- Extracción de listas de empaque para logística: convierte tablas de bultos, pesos y dimensiones en estructuras JSON que se cargan directamente en un WMS o ERP.
- Auditoría automática de documentos: la tasa de aprobación AUTO_APPROVED del 84,44 % con cero falsos aprobados en comprobaciones matemáticas permite usar el modelo como primer filtro en un flujo de cuentas por pagar, derivando solo los casos dudosos a revisión humana.
- Despliegue en entornos con hardware limitado: con 4 GB de VRAM (por ejemplo, una Quadro P1000) se puede ejecutar en sucursales, almacenes o dispositivos de borde sin GPU de datacenter, usando llama.cpp.
- Enriquecimiento de pipelines RPA: integrado vía llama-mtmd-cli o llama.cpp, el modelo actúa como paso de extracción estructurada dentro de automatizaciones que antes requerían plantillas OCR frágiles.
- Validación de pedidos de compra: la coincidencia exacta de po_number y document_number (97,78 %) permite cruzar facturas recibidas contra órdenes de compra registradas y detectar discrepancias automáticamente.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 45 documentos multi-página de cadena de suministro no vistos, evaluados en una NVIDIA Quadro P1000 (4 GB VRAM) con llama-mtmd-cli:

| Métrica | LogiDoc-2B (Q8_0 GGUF) |
|---|---|
| Tasa de esquema JSON válido | 97,78 % (44/45) |
| Coincidencia exacta de ID crítico (document_number + po_number) | 97,78 % (44/45) |
| F1 medio de tuplas de línea de pedido | 95,33 % (36/45 documentos con coincidencia exacta) |
| Tasa de aprobación de auditoría determinista (AUTO_APPROVED) | 84,44 % (cero falsos aprobados en matemáticas/FK) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GB en total (1,98 GB del backbone Q8_0 + 637 MB del mmproj F16); el autor indica que cabe en 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; el autor valida en NVIDIA Quadro P1000. GPUs consumer como RTX 3060, RTX 4060 o superiores funcionan con holgura.
- Cabe en GPU consumer: sí, en modelos con 4 GB o más. Con `--no-mmproj-offload` se recomienda mantener el proyector en CPU en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli para multimodal), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; el tag endpoints_compatible sugiere compatibilidad con APIs tipo endpoint.
- Parámetros de inferencia del autor: `--image-max-tokens 768`, `-n 2560`, `--temp 0.0`, `-c 4096`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. Como referencia estructural:

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| LogiDoc-2B (Q8_0 GGUF) | ~2B | 4.096 (recomendado) | Extracción documental de cadena de suministro | No disponible | GGUF |
| Qwen3.5-2B (base) | ~2B | No disponible | Modelo generalista visión-lenguaje | No disponible | safetensors |
| Alternativas VLM de ~2B para documentos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables directos con datos verificables en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial permitido; es imprescindible contactar con el autor antes de usarlo en producción.
- Idiomas no declarados: no hay garantía de funcionamiento fuera del inglés (los documentos de ejemplo y el prompt están en inglés).
- Especialización estrecha: entrenado para tres tipos de documento (facturas, conocimientos de embarque y listas de empaque); el rendimiento en otros formatos es desconocido.
- Riesgo de alucinación en campos no presentes: aunque el JSON sea válido, un campo ausente en la imagen podría rellenarse con valores plausibles; la auditoría determinista mitiga parte del riesgo, pero no lo elimina.
- Tasa de aprobación automática del 84,44 %: implica que aproximadamente 1 de cada 6 documentos requiere revisión humana; no es un sistema totalmente autónomo.
- Contexto limitado a 4.096 tokens en la configuración recomendada: documentos con muchas líneas de pedido o prompts de estado extensos pueden truncarse.
- Métricas autoinformadas: los benchmarks provienen del autor, sobre 45 documentos y una única GPU; no han sido replicados de forma independiente.
- Repositorio con 0 descargas y 0 likes: sin validación de la comunidad; tratar como modelo experimental.
- El proyector multimodal en F16 (637 MB) puede ser problemático en GPUs de 4 GB si se descarga a la GPU; usar `--no-mmproj-offload`.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Raja526/LogiDoc-2B-GGUF
- Modelo base: https://huggingface.co/Raja526/LogiDoc-2B
- llama.cpp (runtime recomendado): no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
