# ridloabelian/tamengnusa-mmbert-guard-onnx

## Resumen

TamengNusa-mmBERT-guard-onnx (TamengNusa v1.0) es un modelo de clasificación de texto con doble cabecera, desarrollado por ridloabelian, orientado a la seguridad digital en indonesio. Se construye mediante fine-tuning de jhu-clsp/mmBERT-small, un ModernBERT multilingüe con contexto de 8192 tokens y vocabulario de 256 000 entradas que cubre bahasa indonesio y lenguas regionales. El modelo resuelve dos tareas en una sola pasada hacia delante: clasificación de amenazas en seis clases (contenido seguro, promoción de juego ilegal judol, phishing/scam con APK, préstamos e inversiones ilegales pinjol, fraude de suplantación de pymes y exposición de PII) y etiquetado BIO a nivel de token para redacción automática de datos personales conforme a la ley indonesia UU PDP n.º 27 de 2022.

El modelo se distribuye en dos formatos: pesos FP16 en safetensors (268 MB) y un ONNX cuantizado por canal QUInt8 con reduce_range (135,11 MB, compresión 4,17× frente a FP32). Con 140,5 millones de parámetros totales, está diseñado para desplegarse como guardrail en producción con latencia de 77,76 ms por consulta en CPU de 2 núcleos. La licencia MIT y su tamaño contenido lo hacen apto para integrarse en pipelines de moderación de contenido, filtros antiscam y sistemas de cumplimiento normativo en Indonesia.

Su relevancia actual reside en la combinación de clasificación de amenazas y redacción de PII en un único modelo compacto, con benchmarks honestos que incluyen conjuntos adversariales y de negativos duros, y con evaluación zero-shot sobre datasets externos de gambling indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), base jhu-clsp/mmBERT-small, doble cabecera (threat_logits y pii_logits) |
| Parametros totales | 140.501.781 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE) |
| Tipos de cuantizacion | QUInt8 por canal con reduce_range, cabezas de atencion y capa final en FP32; FP16 en safetensors |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), en (inglés), multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), ONNX (QUInt8) |
| Vocabulario | 256.000 tokens |
| Tamano del repo | 0,5 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe con atención RoPE y ventana de 8192 tokens. Sobre esa base se añaden dos cabezas: una de clasificación a nivel de secuencia con 6 clases de amenaza y otra de etiquetado token a token con esquema BIO de 15 etiquetas para entidades PII (NIK, KK, NPWP, BPJS, PHONE_WA, FIN_ACCOUNT, ID_ADDRESS). Ambas salidas se producen en una única pasada hacia delante.

El fine-tuning se realizó sobre el dataset propio TamengNusa-Bench, con particiones de evaluación sin solapamiento con el entrenamiento (exact_text_overlap=0, deobfuscated_fingerprint_overlap=0, pii_entity_value_overlap=0, brand_or_domain_overlap=0). La receta de cuantización QUInt8 por canal mantiene 46 nodos MatMul de atención con peso cero y la cabeza lineal final en FP32, con quant_pre_process habilitado. La paridad PyTorch FP32 frente a ONNX FP32 presenta una diferencia absoluta máxima de 3,58e-06 en threat_logits y 2,12e-05 en pii_logits, y la invariancia frente a padding por lotes es de 0,0 en ambas salidas. La similitud coseno entre FP32 y cuantizado es de 0,9770 (threat_logits) y 0,9783 (pii_logits).

## Capacidades

