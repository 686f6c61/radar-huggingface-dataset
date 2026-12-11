# ridloabelian/tamengnusa-qwen3-4b-guard-lora

## Resumen

TamengNusa v1.0 es un adaptador QLoRA de 4 bits (NF4) entrenado sobre Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario ridloabelian. No es un modelo base completo, sino un adaptador PEFT de 33,03 millones de parametros entrenables (0,8145 % del modelo base) que actua como razonador de seguridad generativa de segunda etapa dentro de la suite de seguridad digital indonesia TamengNusa v1.0. Su funcion es recibir texto en indonesio (chats, comentarios en redes, SMS, correos o documentos) y emitir un unico objeto JSON estricto que clasifica la amenaza digital, el nivel de riesgo, la presencia de ofuscacion Unicode, las categorias de datos personales expuestas segun la ley indonesia UU PDP n.º 27/2022 y consejos concretos de seguridad para el ciudadano.

El problema que resuelve es muy especifico: la deteccion estructurada de amenazas digitales tipicas del ecosistema indonesio (promocion de juego online ilegal o judol, estafas de phishing con APK, prestamos e inversiones ilegales o pinjol, suplantacion de pequenas empresas o UMKM y exposicion de PII), con salida en JSON valido y sin charla Markdown alrededor. La relevancia practica esta en que el modelo base sin ajustar solo produce JSON estricto en el 41,67 % de los casos y acierta la categoria de amenaza en el 24,67 %, mientras que el adaptador alcanza el 100 % de JSON valido y el 99,67 % de acierto de categoria en un conjunto de evaluacion de 300 casos no vistos.

