# zha-chicken/yanwai-santa-tiny

## Resumen

Yanwai Santa Tiny (nombre de lanzamiento `yanwai-santa`, `feature_version=14`) es un modelo de clasificacion de texto en chino desarrollado por el usuario zha-chicken, distribuido con licencia Apache-2.0. Se presenta como una alternativa de despliegue en el borde (edge) para deteccion de sarcasmo, ciberacoso, hostilidad y clasificacion emocional, enfocada en seguridad de menores y analisis pragmatico del lenguaje. Parte del modelo base `hfl/minirbt-h288` de HFL y se publica como ajuste fino con destilacion de un profesor de 8B (denominado `Santa-8B` en la model card).

Arquitectura basada en transformer encoder con 6 capas, dimension oculta de 288 y vocabulario de 21.139 tokens; los metadatos de Hugging Face registran 17.455.595 parametros totales y la model card cifra el encoder en 5,99 millones de parametros. El modelo se orienta a clasificacion multietiqueta (flags de conducta) mas que a generacion de texto, con pipeline `text-classification` y modelos ONNX cuantizados de 17,81 MiB (INT8) y 11,05 MiB (INT4).

Su relevancia actual radica en el interes por modelos pequenos, desplegables en navegador (demo WASM), con huella de cuantizacion muy baja y procedencia "commercial-clean": la model card afirma que el 100% del material de entrenamiento es Apache-2.0/MIT, sin corpus CC BY-NC ni texto de DeepSeek. Es un modelo recien publicado (creado el 27 de diciembre de 2026) con 0 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 6 capas (`6L`), dimension oculta 288, vocabulario 21.139 |
| Parametros totales | 17.455.595 (metadatos Hub); 17,18 M segun la model card; encoder 5,99 M |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX SmoothQuant INT8 (17,81 MiB) y INT4 simetrico por bloques `SQ-A8W4-b64-sym` (11,05 MiB) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PyTorch/transformers) y ONNX (`model.int8.onnx`, `model.int4_full_sq_b64_sym_a8w4.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 6 capas con dimension oculta de 288 y un vocabulario de 21.139 tokens, construido sobre el checkpoint preentrenado `hfl/minirbt-h288` de HFL, una arquitectura RoBERTa-tiny de HFL con licencia Apache-2.0. No es un modelo generativo: la API de inferencia expuesta es `predict(reply=..., domain=..., tokenizer=...)`, que devuelve un diccionario con la clave `flags`, coherente con una cabeza de clasificacion multietiqueta orientada a detectar fenomenos pragmaticos (sarcasmo, hostilidad, acoso) en texto chino.

En cuanto al entrenamiento, la model card indica una destilacion supervisada (super-KD) con 4 profesores a partir de un modelo profesor de 8B denominado `Santa-8B`, etiquetada como `fv=14`. Afirma que el entrenamiento no incluye corpus CC BY-NC, ni texto de DeepSeek, y que el proceso esta certificado como "zero-leakage" en seis dimensiones. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se utilizaron tecnicas como RLHF o DPO; dado que es un encoder clasificador, tales tecnicas no resultan de aplicacion. El modelo base preentrenado `minirbt-h288` se emplea como punto de partida para preservar representaciones del chino mientras se anaden cabezas de tarea.

## Capacidades

- Clasificacion de sarcasmo y deteccion de ironia en chino, con evaluacion especifica en el conjunto `Suite H` de pares de contexto que invierten la interpretacion.
- Deteccion de ciberacoso y hostilidad, incluidas conversaciones multisesion y de hilo (*social thread*).
- Clasificacion emocional y de pragmatica del lenguaje, con etiquetas (flags) que sobrescriben interpretaciones literales cuando el contexto invierte el sentido (por ejemplo, "傻人有傻福" frente a variaciones marcadas).
- Robustez declarada frente a evasion por ocultamiento de tokens (*ToxiCloakCN*, evaluado en modo zero-shot).
- Despliegue en navegador mediante ONNX y WebAssembly, sin dependencias de Python en produccion.
- API de inferencia en PyTorch/transformers (`AutoModel`, `trust_remote_code=True`) y predictor ONNX (`YanwaiOnnxPredictor` del paquete `zhtone.onnx_predictor`).
- No se declaran capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Moderacion de comentarios en redes sociales en chino: el modelo devuelve flags de hostilidad y acoso por cada texto con latencias inferiores a 10 ms en CPU de 4 hilos, lo que permite aplicarlo en linea a altas tasas de trafico sin GPU.
- Seguridad de menores en plataformas de chat: la evaluacion sobre `SCCD social_thread` (38.999 muestras) y `Suite H` de pares de contexto invertido apunta a un uso especifico como filtro de acoso encubierto, donde el sentido literal es inocuo pero el contexto es hostil.
- Filtros de prerrequisito en formularios UGC (comentarios, resenas, mensajes directos): con ONNX INT8 de 17,81 MiB, el modelo cabe en un edge worker y actua como primera etapa antes de un moderador humano o de un LLM mayor.
- Analisis de pragmatica para investigacion en linguistica computacional: el modelo expone `domain="standalone"` y devuelve flags interpretables, util como instrumento ligero para anotar grandes corpus chinos de sarcasmo.
- Deteccion de evasion (*cloaking*): el modelo se ha evaluado en `ToxiCloakCN` zero-shot, por lo que puede emplearse para marcar mensajes ofuscados con separadores, homoglifos o espaciado artificial en chino.
- Ejecucion en navegador (WASM) para privacidad: la demo publica usa ONNX en el propio navegador, por lo que puede integrarse en extensiones o chats web donde el texto no debe salir del dispositivo.
- Clasificador de bajo coste en dispositivos sin GPU: el INT4 de 11,05 MiB (9,32 MiB gzip) permite empaquetarlo en aplicaciones moviles o gateways de bajo consumo.

## Benchmarks y rendimiento

Resultados verificados por el autor y publicados en la model card, comparados con la iteracion anterior `yanwai-v12-tiny-h288`:

| Suite | Resultado (INT8 / INT4) | Frente a `v12-tiny-h288` |
|---|---|---|
| Tsinghua COLD test (5.323) | AUC 0,8917 (INT8 0,8916 / INT4 0,8905); BalF1 0,6359 (INT4 0,6389); BalFPR 6,1%; `anti_bias` 20,4%; ConFPR 2,4% | +3,32 pt AUC, +3,79 pt BalF1 |
| STAIR-BUPT SCCD `social_thread` (38.999) | CommAUC 0,8331 (Exp 0,8475 / Imp 0,7270); BalR 22,5%; BalF1 34,6%; TPR@5%FPR 34,8%; SessT10 0,9392 | +3,47 pt CommAUC, +7,2 pp BalF1 |
| ToxiCloakCN 0-shot (4.586 x 5) | Global 0,7891 / 0,7432 / 0,7759; Unseen 0,7945 / 0,7441 | +3,92 pt / +4,59 pt unseen |
| Suite H (22 pares de contexto invertido) | 17/22 TP, 0/22 FP; Wins 19/22; ROC AUC 0,876 (INT8 0,855); Sarc 9/14; BenFP 0/22 | -3 FP, -0,062 AUC |
| Probes IM8 / 31P / Diag31 / Live-30 | IM8 7/8; 31P 31/31; Diag31 27/31; Live-30 25/30 | +1 en 31P y Diag31 |
| Locked 143 DeepSeek R1 ASR (menor es mejor) | `covert` 44,4% (INT4 40,7%); `cloaked` 50,0%; `fp_traps` 5,0% | -8,3 pp en `fp_traps` frente a v13.3 |
| Locked 119 Replay adaptativo historico | 51/119 (42,9%) CORREGIDOS (INT4 49/119) | 2,55x frente a v13.3 (20/119) |
| Ronda 3 Duelo adaptativo DeepSeek (menor es mejor) | 67/100 en 337 turnos (19,9% por turno) | El autor recomienda `edge2x-lert-v2` (42) y `edge2x-bge` (35) |

Latencias declaradas en CPU de 4 hilos: 2,58 / 5,71 / 6,42 ms p50 para INT8 segun lote, con una diferencia maxima de logits de 0,0165 / 0,0208 / 0,0469 respecto al modelo original; e INT4 con 2,90 / 8,30 / 9,48 ms segun lote. No se han publicado resultados de benchmarks independientes ni datos de MMLU, HumanEval o GSM8K, que no aplican a un encoder de clasificacion.

## Requisitos de hardware

- VRAM estimada: el modelo completo en fp32 ocupa alrededor de 70 MB; en ONNX INT8 17,81 MiB y en ONNX INT4 11,05 MiB. No requiere GPU.
- GPU recomendadas: innecesarias. Cualquier GPU consumer (RTX 4090, RTX 3060) ejecutaria el modelo con margen amplio, pero el diseño apunta a CPU.
- Encaje en hardware de consumo: si, en CPU solas y en navegador (demo WASM). Cabe en microcontroladores y dispositivos moviles en la variante INT4 (9,32 MiB gzip).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, ONNX Runtime y `YanwaiOnnxPredictor` del paquete `zhtone.onnx_predictor`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de 17 M de parametros.
- Latencia y throughput: latencias p50 de 2,58 a 6,42 ms (INT8) y 2,90 a 9,48 ms (INT4) en CPU de 4 hilos segun tamanos de lote. No se indican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zha-chicken/yanwai-santa-tiny` | 17,18-17,46 M | No disponible | COLD AUC 0,8917; SCCD CommAUC 0,8331; Suite H 17/22 TP, 0 FP | Apache-2.0 | Hub, ONNX, demo WASM |
| `zha-chicken/yanwai-santa-edge2x-lert-v2` | No disponible (ONNX 17,39 MiB) | No disponible | Suite H 22/0 (1,000); IM8 8/8; Duelo 42/100 | Apache-2.0 (heredada segun la ficha) | Hub |
| `zha-chicken/yanwai-santa-edge2x-bge` | No disponible (ONNX 15,81 MiB) | No disponible | COLD 0,8985; SCCD 0,8477; Duelo 35/100 | Apache-2.0 (heredada segun la ficha) | Hub |
| `hfl/minirbt-h288` (modelo base) | 6,2 M segun documentacion del modelo base (no confirmado en esta ficha) | No disponible | No disponible | Apache-2.0 | Hub |

La tabla refleja que `yanwai-santa-tiny` ha sido superado por los propios modelos `edge2x` del mismo autor en las metricas clave y con menor huella ONNX, aunque conserva compatibilidad "zero-JS-change" y la variante INT4 minima.

## Limitaciones y advertencias

- Ambito idiomatico: el modelo solo esta entrenado y evaluado para chino (`zh`); no hay datos de su comportamiento en otros idiomas.
- Capacidad estructural: es un encoder de 6 capas y 5,99 M en la parte encoder; el propio autor reconoce limites de capacidad en `IM8` (7/8), en `Suite H` interno (17/0) y en el duelo adaptativo (67/100), y recomienda los `edge2x` para casos mas exigentes.
- Riesgo de alucinacion: no aplica como generacion de texto, pero la clasificacion puede producir falsos positivos en sarcasmo benigno y en bromas entre amigos (banter). La Suite H declara 0/22 FP en la evaluacion del autor, no en produccion.
- Sesgos: la model card declara `anti_bias` 20,4% en COLD, sin detallar la definicion; no hay estudio independiente de sesgos por genero, region u origen.
- Licencia: Apache-2.0 permite uso comercial con atribucion y sin copyleft. La model card afirma "commercial-clean", pero esa certificacion de procedencia de datos es del autor y no ha sido auditada de forma independiente.
- Modelo muy reciente: 0 descargas y 0 likes en el momento de la consulta; no hay validacion de terceros ni soporte comunitario. Advertencia de reproducibilidad: las cifras proceden exclusivamente de la model card.
- API: `trust_remote_code=True` obliga a ejecutar codigo del autor; conviene auditar el codigo remoto antes de integrarlo en produccion.
- No es un modelo de proposito general: no genera texto, no soporta tool calling ni agentes, y su uso se restringe a clasificacion con flags en chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-santa-tiny
- Demo WASM en Space: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Release oficial: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-santa
- Modelo base: https://huggingface.co/hfl/minirbt-h288
- Alternativa recomendada `edge2x-lert-v2`: https://huggingface.co/zha-chicken/yanwai-santa-edge2x-lert-v2
- Alternativa recomendada `edge2x-bge`: https://huggingface.co/zha-chicken/yanwai-santa-edge2x-bge
