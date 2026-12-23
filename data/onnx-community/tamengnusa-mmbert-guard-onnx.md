# onnx-community/tamengnusa-mmbert-guard-ONNX

## Resumen

TamengNusa-mmBERT-guard (v1.0) es un modelo de clasificación de texto multilingüe orientado a la seguridad digital en indonesio, desarrollado sobre el encoder jhu-clsp/mmBERT-small (ModernBERT multilingüe con 8.192 tokens de contexto y vocabulario de 256k). Su función es doble: clasificar amenazas digitales en seis categorías (texto seguro, promoción de juego ilegal o "judol", phishing/scam con APK, préstamos e inversiones ilegales, suplantación de identidad de PYMEs y exposición de datos personales) y, en la misma pasada, etiquetar a nivel de token entidades PII para cumplir con la ley indonesia de protección de datos UU PDP n.º 27 de 2022.

El modelo se distribuye en formato ONNX cuantizado en QUInt8 por canal (135,11 MB) junto con pesos FP16 en safetensors (268 MB), y está pensado como guardrail desplegable en entornos de producción con CPU o GPU modesta. Su relevancia radica en combinar detección de fraude y redacción de PII en un único forward pass con licencia MIT, algo poco habitual en el ecosistema indonesio, donde las alternativas suelen ser binarias, monolingües o sin capacidad de anonimización.

La ficha se basa en los datos publicados por el autor en la model card y en el model-index de Hugging Face; no se ha verificado de forma independiente ninguno de los resultados declarados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT multilingüe (mmBERT), doble cabeza: clasificación de 6 clases + etiquetado BIO de 15 etiquetas |
| Parámetros totales | 140.501.781 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE); evaluación con max_len=1536 |
| Tipos de cuantización | QUInt8 por canal con reduce_range=True (FP32 en cabezas de atención y proyección final); FP16 en safetensors |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), en (inglés), multilingüe |
| Licencia | MIT |
| Formato de pesos | ONNX (QUInt8, 135,11 MB) y safetensors (FP16, 268 MB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT con atención de contexto largo mediante RoPE (8.192 tokens) y un vocabulario de 256.000 tokens que cubre indonesio y lenguas regionales de Indonesia. Sobre esa base se añaden dos cabezas en un único forward pass: `threat_logits [B, 6]` para clasificación de amenazas y `pii_logits [B, T, 15]` para etiquetado BIO a nivel de token con las etiquetas NIK, KK, NPWP, BPJS, PHONE_WA, FIN_ACCOUNT e ID_ADDRESS.

El autor declara que todos los splits de evaluación de TamengNusa-Bench tienen solapamiento cero con los datos de entrenamiento (exact_text_overlap=0, deobfuscated_fingerprint_overlap=0, pii_entity_value_overlap=0, brand_or_domain_overlap=0). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La receta de cuantización es QUInt8 por canal con reduce_range=True, manteniendo en FP32 46 nodos MatMul de atención con pesos cero y la cabeza lineal final, con quant_pre_process activado; la compresión resultante es de 4,17× frente a FP32. La paridad PyTorch FP32 frente a ONNX FP32 es de 3,58e-06 en threat_logits y 2,12e-05 en pii_logits, con invariancia de padding por lotes de 0.0 en ambas salidas.

## Capacidades

- Clasificación de texto en seis clases de amenaza: safe, judol_promotion, scam_phishing_apk, pinjol_investasi_ilegal, impersonation_umkm_fraud y pii_exposure_only.
- Redacción automática de PII a nivel de token (NIK, KK, NPWP, BPJS, PHONE_WA, FIN_ACCOUNT, ID_ADDRESS) para cumplimiento de UU PDP n.º 27/2022.
- Detección robusta frente a ofuscación Unicode adversarial en promoción de juego ilegal.
- Procesamiento multilingüe en indonesio, javanés, sundanés e inglés.
- Inferencia en un único forward pass con dos salidas simultáneas (clasificación y etiquetado).
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un modelo discriminativo de clasificación y etiquetado.

## Casos de uso

- Moderación de comentarios en plataformas sociales: el modelo clasifica en una pasada cada comentario entrante en una de las seis categorías, permitiendo filtrar promoción de juego ilegal o phishing con un coste de inferencia bajo (77,76 ms por consulta en CPU de 2 núcleos en Colab).
- Detección de phishing y APK fraudulentos en mensajería: la clase scam_phishing_apk permite marcar mensajes con enlaces o instrucciones de instalación sospechosas antes de que lleguen al usuario final.
- Cumplimiento de UU PDP en formularios y chats: la cabeza de PII etiqueta NIK, NPWP, BPJS y cuentas financieras a nivel de token para enmascararlos automáticamente antes de almacenar o registrar la conversación.
- Protección de PYMEs frente a suplantación: la clase impersonation_umkm_fraud detecta mensajes que se hacen pasar por comercios locales, útil en líneas de atención al cliente o marketplaces.
- Filtrado de préstamos e inversiones ilegales: la clase pinjol_investasi_ilegal permite bloquear ofertas de crédito o inversión no reguladas en canales de atención y foros.
- Pipeline de guardrail previo a un LLM generativo: el modelo actúa como primera capa de filtrado (guardrail) que descarta o redacta entradas antes de pasarlas a un modelo generativo, reduciendo coste y riesgo de fuga de PII.
- Auditoría de corpus existentes: el etiquetado BIO permite anonimizar grandes volúmenes de texto en indonesio para su publicación o análisis posterior sin exponer datos personales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente). La evaluación se realizó con max_len=1536 para mmBERT y 512 para IndoBERT.

