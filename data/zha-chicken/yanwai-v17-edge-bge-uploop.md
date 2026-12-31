# zha-chicken/yanwai-v17-edge-bge-uploop

## Resumen

Yanwai v17 Edge BGE UpLoop es un clasificador de texto en chino derivado de BAAI/bge-small-zh-v1.5, desarrollado por el usuario zha-chicken y orientado a la deteccion de sarcasmo, ciberacoso, hostilidad y riesgos para menores en conversaciones. Su rasgo diferencial es que esta disenado para ejecucion en el borde (edge AI): con 33,1 millones de parametros y una exportacion ONNX cuantizada a INT4 de 16,10 MiB, puede correr en navegador mediante WASM (onnxruntime-web 1.20.1) y en CPU sin PyTorch.

El modelo incorpora una ventana nativa de chat multi-turno con hablantes etiquetados (`predict_chat_window`), lo que permite evaluar conversaciones completas sin resumen intermedio por LLM. Segun la model card, alcanza un 91,7 % de precision y un 91,3 % de F1 en el benchmark propio WATCH_CHAT_BENCH_V16 (384 conversaciones crudas), y un 88,3 % de precision y 87,9 % de F1 en YOUTH_WATCH con un 2,2 % de falsos positivos.

Su relevancia actual radica en la combinacion de licencia MIT, ausencia declarada de datos con restricciones no comerciales y un tamano de artefacto que lo hace viable en entornos con menos de 18 MiB de presupuesto de memoria, algo poco habitual en modelos de moderacion de contenido en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT derivado de BGE-Small-ZH v1.5, con bucle compartido de pesos 4L->6L equivalente (UpLoop, `feature_version=17`) |
| Parametros totales | 33.130.142 (metadatos Hub); 32,81 M segun la model card |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (varios turnos de chat; longitud maxima no especificada) |
| Tipos de cuantizacion | QAT-INT4 (`SQ-A8W4-b64-sym`) en ONNX; pesos safetensors en PyTorch |
| Idiomas soportados | Chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch/transformers con `trust_remote_code=True`) y ONNX (`onnx/model.int4_full_sq_b64_sym_a8w4.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-small-zh-v1.5 y aplica una modificacion de "UpLoop" con pesos compartidos: dos capas adicionales reutilizan pesos de las capas 1 y 2, de modo que 4 capas fisicas equivalen a 6 en computo. El bloque ONNX cuantizado reporta 82 tensores Q4 unicos frente a 95 nodos MatMulNBits (13 llamadas compartidas y 0 blobs duplicados) y solo 23,0 KiB adicionales respecto a la variante de 4 capas.

El tokenizador usa una version completa de 21.150 tokens con las comillas chinas `“”‘’` anadidas; en el vocabulario podado para edge (`V=10.000`) esas cuatro comillas quedan fijadas en las posiciones 8124..8127 para evitar tokens `[UNK]`, con paridad bit a bit entre `BertTokenizerFast` y el tokenizador wordpiece "PureChinese" del autor.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Si declara que los datos de entrenamiento son exclusivamente Apache-2.0, MIT y CC-BY-4.0 (sin datos CC BY-NC, sin texto de DeepSeek y sin reglas regex de hostilidad) y que la cuantizacion se realizo con QAT. Para la version ONNX se reporta una verificacion en `onnxruntime-web 1.20.1` (ST-WASM) con `maxDiff <= 0.024` en cuatro sondas y una mediana de 58,8 ms de latencia.

## Capacidades

- Clasificacion de texto para deteccion de sarcasmo (`ToSarcasm`), ciberacoso, hostilidad y amenazas (`HateCheck-Mandarin`, `ToxiCloakCN`).
- Deteccion de discurso hostil en chino con conversaciones multi-turno: `predict_chat_window` procesa turnos etiquetados por hablante sin resumen por LLM.
- Evaluacion de seguridad para jovenes (`YOUTH_WATCH`, `YOUTH_WATCH_BENCH`).
- Analisis pragmatico de contra-respuestas y discurso citado (`predict(reply=..., context=...)`), con soporte para casos de cita de insulto y normalizacion de amenazas.
- Robustez declarada frente a ofuscacion y evasiones (`ToxiCloakCN` full/unseen) y frente a sesgo anti-sesgo (`COLD anti_bias`).
- Ejecucion sin PyTorch mediante `onnxruntime` en CPU y en navegador con WASM (`onnxruntime-web`).
- No dispone de generacion de texto, razonamiento generativo, tool calling, vision ni audio: es un modelo exclusivo de feature extraction y clasificacion.

## Casos de uso

- Moderacion de chat escolar y plataformas juveniles: el modelo analiza la ventana de conversacion con hablantes etiquetados y puntua hostilidad agregada, con un FPR declarado del 2,2 % en YOUTH_WATCH, lo que reduce la carga de revision manual.
- Deteccion de ciberacoso en foros y comentarios: clasifica mensajes individuales y eventos con contexto previo, cubriendo insultos citados y sarcasmo encubierto (`c3_stealth_sarc 95,8 %` en el benchmark propio).
- Filtrado en navegador o extension cliente: al pesar 16,10 MiB en ONNX INT4 (14,35 MiB comprimido en gzip), puede ejecutarse en el propio dispositivo mediante WASM, evitando enviar contenido sensible al servidor.
- Moderacion previa en pipelines de bajo presupuesto: con 33 M de parametros y CPU, se puede integrar como etapa de pre-filtrado anterior a un modelo de moderacion mayor, reduciendo coste por peticion.
- Analisis de toxicidad en investigacion social: los benchmarks `STATE-ToxiCN`, `PCR-ToxiCN` y `SCCD` permiten medir correlacion con categorias sociolinguisticas y de discurso de odio en chino.
- Deteccion de contra-discurso en hilos de respuesta: `predict(reply=..., context=...)` evalua si una respuesta modera o refuerza una agresion previa, util para evaluar campanas de contra-narrativa.
- Monitorizacion de riesgo en herramientas de seguridad infantil: `YOUTH_WATCH_BENCH` y el seguimiento de turnos permiten alertar en conversaciones multi-participante donde el riesgo emerge de forma acumulativa.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y corresponden a benchmarks propios y publicos evaluados por el autor. Se comparan con las otras variantes de la misma familia Yanwai v17.

| Benchmark | upLoop (este modelo) | edge-bge (4L) | lite | watch-10m (I8) |
|---|---:|---:|---:|---:|
| WATCH_CHAT_V16 Acc / F1 | 91,7 % / 91,3 % | 89,6 % / 88,6 % | 90,6 % / 89,7 % | 90,9 % / 90,0 % |
| YOUTH_WATCH Acc / F1 | 88,3 % / 87,9 % | 86,2 % / 85,4 % | 91,9 % / 91,8 % | 89,1 % / 89,0 % |
| HateCheck-3377 AUC / BalAcc | 0,6785 / 60,2 % | 0,6885 / 61,5 % | 0,7751 / 68,0 % | 0,7515 / 64,0 % (I4) |
| SCCD CommAUC / Imp | 0,8516 / 0,7583 | 0,8498 / 0,7532 | 0,8726 / 0,7746 | 0,8483 / 0,7612 |
| ToxiCloak full / unseen | 0,7953 / 0,7883 | 0,7945 / 0,7905 | 0,8248 / 0,8259 | 0,8007 / 0,7938 |
| WATCH_CHAT_V16 AUC | 0,9737 | no disponible | no disponible | 0,9905 (I8) |

Desglose adicional de WATCH_CHAT_V16 en este modelo: 86/96 pares (ranking 95/96), `c1_pileon` 100 %, `c2_roleflip` 93,8 %, `c3_stealth_sarc` 95,8 % y `c6_bestie` FP 0/48. Otros datos declarados: PCR-ToxiCN AUC 0,7101 y F1 41,6 %; COLD anti_bias FPR 16,92 %; mejoras de HateCheck en `threat_norm` (+6,4 pp), `counter_quote` (+1,8 pp) e `ident_neutral` (100 %). Los resultados de MMLU, HumanEval o GSM8K no aplican ni aparecen publicados: es un modelo de clasificacion, no generativo.

## Requisitos de hardware

- Inferencia en CPU: viable con el ONNX INT4 de 16,10 MiB; la model card reporta 58,8 ms de mediana en WebAssembly (`onnxruntime-web 1.20.1`).
- VRAM estimada: aproximadamente 0,1 GB para el artefacto INT4 y en torno a 130 MB en fp32 para los 33,1 M de parametros; no se publica presupuesto exacto de memoria.
- Cabe con holgura en cualquier GPU consumer (RTX 3050, RTX 4090, GTX 1650), aunque su objetivo real es CPU y navegador.
- Despliegue: `transformers` con `trust_remote_code=True` y `onnxruntime` CPU. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; por tamano y arquitectura de clasificacion no son el camino recomendado.
- Latencia y throughput: mediana de 58,8 ms por inferencia en el entorno WASM declarado; no se publican cifras de throughput en servidor.

## Comparativa con modelos similares

| Modelo | Licencia | Tamano ONNX | Enfoque | Ventaja principal |
|---|---|---:|---|---|
| `zha-chicken/yanwai-v17-edge-bge-uploop` | MIT | 16,10 MiB (QAT-INT4, 82:95) | Clasificacion pragmatica y seguridad en chino, chat multi-turno | Mejor equilibrio tamano/rendimiento en chat multi-turno con `<= 18 MiB` |
| `zha-chicken/yanwai-v17-edge-bge` | MIT | 16,08 MiB (QAT-INT4, 82:83) | Version 4L sin bucle | Huella ligeramente menor, peor rendimiento en todos los benchmarks |
| `zha-chicken/yanwai-v17-lite` | Apache-2.0 | 134,74 MiB (SQ-I8) | Version grande | Mejor HateCheck (0,7751), YOUTH_WATCH (91,9 %) y SCCD |
| `zha-chicken/yanwai-v17-watch-10m` | Apache-2.0 | 10,59 MiB (I4) + 17,71 MiB (I8) | Variante minima | Menor artefacto INT4 (10,59 MiB) con rendimiento cercano |

No se identifican en la informacion disponible modelos externos equivalentes de terceros para comparar con datos de benchmark comparables.

## Limitaciones y advertencias

- Solo soporta chino; no hay evaluacion multilingue publicada.
- No es un generador: la salida es una puntuacion o etiqueta de clasificacion, sin explicacion en lenguaje natural.
- Los benchmarks publicados pertenecen al autor del modelo y no estan replicados por terceros; los resultados de HateCheck-3377 (AUC 0,6785 / BalAcc 60,2 %) son sensiblemente inferiores a los de la variante `lite`, por lo que en tareas de odio o amenaza compleja conviene validar.
- La model card declara una "certificacion de fuga cero" en once benchmarks, pero se trata de una afirmacion interna del autor, no de una auditoria independiente.
- El FPR anti-sesgo en COLD alcanza el 16,92 %, lo que implica falsos positivos relevantes en poblaciones dialectales o lenguajes minorizados.
- Requiere `trust_remote_code=True`, por lo que implica ejecutar codigo personalizado del autor en el pipeline de `transformers`; hay que revisar y fijar la revision del repositorio antes de usarlo en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la documentacion no detalla el dataset ni el procedimiento de entrenamiento, lo que limita la reproducibilidad.
- La licencia MIT es permisiva para uso comercial, pero se recomienda comprobar las licencias de los benchmarks y datasets citados si se van a redistribuir derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zha-chicken/yanwai-v17-edge-bge-uploop
- Release y informe completo en GitHub: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v17
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Variante `yanwai-v17-lite`: https://huggingface.co/zha-chicken/yanwai-v17-lite
- Variante `yanwai-v17-edge-bge`: https://huggingface.co/zha-chicken/yanwai-v17-edge-bge
- Variante `yanwai-v17-watch-10m`: https://huggingface.co/zha-chicken/yanwai-v17-watch-10m
