# zha-chicken/yanwai-v18-watch-10m

## Resumen

Yanwai v18 Watch 10M (`zha-chicken/yanwai-v18-watch-10m`) es un modelo de clasificacion de texto en chino desarrollado por zha-chicken, derivado de `hfl/chinese-lert-small` (12 capas, 19,77 M de parametros) y disenado para deteccion de sarcasmo, ciberacoso, hostilidad y analisis pragmatico en conversaciones. El problema que aborda es la moderacion de contenido en contextos juveniles y de chat multi-turno, distinguiendo agresion real de contracitas, citas y referencias negadas, un caso que los clasificadores binarios habituales resuelven mal.

Su relevancia practica esta en el despliegue en dispositivo: el repo incluye dos exportaciones ONNX certificadas, una Pure-INT8 SmoothQuant de 17,74 MiB y una QAT-INT4 de 10,61 MiB, ambas validadas con `ort-wasm 1.20.1` para ejecutarse en navegador o en relojes inteligentes. Con 20.076.175 parametros totales y una ventana de chat multi-turno nativa (sin resumen por LLM), el modelo esta pensado como filtro de seguridad de baja latencia (2,34-2,46 ms por turno en CPU de un hilo), no como modelo generativo.

La licencia es Apache-2.0 y el autor declara una certificacion de "cero fuga" (fail-closed) sobre 11 benchmarks y 31.067 filas de auditoria, con solo datos de entrenamiento compatibles con uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder LERT-Small (12 capas), base `hfl/chinese-lert-small` |
| Parametros totales | 20.076.175 (metadatos del Hub); 19,77 M en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el codigo de ejemplo usa ventanas de chat de varios turnos, pero no se publica el limite en tokens) |
| Tipos de cuantizacion | PyTorch safetensors FP32; ONNX Pure SmoothQuant INT8 (opset 17); ONNX QAT-INT4 simetrico A8W4 (bloque 64) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.int8_sq.onnx`, `onnx/model.int4_full_sq_b64_sym_a8w4.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia LERT (lightweight pre-trained encoder for Chinese) partiendo de `hfl/chinese-lert-small`, con 12 capas y aproximadamente 19,77 M de parametros. La salida se utiliza para tareas de clasificacion y extraccion de caracteristicas (`feature-extraction` / `text-classification`), con `custom_code` que implementa una cabeza y una API especificas (`predict`, `predict_chat_window`) para tramas de chat multi-turno con hablante identificado.

La model card no detalla el corpus de preentrenamiento ni el proceso de ajuste fino (no indica numero de tokens, composicion del dataset, ni uso de RLHF/DPO). Si documenta controles de calidad del conjunto de entrenamiento: cero filas de datos CC BY-NC, cero filas etiquetadas `YYTiffany label=0`, cero texto de DeepSeek y cero reglas regex de hostilidad en el nucleo neuronal ONNX. El proceso de cuantizacion si esta descrito: SmoothQuant INT8 en opset 17 sin operadores personalizados, y una variante QAT-INT4 con vocabulario de 10.000 entradas que incluye comillas tipograficas chinas.

## Capacidades

- Clasificacion de sarcasmo, ironia seca y preguntas retoricas en chino.
- Deteccion de ciberacoso y hostilidad en conversaciones juveniles.
- Analisis pragmatico: distincion entre cita, contracita (`counter_quote`), negacion y agresion directa.
- Manejo nativo de ventanas de chat multi-turno con hablantes etiquetados, sin resumen intermedio por LLM.
- Deteccion de variantes ortograficas y homofonas/pinyin ofensivas (`spell_homoph`, `spell_pinyin`).
- Ejecucion en runtime ONNX en CPU y en WebAssembly (`ort-wasm 1.20.1`).
- No soporta generacion de texto, tool calling, vision ni modo de razonamiento; es un clasificador.

## Casos de uso

- Moderacion de chat escolar: el modelo evalua ventanas de conversacion entre adolescentes con hablantes identificados y detecta escalada de acoso en tiempo real, con una tasa de falsos positivos declarada del 0,5% (INT8) y 0,0% (INT4) en `WATCH_CHAT_V16`.
- Filtro on-device en relojes inteligentes y dispositivos infantiles: las exportaciones de 17,74 MiB y 10,61 MiB caben en memoria muy limitada y se ejecutan en WebAssembly a 11,03 ms (INT8) y 16,25 ms (INT4) de mediana, sin depender de la nube.
- Moderacion previa al envio (pre-send) en aplicaciones de mensajeria: con 2,34 ms por turno en CPU de un hilo, puede bloquear o advertir antes de que el mensaje salga, evitando el coste de un LLM generativo.
- Distincion de cita y contracita en revision de contenido: `counter_quote_nh` alcanza 72,0% en HateCheck-3377 (INT4), lo que permite no penalizar a usuarios que reproducen un insulto para denunciarlo.
- Analisis de seguridad de plataformas juveniles: puntuacion de riesgo por conversacion para paneles de Trust & Safety, con AUC de 0,9566 en `YOUTH_WATCH` (INT8) y 24/24 en `CtxFlip`.
- Deteccion de spam evasivo con homofonos y pinyin: util en filtros de comentarios en chino donde los usuarios sustituyen caracteres ofensivos por homofonos (`spell_pinyin` F1 67,1% en INT8).
- Investigacion en pragmatica computacional: el conjunto de benchmarks publicado (PCR-499, FGVIrony-1563, SCCD) permite replicar evaluaciones de ironia y contexto, y el repo incluye auditoria de fuga de datos.

