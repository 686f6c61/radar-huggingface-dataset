# Tiendat88/vi-scam-mmbert-small

## Resumen

`vi-scam-mmbert-small` es un clasificador multi-etiqueta basado en `jhu-clsp/mmBERT-small` (ModernBERT) que detecta mensajes fraudulentos en vietnamita, tanto SMS individuales como conversaciones de varios turnos. A diferencia de un detector binario, devuelve simultáneamente la probabilidad de fraude, el tipo de estafa (suplantación policial, falsa entidad bancaria, ofertas de empleo con pago por adelantado, suplantación de familiar, etc.) y las señales de alarma detectadas (petición de OTP, transferencias, enlaces sospechosos, instalación de aplicaciones).

Lo desarrolla el usuario Tiendat88, con 140,6 M de parámetros y una ventana máxima de 512 tokens. La versión pública es experimental (v0.2) y no alcanza su propio objetivo de F1 0,90 en SMS reales: obtiene 0,857, con 5/62 fraudes no detectados y 10/378 falsos positivos.

Su relevancia actual es doble: por un lado cubre un nicho poco servido (detección de estafas en vietnamita con etiquetas de tipo y señal), y por otro su licencia ha cambiado a solo investigación el 30 de diciembre de 2026 porque parte de los datos de entrenamiento contienen UIT-ViHSD, restringido por sus autores a uso no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base `jhu-clsp/mmBERT-small`) |
| Parámetros totales | 140.648.466 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | int8 ONNX (`onnx/model_quantized.onnx`); pesos safetensors en precisión original |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | `other`, nombre `research-only-training-data` (solo investigación, no comercial) |
| Formato de pesos | safetensors, ONNX (incluida versión cuantizada int8) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe, y añade una cabeza de clasificación multi-etiqueta con activación sigmoide sobre logits (según la documentación del export ONNX). Las etiquetas cubren categorías como `SCAM` y `SPAM_AD` (publicidad no deseada, incluida la promoción de apuestas) y un conjunto de tipos de estafa y señales de riesgo. La correcta lectura del modelo exige evaluar al menos los dos campos (`risky` es verdadero con `SCAM` o `SPAM_AD`).

Los datos provienen de cinco fuentes declaradas: `trannguyenthaituan/vietnamese_sms_dataset`, `huyleit/vietnamese-social-moderation`, `5CD-AI/Vietnamese-Multi-turn-Chat-Alpaca`, `adamtc/scam_dialogues` y `Tiendat88/vi-scam-bench`. Aproximadamente el 44 % del material de entrenamiento fue escrito o generado por IA, y tanto las etiquetas como los conjuntos de evaluación escritos a mano fueron producidos por IA sin revisión humana. No se documentan detalles de entrenamiento con refuerzo (RLHF/DPO) ni el número total de tokens vistos.

## Capacidades

- Clasificación multi-etiqueta de texto vietnamita: devuelve probabilidades por etiqueta (SCAM, SPAM_AD, tipo de estafa, señales).
- Detección sobre SMS individuales y sobre conversaciones de varios turnos (un turno por línea, formato `Nombre: contenido`).
- Salida enriquecida mediante el helper `vi_scam.py`: campo `label`, `advice`, `risky`, `scam_score`, `spam_ad_score`, `type` y `signals`.
- Umbrales documentados: SCAM 0,35, SPAM_AD 0,7, señales 0,4.
- Exportación a ONNX con entrada `input_ids` y `attention_mask` y salida `logits` (aplicar sigmoide).
- Integración con `transformers` (`pipeline("text-classification")`) y con Text Embeddings Inference.
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso delegado.
- Capacidad multilingüe limitada al vietnamita.

## Casos de uso

- Filtro de avisos en aplicaciones de mensajería: el modelo marca SMS sospechosos con una puntuación SCAM y un tipo de estafa, lo que permite mostrar una advertencia contextual al usuario (por ejemplo, "posible suplantación bancaria") en lugar de un simple aviso genérico.
- Moderación de chats en plataformas sociales: al aceptar conversaciones de varios turnos de hasta 512 tokens, puede revisar ventanas de diálogo completas y detectar el patrón típico de "trabajo fácil" con pago por adelantado que solo aparece tras varios mensajes.
- Soporte a equipos antifraude: como señal previa a la revisión humana, prioriza los tickets o mensajes reportados por usuarios según `scam_score` y `type`, reduciendo el volumen de casos revisados manualmente.
- Detección de señales conductuales concretas: los campos `signals` (OTP solicitado, transferencia, enlace extraño, instalación de app) permiten construir reglas de escalado o de autenticación reforzada en banca móvil.
- Investigación académica sobre fraude en vietnamita: el repo publica el conjunto de evaluación `Tiendat88/vi-scam-bench` y el código de inferencia con umbrales, útil para comparar detectores sobre SMS reales y sobre conversaciones.
- Análisis de corpus y monitorización de campañas: para lotes offline, la versión int8 ONNX permite procesar grandes volúmenes en CPU (aproximadamente 2 veces más rápida que la versión completa en un Apple M3 Max a 4 hilos) y agrupar mensajes por tipo de estafa.
- Filtro de seguridad en herramientas de agentes: etiquetas de guardrail sobre la entrada del usuario, siempre como aviso y no como bloqueo automático, dado que el modelo falla con frecuencia aceptable para detección pero no para decisiones irreversibles.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre SMS reales (conjunto de desarrollo):

