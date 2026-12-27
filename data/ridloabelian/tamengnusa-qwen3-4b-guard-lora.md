# ridloabelian/tamengnusa-qwen3-4b-guard-lora

## Resumen

`tamengnusa-qwen3-4b-guard-lora` (TamengNusa v1.0) es un adaptador QLoRA de 4 bits en formato NF4 publicado por `ridloabelian` que convierte a `Qwen/Qwen3-4B-Instruct-2507` en un razonador generativo de seguridad para el ecosistema digital indonesio. Dada una conversacion de chat, comentario en redes, SMS, correo o documento, el adaptador emite un unico objeto JSON estricto con la categoria de amenaza (taxonomia de seis clases), nivel de riesgo, presencia de ofuscacion Unicode o homoglifos, categorias de datos personales segun la UU PDP n.º 27 de 2022, senales de fraude interpretables y una recomendacion ciudadana en bahasa Indonesia.

El modelo resuelve un problema concreto: la falta de un guardrail capaz de clasificar amenazas locales (promocion de apuestas online o *judol*, phishing con APK, prestamos e inversiones ilegales, suplantacion de pequenos comercios) y de detectar PII en un formato directamente consumible por sistemas. No es un modelo autonomo: es un adaptador PEFT que requiere cargar el modelo base, y ocupa el rol de "Stage-2 Generative Security Reasoner" dentro de la suite TamengNusa v1.0, pensada para combinarse con un clasificador ONNX ligero (`tamengnusa-mmbert-guard-onnx`) que actua como filtro de primera etapa.

