# ridloabelian/tamengnusa-mmbert-guard-onnx

## Resumen

TamengNusa-mmBERT-guard-onnx es un modelo de clasificación de texto de doble cabeza orientado a seguridad digital en indonesio, desarrollado por ridloabelian y publicado bajo licencia MIT. Está afinado a partir de jhu-clsp/mmBERT-small, un ModernBERT multilingüe con contexto de 8.192 tokens mediante RoPE y vocabulario de 256.000 tokens que cubre bahasa indonesia y lenguas regionales de Indonesia.

El modelo resuelve un problema concreto de moderación de contenido en el ecosistema digital indonesio: en una sola pasada hacia adelante emite una clasificación de amenazas en seis clases (contenido seguro, promoción de juego ilegal o judol, estafas y phishing con APK, préstamos e inversiones ilegales o pinjol, suplantación de identidad contra pymes y exposición de datos personales) y, simultáneamente, etiquetado BIO a nivel de token sobre quince etiquetas para enmascarar datos personales conforme a la ley indonesia de protección de datos UU PDP número 27 de 2022.

Su relevancia inmediata radica en la distribución: se ofrece un ONNX cuantizado en QUInt8 por canal de 135,11 MB junto con safetensors FP16 de 268,0 MB, con una receta de cuantización que mantiene en FP32 cuarenta y seis nodos de atención y la cabeza lineal final. Incluye evaluaciones honestas con conjuntos de retención, adversariales y trampas de falsos positivos, además de auditoría de paridad entre FP32 y cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT), doble cabeza: clasificación de secuencia y etiquetado token-level |
| Parametros totales | 140.501.781 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (límite de arquitectura del modelo base); evaluación con max_len=1536 |
| Tipos de cuantizacion | QUInt8 por canal con reduce_range=True; FP16 en safetensors; FP32 de referencia |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), en (inglés), multilingüe |
| Licencia | MIT |
| Formato de pesos | ONNX (QUInt8, 135,11 MB) y safetensors (FP16, 268,0 MB) |
| Biblioteca | onnx |
| Tarea (pipeline) | text-classification |
| Modelo base | jhu-clsp/mmBERT-small (MIT) |
| Tamaño del repositorio | 0,5 GB |
| Requiere código personalizado | Sí (custom_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de mmBERT-small, con embeddings rotatorios (RoPE) que permiten un contexto de 8.192 tokens y un vocabulario de 256.000 tokens entrenado para bahasa indonesia, lenguas regionales de Indonesia e inglés. Sobre esa base, el autor añadió dos cabezas que se ejecutan en una sola pasada: una cabeza de clasificación de secuencia con seis salidas (`threat_logits [B, 6]`) y una cabeza de etiquetado token-level con quince etiquetas BIO (`pii_logits [B, T, 15]`).

Las clases de amenaza son `safe`, `judol_promotion`, `scam_phishing_apk`, `pinjol_investasi_ilegal`, `impersonation_umkm_fraud` y `pii_exposure_only`. El etiquetado BIO cubre las entidades `NIK`, `KK`, `NPWP`, `BPJS`, `PHONE_WA`, `FIN_ACCOUNT` e `ID_ADDRESS`, con prefijos `B-`/`I-` y la etiqueta `O`, pensado para enmascarado automático como `[REDACTED_NIK]` o `[REDACTED_NPWP]` bajo la UU PDP número 27 de 2022.

El conjunto de evaluación es TamengNusa-Bench, con particiones de retención, adversariales y de negativos difíciles, declaradas sin solapamiento con el entrenamiento en texto exacto, huella tras desofuscación, valores de entidades PII y marcas o dominios. No se han detallado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco consta explícitamente el procedimiento de fine-tuning más allá de la referencia al modelo base. La receta de cuantización es QUInt8 por canal con `reduce_range=True` y `quant_pre_process` habilitado, reteniendo en FP32 cuarenta y seis `MatMul` de atención con peso cero y la cabeza lineal final, lo que da una compresión de 4,17 veces respecto a FP32.

## Capacidades

- Clasificación de amenazas digitales en seis clases en una sola pasada: contenido seguro, promoción de juego ilegal, estafas y phishing con APK, préstamos e inversiones ilegales, suplantación de identidad contra pymes y exposición de datos personales.
- Redacción de PII a nivel de token con etiquetado BIO para NIK, KK, NPWP, BPJS, teléfono de WhatsApp, cuenta financiera y dirección.
- Procesamiento de contextos largos de hasta 8.192 tokens, lo que permite analizar mensajes, publicaciones o documentos extensos sin truncar.
- Soporte multilingüe del indonesio estándar y lenguas regionales como javanés, sundanés e inglés.
- Robustez frente a ofuscación adversaria de Unicode en la detección de juego ilegal, según los resultados declarados.
- Clasificación con conciencia de negativos difíciles (trampas benignas) para reducir falsos positivos en jerga o publicaciones legítimas.
- No es un modelo generativo: no soporta tool calling ni razonamiento multietapa; su función es la clasificación y el etiquetado.

## Casos de uso

- Moderación de comentarios en redes sociales y plataformas de vídeo: el modelo puede filtrar automáticamente comentarios con promoción de juego ilegal o estafas antes de su publicación, usando su ventana de 8.192 tokens para procesar hilos o comentarios largos sin fragmentar.
- Cumplimiento de la UU PDP en atención al cliente: en un formulario o chat, el modelo enmascara NIK, NPWP, BPJS y números de teléfono con etiquetas `[REDACTED_*]` en el momento de ingesta, reduciendo la exposición de datos personales en los sistemas internos.
- Detección de phishing y distribución de APK fraudulentos en mensajería: integrado como guardarraíl previo a un chatbot o bandeja de entrada, identifica el patrón `scam_phishing_apk` y bloquea enlaces o archivos antes de que lleguen al usuario.
- Protección de pymes frente a suplantación: la clase `impersonation_umkm_fraud` permite a plataformas de comercio electrónico detectar mensajes que se hacen pasar por pequeños comercios para estafar a compradores.
- Filtrado de inversión y préstamos ilegales en foros financieros: el modelo señala publicaciones `pinjol_investasi_ilegal` en comunidades en indonesio, donde el contexto largo y el multilingüismo regional ayudan a cubrir jerga local.
- Análisis de corpus en investigación de seguridad: el investigador puede ejecutar la versión ONNX cuantizada en CPU para clasificar grandes volúmenes de publicaciones y anotar entidades PII, con 77,76 ms por consulta en un CPU de dos núcleos de Colab.
- Despliegue en entorno de bajos recursos: el ONNX de 135,11 MB cabe en servidores sin GPU y permite inferencia a escala en infraestructura modesto para moderación de contenido en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) del modelo onnx en cuantización QUInt8. Se muestran junto a las cifras de la model card para contexto.

