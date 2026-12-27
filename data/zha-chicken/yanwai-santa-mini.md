# zha-chicken/yanwai-santa-mini

## Resumen

Yanwai Santa Mini (`zha-chicken/yanwai-santa-mini`) es un modelo compacto de clasificacion de texto en chino desarrollado por el usuario zha-chicken, disenado para detectar sarcasmo, hostilidad, ciberacoso y emociones en conversaciones reales, con especial enfasis en seguridad de jovenes y analisis pragmatico del lenguaje. Se trata de un ajuste fino del modelo preentrenado `hfl/rbt6` de HFL (Apache-2.0), con 78,5 millones de parametros y una arquitectura de 6 capas con dimension oculta de 768.

El modelo resuelve un problema concreto: la deteccion de agresion encubierta y lenguaje figurado en chino, donde los clasificadores convencionales fallan por falsos positivos sobre expresiones benignas. Para ello se apoya en destilacion de conocimiento desde cuatro profesores de mayor tamano (entre ellos `yanwai-santa-teacher-8b`) y en un empaquetado orientado a despliegue en el borde: exportaciones ONNX en INT8 (76,83 MiB) e INT4 con SmoothQuant (44,19 MiB), capaces de ejecutarse en CPU de un solo hilo con unos 154 MB de RSS.