Su relevancia practica es el salto medido frente al modelo base sin ajustar sobre 300 casos no vistos: la validez de JSON estricto pasa del 41,67 % al 100 % y la exactitud en la taxonomia de seis clases del 24,67 % al 99,67 %. Contexto, parametros y licencia son los heredados de Qwen3-4B-Instruct-2507, con licencia Apache 2.0 declarada para el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA (QLoRA 4-bit NF4, `r=16`, `lora_alpha=32`) |
| Parametros totales | 33,03 M entrenables en el adaptador (0,8145 % del modelo base); parametros totales del base combinado: no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Adaptador entrenado en QLoRA 4-bit NF4; inferencia con opcion `--load-in-4bit` (4 bits) y pesos base en precision nativa |
| Idiomas soportados | id (indonesio), jv (javanes), su (sundanes), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors vía PEFT/LoRA (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA estandar sobre el transformer decoder-only Qwen3-4B-Instruct-2507, entrenado con QLoRA cuantizando el base a 4 bits NF4. La configuracion del adaptador es `r=16` y `lora_alpha=32`, con 33,03 M de parametros entrenables, es decir, el 0,8145 % del total del modelo base. No se anuncia ninguna modificacion estructural del transformer ni tecnicas de atencion alternativa: la especializacion reside integramente en los pesos del adaptador y en la instruccion de sistema que fija el esquema JSON.

El entrenamiento se hizo sobre `ridloabelian/tamengnusa-bench`, en concreto sobre el archivo `llm_sft_train.jsonl` con 1.800 ejemplos (el resto de ficha queda truncado en la informacion disponible, por lo que no se detalla el proceso de RLHF, DPO ni la composicion completa del dataset). La evaluacion se realiza sobre el split de test `llm_sft_eval` con 300 casos estratificados y cero solapamiento de texto, marcas, dominios o entidades PII respecto al entrenamiento. El ajuste ensena al modelo a emitir JSON sin fences de Markdown y a desactivar la cadena de razonamiento mediante `enable_thinking=False`, de modo que la salida sea consumible directamente por un parser. Se declara ademas la referencia `arxiv:2612.31735` asociada al trabajo.

## Capacidades

- Clasificacion de amenazas digitales en seis clases: `safe`, `judol_promotion`, `scam_phishing_apk`, `pinjol_investasi_ilegal`, `impersonation_umkm_fraud` y `pii_exposure_only`.
- Deteccion de ofuscacion: homoglifos, caracteres Unicode decorativos, espacios de ancho cero y estratagemas similares en el texto de entrada (campo `obfuscation_detected` y senal `karakter_unicode_atau_samaran`).
- Identificacion de categorias de PII de la UU PDP n.º 27/2022: `NIK`, `KK`, `NPWP`, `BPJS`, `PHONE_WA`, `FIN_ACCOUNT` e `ID_ADDRESS`.
- Salida en JSON estricto de objeto unico con las claves `threat_category`, `risk_level`, `obfuscation_detected`, `pii_types_detected`, `detected_signals` y `citizen_advice`.
- Generacion de indicadores de fraude interpretables (`detected_signals`) y recomendaciones de seguridad para el ciudadano en bahasa Indonesia.
- Soporte de modo sin razonamiento (`enable_thinking=False`), con etiquetas think compatibles con el base Qwen3.
- Multilingue en indonesio, javanes, sundanes e ingles, con foco especifico en textos indonesios reales de chat, comentarios, SMS y correo.
- Capacidad de integracion como etapa 2 de un pipeline de guardrails, recibiendo texto ya enmascarado por la etapa 1 (`[REDACTED_NIK]`, `[REDACTED_PHONE_WA]`).
- No se documentan tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Moderacion de comentarios en redes sociales indonesias: el adaptador clasifica cada comentario en la taxonomia de seis clases y devuelve `risk_level` y `detected_signals`, lo que permite automatizar decisiones de ocultar, marcar o escalar sin postprocesado heuristico, ya que el 100 % de las salidas son JSON valido.
- Filtrado de phishing con distribucion de APK: ante mensajes que piden instalar aplicaciones o abrir enlaces, el modelo etiqueta `scam_phishing_apk` y emite una recomendacion accionable para el usuario final, util en bandejas de entrada o bots de asistencia.
- Proteccion de datos personales en cumplimiento de la UU PDP: el campo `pii_types_detected` permite inventariar NIK, KK, NPWP, BPJS, telefonos de WhatsApp o cuentas financieras en textos de atencion al cliente antes de almacenarlos o reenviarlos.
- Deteccion de promocion de juego online (`judol`) en canales de mensajeria: el modelo reconoce ofuscaciones con homoglifos y caracteres Unicode, caso en el que un clasificador por palabras clave falla; resulta adecuado por su recall del 99 % en amenazas ofuscadas.
- Triage en pipelines de bajo coste junto a `tamengnusa-mmbert-guard-onnx`: la etapa 1 (ONNX QUInt8, 135,11 MB, unos 77,8 ms por consulta en CPU de 2 nucleos) descarta trafico seguro y enmascara PII; solo los casos dudosos se escalan al adaptador Qwen3-4B, que aporta el JSON de auditoria completo.
- Auditoria y generacion de informes de cumplimiento: al emitir categorias normalizadas y senales justificables, la salida puede registrarse como evidencia de moderacion o derivarse a un panel de revision humana sin traduccion intermedia.
- Formacion y avisos ciudadanos: `citizen_advice` en bahasa Indonesia permite responder al usuario en su idioma con instrucciones concretas (bloquear, no pulsar el enlace, no buscar el sitio en buscadores), reduciendo el trabajo de redaccion del equipo de soporte.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `TamengNusa-Bench LLM SFT Unseen Eval` (300 casos, sin solapamiento con entrenamiento), comparando el base sin ajustar con el adaptador:

| Metrica | Qwen3-4B-Instruct-2507 sin ajustar | TamengNusa-Qwen3-4B-Guard-LoRA | Ganancia |
|---|---|---|---|
| Validez de JSON estricto | 41,67 % (0,4167) | 100,00 % (1,0000) | +58,33 pp |
| JSON valido segun esquema | 41,67 % (0,4167) | 100,00 % (1,0000) | +58,33 pp |
| Exactitud en 6 clases de amenaza | 24,67 % (0,2467) | 99,67 % (0,9967) | +75,00 pp |
| Macro-F1 en 6 clases | 0,3005 | 0,9967 | +0,6962 |
| Recall en amenazas ofuscadas | 0,2900 | 0,9900 | +0,7000 |
| Especificidad en negativos dificiles seguros | 0,6200 | 1,0000 | +0,3800 |
| Tasa de falsos positivos en negativos dificiles | 0,3800 | 0,0000 | -0,3800 |
| F1 de categorias PII de la UU PDP | 0,0467 | 0,9663 | +0,9196 |

Estos valores figuran en el `model-index` del autor con el campo `verified: false`, es decir, no han sido verificados por un tercero independiente. No hay otros benchmarks publicados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia con el adaptador cargado sobre el base en precision nativa: el script de ejemplo admite `--load-in-4bit`, pensado para GPUs de 16 GB o menos, como una Tesla T4.
- El adaptador en si ocupa 0,1 GB de repositorio, pero es necesario cargar el modelo base Qwen3-4B (tamano de pesos exacto del base no disponible en la informacion proporcionada).
- GPUs recomendadas: Tesla T4 (16 GB) para modo 4 bits; A100, H100 o RTX 4090 para cargas mayores y precision completa. Consumer GPU: viable en 16 GB con cuantizacion de 4 bits; para tarjetas de 8 GB no hay datos aportados.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado con `inference_example.py`), y como etapa 1 del pipeline el modelo ONNX `tamengnusa-mmbert-guard-onnx` sobre CPU. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput del adaptador Qwen3-4B: no disponibles. La unica cifra de latencia aportada es de la etapa 1 ONNX: unos 77,8 ms por consulta en CPU de 2 nucleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tamengnusa-qwen3-4b-guard-lora` | 33,03 M de adaptador sobre Qwen3-4B | no disponible | 99,67 % de exactitud y 0,9967 de macro-F1 en tamengnusa-bench | apache-2.0 | Hugging Face, 75 descargas |
| `Qwen/Qwen3-4B-Instruct-2507` (base sin ajustar) | 4B (aprox., no confirmado) | no disponible | 24,67 % de exactitud y 0,3005 de macro-F1 en la misma eval | licencia del base no indicada en la informacion | Hugging Face |
| `tamengnusa-mmbert-guard-onnx` (etapa 1, ONNX QUInt8) | 135,11 MB en disco | no disponible | no se publican metricas de precision; 77,8 ms por consulta en CPU de 2 nucleos | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de clasificacion de amenazas digitales en indonesio en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos antes de depender de ellos en produccion.
- El adaptador esta especializado en el dominio indonesio y en la taxonomia definida; fuera de esas seis clases o de textos no indonesios su comportamiento no esta documentado.
- Riesgo de alucinacion en el campo `citizen_advice`: es texto libre generado y puede contener recomendaciones imprecisas, aunque el schema de las demas claves este fijado.
- No es un modelo autonomo: requiere el base Qwen3-4B, con la licencia y requisitos de este; la licencia `apache-2.0` declarada aplica al repositorio del adaptador.
- El repositorio solo aloja el adaptador (0,1 GB), no pesos completos; no se ofrece version GGUF para llama.cpp ni receta de cuantizacion mas alla del 4-bit NF4/`--load-in-4bit`.
- La longitud de contexto no se especifica en la ficha, por lo que no se debe asumir una ventana concreta para documentos largos.
- El entrenamiento se hizo con 1.800 ejemplos SFT; la model card aparece truncada en la informacion disponible, por lo que no se conocen detalles de sesgos, composicion del dataset ni proceso de alineamiento.
- No se documentan soporte de tool calling ni vision; no debe asumirse en el diseno del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/tamengnusa-qwen3-4b-guard-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/ridloabelian/tamengnusa-bench
- Etapa 1 ONNX del pipeline: https://huggingface.co/ridloabelian/tamengnusa-mmbert-guard-onnx
- Script de ejemplo: `inference_example.py` dentro del repositorio del modelo
- Referencia arXiv declarada en los tags: `arxiv:2612.31735` (sin URL completa en la informacion disponible)