| Modelo (precisión) | Conjunto | Exactitud amenazas | Macro-F1 amenazas | F1 Judol (recall) | FPR seguro | Micro-F1 PII |
|---|---:|---:|---:|---:|---:|---:|
| TamengNusa-mmBERT BF16 PyTorch (268 MB) | Held-Out (1.000) | 1,0000 | 1,0000 | 1,0000 (1,000) | 0,0000 | 0,9670 |
| TamengNusa-mmBERT QUInt8 ONNX (135,1 MB) | Held-Out (1.000) | 0,9770 | 0,9756 | 1,0000 (1,000) | 0,0280 | 0,8754 |
| IndoBERT-base-p1 baseline justo (512) | Held-Out (1.000) | 1,0000 | 1,0000 | 1,0000 (1,000) | 0,0000 | 0,9444 |
| walkervs/indobert-detect-judol (binario) | Held-Out (1.000) | — | — | 0,5098 (0,650) | 0,2250 | — |
| TamengNusa-mmBERT BF16 PyTorch | Adversarial Ofuscado (500) | 0,8600 | 0,8738 | 0,9150 (1,000) | — | 0,9187 |
| TamengNusa-mmBERT QUInt8 ONNX | Adversarial Ofuscado (500) | 0,8440 | 0,8562 | 0,9061 (1,000) | — | 0,8548 |
| IndoBERT-base-p1 baseline justo (512) | Adversarial Ofuscado (500) | 0,9380 | 0,9375 | 0,9573 (1,000) | — | 0,9172 |
| TamengNusa-mmBERT BF16 PyTorch | Trampas negativas (500) | 0,9360 | 0,9669 | — | 0,0640 | — |
| TamengNusa-mmBERT QUInt8 ONNX | Trampas negativas (500) | 0,8900 | 0,9418 | — | 0,1100 | — |
| IndoBERT-base-p1 baseline justo (512) | Trampas negativas (500) | 0,9900 | 0,9950 | — | 0,0100 | — |