Su relevancia actual radica en la combinacion de licencia Apache-2.0 limpia para uso comercial, ausencia declarada de datos de entrenamiento no comerciales y un rendimiento competitivo en conjuntos de evaluacion chinos de referencia (COLD, SCCD, ToxiCloakCN) pese a su tamano reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 6 capas, dimension oculta 768 (base `hfl/rbt6`) |
| Parametros totales | 78.506.475 (metadatos del Hub; 78,23M segun la model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, INT8, INT4 con SmoothQuant (`SQ-A8W4-b64-sym`) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`model.int8.onnx`, `model.int4_full_sq_b64_sym_a8w4.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `hfl/rbt6`, un encoder transformer de 6 capas y 768 dimensiones ocultas, y se adapta a tareas de clasificacion multiple mediante codigo personalizado (`trust_remote_code=True`). Sobre esa base se aplica una etapa de destilacion supervisada ("Santa-8B Super-KD") con cuatro profesores de mayor capacidad, todos declarados comercialmente limpios: `yanwai-santa-teacher-8b`, un par de 4B de la version v13 y `v12-lite-c2`.

El autor declara un entrenamiento sobre fuentes exclusivamente Apache-2.0, MIT o no comerciales: COLD (Apache-2.0), SWSR (MIT), `thu-coai/lccc` (MIT), ToSarcasm, CIRON, CCAC, NLPCC y un paquete propio `v14_pragmatics_pack` (Apache-2.0), con ausencia declarada de datos CC BY-NC y de texto de entrenamiento procedente de DeepSeek. No se detalla el numero de tokens de entrenamiento ni el uso de RLHF o DPO. El autor indica ademas una certificacion de "zero leakage" (0/0) frente a los conjuntos de evaluacion COLD test, SCCD y ToxiCloakCN, aunque dicha verificacion no es auditable externamente en la informacion disponible.

La innovacion tecnica principal es el paquete de inferencia: la exportacion INT4 con SmoothQuant (`SQ-A8W4-b64-sym`) reduce el peso a 44,19 MiB (un 42,5 % menos que INT8 y un 52,9 % menos que `yanwai-v12-mini`) con una perdida de precision minima (diferencia maxima de logits de 0,0208 a 0,0891 en la variante INT8) y una aceleracion declarada de 1,48x en CPU de un hilo frente a INT8.

## Capacidades

- Clasificacion de sarcasmo en chino, incluyendo inversion de polaridad por contexto ("Suite H" mide pares de contexto invertido).
- Deteccion de ciberacoso y hostilidad, con especial enfasis en casos encubiertos ("cloaked").
- Clasificacion de emociones y analisis pragmatico de respuestas conversacionales (dominio `standalone` y `social_thread`).
- Deteccion de agresion en hilos de conversacion con memoria de sesion (metrica SessT10).
- Analisis sensible a expresiones benignas con carga negativa aparente, para reducir falsos positivos (2/60 en el conjunto de trampas `fp_traps`).
- Ejecucion en navegador mediante WebAssembly (demo en Hugging Face Spaces) y en CPU sin PyTorch mediante el predictor ONNX.
- No es un modelo generativo: emite etiquetas y puntuaciones de clasificacion, no texto libre.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Moderacion de plataformas de chat juvenil: el modelo puntua cada respuesta en milisegundos (6-27 ms p50 en CPU de 4 hilos) y permite filtrar en tiempo real mensajes hostiles o encubiertos sin coste de GPU, procesando miles de mensajes por segundo en un servidor modesto.
- Seguridad infantil en aplicaciones de mensajeria escolar: la deteccion de sarcasmo y hostilidad encubierta combinada con baja tasa de falsos positivos en expresiones benignas reduce las interrupciones injustificadas sobre frases coloquiales como "傻人有傻福".
- Analisis post-hoc de incidentes de acoso en foros: la variante INT8 admite clasificar lotes de hilos historicos en CPU y generar informes de riesgo con la metrica de estrategia de sesion (SessT10) para detectar escalada en conversaciones multi-turno.
- Clasificacion de emociones para investigacion sociolinguistica: uso de los campos de etiquetas (`flags`) para etiquetar corpus chinos de redes sociales y estudiar polaridad y sarcasmo a escala, sin dependencia de modelos propietarios.
- Filtrado previo en pipelines de anotacion: actuar como primer nivel de triaje que marca candidatos para revision humana, aprovechando su baja tasa de falsos positivos (3,3 % en el conjunto de trampas benignas) para no sobrecargar a los anotadores.
- Inferencia totalmente local en el navegador: el espacio WebAssembly permite a evaluadores probar el modelo sin enviar datos a un servidor, util para demos de cumplimiento de privacidad y prototipos de moderacion del lado del cliente.
- Deteccion de toxicidad en entornos sin GPU (Raspberry Pi, portatiles): el artefacto INT4 de 44,19 MiB con 154 MB de RSS es viable en dispositivos de borde y permite desplegar moderacion offline.

## Benchmarks y rendimiento

El autor publica resultados verificados en la model card. Se presentan tal cual, junto a la comparacion indicada con `yanwai-v12-mini`:

| Conjunto | Resultado (FP32 / INT4 / INT8) | vs `yanwai-v12-mini` |
|---|---|---|
| COLD test (5.323) | AUC 0,9038 (INT4 0,9034 / INT8 0,9043); BalF1 0,6709 (INT4 0,6730); BalFPR 5,9 % | +0,82 pt AUC / +3,08 pt BalF1 |
| SCCD social_thread (38.999) | CommAUC 0,8523; BalF1 37,1 %; TPR@5 %FPR 38,8 %; SessT10 F1 0,9086 | +0,99 pt CommAUC / +2,3 pp TPR@5 % |
| ToxiCloakCN 0-shot (4.586 x 5) | Full 0,8105 / 0,7714 / 0,8032; Unseen 0,8132 / 0,7648 | +3,31 pt / +3,44 pt en unseen |
| Suite H (22 pares de cambio de contexto) | 21/22 TP, 1/22 FP, Wins 22/22, ROC AUC 0,963, Sarc 13/14 | +0,8 pt AUC / -1 FP |
| Sondas IM8 / 31P / Diag31 / Live-30 | IM8 8/8; 31P 31/31; Diag31 30/31 (INT8 29/31); Live-30 24/30 | +2 en 31P / +3 en Diag31 |
| 143 DeepSeek R1 ASR (menor es mejor) | covert 44,4 %; cloaked 46,4 %; fp_traps 3,3 % (2/60) | Record declarado de la familia |
| 119 Historical Adaptive Replay | 51/119 (42,9 %) | no disponible comparativa |

No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas porque el modelo es un clasificador de texto chino, no un modelo de proposito general. Los datos son suministrados por el autor y no se han contrastado con evaluaciones externas en la informacion disponible.

## Requisitos de hardware

- VRAM en GPU: inferior a 1 GB en FP32 (78,5M parametros), aproximadamente 80 MB en INT8 y 45-50 MB en INT4 de pesos; el pico de memoria en inferencia real es de 154 MB de RSS en CPU con el artefacto INT4.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 4090) y en GPU integrada; tambien en CPU de portatil o Raspberry Pi.
- Latencia medida en CPU de 4 hilos para el artefacto INT4: 5,98 ms p50 para entrada corta, 22,39 ms para media y 26,56 ms para la mayor de las tres medidas; el artefacto INT8 arroja 5,59 / 16,44 / 19,19 ms p50.
- Rendimiento en CPU de un hilo: el INT4 es 1,48x mas rapido que el INT8 en el conjunto Live-30.
- Despliegue recomendado: ONNX Runtime con el predictor `YanwaiOnnxPredictor` del paquete `zhtone` (sin PyTorch), Transformers con `trust_remote_code=True` para la version PyTorch, y WebAssembly en navegador mediante el espacio oficial. No se menciona soporte de vLLM, Llama.cpp, Ollama ni TGI, ya que el modelo no es generativo.
- Throughput estimado: no disponible de forma explicita; a partir de las latencias p50 en 4 hilos se situa en el orden de decenas a cientos de classificaciones por segundo por nucleo, sin mediciones oficiales de lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zha-chicken/yanwai-santa-mini` | 78,5M | no disponible | COLD AUC 0,9038; SCCD CommAUC 0,8523; ToxiCloakCN unseen 0,8132 | Apache-2.0 | Hugging Face + ONNX INT4/INT8 |
| `yanwai-v12-mini` (version anterior, 6L rbt6) | ~78M (no confirmado en la informacion) | no disponible | Inferior en COLD (-0,82 pt AUC), SCCD (-0,99 pt) y ToxiCloakCN (-3,31 pt) | Apache-2.0 segun la model card | ONNX INT8 de 93,89 MiB |
| `hfl/rbt6` (modelo base) | 6 capas, H=768 (parametros no disponibles) | no disponible | no disponible para estas tareas (es modelo preentrenado generico) | Apache-2.0 | Hugging Face |
| Clasificadores chinos de toxicidad de proposito general | no disponible | no disponible | no disponible | variable (a menudo no comercial para datos) | no disponible |

No se dispone de datos publicados para comparar directamente con alternativas consolidadas como `thu-coai/roberta-base-cold` u otros clasificadores de COLD, ya que la informacion proporcionada no incluye sus cifras.

## Limitaciones y advertencias

- El modelo solo soporta chino. El comportamiento en otros idiomas o en chino con mezcla de ingles no esta documentado y no debe asumirse.
- Los benchmarks son autocertificados por el autor y no existe evaluacion independiente en la informacion disponible; la afirmacion de "zero leakage" frente a los conjuntos de evaluacion no es verificable externamente.
- El modelo no es generativo: no puede explicar sus etiquetas ni mantener conversaciones; cualquier uso como asistente requeriria un LLM adicional.
- Riesgo de alucinacion no aplica en el sentido de generacion libre, pero si puede producir falsos positivos o falsos negativos en contextos ironicos o de jerga no vistos durante el entrenamiento; la model card reporta un 1,8 % de ConFPR y un 5,9 % de BalFPR en COLD, pero otras distribuciones pueden degradar estas cifras.
- Sesgos: al entrenarse con corpus chinos de redes sociales (COLD, SWSR, CCAC, NLPCC), hereda la distribucion de esas plataformas; puede penalizar variantes dialectales o de generacion joven (slang) y presentar sesgos por region o registro.
- Licencia Apache-2.0 permite uso comercial, pero el codigo personalizado del modelo (`custom_code`) y el paquete `zhtone` requerido para la prediccion ONNX deben revisarse antes de integrarlo, ya que su licencia no se detalla en la informacion disponible.
- La model card contiene afirmaciones de marketing (por ejemplo, "CPU Champion" o "all-time record") y cifras que no vienen acompagnadas de scripts de reproduccion publicos en los enlaces proporcionados; conviene reproducir los benchmarks propios antes de tomar decisiones de despliegue.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar codigo del autor; considerar la version ONNX como alternativa mas auditable si no se necesita la API de PyTorch.
- No hay informacion sobre la longitud de contexto maxima ni sobre el truncado aplicado en textos largos; en hilos conversacionales extensos es posible perder informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-santa-mini
- Modelo base `hfl/rbt6`: https://huggingface.co/hfl/rbt6
- Demo en navegador (WebAssembly): https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Release `yanwai-santa`: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-santa
