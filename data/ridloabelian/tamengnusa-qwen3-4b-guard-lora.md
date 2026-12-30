# ridloabelian/tamengnusa-qwen3-4b-guard-lora

## Resumen

TamengNusa-Qwen3-4B-Guard-LoRA es un adaptador QLoRA de 4 bits (NF4) desarrollado por el usuario ridloabelian sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Actua como la etapa 2 (razonador generativo de seguridad) de la suite TamengNusa v1.0, un conjunto de herramientas orientadas a la seguridad digital en Indonesia. Su funcion es analizar texto en indonesio (chats, comentarios en redes sociales, SMS, correos electronicos o documentos) y emitir un unico objeto JSON estricto que clasifica amenazas digitales y detecta datos personales protegidos por la ley UU PDP n.º 27/2022.

El adaptador cubre una taxonomia de seis clases de amenaza (contenido seguro, promocion de juego online, estafas de phishing con APK, prestamos o inversiones ilegales, suplantacion de identidad de pequenas empresas y exposicion de datos personales) y anade niveles de riesgo, deteccion de ofuscacion Unicode/homoglifos y recomendaciones de seguridad ciudadana en bahasa indonesia. Con solo 33,03 millones de parametros entrenables (0,8145 % del modelo base), consigue mejoras muy pronunciadas frente al modelo base sin ajustar en el banco de evaluacion TamengNusa-Bench (300 casos no vistos): la validez estricta de JSON pasa del 41,67 % al 100 % y la precision en las seis clases de amenaza del 24,67 % al 99,67 %.

Es relevante ahora porque demuestra que un adaptador LoRA de bajo coste sobre un modelo de 4B puede convertir un modelo conversacional generalista en un clasificador estructurado utilizable en produccion, con salida JSON estricta y sin necesidad de fine-tuning completo. Su integracion en una arquitectura de dos etapas (junto a un clasificador mmBERT en ONNX como etapa 1) lo hace adecuado para pipelines de moderacion de bajo coste y baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (LoRA con rango r=16, lora_alpha=32) sobre transformers Qwen3-4B-Instruct-2507 |
| Parametros totales | 33,03 M parametros entrenables (0,8145 % del modelo base); tamano del adaptador en repo ~0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507; no especificada en la informacion) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; soporta carga del modelo base en 4 bits (flag --load-in-4bit en el script de inferencia) |
| Idiomas soportados | indonesio (id), javanes (jv), sundanés (su), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT/LoRA con rango r=16 y lora_alpha=32, entrenado con QLoRA en 4 bits NF4 sobre Qwen/Qwen3-4B-Instruct-2507. Los parametros entrenables suman 33,03 millones, lo que representa un 0,8145 % del total del modelo base. El adaptador se aplica sobre el transformer de Qwen3 y produce respuestas normalizadas como un unico objeto JSON sin fences de Markdown, con soporte para desactivar el modo de razonamiento interno mediante el parametro enable_thinking=False en la plantilla de chat.

El entrenamiento se realizo con el conjunto ridloabelian/tamengnusa-bench (fichero llm_sft_train.jsonl, 1.800 ejemplos segun la informacion de la model card) y se evaluo sobre la particion llm_sft_eval de 300 casos estratificados sin solapamiento en texto, marcas, dominios ni entidades PII respecto a los datos de entrenamiento. La salida cubre seis campos: threat_category (safe, judol_promotion, scam_phishing_apk, pinjol_investasi_ilegal, impersonation_umkm_fraud, pii_exposure_only), risk_level, obfuscation_detected (para caracteres Unicode, homoglifos y zero-width), pii_types_detected (NIK, KK, NPWP, BPJS, PHONE_WA, FIN_ACCOUNT, ID_ADDRESS), detected_signals y citizen_advice. No se detallan en la informacion disponible datos de RLHF ni DPO.

## Capacidades

- Clasificacion de amenazas digitales en indonesio en seis categorias fijas, con nivel de riesgo asociado.
- Deteccion de ofuscacion textual (caracteres Unicode, homoglifos y de anchura cero) en mensajes de fraude y juego online.
- Identificacion de categorias de datos personales protegidos por la UU PDP n.º 27/2022 (NIK, KK, NPWP, BPJS, telefono/WhatsApp, cuentas financieras, direccion identificativa).
- Generacion de JSON estricto y valido como formato de salida, sin texto adicional ni fences de Markdown.
- Produccion de recomendaciones de seguridad ciudadana en bahasa indonesia (campo citizen_advice).
- Operacion como etapa 2 de un pipeline de guardrails de dos etapas junto a un clasificador mmBERT en ONNX.
- Soporte de desactivacion del modo de razonamiento interno (enable_thinking=False) para reducir latencia y ruido en la salida.
- Capacidad multilingue limitada a indonesio, javanes, sundanés e ingles; en la practica, el entrenamiento esta orientado a texto indonesio.

## Casos de uso

