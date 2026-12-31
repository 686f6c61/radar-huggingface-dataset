# zha-chicken/yanwai-v17-edge-bge

## Resumen

Yanwai v17 Edge BGE (identificador `zha-chicken/yanwai-v17-edge-bge`) es un modelo de clasificacion de texto en chino desarrollado por zha-chicken, derivado de `BAAI/bge-small-zh-v1.5` y orientado a la deteccion de sarcasmo, acoso en linea, hostilidad y pragmatica conversacional en entornos de seguridad para jovenes. El modelo resuelve un problema concreto: clasificar mensajes y ventanas de chat multi-turno con matices pragmaticos (sarcasmo, amenazas implicitas, derogaciones encubiertas) manteniendo un coste computacional muy bajo para ejecucion en el borde.

La arquitectura es un transformer BERT-style de 4 capas y 512 dimensiones de embedding, con 33.123.486 parametros totales de pesos segun los metadatos del Hub. Se distribuye en formato PyTorch safetensors (con codigo personalizado que requiere `trust_remote_code=True`) y en ONNX cuantizado QAT-INT4 de 16,08 MiB para ejecucion en CPU y WASM. Su relevancia actual esta en el nicho de moderacion de contenido en tiempo real sobre dispositivos de bajo consumo (navegador, movil, edge), con licencia MIT y un conjunto de artefactos cuantizados verificados para `onnxruntime-web`.