| Medida | Objetivo | Resultado |
|---|---|---|
| F1 SCAM, SMS reales (dev) | ≥ 0,90 | 0,857 (no cumplido) |
| Recall SCAM, conjunto reservado (held-out) | ≥ 0,90 | 0,986 (cumplido) |
| Falsos positivos sobre válidos, held-out | ≤ 8 % | 2/67 (3,0 %) (cumplido) |
| Macro F1 de tipo de estafa, held-out | ≥ 0,75 | 0,858 (cumplido) |
| F1 SCAM frente a dos baselines, held-out | superior a ambos | 0,979 frente a 0,593 y 0,716 (cumplido) |

Segundo conjunto reservado (124 muestras generadas por IA, no revisadas a mano): 54/54 estafas detectadas y 2/70 falsos positivos, F1 SCAM 0,982 (macro F1 de tipo de estafa 0,878). En ese conjunto los baselines obtienen 0,771 (`nxtcute/fine-tune-xlmr…`, 42/54 y 13/70) y 0,639 (`MinkPhc/visobert-scam-vn`, 54/54 y 61/70).

Sobre el conjunto escrito a mano: F1 SCAM 0,992 en mensajes individuales y 0,965 en conversaciones multi-turno. La versión int8 ONNX: 0,981 → 0,977 en el conjunto escrito a mano y 0,857 → 0,905 en SMS reales, diferencia que el propio autor atribuye a 7 mensajes de variación; no se ha evaluado en el conjunto reservado.

## Requisitos de hardware

- Inferencia en FP32: peso del modelo de aproximadamente 563 MB, según la comparación ofrecida en la model card; requiere al menos ~1 GB de memoria disponible.
- Versión ONNX int8: 142 MB; apta para CPU y para dispositivos de gama baja.
- Cabe en GPU de consumo: cualquier GPU con ≥ 2 GB de VRAM puede ejecutar la versión FP32 en batching pequeño, y la versión int8 funciona sin GPU.
- Despliegue: `transformers`, ONNX Runtime, Text Embeddings Inference y `endpoints_compatible`; no se documenta compatibilidad con vLLM (no es un modelo generativo) ni con `llama.cpp`.
- Latencia y throughput: el único dato publicado es un factor de ~2 veces más rápido para int8 frente a FP32 en un Apple M3 Max (CPU, 4 hilos). No hay cifras absolutas de latencia ni de tokens o mensajes por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 SCAM en conjunto reservado | Licencia | Uso comercial |
|---|---|---|---|---|---|
| **vi-scam-mmbert-small** | 140,6 M | 512 tokens | 0,982 (54/54 y 2/70) | Reseach-only (restricción de datos) | No |
| nxtcute/fine-tune-xlmr… | no disponible | no disponible | 0,771 (42/54 y 13/70) | no disponible | no disponible |
| MinkPhc/visobert-scam-vn | no disponible | no disponible | 0,639 (54/54 y 61/70) | no disponible | no disponible |

Los dos baselines pertenecen a la misma tarea (detección de estafas en vietnamita) y los resultados provienen del mismo conjunto evaluado por el autor de este modelo; no se dispone de datos independientes ni de sus especificaciones completas.

## Limitaciones y advertencias

- Licencia: solo investigación. Parte del entrenamiento proviene de `huyleit/vietnamese-social-moderation`, que incluye UIT-ViHSD, conjunta publicada por sus autores solo para investigación. El autor reconoce que la licencia MIT anterior era incorrecta y planea reentrenar sin esos datos.
- No alcanza el objetivo de F1 en SMS reales: 5 de 62 estafas no se detectaron y 10 de 378 mensajes legítimos se marcaron como SCAM.
- Los mensajes no marcados no implican que sean seguros; el uso previsto es solo de aviso, nunca de bloqueo automático, borrado, cierre de cuentas o acusaciones.
- Etiquetado: cerca del 44 % de los datos es sintético y las etiquetas y los conjuntos de evaluación escritos a mano no han sido revisados por personas.
- Las promociones de apuestas suelen etiquetarse como `SPAM_AD` y no como `SCAM`; es necesario consultar ambas etiquetas para detectar todas las amenazas.
- Los resultados en textos escritos a mano (F1 ~0,98) son mucho más altos que en SMS reales (0,857); deben tomarse como expectativa realista los datos de SMS reales.
- Ventana de 512 tokens: las conversaciones más largas deben trocearse.
- Solo vietnamita; rendimiento no evaluado en otros idiomas ni en variantes diatópicas.
- Riesgo de sesgo por la composición de los datos (mayoritariamente SMS y conversaciones generadas o de fuentes web), no analizado en la documentación.
- La versión int8 ONNX no ha sido evaluada en el conjunto reservado.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/vi-scam-mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación: https://huggingface.co/datasets/Tiendat88/vi-scam-bench
- Dataset de SMS: https://huggingface.co/datasets/trannguyenthaituan/vietnamese_sms_dataset
- Dataset de moderación: https://huggingface.co/datasets/huyleit/vietnamese-social-moderation
- Dataset de chat multi-turno: https://huggingface.co/datasets/5CD-AI/Vietnamese-Multi-turn-Chat-Alpaca
- Dataset de diálogos de estafa: https://huggingface.co/datasets/adamtc/scam_dialogues
- UIT-ViHSD (restricción de uso de los datos): https://github.com/sonlam1102/vihsd