- Clasificación de amenazas en 6 clases: safe, judol_promotion, scam_phishing_apk, pinjol_investasi_ilegal, impersonation_umkm_fraud y pii_exposure_only.
- Redacción de PII a nivel de token con etiquetas BIO para NIK, KK, NPWP, BPJS, PHONE_WA, FIN_ACCOUNT e ID_ADDRESS, con máscaras tipo [REDACTED_NIK].
- Procesamiento de texto en indonesio, javanés, sundanés e inglés, con vocabulario multilingüe de 256 000 tokens.
- Manejo de ofuscación Unicode adversarial en texto judol (F1 de 0,9061 en el conjunto adversarial cuantizado).
- Doble salida en una sola pasada, lo que permite clasificar amenaza y enmascarar PII de forma conjunta.
- No dispone de tool calling, function calling, capacidades de agente ni generación de texto: es un modelo discriminativo de clasificación.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Moderación de contenido en plataformas indonesias: el modelo clasifica comentarios y publicaciones en las seis categorías de amenaza, con contexto de 8192 tokens que permite procesar hilos completos o descripciones largas sin truncar.
- Filtro antijudol en redes sociales y foros: detecta promoción de juego ilegal incluso con ofuscación Unicode, con F1 de 1,0000 en el conjunto held-out y 0,9061 en el adversarial cuantizado.
- Detección de phishing y scam con APK: identifica mensajes que distribuyen aplicaciones maliciosas o intentan robar credenciales, integrándose en pasarelas de mensajería.
- Cumplimiento de UU PDP n.º 27/2022: la cabecera PII enmascara NIK, NPWP, BPJS, cuentas financieras y direcciones antes de almacenar o registrar textos, con micro-F1 de 0,8754 en el conjunto held-out cuantizado.
- Protección de pymes frente a suplantación: la clase impersonation_umkm_fraud permite alertar sobre mensajes que se hacen pasar por marcas o negocios locales.
- Detección de préstamos e inversiones ilegales (pinjol): clasifica ofertas financieras no reguladas en chats de atención al cliente o bandejas de entrada.
- Guardrail previo a un LLM generativo: al ser un encoder compacto de 135 MB en ONNX, puede ejecutarse como filtro de entrada y salida en CPU antes de invocar un modelo mayor, con latencia de 77,76 ms por consulta en 2 núcleos.
- Enmascarado de PII en pipelines de datos: la salida BIO permite redactar registros antes de enviarlos a sistemas externos o de almacenarlos para analítica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre TamengNusa-Bench, con max_len=1536 para mmBERT y 512 para IndoBERT:

| Modelo | Suite | Threat Acc | Threat Macro-F1 | Judol F1 (Recall) | Safe FPR | PII Token Micro-F1 |
|---|---|---|---|---|---|---|
| TamengNusa-mmBERT BF16 PyTorch | Held-Out (1.000) | 1,0000 | 1,0000 | 1,0000 (1,000) | 0,0000 | 0,9670 |
| TamengNusa-mmBERT QUInt8 ONNX | Held-Out (1.000) | 0,9770 | 0,9756 | 1,0000 (1,000) | 0,0280 | 0,8754 |
| IndoBERT-base-p1 Fair Baseline | Held-Out (1.000) | 1,0000 | 1,0000 | 1,0000 (1,000) | 0,0000 | 0,9444 |
| walkervs/indobert-detect-judol | Held-Out (1.000) | — | — | 0,5098 (0,650) | 0,2250 | — |
| TamengNusa-mmBERT BF16 PyTorch | Adversarial (500) | 0,8600 | 0,8738 | 0,9150 (1,000) | — | 0,9187 |
| TamengNusa-mmBERT QUInt8 ONNX | Adversarial (500) | 0,8440 | 0,8562 | 0,9061 (1,000) | — | 0,8548 |
| IndoBERT-base-p1 Fair Baseline | Adversarial (500) | 0,9380 | 0,9375 | 0,9573 (1,000) | — | 0,9172 |
| walkervs/indobert-detect-judol | Adversarial (500) | — | — | 0,6494 (0,629) | 0,3909 | — |
| TamengNusa-mmBERT BF16 PyTorch | Hard-Negative (500) | 0,9360 | 0,9669 | — | 0,0640 | — |
| TamengNusa-mmBERT QUInt8 ONNX | Hard-Negative (500) | 0,8900 | 0,9418 | — | 0,1100 | — |
| IndoBERT-base-p1 Fair Baseline | Hard-Negative (500) | 0,9900 | 0,9950 | — | 0,0100 | — |
| walkervs/indobert-detect-judol | Hard-Negative (500) | — | — | — | 0,3600 | — |

Evaluación zero-shot sobre datasets externos:

