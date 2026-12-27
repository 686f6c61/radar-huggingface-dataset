# SkrOYC/clef-2

## Resumen
Clef-2 es un modelo de decision multimodal desarrollado por SkrOYC (con interfaz compatible con el ecosistema Cloudflare/SystemOne) construido sobre el backbone Qwen4-35B-A3B en BF16, incluyendo su encoder de vision. En lugar de generar texto libre, el modelo recibe un estado (texto, JSON, imagenes o video) junto con un esquema de preguntas tipadas y devuelve, en un unico forward pass, las probabilidades de cada opcion permitida.

La innovacion principal es el diseno de "decision model": un joint schema head que lee los estados ocultos finales del backbone y puntua conjuntamente las opciones de todas las preguntas, eliminando la necesidad de generacion autoregresiva y de parsers de salida. Resulta relevante para pipelines de clasificacion y enrutamiento deterministas donde se exige salida estructurada tipada y controlable, con soporte nativo para `noul` (booleano), `choice` (seleccion entre opciones) y `score` (escala ordinal).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone Qwen4 MoE (Qwen/Qwen4-35B-A3B) + joint schema head |
| Parametros totales | 56.823.261.843 |
| Parametros activos | No disponible explicitamente en metadatos (el backbone se etiqueta como 35B-A3B) |
| Longitud de contexto | 16.384 tokens por defecto (`max_length` configurable en `encode_record`) |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-*.safetensors`, `joint_head.safetensors`) |

## Arquitectura y entrenamiento
Clef-2 combina dos componentes: un backbone Qwen4-35B-A3B, un transformer Mixture-of-Experts multimodal con encoder de vision, y un joint schema head, un head transformer adicional que consume los estados ocultos finales del backbone y produce un logit por opcion permitida en todas las preguntas del esquema. La salida se convierte en probabilidades mediante softmax por pregunta.

El procesamiento es no autoregresivo: no hay generacion libre ni parseo de texto. El tokenizador nativo Qwen4 (`tiktoken.model`, `tokenization_qwen4.py`) y el processor de imagenes y video formalizan el estado de entrada, y `encode_record`/`collate_records` construyen lotes que pueden mezclar registros solo de texto con registros visuales. No se detallan en la informacion disponible los datos de entrenamiento (tokens, composicion del dataset, si hubo RLHF/DPO).

## Capacidades
- Clasificacion y decision tipada: preguntas de tipo `noul` (booleano), `choice` (seleccion entre opciones con criterios) y `score` (escala ordinal con niveles).
- Salida estructurada probabilistica: un logit por opcion permitida; softmax por pregunta para obtener confianza.
- Decision conjunta multi-pregunta en un solo forward pass (joint scoring).
- Procesamiento multimodal: entrada de texto, JSON, imagenes (PIL) y video (arrays de fotogramas).
- Compatibilidad con la API Jev/SystemOne (`systemone`): respuestas `choice` con opcion seleccionada, confianza y probabilidades; `score` con puntuacion esperada, confianza, leyenda y probabilidades por nivel; `noul` con probabilidad de verdadero.
- Soporte de lotes mixtos texto/visual y batching con `collate_records`.
- No soporta generacion de texto libre ni dialogo general (por diseno).
- No hay datos disponibles sobre tool calling ni capacidades de agente.

## Casos de uso
- Enrutamiento de tickets de soporte: con un esquema `choice` de departamentos y `score` de urgencia, el modelo asigna cada mensaje al equipo adecuado en un forward pass, sin parseo de salida.
- Triaje de incidencias de servicio: la pregunta `noul` ("Is a service down?") con estado textual permite activar alertas con una probabilidad calibrada de verdadero.
- Clasificacion de facturas y recibos: usando la entrada de imagenes junto con preguntas `noul` y `choice` sobre legibilidad, estado de pago o importe declarado.
- Validacion de contratos: preguntas `choice` y `noul` sobre clausulas con criterios definidos, al estilo de ContractNLI, para cribar documentos antes de revision humana.
- Filtrado de seguridad de contenido: evaluacion de imagenes y videos con preguntas booleanas o escalas de riesgo definidas en el esquema.
- Enrutamiento de consultas a modelos o herramientas en RouterBench: la entrada `choice` elige el destino con calidad de seleccion medible (80,0 en RouterBench).
- Clasificacion de intenciones en asistentes: BANKING77 y CLINC150+OOS son escenarios directos de `choice` sobre texto de usuario.

## Benchmarks y rendimiento
Resultados de decision index interno sobre el espacio publico Jev Decision Index (exactitud exacta por caso salvo indicacion):

| Benchmark | Clef-2 | Clef | Baseten Bison 1 | LiquidAI D1.3 Ultra |
|---|---|---|---|---|
| BFCL (case exact accuracy) | 99,4 | 98,5 | 98,1 | 97,6 |
| ToolRet (nDCG@10) | 65,3 | 69,1 | 72,9 | 69,3 |
| API-Bank (accuracy) | 94,9 | 91,9 | 89,2 | 87,8 |
| BANKING77 (macro-F1) | 96,0 | 94,1 | 92,4 | 92,1 |
| CLINC150+OOS (macro-F1) | 99,0 | 97,4 | 97,5 | 94,4 |
| RouterBench (selected quality, quality objective) | 80,0 | 79,7 | 79,8 | 79,5 |
| Home appliance simulator (case exact accuracy) | 87,5 | 80,7 | 100,0 | 84,1 |
| SGD/SGD-X (macro-F1) | 44,7 | 43,8 | 73,4 | 73,0 |
| ContractNLI (macro-F1) | 84,5 | 81,4 | 86,2 | 84,7 |
| ANLI | (dato no completo en la model card proporcionada) | | | |

## Requisitos de hardware
- El repositorio ocupa 113,9 GB y los pesos se publican en BF16 con ~56,8B parametros totales, lo que exige almacenamiento y memoria considerables.
- VRAM estimada para inferencia en BF16: alrededor de 110-120 GB para pesos y activaciones, lo que encaja en H100 80GB en configuracion multi-GPU o A100 80GB x2; no cabe en GPUs consumer de 24 GB.
- El codigo de carga expone `offload_ngram_to_cpu=True`, lo que permite aliviar parte de la memoria del componente n-gram hacia CPU.
- Opciones de despliegue: transformers (Python) mediante `load_release_model`; la integracion SGLang esta marcada como "coming soon"; no se mencionan llama.cpp, Ollama ni TGI para este formato de salida tipica.
- No hay datos disponibles de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave (Decision Index) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 | ~56,8B totales (backbone 35B-A3B) | 16.384 | BFCL 99,4; API-Bank 94,9; BANKING77 96,0 | Apache-2.0 | Hugging Face SkrOYC/clef-2 |
| Clef | no disponible | no disponible | BFCL 98,5; API-Bank 91,9; BANKING77 94,1 | no disponible en esta busqueda | Cloudflare/clef en Hugging Face |
| Baseten Bison 1 | no disponible | no disponible | BFCL 98,1; ToolRet 72,9; SGD/SGD-X 73,4 | no disponible | no disponible |
| LiquidAI D1.3 Ultra | no disponible | no disponible | BFCL 97,6; API-Bank 87,8; RouterBench 79,5 | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo de decision: no genera texto libre; cualquier caso que requiera respuesta abierta queda fuera de su diseno.
- En ToolRet (65,3), SGD/SGD-X (44,7), ContractNLI (84,5) y el simulador de electrodomesticos (87,5), Clef-2 queda por debajo de Bison 1; en RouterBench solo mejora minimamente.
- Los resultados de decision proceden de un benchmark interno sobre el espacio publico Jev Decision Index, no de una evaluacion independiente.
- La model card advierte que las puntuaciones no constituyen una medicion de calidad multimodal, pese a soportar imagenes y video.
- No hay datos publicados sobre sesgos, idiomas soportados ni tasas de calibracion en produccion.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan restricciones adicionales derivadas del backbone Qwen4 (conviene revisar la licencia de Qwen/Qwen4-35B-A3B antes de productivizar).
- La integracion SGLang aun no esta disponible y la carga requiere del codigo custom (`joint_schema_model.py`) presente en el repo.
- El ejemplo de uso de la model card descarga "Cloudflare/clef-2" con token, pero el modelo publicado aqui es SkrOYC/clef-2; verificar que el repositorio referenciado corresponde antes de ejecutar en produccion.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/SkrOYC/clef-2
- Hugging Face (Clef original): https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Espacio de benchmark Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
