# YuYamada/ja-pii-detector-k64-onnx

## Resumen

ja-pii-detector-k64-onnx es un modelo de clasificación de tokens (token-classification) especializado en la detección de información personal identificable (PII) en textos en japonés e inglés. Lo desarrolla YuYamada y se distribuye como una versión cuantizada en formato ONNX del modelo base YuYamada/ja-pii-detector, derivado a su vez de la familia de filtros de privacidad de OpenAI (openai_privacy_filter). Su función es etiquetar fragmentos de texto que contienen datos sensibles —nombres, direcciones, números de teléfono, identificadores— para permitir su anonimización o redacción automática antes de almacenar o procesar el texto.

El modelo está pensado para ejecutarse en entornos web y de borde: los tags incluyen WebGPU y ONNX, lo que indica que puede desplegarse en el navegador o en dispositivos sin GPU dedicada. El sufijo "k64" sugiere una configuración de cuantización con granularidad de 64 bloques, orientada a reducir el tamaño del repositorio (1,0 GB) manteniendo la precisión de la tarea de etiquetado.

Es relevante ahora porque la detección de PII se ha convertido en un requisito de cumplimiento (RGPD, normativas japonesas de protección de datos) y porque permite ejecutar la redacción de datos sensibles en local, sin enviar el texto a un servicio externo. El acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para token-classification (derivado de openai_privacy_filter); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (configuracion k64); resto de variantes no disponible |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |
| Pipeline | token-classification |
| Modelo base | YuYamada/ja-pii-detector (a su vez basado en openai_privacy_filter) |
| Tamano del repositorio | 1,0 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo es una adaptacion del filtro de privacidad de OpenAI (openai_privacy_filter), reentrenado o ajustado por YuYamada para el modelo base ja-pii-detector y posteriormente exportado y cuantizado a ONNX. La tarea es de clasificacion de tokens: cada token recibe una etiqueta BIO (begin/inside/outside) que indica si pertenece a una entidad PII y de que tipo. La version k64 aplica cuantizacion por bloques sobre los pesos para reducir el tamano y permitir inferencia en WebGPU y CPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a un modelo de etiquetado). Tampoco se detalla la innovacion de cuantizacion mas alla del sufijo k64. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Deteccion y clasificacion de entidades PII en texto: nombres, direcciones, telefonos, correos, identificadores y otras categorias segun el esquema del modelo base.
- Etiquetado a nivel de token con formato BIO, apto para pipelines de anonimizacion y redaccion.
- Soporte bilingue japones-ingles.
- Ejecucion en navegador mediante ONNX Runtime Web y WebGPU.
- Inferencia en CPU sin GPU dedicada gracias a la cuantizacion.
- Integracion en pipelines de preprocesamiento de texto antes de almacenamiento o envio a LLMs.
- No soporta tool calling, agentes ni generacion de texto: es un modelo discriminativo de etiquetado.

## Casos de uso

- Redaccion de PII en logs: el modelo etiqueta nombres y telefonos en registros de aplicacion antes de enviarlos a un sistema de observabilidad, evitando fugas de datos personales.
- Preprocesamiento previo a LLMs: se ejecuta sobre las consultas de usuario para enmascarar datos sensibles antes de enviarlas a una API de modelo generativo, cumpliendo requisitos de minimizacion de datos.
- Cumplimiento del RGPD en formularios: deteccion automatica de campos que contienen datos personales para decidir su cifrado o su eliminacion.
- Anonimizacion de corpus para investigacion: limpieza de datasets en japones e ingles antes de su publicacion o comparticion.
- Ejecucion en el navegador con WebGPU: extension o aplicacion web que resalta PII en tiempo real mientras el usuario escribe, sin enviar el texto a un servidor.
- Filtrado en pipelines de atencion al cliente: deteccion de datos personales en transcripciones de chat para su redaccion antes de almacenarlas.
- Moderacion y auditoria documental: marcado de documentos internos que contienen informacion sensible para su revision por el equipo de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 1,0 GB, por lo que la inferencia en FP16 o cuantizada cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con soporte WebGPU (navegadores modernos) o GPU consumer tipo RTX 3060/4060 en adelante; el modelo es pequeno para su tamano de repositorio.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, WebGPU), ONNX Runtime Web para navegador; compatible con servidores de inferencia que acepten ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| ja-pii-detector-k64-onnx | no disponible | no disponible | Deteccion PII (ja/en) | apache-2.0 | ONNX |
| YuYamada/ja-pii-detector | no disponible | no disponible | Deteccion PII (ja/en) | no disponible | safetensors (presumible) |
| openai_privacy_filter | no disponible | no disponible | Deteccion PII | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Solo cubre japones e ingles; el rendimiento en otros idiomas no esta garantizado.
- Es un modelo discriminativo de etiquetado, no genera texto ni razona; no debe usarse como sustituto de un LLM.
- Riesgo de falsos negativos en PII: la deteccion puede fallar en formatos poco frecuentes, texto ruidoso o entidades ambiguas, por lo que conviene combinarlo con reglas y revision humana en entornos criticos.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre su evaluacion en dominios concretos.
- La cuantizacion k64 puede degradar ligeramente la precision respecto al modelo base sin cuantizar; no se han publicado metricas que lo cuantifiquen.
- No se detalla el esquema exacto de etiquetas PII soportado; debe consultarse la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuYamada/ja-pii-detector-k64-onnx
- Modelo base: https://huggingface.co/YuYamada/ja-pii-detector
- Filtro de privacidad de OpenAI (referencia): https://huggingface.co/openai/privacy-filter