- Moderacion de comentarios en redes sociales indonesias: el adaptador analiza cada comentario y devuelve JSON con la categoria de amenaza y el nivel de riesgo, lo que permite bloquear o etiquetar automaticamente promociones de juego online y estafas de phishing.
- Filtrado de SMS y mensajes de WhatsApp sospechosos: al recibir un mensaje con enlaces y datos de contacto, el modelo clasifica si corresponde a un esquema pinjol o a una estafa con descarga de APK y ofrece una recomendacion concreta al usuario.
- Proteccion de datos en atencion al cliente: detecta si una conversacion contiene NIK, NPWP, numero de telefono o cuentas financieras para redactarlos antes de almacenar o reenviar el contenido, alineandose con la UU PDP.
- Revision documental en back office: procesa correos y documentos para señalar exposicion de datos personales y posibles intentos de suplantacion de identidad de pequenas empresas (UMKM).
- Enriquecimiento de un pipeline de dos etapas: la etapa 1 (mmBERT ONNX) descarta el trafico seguro y redacta los valores PII; la etapa 2 (este adaptador) genera la auditoria estructurada y la guia para el ciudadano solo en los casos marcados o ambiguos.
- Generacion de informes de seguridad agregados: como la salida es JSON tipado, se puede ingestar directamente en bases de datos o dashboards para calcular estadisticas de amenazas por categoria, riesgo y tipo de PII.
- Evaluacion comparativa de modelos: el banco TamengNusa-Bench (300 casos) permite medir la calidad de otros modelos base frente a este adaptador en tareas de deteccion de fraude en indonesio.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en TamengNusa-Bench LLM SFT Unseen Eval, 300 casos del split llm_sft_eval sin solapamiento con entrenamiento:

| Metrica | Qwen3-4B-Instruct-2507 base | TamengNusa-Qwen3-4B-Guard-LoRA | Mejora |
|---|---:|---:|---:|
| Validez JSON estricta | 0,4167 | 1,0000 | +58,33 pp |
| Precision en 6 clases de amenaza | 0,2467 | 0,9967 | +75,00 pp |
| Macro-F1 en 6 clases de amenaza | 0,3005 | 0,9967 | +0,6962 |
| Recall en amenazas ofuscadas | 0,2900 | 0,9900 | +0,7000 |
| Especificidad en negativos dificiles seguros | 0,6200 | 1,0000 | +0,3800 |
| Tasa de falsos positivos en negativos dificiles | 0,3800 | 0,0000 | -0,3800 |
| F1 en categorias PII UU PDP | 0,0467 | 0,9663 | +0,9196 |

## Requisitos de hardware

- El adaptador en si es muy pequeno (~0,1 GB en el repositorio); el requisito de VRAM lo marca el modelo base Qwen3-4B-Instruct-2507.
- Con el modelo base en 4 bits (flag --load-in-4bit del script de inferencia), cabe en GPUs con 16 GB o menos, como una Tesla T4, segun el autor.
- En precision completa, se recomienda una GPU con al menos 16-24 GB de VRAM; no hay datos especificos de A100, H100 o RTX 4090 en la informacion disponible.
- Limite especifico de VRAM, latencia y throughput para este adaptador: no disponibles. El autor cita ~77,8 ms por consulta en CPU de 2 nucleos para el modelo de etapa 1 (mmBERT ONNX QUInt8, 135,11 MB), no para este adaptador.
- Despliegue: el autor proporciona un script de inferencia con transformers + peft. Soporte concreto para vLLM, llama.cpp, Ollama o TGI no esta documentado en la model card; al ser un adaptador PEFT sobre safetensors, la via directa es transformers + peft.
- Arquitectura recomendada en produccion: dos etapas, con mmBERT ONNX como filtro de baja latencia y este adaptador como auditoria estructurada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida estructurada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TamengNusa-Qwen3-4B-Guard-LoRA | 33,03 M adaptador sobre Qwen3-4B (~0,81 %) | No disponible | JSON estricto por diseno (100 % en eval) | Apache 2.0 | Hugging Face (adapter PEFT) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4 B | No disponible en la informacion | Sintaxis JSON no forzada (41,67 % valido en eval) | Apache 2.0 | Hugging Face |
| TamengNusa-mmBERT-guard-onnx (etapa 1) | No disponible (ONNX QUInt8 de 135,11 MB) | No disponible | Clasificacion + redaccion de PII | No disponible | Hugging Face |

Como alternativas genericas de clasificacion de fraude/seguridad en indonesio o de guardrails ligeros no constan modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Metrica declarada por el autor y marcada como no verificada (verified: false en el model-index); las cifras de 100 % y 99,67 % provienen de 300 casos de un banco propio y pueden no transferirse a distribuciones reales.
- El adaptador esta especializado en texto indonesio y en la taxonomia concreta de seis clases y siete tipos de PII; el comportamiento fuera de esa taxonomia o en otras lenguas (javanes, sundanés, ingles) no esta evaluado en la informacion disponible.
- Riesgo de alucinacion en el campo citizen_advice y en los detected_signals: son texto libre generado, no verificable automaticamente.
- El modo de razonamiento de Qwen3 debe desactivarse explicitamente (enable_thinking=False) para obtener JSON limpio; sin ello puede aparcar etiquetas think o texto adicional en la salida.
- La deteccion de ofuscacion se limita a Unicode, homoglifos y caracteres zero-width; no se documentan otros vectores como imagenes.
- Licencia Apache 2.0 permisiva para uso comercial, pero el uso en produccion debe acompanarse de validacion propia y monitorizacion de falsos positivos, dado que la evaluacion publicada es limitada.
- El modelo base Qwen3-4B-Instruct-2507 no esta incluido en el repositorio; hay que descargarlo por separado respetando su propia licencia.
- Para extraer la salida JSON sin errores en produccion conviene aplicar validacion de esquema y una politica de reintento o caida segura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/tamengnusa-qwen3-4b-guard-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset TamengNusa-Bench: https://huggingface.co/datasets/ridloabelian/tamengnusa-bench
- Etapa 1 (mmBERT ONNX): https://huggingface.co/ridloabelian/tamengnusa-mmbert-guard-onnx
- Referencia arXiv citada en tags: arxiv:2612.31735
- Script de inferencia: inference_example.py (incluido en el repositorio del modelo)
