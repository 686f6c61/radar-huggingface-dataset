# smolnikov/Ameli-LeadGuard-118M-ONNX

## Resumen

Ameli-LeadGuard-118M-ONNX es un clasificador binario de texto disenado para detectar spam en formularios web, desarrollado por Smolnikov Research como parte de la coleccion Ameli de modelos rusos multimodales y agenticos. Se construye sobre el backbone `intfloat/multilingual-e5-small` (118 millones de parametros) y se distribuye en dos artefactos ONNX: uno en FP32 (450 MB) y otro cuantizado dinamicamente a INT8 (113 MB), ambos con calibracion de probabilidades mediante escalado de Platt.

El modelo resuelve la clasificacion de envios de formularios web (nombre del remitente y mensaje) como spam o consulta de negocio legitima en tres idiomas: ruso, ingles y kazajo. Su relevancia practica radica en su tamano reducido, que permite despliegue en CPU sin GPU, y en su diseno para operar como filtro autonomo o como verificador de segunda etapa en cascadas de moderacion, escalando solo los envios ambiguos con probabilidades en el rango [0,15, 0,85].

La evaluacion publicada se realizo sobre un conjunto sintetico OOD disjunto de 400 ejemplos, reportando un ROC-AUC de 0,99952 en FP32 y 0,99844 en INT8, con una tasa de falsos positivos del 1,08 % y 1,61 % respectivamente a un umbral de 0,55.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone `intfloat/multilingual-e5-small`) |
| Parametros totales | 118 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Definida por `max_length` en `calibration.json`; valor concreto no disponible |
| Tipos de cuantizacion | FP32 (model.onnx, 450 MB) e INT8 dinamica (model_int8.onnx, 113 MB) |
| Idiomas soportados | Ruso (ru), ingles (en), kazajo (kk) |
| Licencia | MIT |
| Formato de pesos | ONNX (mas tokenizer.json, calibration.json y sha256sums.txt) |

## Arquitectura y entrenamiento

El modelo utiliza como backbone el encoder transformer `intfloat/multilingual-e5-small`, de 118 millones de parametros, al que se anade una cabeza de clasificacion binaria para la tarea spam/legitimo. La salida se compone de dos logits; la probabilidad de spam se obtiene aplicando escalado de Platt sobre el margen `m = logits[1] - logits[0]` con los parametros `a` y `b` almacenados en `calibration.json`. El proceso de exportacion genera dos grafos ONNX: uno con pesos en FP32 y otro con cuantizacion dinamica a INT8, pensado para minimizar el uso de memoria y acelerar la inferencia en CPU.

El entrenamiento se realizo exclusivamente con conjuntos de datos sinteticos auditados de consultas de negocio B2B frente a spam de formularios web, en rusos, ingles y kazajo, sin registros de clientes, personales ni privados. No se detalla en la informacion disponible el numero de tokens empleados, la composicion exacta del dataset ni si se aplico RLHF o DPO, algo poco habitual en un clasificador de este tipo. El autor destaca un "canary" de seguridad B2B sintetico (n=22) con 0 falsos positivos en ambos artefactos.

## Capacidades

- Clasificacion binaria de texto: distingue spam de consultas legitima en formularios web.
- Multilingue en ruso, ingles y kazajo.
- Formato de entrada especifico con prefijo `query:` y plantilla `Name: <sender_name> / Message: `.
- Calibracion de probabilidades mediante escalado de Platt, con umbral operativo recomendado de 0,55.
- Modo verificador en cascada: solo escala envios con probabilidad entre 0,15 y 0,85.
- Compatibilidad con inferencia en CPU mediante ONNX Runtime.
- Suministra hashes SHA-256 (`sha256sums.txt`) para verificacion de integridad.
- No dispone de tool calling, capacidades de agente, generacion de texto, vision ni razonamiento multi-paso, al ser un clasificador puro.

## Casos de uso

