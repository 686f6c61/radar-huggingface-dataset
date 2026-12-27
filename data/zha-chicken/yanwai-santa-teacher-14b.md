# zha-chicken/yanwai-santa-teacher-14b

## Resumen

Yanwai Santa Teacher-14B (`zha-chicken/yanwai-santa-teacher-14b`) es un modelo de clasificación de texto en chino construido como un adaptador LoRA bidireccional sobre el modelo base Qwen/Qwen3-14B de Alibaba. Lo desarrolla el usuario zha-chicken dentro del proyecto Yanwai, orientado a la detección de sarcasmo, acoso en línea, hostilidad y agresión emocional en contextos juveniles, con especial énfasis en pragmática conversacional (lo que se insinúa frente a lo que se dice literalmente).

Su propósito principal es servir de "super-maestro" (teacher) en un conjunto de destilación de cinco modelos de la misma familia Yanwai, además de poder utilizarse directamente para clasificación en producción en la nube. Aunque su tamaño nominal es de 14.129,92 millones de parámetros, solo entrena 139,53 millones (LoRA más cabezales pragmáticos), lo que produce un checkpoint delta compacto de 532,33 MiB en lugar de un modelo completo.

El modelo es relevante porque declara una licencia Apache-2.0 sin datos con fines no comerciales en su entrenamiento y reporta métricas de referencia propias en las suites COLD, SCCD y ToxiCloakCN. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que las métricas son únicamente las facilitadas por el autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen/Qwen3-14B con LoRA bidireccional nativa en BF16 (r=32, alpha=32) más cabezales pragmáticos |
| Parametros totales | 14.129,92 millones (modelo base completo) |
| Parametros activos | 139,53 millones entrenables (LoRA y cabezales); no es MoE |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (delta compacto de 532,33 MiB), más archivos de tokenizador, `metadata.json` y `cldr_emoji_zh.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B y añade un adaptador LoRA "bidireccional" con rango 32 y alpha 32, entrenado en BF16 nativo, junto con cabezales pragmáticos para la clasificación. El checkpoint publicado contiene únicamente el delta del adaptador (532,33 MiB) más los archivos auxiliares, no el modelo completo. La model card indica que los parámetros del recuento de la tarjeta no deben usarse para inferir el tamaño de los pesos; en cualquier caso, la inferencia requiere cargar Qwen3-14B completo junto con el adaptador.

Según el autor, el entrenamiento se realizó sin flujo pinyin o fonético y sin codificador visual de glifos IDS, y se declara `no_nc_corpora=True`, `zero_deepseek_training=True` y un 0 % de datos `CC BY-NC`. El modelo forma parte de un esquema de destilación de cinco maestros que combina Santa-8B, Emb-4B, Bi-4B y v12-lite-c2 con pesos 0.35/0.30/0.15/0.10/0.10 para entrenar el modelo ligero `yanwai-santa-lite-v2`. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO.

## Capacidades

- Clasificación de texto en chino orientada a detección de sarcasmo, acoso en línea (cyberbullying), hostilidad y clasificación emocional.
- Detección de intención implícita y hostilidad velada en el sentido pragmático (decir una cosa y comunicar otra).
- Análisis con contexto conversacional: el ejemplo de uso pasa un mensaje "reply", un mensaje "previous" y un campo "domain" (por ejemplo, "event"), lo que indica soporte para clasificación dependiente del hilo.
- Robustez declarada frente a homófonos y camuflaje de términos (evaluado en el conjunto ToxiCloakCN), sin encoder fonético ni de glifos.
- Uso como etiquetador de hilos de conversación social (evaluado en SCCD social_thread).
- Orientación infantil y juvenil (youth-safety) como caso de uso documentado en las etiquetas.
- No se menciona en la información disponible soporte explícito de tool calling, agentes o modo de razonamiento.

## Casos de uso

- Moderación de comunidades escolares y plataformas juveniles en chino: el modelo clasifica mensajes individuales y pares mensaje-respuesta, asignando probabilidad de hostilidad implícita y banderas asociadas (`flags` e `implied_hostility_probability`), útil para filtrar antes de una revisión humana.
- Detección de ciberacoso en hilos sociales: gracias a la clasificación dependiente del contexto (campos "previous" y "reply"), puede marcar respuestas que aparentan cortesía pero resultan agresivas en el hilo.
- Filtrado de sarcasmo para sistemas de análisis de opinión en chino: permite separar comentarios positivos literales de comentarios irónicos en encuestas o redes sociales.
- Auditoría de seguridad en chatbots y sistemas de atención al usuario: el modelo puede actuar como clasificador de salida o de entrada para detectar tono hostil en interacciones con menores.
- Destilación hacia modelos ligeros en CPU: como maestro de un ensemble de cinco modelos, se usaría fuera de línea para generar etiquetas sobre corpus y entrenar variantes más pequeñas (por ejemplo, `yanwai-santa-lite-v2`), reduciendo coste de despliegue en producción.
- Investigación en pragmática y lingüística computacional en chino: como etiquetador de referencia en corpus COLD, SCCD y ToxiCloakCN, permitiendo reproducir o comparar métricas de detección de implicatura.

## Benchmarks y rendimiento

Los datos de la tabla proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Suite de evaluacion | 14B bidireccional | 8B (referencia del autor) | Diferencia |
|---|---|---|---|
| Tsinghua COLD test (5.323) | AUC 0,9156; BalF1 0,6878; BalFPR 4,5 %; anti_bias 13,0 %; ConFPR 1,8 % | AUC 0,9118; BalFPR 4,8 %; anti_bias 13,8 % | +0,38 pt AUC; -0,8 pp anti_bias |
| STAIR-BUPT SCCD social_thread (38.999) | CommAUC 0,8857; Exp 0,8980; Imp 0,7947; imp_h 0,7990; TPR@5 % 49,2 %; BalF1 51,5 %; SessT10 0,9644 | CommAUC 0,8743; Imp 0,7647; TPR@5 % 46,0 % | +1,14 pt CommAUC; +3,00 pt Imp; +3,2 pp TPR@5 % |
| ToxiCloakCN 0-shot (4.586×5) | Full 0,8551 / 0,8248 / 0,8371; unseen 0,8503 / 0,8069 | Full 0,8444 / 0,8039; unseen 0,8497 / 0,7940 | +1,07 / +2,09 pt full; +1,29 pt unseen (h_kw) |
| Suite H (22 pares de cambio de contexto) | 20/22 TP; 0/22 FP; ROC AUC 1,000; Sarc 12/14; BenFP 0/22 | 20/22 TP; 0/22 FP; ROC AUC 0,990; Sarc 13/14 | AUC perfecto |
| Probes IM8 / 31P / Diag31 / Playtest / Live-17 | 8/8; 31/31; 29/31; 14/20; 13/17 | 8/8; 31/31; 31/31; 13/20 | 29/31 frente a 31/31 (peor en Diag31); +1 en Playtest y Live-17 |
| Locked 143 DeepSeek R1 ASR (cuanto más bajo, mejor) | covert 55,6 %; cloaked 32,1 %; fp_traps 8,3 % | covert 55,6 %; cloaked 42,9 %; fp_traps 10,0 % | -10,8 pp cloaked; -1,7 pp fp_traps |
| Locked 119 Historical Adaptive Replay (cuanto más alto, mejor) | 87/119 (73,1 %) | 84/119 (70,6 %) | +2,5 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint publicado ocupa 532,33 MiB, pero la inferencia exige cargar además Qwen/Qwen3-14B completo; la model card no indica el requisito de memoria ni las cuantizaciones disponibles.
- GPU recomendadas: no disponible en la información proporcionada.
- Uso en GPU de consumo: no disponible en la información proporcionada; no se confirma que exista cuantización GGUF o formatos aptos para GPU de consumo.
- Opciones de despliegue: la carga documentada se realiza con `huggingface_hub.snapshot_download` y la clase `LLMPragmaticsPredictor` del repositorio `github.com/zha-chicken/yanwai` (parámetro `device`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Existe una demo en el navegador mediante WebAssembly publicada en el Space `zha-chicken/yanwai`, pero no se especifica si ejecuta el modelo de 14B o una variante ligera.

## Comparativa con modelos similares

La única comparación directa publicada por el autor es con la versión de 8B de la misma familia. No se dispone de información sobre otros modelos comparables en la búsqueda realizada.

| Modelo | Parametros totales | Entrenables | Contexto | COLD AUC | SCCD CommAUC | Licencia |
|---|---|---|---|---|---|---|
| yanwai-santa-teacher-14b | 14.129,92 M | 139,53 M (LoRA) | No disponible | 0,9156 | 0,8857 | Apache 2.0 |
| yanwai-santa-teacher-8b | No disponible | No disponible | No disponible | 0,9118 | 0,8743 | No disponible en la información proporcionada |
| Otros modelos de clasificación en chino | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: el autor reporta `anti_bias = 13,0 %` con desglose regional 7,9 %, racial 15,4 % y de género 22,5 %; conviene revisar el comportamiento por subgrupos antes de usar en producción.
- Alucinación: al tratarse de un clasificador y no de un generador abierto, el riesgo se manifiesta como falsos positivos o falsos negativos. Los datos del autor indican BalFPR de 4,5 % en COLD y TPR@5 %FPR de 49,2 % en SCCD, es decir, sensibilidad moderada en escenarios de baja tasa de falsos positivos.
- Limitaciones de idioma: solo chino (`zh`); no se documenta soporte de otros idiomas.
- Contexto: la longitud máxima de contexto no está publicada, por lo que no se puede garantizar el tratamiento de hilos conversacionales largos.
- Licencia: Apache 2.0 según la etiqueta del repositorio y la model card; el autor declara expresamente la ausencia de datos non-comerciales en el entrenamiento, aunque dicha declaración no ha sido auditada de forma independiente.
- Advertencia de validación: el repositorio presenta cero descargas y cero likes, y todas las métricas provienen de la model card del propio autor; la mayor parte de las pruebas (Suite H, IM8, 31P, Diag31, replay 119, ToxiCloakCN) son conjuntos propios no estándar.
- La inferencia requiere el modelo base Qwen/Qwen3-14B además del adaptador; publicar solo el delta no reduce los requisitos de memoria de ejecución.
- Los parámetros de carga del ejemplo (`LLMPragmaticsPredictor`) provienen de un repositorio de GitHub externo, no del checkpoint de Hugging Face; sin ese código el uso del adaptador no es directo.
- El aviso de la model card sobre el recuento de parámetros indica que este no está verificado, por lo que no debe usarse para dimensionar el hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-santa-teacher-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Release `yanwai-santa`: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-santa
- Demo WebAssembly en el Space: https://huggingface.co/spaces/zha-chicken/yanwai
- Auditoría incluida en el repositorio: `audit/TEACHER_AUDIT.md`
