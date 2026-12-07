# ridloabelian/tamengnusa-qwen3-4b-guard-lora

## Resumen

TamengNusa-Qwen3-4B-Guard-LoRA es un adaptador QLoRA de 4 bits (NF4) publicado por el usuario ridloabelian sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su funcion es actuar como razonador generativo de seguridad (Stage-2) dentro de una suite denominada TamengNusa v1.0, orientada a la proteccion digital del ciudadano indonesio. El adaptador recibe texto en indonesio (chat, comentarios, SMS, correo o documentos) y devuelve un unico objeto JSON estricto que clasifica la amenaza, estima el riesgo, detecta ofuscacion Unicode, identifica categorias de datos personales segun la ley UU PDP n. 27/2022 y genera consejos de seguridad para el usuario.

El adaptador tiene 33,03 millones de parametros entrenables, lo que representa el 0,8145 por ciento del modelo base, con rango LoRA r=16 y lora_alpha=32. La relevancia actual reside en su enfoque de guardrail estructurado y auditable: no se limita a generar texto libre, sino que produce JSON validable por esquema, lo que facilita su integracion en pipelines de moderacion y cumplimiento normativo. Se distribuye con licencia Apache 2.0 y soporta indonesio, javanes, sundanés e ingles.

La arquitectura subyacente es la del transformer denso Qwen3-4B-Instruct-2507, sobre el que se aplica el adaptador PEFT. El modelo esta pensado para desplegarse en dos etapas junto a un clasificador ONNX ligero (mmBERT) que filtra trafico seguro y enmascara datos personales antes de escalar los casos ambiguos al adaptador generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) con adaptador QLoRA (PEFT) |
| Parametros totales | 4B en el modelo base; 33,03 M entrenables en el adaptador (0,8145 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 en entrenamiento; inferencia con `--load-in-4bit` para GPUs de hasta 16 GB |
| Idiomas soportados | Indonesio (id), javanes (jv), sundanés (su), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA en cuantizacion 4-bit NF4 sobre Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parametros. La configuracion LoRA emplea r=16 y lora_alpha=32, con 33,03 M de parametros entrenables. El entrenamiento utiliza el dataset ridloabelian/tamengnusa-bench, concretamente el fichero llm_sft_train.jsonl con 1.800 filas estratificadas y sin truncamiento a max_length. La salida se fuerza a un unico objeto JSON sin fences de Markdown, y se soporta `enable_thinking=False` para desactivar el modo de razonamiento del modelo base y obtener respuestas directas.

La innovacion principal es el diseno de la tarea: clasificacion de seis clases de amenaza digital indonesia (safe, judol_promotion, scam_phishing_apk, pinjol_investasi_ilegal, impersonation_umkm_fraud, pii_exposure_only), deteccion de ofuscacion mediante caracteres Unicode, homoglifos y caracteres de ancho cero, identificacion de categorias PII segun la UU PDP (NIK, KK, NPWP, BPJS, PHONE_WA, FIN_ACCOUNT, ID_ADDRESS) y generacion de consejo ciudadano en bahasa indonesio. No se documentan en la informacion disponible detalles sobre RLHF o DPO.

## Capacidades

- Clasificacion estructurada de amenazas digitales en seis categorias con salida JSON estricta y validable por esquema.
- Deteccion de ofuscacion Unicode, homoglifos y caracteres de ancho cero en texto fraudulento.
- Identificacion de categorias de datos personales segun la UU PDP n. 27/2022 (NIK, KK, NPWP, BPJS, PHONE_WA, FIN_ACCOUNT, ID_ADDRESS).
- Generacion de indicadores de fraude interpretables (`detected_signals`) y consejo de seguridad ciudadana (`citizen_advice`) en bahasa indonesio.
- Soporte multilingue limitado a indonesio, javanes, sundanés e ingles.
- Compatible con tool calling y function calling heredados del modelo base Qwen3-4B-Instruct-2507.
- Modo sin razonamiento explicito (`enable_thinking=False`) para respuestas directas de baja latencia.
- Integrable en arquitectura de dos etapas junto a un clasificador ONNX ligero para triaje previo.

## Casos de uso

- Moderacion de comentarios en redes sociales: el adaptador clasifica comentarios y publicaciones en las seis categorias de amenaza y devuelve JSON listo para consumir por un sistema de moderacion, con consejo al usuario incluido.
- Filtrado de SMS y correos fraudulentos: analiza el texto entrante, detecta promociones de judol (juego online ilegal), phishing con APK o pinjol (prestamos ilegales) y emite una recomendacion de bloqueo al ciudadano.
- Cumplimiento de la UU PDP: identifica categorias de datos personales expuestos en documentos o mensajes, lo que permite a una organizacion activar protocolos de notificacion y proteccion de datos.
- Deteccion de suplantacion de identidad de pymes (UMKM): clasifica mensajes que suplantan marcas o comercios locales y genera senales de fraude interpretables para revision humana.
- Pasarela de seguridad en dos etapas: combinado con el clasificador mmBERT ONNX (135,11 MB, ~77,8 ms por consulta en CPU de 2 nucleos), el adaptador se reserva para casos ambiguos o marcados, reduciendo coste computacional.
- Analisis forense de campanas de fraude: procesa lotes de mensajes ofuscados con homoglifos y caracteres de ancho cero para extraer patrones y generar informes estructurados.
- Asistente de proteccion al ciudadano: integrado en una app o chatbot que explique al usuario, en bahasa indonesio, por que un mensaje es peligroso y que hacer al respecto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre 300 casos no vistos del conjunto TamengNusa-Bench LLM SFT Unseen Eval, comparando el modelo base sin ajustar con el adaptador:

| Metrica | Base sin ajustar | Adaptador | Ganancia |
|---|---|---|---|
| Tasa de JSON estricto valido | 41,67 % | 100,00 % | +58,33 pp |
| Tasa de JSON valido por esquema | 41,67 % | 100,00 % | +58,33 pp |
| Precision de amenaza (6 clases) | 24,67 % | 99,67 % | +75,00 pp |
| Macro-F1 de amenaza (6 clases) | 0,3005 | 0,9967 | +0,6962 |
| Recall de amenaza ofuscada | 0,2900 | 0,9900 | +0,7000 |
| Especificidad en negativos dificiles | 0,6200 | 1,0000 | +0,3800 |
| Tasa de falsos positivos en negativos dificiles | 0,3800 | 0,0000 | -0,3800 |
| F1 de categoria PII (UU PDP) | 0,0467 | 0,9663 | +0,9196 |

Los resultados no estan verificados de forma independiente (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador puede cargarse en 4 bits (`--load-in-4bit`) en GPUs de hasta 16 GB, segun la model card; en precision completa, el modelo base de 4B requiere aproximadamente 8-10 GB.
- GPU recomendadas: Tesla T4 (16 GB) como minimo documentado; A100, H100 o RTX 4090 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090) usando cuantizacion 4 bits.
- Opciones de despliegue: transformers + peft (documentado), vLLM y TGI previa fusion del adaptador con el modelo base; llama.cpp y Ollama requeririan conversion a GGUF del modelo fusionado.
- Latencia y throughput: no disponibles para el adaptador; el clasificador Stage-1 asociado reporta ~77,8 ms por consulta en CPU de 2 nucleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TamengNusa-Qwen3-4B-Guard-LoRA | 4B (33 M adaptador) | No disponible | Guardrail JSON para amenazas digitales indonesias | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| tamengnusa-mmbert-guard-onnx (Stage-1) | No disponible | No disponible | Clasificador ONNX ligero, enmascarado PII | No disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor y no estan verificados de forma independiente.
- El modelo esta especializado en el contexto legal y linguistico indonesio; su rendimiento fuera de ese dominio no esta documentado.
- La salida forzada a JSON estricto puede degradarse ante entradas muy fuera de distribucion o prompts que no sigan la plantilla de sistema esperada.
- Riesgo de alucinacion en la clasificacion de casos ambiguos o en la generacion de `citizen_advice`; se recomienda validacion por esquema y revision humana en decisiones criticas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo de la UU PDP en produccion.
- El adaptador debe combinarse con el modelo base Qwen3-4B-Instruct-2507; no es un modelo autonomo.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a ataques adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/tamengnusa-qwen3-4b-guard-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset TamengNusa-Bench: https://huggingface.co/datasets/ridloabelian/tamengnusa-bench
- Clasificador Stage-1 ONNX: https://huggingface.co/ridloabelian/tamengnusa-mmbert-guard-onnx
- Script de inferencia: https://huggingface.co/ridloabelian/tamengnusa-qwen3-4b-guard-lora/blob/main/inference_example.py
