# UniversalMetricMismatch/granite-docling-v2-500m-V-CORE-L1

## Resumen

granite-docling-v2-500m-V-CORE-L1 es una recompresión y cuantización del modelo multimodal ibm-granite/granite-docling-v2-500m de IBM, publicada por el usuario UniversalMetricMismatch bajo el marco que el autor denomina V-CORE (L1)-Certified v6.0. El modelo base es un vision-language model orientado a la conversión de documentos a formato estructurado (DocTags), es decir, una tarea de OCR y comprensión de layout documental. Esta variante reduce el tamaño de los pesos de 1.153,2 MB a 526,2 MB mediante una mezcla de capas en INT4 y FP16.

La propuesta concreta del autor es una compresión de 2,19x (‑54,4 %) manteniendo una similitud de coseno de logits de 0,99503 frente a la referencia FP32, con una huella de RAM en CPU de 2,76 GB. El modelo se distribuye tanto en safetensors como en un bundle propietario `.vcore` de 540 MB que, según la model card, incorpora un "pasaporte" de pruebas formales en Lean 4 (27 módulos, 0 sorry). La relevancia práctica está en el despliegue de OCR documental en dispositivos de borde con menos de 3 GB de memoria.

El modelo conserva la arquitectura del original (transformer vision-language de tipo image-text-to-text) y está pensado para idioma inglés. La licencia declarada es Apache 2.0, heredada del modelo base. No debe confundirse el etiquetado "L1-certified" con una certificación de terceros: se trata de una afirmación del publicador, sin verificación independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (image-text-to-text), base ibm-granite/granite-docling-v2-500m |
| Parametros totales | 371.365.306 (safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla INT4 (311 capas) + FP16 (232 capas); bundle `.vcore`; tag 8-bit |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y bundle propietario `.vcore` |
| Tamano del repositorio | 1,1 GB |
| Tamano de pesos declarado | 526,2 MB (safetensors comprimido) / 540 MB (`.vcore`) |
| Pipeline | image-text-to-text |
| Libreria | transformers (con `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del granite-docling-v2-500m de IBM, un vision-language model de ~371 M de parametros disenado para tareas de document understanding y conversion a DocTags. La intervencion del publicador no reentrena el modelo: aplica una asignacion selectiva de precision por capas (311 capas en INT4 y 232 en FP16, con 310 capas filtradas por el denominado "Optimus") para reducir el peso sin degradar la salida OCR. Segun la model card, la fidelidad se mide por similitud de coseno de logits (0,99503 frente a FP32) y por la validez de los DocTags generados (100 % validos).

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si hubo RLHF o DPO; esos datos corresponden al modelo base de IBM y no se detallan en la informacion proporcionada. La innovacion declarada por el publicador es el empaquetado `.vcore` con pruebas formales en Lean 4 y la politica de mezcla de precisiones. Conviene tratar estas afirmaciones como no verificadas de forma independiente.

## Capacidades

- Conversion de imagenes de documentos a DocTags estructurados (OCR con layout).
- Comprension de imagen y texto conjuntamente (image-text-to-text).
- Generacion de texto descriptivo a partir de imagenes de paginas.
- Soporte de prompts conversacionales mediante plantilla de chat (`apply_chat_template`).
- Ejecucion en CPU y GPU (el ejemplo de la model card usa `device="cuda" if available else "cpu"`).
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Tool calling / function calling: no disponible.
- Modo thinking, vision avanzada o audio: no disponible (solo vision para documentos).

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo convierte imagenes de documentos a DocTags, lo que permite extraer campos estructurados en pipelines contables sin depender de OCR comercial.
- Archivado de documentacion tecnica: procesar manuales y reportes en PDF escaneados para generar representaciones estructuradas indexables, aprovechando la fidelidad OCR declarada (100 % DocTags validos).
- Digitalizacion en dispositivos de borde: con una huella de RAM de 2,76 GB en CPU, puede ejecutarse en mini-PC o gateways industriales para escanear documentos localmente sin enviar datos a la nube.
- Preprocesado para RAG documental: usar la salida DocTags como entrada limpia y estructurada para un pipeline de recuperacion aumentada, reduciendo errores de parsing posteriores.
- Automatizacion de back-office: integracion en flujos de validacion de formularios donde se necesita extraer texto y estructura de imagenes de forma determinista (`do_sample=False`).
- Prototipado rapido con transformers: al mantener la interfaz de `AutoProcessor` y un wrapper de vision-seq, permite sustituir el modelo base por esta variante cuantizada para pruebas de concepto con menor requisito de memoria.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la model card del publicador, que comparan la variante cuantizada con el modelo oficial en BF16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | IBM oficial (BF16) | V-CORE Optimus v6 | Mejora / fidelidad |
|---|---|---|---|
| Tamano del modelo | 1.153,2 MB | 526,2 MB | 2,19x compresion (‑54,4 %) |
| Similitud de coseno de logits | 1,00000 | 0,99503 | 99,50 % alineacion vs FP32 |
| RAM pico en CPU | ~4,20 GB | 2,76 GB | Cabe en dispositivos < 3 GB |
| Vision OCR (`<doclang>`) | DocTags validos | 100 % DocTags validos | Sin degradacion OCR |
| Asignacion de capas | 543 capas FP16 | 311 INT4 + 232 FP16 | 310 capas filtradas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de pesos (526 MB) cabria en GPUs con 2-4 GB de VRAM, pero no se confirma en la informacion.
- RAM en CPU: 2,76 GB pico segun la model card, lo que permite ejecucion en dispositivos de menos de 3 GB.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) seria suficiente en teoria, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de pesos, aunque no se confirma.
- Opciones de despliegue: transformers con `trust_remote_code`; el autor ofrece `vcore-web`, `vcore-ui` y `vcore-serve` para el bundle `.vcore`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| granite-docling-v2-500m-V-CORE-L1 | 371 M | no disponible | Apache 2.0 | Hugging Face (54 descargas) | Cuantizado INT4/FP16, bundle `.vcore` |
| ibm-granite/granite-docling-v2-500m (base) | ~500 M (nominal) | no disponible | Apache 2.0 | Hugging Face (IBM) | Referencia BF16, sin cuantizar |
| Otros OCR/VLM de ~500 M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El etiquetado "L1-certified" y las pruebas en Lean 4 son afirmaciones del publicador, sin verificacion independiente disponible.
- El wrapper `VCoreModelForVision2Seq` y el bundle `.vcore` son propietarios y requieren `trust_remote_code=True`, lo que implica ejecutar codigo de terceros.
- La model card contiene errores evidentes (por ejemplo, `images=` sin valor en el ejemplo de codigo), lo que reduce la fiabilidad de la documentacion.
- Riesgo de alucinacion en la generacion de DocTags no cuantificado; la metrica de similitud de logits no garantiza correccion semantica en todos los documentos.
- El repositorio tiene muy poca traccion (54 descargas, 0 likes) y fue creado recientemente, por lo que no hay validacion de la comunidad.
- Aunque la licencia declarada es Apache 2.0, conviene revisar los terminos del modelo base de IBM antes de uso comercial.
- No se especifica la longitud de contexto, lo que limita la planificacion para documentos de muchas paginas.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/granite-docling-v2-500m-V-CORE-L1
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Repositorio del publicador: https://github.com/fomamarkov-creator/vcore-l1-certified
- DOI Zenodo: 10.5281/zenodo.24527692