El adaptador se distribuye como pesos safetensors de PEFT (0,1 GB de repositorio) bajo licencia Apache 2.0, soporta los idiomas indonesio, javanes, sundanés e ingles, y esta pensado para desplegarse en pareja con un clasificador mmBERT ONNX de primera etapa (135,11 MB, ~77,8 ms por consulta en CPU de 2 nucleos) que enmascara los valores de PII antes de escalar los mensajes sospechosos al Qwen3-4B ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 33,03 M entrenables en el adaptador (0,8145 % de los ~4B del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4; inferencia documentada con `--load-in-4bit` para GPUs de <=16 GB (p. ej. Tesla T4) |
| Idiomas soportados | Indonesio (id), javanes (jv), sundanés (su), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en formato transformers |
| Configuracion LoRA | r=16, lora_alpha=32 |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Dataset de entrenamiento | ridloabelian/tamengnusa-bench (`llm_sft_train.jsonl`, 1.800 filas estratificadas) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. La configuracion LoRA usa rango 16 y lora_alpha 32, lo que produce 33,03 millones de parametros entrenables, un 0,8145 % del total del modelo base. El entrenamiento se realiza en cuantizacion 4 bits NF4, lo que permite ajustar el modelo con requisitos de memoria reducidos. La inferencia documentada admite tambien carga en 4 bits para GPUs de hasta 16 GB, como una Tesla T4.

El conjunto de entrenamiento es `llm_sft_train.jsonl` del dataset `ridloabelian/tamengnusa-bench`, con 1.800 filas estratificadas. La evaluacion se realiza sobre `llm_sft_eval`, una particion de test de 300 casos estratificados con cero solapamiento en texto, marcas, dominios o entidades PII respecto al entrenamiento, lo que refuerza la validez de las metricas reportadas. La innovacion tecnica principal no esta en la arquitectura (que es un LoRA estandar) sino en el diseno de la tarea: salida JSON estricta de un solo objeto, sin fences ni texto adicional, con `enable_thinking=False` para suprimir las etiquetas think del modelo base y garantizar parseabilidad directa. El modelo esta disenado como segunda etapa de un pipeline de dos fases, donde la primera etapa (mmBERT ONNX QUInt8) enmascara PII y filtra trafico seguro.

## Capacidades

- Clasificacion estructurada de amenazas digitales indonesias en seis categorias: `safe`, `judol_promotion`, `scam_phishing_apk`, `pinjol_investasi_ilegal`, `impersonation_umkm_fraud` y `pii_exposure_only`.
- Deteccion de ofuscacion Unicode, homoglifos y caracteres de ancho cero en el texto de entrada.
- Deteccion de categorias de PII segun la UU PDP n.º 27/2022: NIK, KK, NPWP, BPJS, telefono/WhatsApp (PHONE_WA), cuenta financiera (FIN_ACCOUNT) y direccion de identidad (ID_ADDRESS).
- Generacion de indicadores de fraude interpretables (`detected_signals`) y consejos de seguridad ciudadana en bahasa indonesio (`citizen_advice`).
- Salida en JSON estricto de un solo objeto, sin Markdown ni fences, apta para parseo directo.
- Soporte multilingue en indonesio, javanes, sundanés e ingles.
- Capacidad de razonamiento de seguridad generativa de segunda etapa en pipelines de guardrail.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Moderacion de comentarios y chats en plataformas indonesias: el modelo clasifica cada mensaje en una de las seis categorias de amenaza y devuelve JSON parseable, lo que permite integrarlo directamente en colas de moderacion sin post-procesado de texto.
- Deteccion de promocion de juego online ilegal (judol): identifica promociones con ofuscacion Unicode u homoglifos (por ejemplo, caracteres de ancho completo o alfabetos decorativos) que evaden filtros basados en palabras clave, gracias a la metrica de recall del 99 % en amenazas ofuscadas.
- Proteccion contra phishing y estafas con APK: clasifica SMS, correos y mensajes con enlaces maliciosos o solicitudes de instalacion de aplicaciones, y genera consejos ciudadanos concretos en bahasa indonesio.
- Deteccion de prestamos e inversiones ilegales (pinjol): identifica ofertas de credito o inversion con senales de fraude y las etiqueta como `pinjol_investasi_ilegal` para su escalado a equipos de cumplimiento.
- Cumplimiento de la UU PDP n.º 27/2022: el modelo detecta y categoriza PII expuesta (NIK, KK, NPWP, BPJS, telefonos, cuentas financieras, direcciones) con un F1 de 0,9663, lo que lo hace util para auditorias de exposicion de datos en comunicaciones.
- Pipeline de dos etapas para produccion de baja latencia: la primera etapa mmBERT ONNX (135,11 MB, ~77,8 ms por consulta en CPU de 2 nucleos) enmascara PII y filtra trafico seguro, y solo los mensajes marcados o ambiguos se escalan al Qwen3-4B ajustado para el JSON de auditoria estructurada.
- Suplantacion de pequenas empresas (UMKM): detecta mensajes que se hacen pasar por comercios locales para obtener datos o pagos, con etiqueta `impersonation_umkm_fraud` y senales de fraude interpretables.
- Analisis de documentos y correos en lote: la salida JSON estricta facilita el procesamiento por lotes y el almacenamiento en bases de datos para paneles de analistas de seguridad.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre TamengNusa-Bench LLM SFT Unseen Eval (300 casos no vistos, sin solapamiento con entrenamiento). Comparativa entre el modelo base sin ajustar y el adaptador:

| Metrica | Base sin ajustar | TamengNusa-Qwen3-4B-Guard-LoRA | Ganancia |
|---|---|---|---|
| Strict Raw JSON Rate (mayor es mejor) | 41,67 % (0,4167) | 100,00 % (1,0000) | +58,33 pp |
| Schema-Valid JSON Rate (mayor es mejor) | 41,67 % (0,4167) | 100,00 % (1,0000) | +58,33 pp |
| 6-Class Threat Accuracy (mayor es mejor) | 24,67 % (0,2467) | 99,67 % (0,9967) | +75,00 pp |
| 6-Class Threat Macro-F1 (mayor es mejor) | 0,3005 | 0,9967 | +0,6962 |
| Obfuscated Threat Recall (mayor es mejor) | 0,2900 | 0,9900 | +0,7000 |
| Hard-Negative Safe Specificity (mayor es mejor) | 0,6200 | 1,0000 | +0,3800 |
| Hard-Negative False Positive Rate (menor es mejor) | 0,3800 | 0,0000 | -0,3800 |
| UU-PDP PII Category F1 (mayor es mejor) | 0,0467 | 0,9663 | +0,9196 |

Nota: las metricas del model-index figuran como no verificadas (`verified: false`) y proceden del propio autor del modelo. No se han publicado otros resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,1 GB; el modelo base Qwen3-4B-Instruct-2507 en 4 bits requiere aproximadamente 3-4 GB de VRAM para los pesos, mas overhead de activaciones y cache KV. La model card documenta `--load-in-4bit` para GPUs de hasta 16 GB, como la Tesla T4.
- GPU recomendadas: Tesla T4 (16 GB) como minimo documentado; A100, H100 o RTX 4090 para mayor throughput y contextos mas largos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-16 GB de VRAM segun la cuantizacion; la carga en 4 bits esta documentada explicitamente para T4.
- Opciones de despliegue: transformers + peft (documentado en `inference_example.py`); el modelo base puede servirse con vLLM o TGI, aunque el adaptador LoRA requiere soporte de adaptadores en el servidor. Para CPU de baja latencia se recomienda la primera etapa mmBERT ONNX (QUInt8, ~77,8 ms por consulta en 2 nucleos).
- Latencia y throughput: no disponible para el adaptador Qwen3-4B; la unica cifra publicada es la de la etapa 1 mmBERT (~77,8 ms por consulta en CPU de 2 nucleos).
- Se recomienda `enable_thinking=False` y `do_sample=False` para inferencia determinista y salida JSON directa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TamengNusa-Qwen3-4B-Guard-LoRA | 33,03 M entrenables sobre ~4B (adaptador LoRA) | no disponible | Guardrail estructurado de amenazas digitales indonesias y PII UU PDP | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-4B-Instruct-2507 (base sin ajustar) | ~4B | no disponible | LLM generalista multilingue | Apache 2.0 | Hugging Face |
| ridloabelian/tamengnusa-mmbert-guard-onnx (etapa 1 del mismo pipeline) | no disponible (135,11 MB QUInt8 ONNX) | no disponible | Clasificacion y enmascarado de PII de baja latencia en CPU | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de guardrail de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen3-4B-Instruct-2507 como base con peft para funcionar.
- Las metricas de benchmark son declaradas por el autor y figuran como no verificadas (`verified: false`); no han sido reproducidas de forma independiente.
- El entrenamiento se limita a 1.800 filas y la evaluacion a 300 casos; el rendimiento en dominios o jergas no cubiertas puede degradarse.
- El modelo esta especializado en el contexto legal y linguistico indonesio (UU PDP n.º 27/2022); su aplicacion fuera de Indonesia o en otros marcos normativos no esta validada.
- Riesgo de alucinacion en la generacion de `citizen_advice` y `detected_signals`: son textos generativos y deben revisarse si se muestran directamente al usuario final.
- La deteccion de PII puede producir falsos negativos en formatos no vistos; no debe usarse como unico control de cumplimiento normativo.
- Sesgos potenciales derivados del dataset de entrenamiento y del modelo base Qwen3, no documentados en detalle.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe respetarse.
- Requiere `enable_thinking=False` para evitar etiquetas think en la salida; sin esta configuracion el JSON puede no ser parseable directamente.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/tamengnusa-qwen3-4b-guard-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/ridloabelian/tamengnusa-bench
- Etapa 1 del pipeline (mmBERT ONNX): https://huggingface.co/ridloabelian/tamengnusa-mmbert-guard-onnx
- Script de inferencia: `inference_example.py` en el repositorio del modelo