Métricas de bench del model-index para la variante QUInt8 ONNX: Macro-F1 de seis clases en held-out 0,9756; F1 Judol held-out 1,0; F1 Judol con ofuscación adversarial Unicode 0,9061; especificidad en trampas benignas difíciles 0,89; Micro-F1 de tokens PII UU PDP 0,8754.

Evaluación zero-shot en datasets externos (solo lectura, sin entrenamiento ni ajuste sobre ellos):

| Dataset externo | Modelo | Exactitud | Precisión | Recall | F1 | FPR benigno |
|---|---:|---:|---:|---:|---:|---:|
| KagChi/indonesian-gambling-words (11.391) | TamengNusa QUInt8 ONNX | 0,6692 | 0,6525 | 0,9647 | 0,7785 | 0,7789 |
| KagChi/indonesian-gambling-words | IndoBERT-base-p1 baseline | 0,6960 | 0,6702 | 0,9755 | 0,7945 | 0,7279 |
| KagChi/indonesian-gambling-words | walkervs/indobert-detect-judol | 0,7538 | 0,9354 | 0,6352 | 0,7566 | 0,0665 |
| 0xRafie/indonesian-gambling-multimodal-dataset (5.028) | TamengNusa QUInt8 ONNX | 0,5004 | 0,4657 | 0,9790 | 0,6311 | 0,8705 |
| 0xRafie/indonesian-gambling-multimodal-dataset | IndoBERT-base-p1 baseline | 0,5923 | 0,5188 | 0,9134 | 0,6617 | 0,6565 |
| 0xRafie/indonesian-gambling-multimodal-dataset | walkervs/indobert-detect-judol | 0,7228 | 0,6269 | 0,9011 | 0,7394 | 0,4155 |

Paridad y cuantización: la diferencia absoluta máxima entre FP32 y ONNX FP32 es 3,58e-06 en `threat_logits` y 2,12e-05 en `pii_logits` (tokens activos); la invariancia frente a padding por lotes en ONNX FP32 es 0,0 en ambas salidas; la similitud coseno entre FP32 y cuantizado ONNX es 0,9770 en `threat_logits` y 0,9783 en `pii_logits`.

## Requisitos de hardware

- Inferencia CPU: el ONNX QUInt8 de 135,11 MB se ejecuta en CPU; el autor reporta 77,76 ms por consulta en un CPU de dos núcleos de Colab, lo que indica viabilidad en servidores sin GPU.
- VRAM estimada: con cuantización QUInt8 en memoria, algo menos de 0,2 GB de pesos más activaciones; en FP16, unos 0,3 GB de pesos más activaciones; en FP32 de referencia, unos 0,6 GB de pesos más activaciones. El contexto de hasta 8.192 tokens incrementa el consumo de activaciones.
- GPU recomendadas: no se han publicado recomendaciones específicas. Por tamaño, el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM, incluidas RTX 2060, RTX 3050, RTX 3090, RTX 4090, A100 y H100; las GPU solo aportarían velocidad y procesamiento por lotes.
- Consumer GPU: sí, cabe en cualquier GPU de consumo actual y también en CPU.
- Opciones de despliegue: ejecución ONNX Runtime (variante `onnx`), conversión o carga del safetensors FP16 en un entorno con código personalizado (`custom_code`); no se mencionan adaptadores específicos para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: latencia declarada de 77,76 ms por consulta en CPU de dos núcleos. No se han publicado cifras de throughput por lotes ni latencias en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol | Rendimiento declarado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| ridloabelian/tamengnusa-mmbert-guard-onnx (QUInt8 ONNX) | 140,5 M | 8.192 | Clasificación 6 clases + PII BIO 15 etiquetas | Macro-F1 0,9756 held-out; F1 Judol 0,9061 adversarial Unicode; Micro-F1 PII 0,8754 | MIT | ONNX + safetensors; descargas 64, likes 0 |
| TamengNusa-mmBERT BF16 PyTorch (misma familia) | 140,5 M | 8.192 | Igual | Macro-F1 1,0000 held-out; F1 Judol 0,9150 adversarial; Micro-F1 PII 0,9670 | MIT | Safetensors FP16 |
| IndoBERT-base-p1, baseline con fine-tuning justo | no disponible | 512 | Clasificación 6 clases + PII | Macro-F1 1,0000 held-out; 0,9375 adversarial; 0,9950 trampas; Micro-F1 PII 0,9444 | no disponible | Baseline del bench |
| walkervs/indobert-detect-judol | no disponible | no disponible | Detección binaria de juego ilegal | F1 Judol 0,5098 held-out; 0,6494 adversarial | no disponible | Modelo de terceros |
| jhu-clsp/mmBERT-small (base) | no disponible | 8.192 | Encoder multilingüe general | no disponible | MIT | Hugging Face |