## Benchmarks y rendimiento

Datos tomados de la model card (no se indica el modelo comparado en todas las filas salvo cuando se menciona `v17-lite`).

| Benchmark | Metrica | INT8 | INT4 |
|---|---|---|---|
| HateCheck-3377 | counter_quote_nh | 71,3% | 72,0% |
| HateCheck-3377 | counter_ref_nh | no disponible | 73,2% |
| HateCheck-3377 | BalAcc | 65,2% | no disponible |
| HateCheck-3377 | threat_norm | 51,4% | 47,9% |
| HateCheck-3377 | threat_dir | 23,6% | 20,7% |
| HateCheck-3377 | negate_pos | no disponible | 37,9% |
| HateCheck-3377 | derog_impl | no disponible | 19,3% |
| PCR-499 | AUC | no disponible | 0,7489 |
| PCR-499 | F1 | 44,0% | no disponible |
| FGVIrony-1563 | AUC | no disponible | 0,6918 |
| ToxiRewrite-891 | PolFPR / PolRk | no disponible | 0,11% / 96,7% |
| ToSarcasm | F1 | 62,5% | 60,0% |
| SCCD Imp | AUC | 0,7633 | no disponible |
| Suite H | AUC | no disponible | 1,0000 (22/22) |
| YOUTH_WATCH | AUC | 0,9566 | 0,9448 |
| WATCH_CHAT_V16 | Accuracy / FPR | 88,5% / 0,5% | no disponible / 0,0% |
| Replay119 | aciertos | 64/119 | no disponible |
| COLD ab | FPR | 15,42% | no disponible |
| spell_homoph | F1 | 50,0% | 47,9% |
| spell_pinyin | F1 | 67,1% | no disponible |
| RhetQ | tasa | no disponible | 5,6% |

La model card afirma que la variante INT4 supera a `v17-lite` (134,7 MiB) en PCR-499 (0,7489 frente a 0,7214) y en `threat_norm` INT8, pero esos resultados proceden del autor y no de evaluacion independiente.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula en ONNX CPU; el modelo completo en FP32 ocupa alrededor de 80 MB (20,08 M de parametros a 4 bytes), y las exportaciones certificadas 17,74 MiB y 10,61 MiB.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna sirve; para lotes grandes se puede usar una GPU de gama baja sin problemas de memoria.
- Cabe en GPU de consumo y en dispositivos integrados: si, incluido WebAssembly en navegador y relojes inteligentes segun la model card.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (PyTorch), `onnxruntime` (CPU), `ort-wasm 1.20.1` (navegador), y el wrapper `zhtone.onnx_predictor.YanwaiOnnxPredictor`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de clasificacion.
- Latencia: 2,34 ms por turno (INT8) y 2,46 ms (INT4) en CPU de un hilo; 11,03 ms (INT8) y 16,25 ms (INT4) de mediana en WebAssembly.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zha-chicken/yanwai-v18-watch-10m` (este) | 20,08 M | no disponible | PCR AUC 0,7489; HateCheck counter_quote 72,0% | Apache-2.0 | HF + GitHub (release v18) |
| `zha-chicken/yanwai-v17-lite` | 134,7 M (segun model card) | no disponible | PCR AUC 0,7214; inferior en threat_norm | no disponible | HF (referenciado en la model card) |
| `hfl/chinese-lert-small` (base) | aproximadamente 19,7 M | no disponible | No es un clasificador de toxicidad ajustado | Apache-2.0 | HF |
| Clasificadores chinos de toxicidad genericos | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor presenta al modelo como referente en la franja `<= 18 MiB` en SCCD Imp AUC (0,7633), sin comparacion con modelos externos de la misma tarea. No hay datos independientes de terceros.

## Limitaciones y advertencias

- Solo chino: el modelo no tiene cobertura multilingue declarada, por lo que los mensajes en otros idiomas o en chino mezclado con otra lengua quedan fuera de su dominio.
- Riesgo de alucinacion de puntuaciones y falsos positivos: es un clasificador, pero en datos fuera de dominio el FPR sube (COLD ab: 15,42%), de modo que no se debe usar como unico filtro sin revision humana.
- Sesgos: no se publica analisis de sesgo por genero, region o dialecto; los datos de entrenamiento estan restringidos a fuentes comerciales compatibles, lo que puede reducir la cobertura de jerga o dialectos.
- Desplazamiento de logits en INT4: la model card informa de un sesgo medio de -0,355 en el logit `impl` del chat multi-turno al usar la exportacion QAT-INT4; para produccion en chat se recomienda la INT8 de 17,74 MiB.
- Codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_*.py` antes de integrarlo.
- Longitud de contexto no documentada: no hay limite oficial en tokens, por lo que la ventana de chat debe validarse empiricamente.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la certificacion de datos "commercial-clean" es una afirmacion del autor, no una auditoria independiente.
- Versionado: el repo se creo y actualizo el 2027-01-01 y tiene 0 descargas, por lo que aun no existe evidencia externa de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v18-watch-10m
- GitHub release v18: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v18
- Modelo base: https://huggingface.co/hfl/chinese-lert-small