| Dataset externo | Modelo | Accuracy | Precision | Recall | F1 | FPR benigno |
|---|---|---|---|---|---|---|
| KagChi/indonesian-gambling-words (11.391) | TamengNusa-mmBERT QUInt8 ONNX | 0,6692 | 0,6525 | 0,9647 | 0,7785 | 0,7789 |
| KagChi/indonesian-gambling-words (11.391) | IndoBERT-base-p1 | 0,6960 | 0,6702 | 0,9755 | 0,7945 | 0,7279 |
| KagChi/indonesian-gambling-words (11.391) | walkervs/indobert-detect-judol | 0,7538 | 0,9354 | 0,6352 | 0,7566 | 0,0665 |
| 0xRafie/indonesian-gambling-multimodal (5.028) | TamengNusa-mmBERT QUInt8 ONNX | 0,5004 | 0,4657 | 0,9790 | 0,6311 | 0,8705 |
| 0xRafie/indonesian-gambling-multimodal (5.028) | IndoBERT-base-p1 | 0,5923 | 0,5188 | 0,9134 | 0,6617 | 0,6565 |
| 0xRafie/indonesian-gambling-multimodal (5.028) | walkervs/indobert-detect-judol | 0,7228 | 0,6269 | 0,9011 | 0,7394 | 0,4155 |

## Requisitos de hardware

- El ONNX QUInt8 ocupa 135,11 MB en disco y requiere muy poca VRAM/RAM para inferencia; el safetensors FP16 ocupa 268 MB.
- Cabe en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) y también en CPU; el autor reporta 77,76 ms por consulta en una CPU de 2 núcleos de Colab.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; en consumer, RTX 4090 o RTX 3090 permiten procesar lotes amplios sin cuello de botella.
- Opciones de despliegue: ONNX Runtime (formato nativo), con posibilidad de exportar a otros runtimes ONNX; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de encoder discriminativo.
- La ventana de 8192 tokens permite procesar documentos largos, aunque el autor evaluó con max_len=1536.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TamengNusa-mmBERT-guard-onnx | 140,5 M | 8.192 | 6 clases de amenaza + PII BIO | MIT | Hugging Face (ONNX y safetensors) |
| IndoBERT-base-p1 (baseline del autor) | ~124 M | 512 | Clasificación de amenazas + PII | no disponible | Hugging Face |
| walkervs/indobert-detect-judol | no disponible | 512 (asumido) | Detección binaria de judol | no disponible | Hugging Face |

Frente a IndoBERT-base-p1, TamengNusa ofrece mayor contexto (8192 frente a 512), doble cabecera y cuantización ONNX lista para producción; IndoBERT obtiene mejores métricas en varios conjuntos held-out y adversariales según la propia tabla del autor. Frente a walkervs/indobert-detect-judol, TamengNusa cubre seis clases y redacción PII, mientras que el modelo de walkervs es binario y muestra un FPR benigno muy superior en el conjunto hard-negative (0,3600 frente a 0,1100).

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no han sido reproducidos de forma independiente.
- En evaluación zero-shot sobre datasets externos, el rendimiento cae notablemente: accuracy de 0,6692 y 0,5004, con FPR benigno de 0,7789 y 0,8705, lo que indica riesgo alto de falsos positivos fuera de la distribución de entrenamiento.
- En el conjunto adversarial, IndoBERT-base-p1 supera a TamengNusa en threat accuracy (0,9380 frente a 0,8440) y en hard-negative (0,9900 frente a 0,8900), por lo que el modelo no es uniformemente superior a las alternativas.
- La cuantización QUInt8 degrada el PII Token Micro-F1 de 0,9670 (BF16) a 0,8754, una pérdida de casi 9 puntos que puede afectar al enmascarado de PII en producción.
- El modelo está especializado en indonesio y lenguas regionales; su rendimiento en inglés y otros idiomas no está cuantificado en la información disponible.
- Es un modelo discriminativo: no genera texto, no soporta tool calling ni razonamiento multi-paso, por lo que no puede usarse como agente.
- Riesgo de sesgos no evaluado en la información disponible; el entrenamiento se apoya en un dataset propio (TamengNusa-Bench) cuya composición no se detalla.
- Licencia MIT permite uso comercial, pero el cumplimiento de UU PDP requiere validación legal adicional; el modelo no sustituye una auditoría de protección de datos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/tamengnusa-mmbert-guard-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset TamengNusa-Bench: https://huggingface.co/datasets/ridloabelian/tamengnusa-bench
- Modelo de referencia externo: https://huggingface.co/walkervs/indobert-detect-judol
- Dataset externo de gambling: https://huggingface.co/datasets/KagChi/indonesian-gambling-words
- Dataset externo multimodal: https://huggingface.co/datasets/0xRafie/indonesian-gambling-multimodal-dataset
