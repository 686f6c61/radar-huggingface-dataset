# OpenTensorLab/Qwen3.5-9B-Signature

## Resumen

Qwen3.5-9B-Signature es un modelo vision-language afinado por OpenTensorLab a partir de Qwen/Qwen3.5-9B, especializado en verificacion de firmas en documentos: deteccion, localizacion con cajas delimitadoras, atribucion de rol del firmante, conteo y VQA documental. El ajuste se realizo con Unsloth sobre el dataset propietario `OpenTensorLab/signature-detection-sft`, y todas las respuestas se emiten en un JSON estricto y validable con Pydantic, lo que lo hace apto para integrarse directamente en pipelines de extraccion estructurada.

El modelo aborda un problema concreto del Document AI: saber no solo si hay una firma en la pagina, sino que rol (Director, Secretario, Solicitante, Apoderado, etc.) la ha estampado, donde esta y como rechazar firmas inexistentes sin generar falsos positivos. Para ello se entrena en cuatro tareas complementarias: grounding positivo, rechazo de negativos duros, descubrimiento abierto de todas las firmas de la pagina y VQA de inventario de firmantes.

Es relevante ahora porque la digitalizacion de procesos administrativos (contratos, vales, formularios multi-firmante) exige verificacion automatica de firmas con salida determinista, y porque la familia incluye artefactos cuantizados W4A16 y adaptadores LoRA pensados para servir en produccion con vLLM en una sola GPU. El checkpoint recomendado por el autor es la variante de 9B en BF16 fusionado (9.653.104.368 parametros, repositorio de 19,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (pipeline image-text-to-text) basado en Qwen3.5 |
| Parametros totales | 9.653.104.368 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 16384 tokens (valor usado en los ejemplos de despliegue con vLLM; maximo oficial del modelo base no disponible) |
| Tipos de cuantizacion | BF16 (checkpoint fusionado) y W4A16 (release cuantizada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (checkpoint fusionado en BF16) de Qwen/Qwen3.5-9B, un modelo vision-language con capacidades de image-text-to-text. El entrenamiento se realizo con la libreria Unsloth sobre el dataset `OpenTensorLab/signature-detection-sft`, un conjunto de datos SFT orientado a deteccion de firmas con anotaciones de rol y coordenadas. No se publica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se uso RLHF o DPO; el enfoque documentado es SFT puro para tareas de grounding visual.

La innovacion tecnica destacable es el esquema de salida: todas las respuestas se normalizan a un unico JSON Pydantic-validado con campos `answer` (resumen en lenguaje natural), `is_present` (booleano), `count` (entero) y `signatures` (lista de objetos con `role` y `bbox_2d`). Las coordenadas se normalizan al rango [0, 1000] relativo a la imagen en orientacion vertical (0 grados), lo que exige transponer el EXIF de las imagenes de entrada antes de inferir. La familia incluye tambien adaptadores LoRA (r=16, alpha=16 para 9B; r=16, alpha=32 para 4B) que permiten servir el modelo como adapter sobre el modelo base cuantizado.

## Capacidades

- Verificacion de firma por rol (positive_grounding): determina si un rol concreto ha firmado y devuelve coordenadas exactas [x1, y1, x2, y2] normalizadas a [0, 1000].
- Rechazo de negativos duros (hard_negative_grounding): devuelve "is_present": false y "signatures": [] cuando se consulta por un rol plausible pero ausente, suprimiendo falsos positivos por alucinacion.
- Descubrimiento abierto (open_discovery): escanea la pagina completa y extrae todas las firmas con su rol asociado y caja delimitadora.
- VQA documental (pure_vqa): responde preguntas de conteo de firmas e inventario de roles de firmantes en el mismo esquema JSON.
- Salida estructurada determinista validable con Pydantic, apta para structured outputs.
- Vision e integracion de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling / agentes: no disponible (no se documenta explicitamente, aunque el esquema JSON estructurado facilita la integracion en agentes).
- Capacidades multilingues: no disponible.

## Casos de uso

- Verificacion automatica de contratos multi-firmante: el modelo comprueba que cada rol requerido (Director, Secretario, Apoderado, etc.) haya firmado y devuelve las coordenadas exactas de cada firma, permitiendo rechazar automaticamente contratos incompletos.
- Auditoria de compliance documental: al soportar negativos duros, puede detectar de forma fiable la ausencia de firmas en roles obligatorios sin inventar firmas inexistentes, clave para procesos regulados.
- Digitalizacion de vales y formularios: el modo open_discovery localiza todas las firmas de una pagina con su rol asociado, util para indexar documentos escaneados en archivos digitales.
- Extraccion estructurada en pipelines ETL: la salida JSON Pydantic-validada se integra directamente en sistemas de gestion documental sin postprocesado de texto libre.
- VQA sobre documentos firmados: permite responder preguntas como "cuantas firmas hay" o "que roles han firmado" en interfaces conversacionales de back-office.
- Control de calidad en flujos de OCR: las bounding boxes normalizadas permiten recortar regiones de firma para verificacion biometrica posterior o para alimentar un segundo modelo especializado.
- Despliegue multi-tenant con LoRA: el adaptador puede cargarse sobre el modelo base cuantizado en vLLM, compartiendo un unico servidor entre varias tareas de extraccion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma cualitativamente que el checkpoint de 9B ofrece la mejor precision espacial, desambiguacion de roles y rechazo de negativos duros, pero no incluye metricas cuantitativas ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada en BF16 (9,65 B parametros): aproximadamente 19-20 GB solo de pesos, mas overhead de KV cache y vision; requiere GPU de 24 GB o superior (RTX 4090/3090, A10, L4 en configuraciones ajustadas, o A100/H100 con margen).
- VRAM estimada con la variante W4A16: aproximadamente 6-7 GB de pesos, apta para servir en una sola GPU de consumo de 12-16 GB segun la model card ("high-throughput production serving on single-GPU setups").
- La variante 4B (no este checkpoint) es la recomendada para VRAM restringida y baja latencia.
- GPU recomendadas: RTX 4090 o RTX 3090 para el checkpoint W4A16 en local; A100 o H100 para servir el checkpoint BF16 fusionado con contexto completo y alto throughput.
- Opciones de despliegue: vLLM (recomendado, con ejemplos oficiales para checkpoint fusionado, cuantizado y LoRA adapter, con prefix caching y thinking deshabilitado via `enable_thinking: false`); compatibilidad con transformers (library_name); Ollama y llama.cpp: no disponible (no se mencionan).
- Latencia y throughput: no disponibles como cifras; la model card posiciona la variante W4A16 como la opcion de alto throughput para produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tarea | Licencia |
|---|---|---|---|---|
| OpenTensorLab/Qwen3.5-9B-Signature | 9,65 B | BF16 fusionado | Deteccion de firmas, grounding, VQA documental | Apache-2.0 |
| OpenTensorLab/Qwen3.5-9B-Signature-W4A16 | 9,65 B | W4A16 cuantizado | Serving en produccion en una GPU | Apache-2.0 |
| OpenTensorLab/Qwen3.5-4B-Signature | no disponible (4B) | BF16 fusionado | Extraccion documental con VRAM limitada | Apache-2.0 |
| Qwen/Qwen3.5-9B (base) | 9,65 B | BF16 | Modelo vision-language generalista | no disponible en la informacion proporcionada |

No se conocen en la informacion disponible modelos de terceros comparables en la misma tarea especializada; los sustitutos habituales serian detectores de firmas dedicados (por ejemplo, modelos YOLO afinados) que, a diferencia de este modelo, no ofrecen atribucion de rol ni razonamiento en lenguaje natural integrado.

## Limitaciones y advertencias

- Las coordenadas se normalizan suponiendo la imagen en orientacion vertical (0 grados); si la entrada no se corrige con transposicion EXIF, las bounding boxes seran incorrectas.
- El modelo esta especializado en firmas y roles de firmante; su rendimiento en tareas vision-language generales puede haberse degradado respecto al modelo base por el fine-tune especializado (catastrophic forgetting no evaluado en la documentacion).
- No hay benchmarks publicos, por lo que la precision real (incluido el rechazo de falsos positivos) debe validarse sobre datos propios antes de produccion.
- Idiomas soportados y comportamiento multilingue no documentados.
- Sesgos conocidos: no disponibles; al tratarse de un dataset SFT propietario, la distribucion de tipos de documentos y roles puede sesgar el modelo hacia los formatos del dataset.
- La licencia Apache-2.0 permite uso comercial sin restricciones relevantes.
- En los ejemplos de vLLM se recomienda deshabilitar el modo thinking (`enable_thinking: false`); si se habilita, la salida podria incluir razonamiento previo al JSON y romper el parsing con Pydantic.
- Riesgo de alucinacion: mitigado por entrenamiento en negativos duros segun la model card, pero no eliminado; se recomienda validacion con umbrales sobre las coordenadas.

## Enlaces

- Model card: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature
- Variante cuantizada W4A16: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-W4A16
- Adaptador LoRA 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-Adapter
- Variante 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature
- Adaptador LoRA 4B: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature-Adapter
- Coleccion completa: https://huggingface.co/collections/OpenTensorLab/signature-detection
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenTensorLab/signature-detection-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