| Modelo | Suite | Threat Acc | Threat Macro-F1 | Judol F1 (Recall) | Safe FPR | PII Token Micro-F1 |
|---|---|---|---|---|---|---|
| TamengNusa-mmBERT BF16 PyTorch | Held-Out (1.000) | 1,0000 | 1,0000 | 1,0000 (1,000) | 0,0000 | 0,9670 |
| TamengNusa-mmBERT QUInt8 ONNX | Held-Out (1.000) | 0,9770 | 0,9756 | 1,0000 (1,000) | 0,0280 | 0,8754 |
| IndoBERT-base-p1 Fair Baseline | Held-Out (1.000) | 1,0000 | 1,0000 | 1,0000 (1,000) | 0,0000 | 0,9444 |
| walkervs/indobert-detect-judol | Held-Out (1.000) | — | — | 0,5098 (0,650) | 0,2250 | — |
| TamengNusa-mmBERT BF16 PyTorch | Adversarial Obfuscated (500) | 0,8600 | 0,8738 | 0,9150 (1,000) | — | 0,9187 |
| TamengNusa-mmBERT QUInt8 ONNX | Adversarial Obfuscated (500) | 0,8440 | 0,8562 | 0,9061 (1,000) | — | 0,8548 |
| IndoBERT-base-p1 Fair Baseline | Adversarial Obfuscated (500) | 0,9380 | 0,9375 | 0,9573 (1,000) | — | 0,9172 |
| walkervs/indobert-detect-judol | Adversarial Obfuscated (500) | — | — | 0,6494 (0,629) | 0,3909 | — |
| TamengNusa-mmBERT BF16 PyTorch | Hard-Negative Traps (500) | 0,9360 | 0,9669 | — | 0,0640 | — |
| TamengNusa-mmBERT QUInt8 ONNX | Hard-Negative Traps (500) | 0,8900 | 0,9418 | — | 0,1100 | — |
| IndoBERT-base-p1 Fair Baseline | Hard-Negative Traps (500) | 0,9900 | 0,9950 | — | 0,0100 | — |
| walkervs/indobert-detect-judol | Hard-Negative Traps (500) | — | — | — | 0,3600 | — |

Evaluación zero-shot en conjuntos externos (sin entrenamiento ni ajuste sobre ellos):

| Dataset externo | Modelo | Accuracy | Precision | Recall | F1 | Benign FPR |
|---|---|---|---|---|---|---|
| KagChi/indonesian-gambling-words (11.391) | TamengNusa-mmBERT QUInt8 ONNX (zero-shot) | 0,6692 | 0,6525 | 0,9647 | 0,7785 | 0,7789 |
| KagChi/indonesian-gambling-words (11.391) | IndoBERT-base-p1 Baseline (zero-shot) | 0,6960 | 0,6702 | 0,9755 | 0,7945 | 0,7279 |
| KagChi/indonesian-gambling-words (11.391) | walkervs/indobert-detect-judol (in-domain YT) | 0,7538 | 0,9354 | 0,6352 | 0,7566 | 0,0665 |
| 0xRafie/indonesian-gambling-multimodal-dataset (5.028) | TamengNusa-mmBERT QUInt8 ONNX (zero-shot) | 0,5004 | 0,4657 | 0,9790 | 0,6311 | 0,8705 |
| 0xRafie/indonesian-gambling-multimodal-dataset (5.028) | IndoBERT-base-p1 Baseline (zero-shot) | 0,5923 | 0,5188 | 0,9134 | 0,6617 | 0,6565 |
| 0xRafie/indonesian-gambling-multimodal-dataset (5.028) | walkervs/indobert-detect-judol (off-shelf) | 0,7228 | 0,6269 | 0,9011 | 0,7394 | 0,4155 |