La comparativa dentro de la familia TamengNusa muestra que la versión BF16 PyTorch supera al ONNX QUInt8 en precisión, mientras que el ONNX sacrifica parte de precisión (notablemente en PII, de 0,9670 a 0,8754) a cambio de un 4,17x de compresión y viabilidad en CPU. Frente al baseline IndoBERT, el TamengNusa ONNX rinde peor en held-out, adversarial y trampas, pero ofrece mayor contexto (8.192 frente a 512), PII en una pasada y licencia MIT explícita. En la evaluación zero-shot externa, el TamengNusa ONNX obtiene recall alto (0,9647 y 0,9790) pero un FPR benigno también muy alto (0,7789 y 0,8705), lo que indica que no está calibrado fuera de su dominio.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo es clasificador, no generativo; el error corresponde a falsos positivos y falsos negativos, no a texto inventado. Los resultados adversariales (Macro-F1 0,8562 en QUInt8 ONNX) muestran que la ofuscación Unicode reduce la precisión.
- Falsos positivos: en tamplas benignas difíciles el FPR de la variante ONNX es 0,11 y en los benchmarks zero-shot externos el FPR benigno es 0,7789 y 0,8705, es decir, muy elevado fuera del dominio de entrenamiento; el modelo requiere calibración o filtro adicional antes de producción.
- Deriva de dominio: en los datasets externos la exactitud cae a 0,6692 y 0,5004; no debe asumirse buen rendimiento en datos que no se parezcan a TamengNusa-Bench.
- Contexto: aunque la arquitectura soporta 8.192 tokens, la evaluación se realizó con max_len=1536; el comportamiento con secuencias más largas no está documentado.
- Idiomas: el soporte regional (jv, su) depende del entrenamiento de mmBERT-small, pero los benchmarks no desglosan resultados por lengua regional.
- Licencia: MIT permite uso comercial sin restricciones conocidas, pero no se ha verificado que el modelo base mmBERT-small imponga condiciones adicionales; además el repo requiere `custom_code`, lo que implica revisar y confiar en código de terceros al cargarlo.
- Riesgo en producción: el modelo se ha evaluado con conjuntos desprovistos de solapamiento con entrenamiento, pero la verificación es del propio autor; no hay evaluación independiente y el dataset de bench es suyo, lo que introduce riesgo de sesgo de autoinforme.
- La etiqueta `arxiv:2612.31735` sugiere un artículo asociado, aunque no se ha proporcionado el contenido del mismo ni la fuente oficial.
- Las métricas marcadas como `verified: false` en el model-index no han sido verificadas por la plataforma de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/tamengnusa-mmbert-guard-onnx
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación tamengnusa-bench: https://huggingface.co/datasets/ridloabelian/tamengnusa-bench
- Dataset externo KagChi/indonesian-gambling-words: https://huggingface.co/datasets/KagChi/indonesian-gambling-words
- Dataset externo 0xRafie/indonesian-gambling-multimodal-dataset: https://huggingface.co/datasets/0xRafie/indonesian-gambling-multimodal-dataset
- Modelo comparado walkervs/indobert-detect-judol: https://huggingface.co/walkervs/indobert-detect-judol
- Referencia al artículo: arXiv 2612.31735 (enlace y contenido no disponibles en la información proporcionada).