- Moderacion de formularios de contacto B2B: filtrar envios spam antes de que lleguen al CRM, usando `model_int8.onnx` en CPU para clasificar cada envio con una latencia minima y liberando al equipo comercial de consultas automatizadas.
- Verificador de segunda etapa en cascadas de moderacion: situar el modelo detras de un filtro rapido y escalar solo los casos con probabilidad entre 0,15 y 0,85, reduciendo falsos positivos y positivos a un coste de computo muy bajo.
- Clasificacion de leads en portales rusos y kazajos: desplegar en servidores sin GPU para segmentar consultas en ruso y kazajo, idiomas con menor cobertura en clasificadores genericos.
- Filtro antispam en formularios de registro o suscripcion: bloquear automaticamente mensajes con contenido promocional o bot antes de la revision humana.
- Etiquetado previo en pipelines de datos: clasificar grandes volumenes de mensajes almacenados para entrenar o curar futuros modelos de moderacion.
- Monitorizacion de abuso en plataformas de anuncios clasificados: detectar contactos enriquecidos con informacion de remitente usando la plantilla `Name:` + `Message:` que incorpora la identidad del emisor.
- Evaluacion de robustez linguistica en entornos multilingues: usar los tres idiomas soportados para validar la clasificacion frente a variaciones de idioma dentro de una misma plataforma.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto sintetico OOD disjunto (`n=400`):

| Artefacto | Tamano | ROC-AUC | PR-AUC | Brier | Recall / FPR @ 0,55 | RU ROC | EN ROC | KK ROC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `model.onnx` (FP32) | 450 MB | 0,99952 | 0,99955 | 0,01289 | 98,13 % / 1,08 % | 0,99973 | 1,00000 | 0,99265 |
| `model_int8.onnx` (INT8) | 113 MB | 0,99844 | 0,99841 | 0,01713 | 98,60 % / 1,61 % | 0,99911 | 0,99725 | 0,98897 |

Canary de seguridad B2B sintetico (`n=22`): 0 falsos positivos en FP32 e INT8.

No se han publicado resultados de benchmarks en la informacion disponible frente a modelos externos de la misma categoria.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; ambos artefactos corren en CPU con ONNX Runtime. En memoria, el grafo INT8 ocupa aproximadamente 113 MB y el FP32 unos 450 MB.
- GPU recomendadas: no aplica de forma obligatoria; si se usa GPU, cualquier tarjeta con soporte de ONNX Runtime (CUDA o ROCm) es suficiente por el tamano del modelo.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~1 GB de memoria disponible, aunque no es su objetivo principal.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion directa con `onnxruntime` y `tokenizers`; compatible con frameworks que acepten grafos ONNX como servicio HTTP o batch offline.
- Latencia y throughput: no disponibles en la informacion proporcionada. El tamano INT8 (113 MB) sugiere inferencia por debajo de decenas de milisegundos por muestra en CPU moderno, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| Ameli-LeadGuard-118M-ONNX | 118 M | Definido por `calibration.json` | ru, en, kk | MIT | ONNX (FP32 e INT8) | Clasificador spam/consulta con calibracion de Platt |
| `intfloat/multilingual-e5-small` (base) | 118 M | 512 tokens (segun model card del backbone) | Multilingue (incluye ru, en, kk) | MIT | safetensors, ONNX en hubs de terceros | Encoder multilingue de recuperacion; no es un clasificador spam especifico |
| Clasificadores spam multilingues en CPU (alternativas de la biblioteca `simpletransformers`/`transformers`) | Variable | Variable | Variable | Variable segun autor | PyTorch / ONNX | No se dispone de metricas comparables publicadas en la informacion disponible |

No se han publicado comparativas directas frente a modelos de spam detection especificos en la informacion disponible.

## Limitaciones y advertencias

- Evaluacion sobre datos sinteticos: las metricas se midieron sobre un conjunto OOD sintetico (`n=400`), por lo que el rendimiento en trafico real de formularios puede diferir significativamente.
- Sesgo de dominio: el modelo se entreno sobre consultas B2B y spam de formularios web; puede degradarse en otros dominios (por ejemplo, atencion al cliente o mensajes informales).
- Cobertura limitada de idiomas: solo ruso, ingles y kazajo; otros idiomas pueden clasificarse de forma poco fiable.
- Riesgo de alucinacion no aplica como tal por ser un clasificador, pero si pueden darse falsos positivos y falsos negativos en entradas atipicas o adversariales.
- Requiere respetar estrictamente la plantilla de entrada y la longitud maxima de `calibration.json`; usar otra formulacion puede invalidar la calibracion de Platt.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el usuario debe verificar la integridad con `sha256sums.txt` y revisar los terminos del backbone `intfloat/multilingual-e5-small` (tambien MIT).
- No se especifican detalles sobre el proceso de cuantizacion INT8 (calibracion, capas afectadas) ni sobre el analisis de sesgos.
- Proyecto recien publicado (0 descargas, 0 likes en el momento de la consulta): sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smolnikov/Ameli-LeadGuard-118M-ONNX
- Backbone: https://huggingface.co/intfloat/multilingual-e5-small
- Coleccion Ameli Russian Multimodal & Agentic Models: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