Métricas de cuantización y paridad: similitud coseno FP32 frente a ONNX cuantizado de 0,9770 en threat_logits y 0,9783 en pii_logits; 77,76 ms por consulta en CPU de 2 núcleos de Colab.

## Requisitos de hardware

- VRAM estimada: aproximadamente 135 MB en ONNX QUInt8 y 268 MB en FP16 safetensors, más el overhead de activaciones y del runtime (no disponible cifra exacta de pico).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el tamaño del modelo permite ejecución en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y también en CPU.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), y conversión a otros runtimes compatibles con ONNX; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 77,76 ms por consulta en CPU de 2 núcleos de Colab con la versión QUInt8 ONNX; no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TamengNusa-mmBERT-guard (este modelo) | 140,5 M | 8.192 tokens (RoPE) | 6 clases de amenaza + PII BIO (15 etiquetas) | MIT | ONNX QUInt8 y safetensors FP16 |
| IndoBERT-base-p1 Fair Baseline | No disponible | 512 tokens | Clasificación de amenazas + PII (según la model card) | No disponible | No disponible |
| walkervs/indobert-detect-judol | No disponible | No disponible | Detección binaria de judol | No disponible | No disponible |

El modelo presenta frente a IndoBERT-base-p1 una ventana de contexto 16 veces mayor (8.192 frente a 512 tokens) y una segunda cabeza de PII que las alternativas comparadas no ofrecen. En los conjuntos held-out, el baseline IndoBERT obtiene métricas ligeramente superiores en threat Macro-F1 y PII Micro-F1, mientras que TamengNusa-mmBERT mantiene recall perfecto en judol incluso bajo ofuscación adversarial Unicode y supera claramente a walkervs/indobert-detect-judol en Judol F1 (0,9756 frente a 0,5098 en held-out). No se dispone de datos públicos de otros modelos comparables para ampliar la tabla.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son declarados por el autor y figuran como no verificados; no hay evaluación independiente publicada.
- En conjuntos externos zero-shot el rendimiento cae de forma notable: accuracy de 0,6692 en KagChi/indonesian-gambling-words y de 0,5004 en 0xRafie/indonesian-gambling-multimodal-dataset, con tasas de falsos positivos sobre texto benigno de 0,7789 y 0,8705 respectivamente. El modelo no generaliza bien fuera de su distribución de entrenamiento.
- En la suite Hard-Negative Traps, la especificidad es de 0,8900 (FPR de 0,1100) en la versión cuantizada, frente a 0,9900 del baseline IndoBERT; la cuantización QUInt8 degrada la precisión en casos límite.
- La cuantización reduce el PII Token Micro-F1 de 0,9670 (BF16) a 0,8754 (QUInt8), una pérdida de casi 9 puntos que puede afectar a la redacción de PII en producción.
- El alcance lingüístico se limita a indonesio, javanés, sundanés e inglés; no hay datos sobre otros idiomas.
- Es un modelo discriminativo: no genera texto ni mantiene conversaciones, por lo que no sirve como guardrail generativo por sí solo.
- Riesgo de alucinación no aplica directamente al ser clasificación, pero sí existe riesgo de clasificación errónea en textos ambiguos o fuera de dominio.
- Licencia MIT: permite uso comercial sin restricciones declaradas, aunque no se especifican condiciones adicionales sobre los datos de entrenamiento.
- No se han publicado datos sobre sesgos demográficos, ni sobre el número de tokens o composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/onnx-community/tamengnusa-mmbert-guard-ONNX
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/tamengnusa-bench
- Referencia arXiv declarada en los tags: arxiv:2612.31735 (no se ha podido verificar el enlace directo en la información disponible)
- Baseline externo citado: https://huggingface.co/walkervs/indobert-detect-judol
- Dataset externo zero-shot 1: https://huggingface.co/datasets/KagChi/indonesian-gambling-words
- Dataset externo zero-shot 2: https://huggingface.co/datasets/0xRafie/indonesian-gambling-multimodal-dataset