El modelo se enmarca en la familia `yanwai-v17` (feature version 17) junto a otros miembros (`lite`, `edge-bge-uploop`, `watch-10m`), comparados entre si en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-style (BGE-Small, 4 capas, 512 dimensiones), `feature_version=17` |
| Parametros totales | 33.123.486 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT-INT4 (`SQ-A8W4-b64-sym`, `MatMulNBits=83`, `unique_Q4=82`), cuantizacion simetrica de pesos 8 bits activaciones / 4 bits pesos |
| Idiomas soportados | Chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | PyTorch safetensors; ONNX (`onnx/model.int4_full_sq_b64_sym_a8w4.onnx`, 16,08 MiB); vocabulario `onnx/vocab.txt` (V=10.000 en version podada) |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-small-zh-v1.5` y aplica una reduccion a 4 capas con embeddings de 512 dimensiones, dando 32,81 M de parametros segun la model card (33.123.486 en los metadatos del Hub). Incluye mejoras especificas de la version 17: el tokenizador incorpora comillas chinas tipograficas (`“”‘’`) para evitar tokens `[UNK]` en citas literales, con paridad bit-exacta entre `BertTokenizerFast` y un `PureChineseWordPieceTokenizer` propio (`4/4` coincidencias). Tambien introduce un pooling de atribucion de citas (`SP15-Pure Quote-Attribution Pooling`, buffer `v17_quote_proj` `uint8` alineado al vocabulario) que permite distinguir quien emite una expresion hostil cuando aparece entrecomillada o en discurso referido.

En cuanto al entrenamiento, la model card no detalla el numero de tokens ni la composicion del dataset, pero certifica que no se usaron datos con licencia CC BY-NC ni texto de entrenamiento de DeepSeek, ni reglas regex de hostilidad; el autor declara una certificacion de "zero-leakage" sobre 11 benchmarks de toxicidad, sarcasmo y seguridad juvenil (`STATE-ToxiCN`, `PCR-ToxiCN`, `ToxiRewriteCN`, `HateCheck-Mandarin`, `FGVIrony`, `ToSarcasm`, `COLD test`, `SCCD`, `ToxiCloakCN`, `YOUTH_WATCH_BENCH`, `WATCH_CHAT_BENCH_V16`). No se indica si hubo RLHF o DPO; al tratarse de un modelo de clasificacion/embeddings, el entrenamiento parece supervisado con tareas de clasificacion pragmatica. Destaca tambien el soporte nativo de ventanas de chat multi-turno con hablante etiquetado (`predict_chat_window`), sin resumen intermedio por LLM.

## Capacidades

- Clasificacion de texto en chino para deteccion de sarcasmo, acoso cibernetico y hostilidad.
- Deteccion de agresion encubierta, amenazas implicitas y derogaciones mediante cuantificacion de pragmatica.
- Analisis de discurso referido y atribucion de citas gracias al pooling `SP15-Pure Quote-Attribution Pooling`.
- Clasificacion de ventanas de chat multi-turno con hablantes etiquetados (`predict_chat_window`) sin resumen por LLM.
- Modo de llamada retrocompatible para turno unico, eventos y dialogos (`predict(reply=..., previous=..., domain=...)`).
- Extraccion de features/embeddings (`pipeline_tag: text-classification`, `feature-extraction` en tags).
- Ejecucion en el borde via ONNX Runtime CPU y WASM (`onnxruntime-web 1.20.1`).
- Soporte de codigo personalizado en `transformers` (`trust_remote_code=True`).

## Casos de uso

- Moderacion de chats juveniles en tiempo real: el modelo puede clasificar cada mensaje o ventana de conversacion en equipos de bajo consumo (navegador, movil o microservicio CPU) gracias a su ONNX INT4 de 16,08 MiB y latencias en el rango de milisegundos en CPU, reduciendo la carga del servidor.
- Filtrado previo en plataformas educativas: deteccion de acoso entre estudiantes en foros o aulas virtuales usando la ventana multi-turno, que conserva el contexto de quien habla en cada intervencion y permite ubica la agresion en un hilo de varias respuestas.
- Deteccion de sarcasmo para sistemas de comprension conversacional: la salida puede alimentar clasificadores posteriores o moderadores que necesitan distinguir critica genuina de ironia, evitando falsos positivos en sistemas de atencion automatica.
- Analisis de discurso de odio en comunidades chinas: etiquetado de mensajes con hostilidad explicita frente a amenazas implicitas, con la posibilidad de ejecucion local para no exfiltrar contenido sensible a terceros.
- Seguridad infantil en aplicaciones de mensajeria: el modelo forma parte del bench `YOUTH_WATCH_BENCH` y puede integrarse como capa de alerta en apps de chat gestionadas por centros educativos o tutores.
- Auditoria offline de grandes volumenes de mensajes en CPU: al no requerir GPU y ser ejecutable via `onnxruntime`, es adecuado para batch scoring de registros historicos en investigacion sobre toxicidad o pragmatica en chino.
- Prototipado en navegador con WASM: gracias a la verificacion live en `onnxruntime-web 1.20.1` con `maxDiff <= 0,033`, permite integrar un moderador de contenido sin backend en demos y extensiones.
- Investigacion sobre pragmatica y linguistica computacional en chino: los tags incluyen `pragmatics` y `multi-turn-chat`, y el repositorio incluye artefactos para analisis de citas y atribuciones que pueden reutilizarse para estudiar discurso referido.

## Benchmarks y rendimiento

La model card publica resultados sobre los benchmarks de la familia y compara contra los otros modelos de `yanwai-v17`:

| Metrica | Valor (setup del autor) |
|---|---|
| PCR-ToxiCN AUC / F1 / HR Recall | 0,7175 / 42,4 % / 20,1 % |
| HateCheck-3377 AUC / Balanced Accuracy | 0,6885 / 61,5 % |
| FGVIrony F1 / Rhetorical Q | 29,8 % / 4,2 % |
| ToSarcasm F1 | 60,6 % |
| WATCH_CHAT_V16 Acc / F1 / AUC / Pares | 89,6 % / 88,6 % / 0,9760 / 81 de 96 |
| YOUTH_WATCH Acc / F1 / FPR | 86,2 % / 85,4 % / 2,2 % |
| Suite H (18/1) AUC | 0,9814 |
| COLD anti_bias FPR | 16,47 % |
| ToxiCloak full / unseen | 0,7945 / 0,7905 |
| SCCD Common / Implicit | 0,8498 / 0,7532 |
| R1 cloaked | 44,6 % |

Latencia ONNX INT4: en CPU de 1 thread, 5,53 ms mediana en llamada unica y 14,54 ms en chat de 5 turnos; en `onnxruntime-web 1.20.1` (ST-WASM), 49,2 ms mediana con `maxDiff <= 0,033`. No hay datos de benchmarks generales tipo MMLU, GSM8K o HumanEval, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como VRAM (el modelo esta disenado para CPU). El artefacto ONNX INT4 ocupa 16,08 MiB (14,33 MiB comprimido en gzip); la version PyTorch safetensors del repo ocupa 0,1 GB.
- GPU recomendadas: no son necesarias. Si se despliega en GPU, no hay recomendacion publicada especifica.
- Cabe en GPU consumer y en CPU: si, dado el tamano (33 M de parametros); funciona en CPU de 1 thread con latencias de milisegundos.
- Opciones de despliegue: `transformers` (PyTorch, requiere `trust_remote_code=True`), `onnxruntime` CPU, `onnxruntime-web` (WASM), y el wrapper propio `zhtone.onnx_predictor.YanwaiOnnxPredictor`. No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: 5,53 ms mediana (1T CPU, inferencia unica), 14,54 ms mediana (5 turnos), 49,2 ms mediana en `ort-wasm 1.20.1`. No se publica throughput en tokens por segundo (no aplica: es clasificador).

## Comparativa con modelos similares

| Modelo | Licencia | ONNX certificado | HateCheck-3377 AUC / BalAcc | WATCH_CHAT_V16 Acc / F1 | YOUTH_WATCH Acc / F1 | SCCD Common / Implicit | ToxiCloak full / unseen |
|---|---|---|---|---|---|---|---|
| yanwai-v17-edge-bge (este) | MIT | 16,08 MiB QAT-I4 (82:83) | 0,6885 / 61,5 % | 89,6 % / 88,6 % | 86,2 % / 85,4 % (2,2 % FPR) | 0,8498 / 0,7532 | 0,7945 / 0,7905 |
| yanwai-v17-edge-bge-uploop | MIT | 16,10 MiB QAT-I4 (82:95) | 0,6785 / 60,2 % | 91,7 % / 91,3 % | 88,3 % / 87,9 % | 0,8516 / 0,7583 | 0,7953 / 0,7883 |
| yanwai-v17-lite | Apache-2.0 | 134,74 MiB SQ-I8 | 0,7751 / 68,0 % | 90,6 % / 89,7 % | 91,9 % / 91,8 % | 0,8726 / 0,7746 | 0,8248 / 0,8259 |
| yanwai-v17-watch-10m | Apache-2.0 | 10,59 MiB I4 + 17,71 MiB I8 | 0,7515 / 64,0 % (I4) | 90,9 % / 90,0 % (I8) | 89,1 % / 89,0 % (I8) | 0,8483 / 0,7612 | 0,8007 / 0,7938 |

Comparado con los modelos publicados por el mismo autor, `edge-bge` ofrece el ONNX INT4 mas pequeno (16,08 MiB con 82:83) y un equilibrio entre latencia minima y rendimiento en `WATCH_CHAT_V16`, aunque queda por detras de `lite` y `watch-10m` en la mayoria de metricas de sesgo y toxicidad. No hay comparativa publicada contra modelos externos de moderacion en chino en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo soporta chino (`language: zh`); su uso en otros idiomas no esta validado.
- Es un modelo de clasificacion/embedding, no un generador: no produce texto ni razonamiento explicito.
- La certificacion "zero-leakage" se refiere a la ausencia de datos CC BY-NC y texto de DeepSeek en el entrenamiento, no a una garantia de ausencia de sesgos; el propio autor reporta FPR de 16,47 % en `COLD anti_bias`.
- Rendimiento limitado en deteccion de sarcasmo y toxicidad encubierta: `PCR-ToxiCN` AUC 0,7175 y `FGVIrony` F1 29,8 % indican margen de error considerable; no debe usarse como unico criterio de moderacion automatica sin revision humana.
- El uso en produccion requiere `trust_remote_code=True` para cargar el modelo con `transformers`, lo que implica ejecutar codigo del autorepositorio: conviene auditar el codigo personalizado.
- La licencia MIT cubre el modelo; sin embargo, no se detallan las licencias de los conjuntos de evaluacion utilisados, que podrian condicionar la redistribucion de datos derivados.
- La version podada del vocabulario (`V=10.000`) puede degradar el tratamiento de terminos fuera del dominio chino comun; el modelo original usa 21.150 tokens.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validacion externa independiente.
- La latencia de 49,2 ms en `ort-wasm` depende de la plataforma; en dispositivos moviles de gama baja puede ser mayor.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v17-edge-bge
- GitHub release y reporte completo: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v17
- Modelo relacionado `yanwai-v17-lite`: https://huggingface.co/zha-chicken/yanwai-v17-lite
- Modelo relacionado `yanwai-v17-edge-bge-uploop`: https://huggingface.co/zha-chicken/yanwai-v17-edge-bge-uploop
- Modelo relacionado `yanwai-v17-watch-10m`: https://huggingface.co/zha-chicken/yanwai-v17-watch-10m
- Modelo base `BAAI/bge-small-zh-v1.5`: https://huggingface.co/BAAI/bge-small-zh-v1.5
