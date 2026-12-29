# Voltline/vimeml-zh-v3

## Resumen

VimeML Chinese v3 es un modelo causal decoder-only de tamano reducido (17,78 millones de parametros) desarrollado por Voltline para alimentar metodos de entrada de pinyin en chino simplificado en dispositivos moviles. Resuelve un problema especifico y acotado: convertir secuencias de pinyin (completas, abreviadas o solo iniciales) en frases chinas condicionadas por el contexto izquierdo, reordenar candidatos del metodo de entrada y predecir frases tras el cursor.

La version incluida en este repositorio es la variante de 20M (`w6_m9_d384_s2`) destinada a iOS mediante Core ML, con una arquitectura propia denominada `tiny_gpt_zh_v3` que no es `AutoModel` de Transformers. El modelo se entrega junto con el codigo fuente congelado, scripts de verificacion de integridad y un manifiesto de ficheros con hashes SHA256.

Su relevancia actual estriba en el enfoque de despliegue: un modelo de 17,8 millones de parametros, con ventana de contexto de 128 tokens y cuantizacion INT8 por bloques en Core ML, pensado para inferencia local en iOS 18 con decodificacion incremental y una politica de confirmacion de candidatos estudiada con tests estadisticos formales (sign-flip agrupado y McNemar exacto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `tiny_gpt_zh_v3`: 9 capas, `d_model = d_emb = 384`, MQA fusionada pura 6:1 (`Q = 6`, `KV = 1`, `head_dim = 64`), SwiGLU 960, RoPE (`theta = 10000`), QK-norm por cabeza, Pre-RMSNorm (`1e-5`), sin bias, 0 `ShortConv`, sin `qkv_conv`, embeddings atados |
| Parametros totales | 17.776.896 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128 tokens (64 caracteres de contexto izquierdo en inferencia) |
| Tipos de cuantizacion | FP32 en `weights.pt`; INT8 por bloques de 32 en los paquetes Core ML (`ios18-int8-block32` y `ios18-int8-block32-kvbatch-v5`) |
| Idiomas soportados | chino (zh) |
| Licencia | GPL-3.0-or-later, con excepcion para App Store (`LICENSE-EXCEPTION`) |
| Formato de pesos | PyTorch (`weights.pt`, FP32, LM head atado almacenado una sola vez, MTP eliminado) y Core ML (`.mlpackage`) |

Datos adicionales: tokenizador SentencePiece unigram de 12.288 piezas (SHA256 `68bd37c4…7e5a`), con tokens especiales `pad 0, unk 1, bos 2, eos 3, CTX 4, READ 5, OUT 6, CONT 37`. Checkpoint `w6_m9_d384_s2-inc` en el paso 4.000. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

`tiny_gpt_zh_v3` es un transformer decoder-only con MQA multi-query fusionada en proporcion 6:1, lo que reduce la cache KV a 1/6 de la del modelo `vimeml-zh-v2-20m`. Incluye RoPE con theta 10000, normalizacion QK por cabeza y Pre-RMSNorm, sin sesgos y con embeddings atados. La arquitectura es custom: el autor advierte explicitamente de que no es un `AutoModel` de Transformers y de que no existe `trust_remote_code`; el codigo vive en `source/`.

El entrenamiento se organizo en cinco etapas: (1) LM base (`zh13-12k-fresh-s2-c128`, 844.730 actualizaciones); (2) destilacion de conocimiento desde un profesor de 200M (90.000 actualizaciones); (3) post-entrenamiento coloquial (`colloq-c40`, 30.000 actualizaciones, mismo profesor); (4) reutilizacion de palabras nuevas (`rs-p05`, 10.000 actualizaciones, con reutilizacion de contexto `PER/LOC/ORG`); y (5) estabilizacion de la decodificacion incremental (`inc-kl`, 4.000 actualizaciones, con `CONT_ID = 37` y regularizacion KL). El numero total de tokens de entrenamiento, la composicion del dataset y el uso o no de RLHF o DPO no se detallan en la informacion proporcionada.

El modelo soporta una politica de decodificacion incremental (`v3_s7_b12_g4`: `cont_id = 37`, `max_active_syls = 7`, `min_lookahead_syls = 3`, `commit_margin = 0.8`, `hysteresis_eta = 0.6`, `cont_bias = -0.6`) que permite emitir caracteres comprometidos antes de completar la secuencia de pinyin.

## Capacidades

- Generacion de frase china a partir de pinyin completo, abreviado mixto o solo iniciales, condicionada por el contexto izquierdo.
- Reordenacion (reranking) de candidatos de metodo de entrada, integrada con librime y rime-ice en el cliente Vime.
- Prediccion de frases despues del cursor (phrase prediction).
- Decodificacion incremental con tokens de continuacion y control de margen de compromiso.
- Inferencia por lotes con cache KV en los paquetes Core ML (`logits`, `scored`, `score`, `prefix`).
- Uso de diccionario de lecturas pinyin compartido en formato Rime (`readings/vime_pinyin.dict.yaml`).
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso; no es un modelo generalista de chat.

## Casos de uso

- Integracion en teclado pinyin para iOS: el modelo se descarga como `.mlpackage` en la app Vime y se ejecuta en CPU con pesos INT8 por bloques, generando frases completas desde pinyin con 64 caracteres de contexto izquierdo.
- Reordenacion de candidatos en un IME existente: sobre librime con rime-ice, el modelo puntua los candidatos devueltos por el motor y reordena la lista antes de mostrarla al usuario.
- Prediccion de texto tras el cursor: en aplicaciones de mensajeria, el modelo propone la continuacion de la frase a partir del ultimo tramo escrito, con la limitacion de 128 tokens de ventana.
- Autocompletado de pinyin abreviado o por iniciales: con la politica incremental `v3_s7_b12_g4` se comprometen caracteres con `max_active_syls = 7` y `min_lookahead_syls = 3`, reduciendo la latencia percibida al escribir rapido.
- Evaluacion controlada de sistemas de entrada: el repositorio incluye `summary.json` con metricas agregadas de confirmacion, alineacion y dispositivo, util para replicar las pruebas estadisticas de liberacion (sign-flip agrupado de 20.000 permutaciones y McNemar exacto).
- Reutilizacion de contexto de entidades nombradas: la etapa `rs-p05` introduce contexto `PER/LOC/ORG` para mejorar la seleccion de palabras nuevas; sirve para sistemas que necesitan reconocer nombres propios introducidos por pinyin.
- Prototipado de teclados en entornos offline o con requisitos de privacidad: la inferencia local en dispositivo evita el envio de pulsaciones a servidores, y el FP32 `weights.pt` permite experimentar en escritorio con `infer.py` en modo completo o `--incremental`.

## Benchmarks y rendimiento

Los datos disponibles corresponden a metricas internas de tareas de metodo de entrada (porcentaje de Top-1 y de Flip con al menos un caracter corregido), no a benchmarks generales tipo MMLU, HumanEval o GSM8K. La tabla recoge la confirmacion ciega de la tercera apertura de `r2`:

| Condicion | Baseline | `v3-s2` | Diferencia | `p` | Gate |
|---|---:|---:|---|---:|---|
| H1a `colloq-r2` online `v3_cons_s7` Flip >=1c vs `rs-p05` | 19.113 (26,98 %) | 17.843 (25,19 %) | -1.270 (-1,79 pt) | 5e-05 | Pass |
| H1b `colloq-r2` online `v3_s7_b12_g4` Flip >=1c vs `rs-p05` | 19.113 (26,98 %) | 18.642 (26,31 %) | -471 (-0,66 pt) | 0,00835 | Pass |
| Guard 1a `v3_cons_s7` online Top-1 vs `inc-kl-r2` | 39,94 % | 39,53 % | -0,40 pt | 0,52 | Pass |
| Guard 1b `v3_cons_s7` online Flip >=1c vs `inc-kl-r2` | 25,32 % | 25,19 % | -0,13 pt | 0,55 | Pass |
| Guard 2a `v3_s7_b12_g4` online Top-1 vs `rs-p05` | 39,19 % | 38,41 % | -0,79 pt | 0,216 | Pass |
| Guard 2b `v3_s7_b12_g4` online Top-1 vs `inc-kl-r2` (>= -1,5 pt) | 39,94 % | 38,41 % | -1,53 pt | 0,0125 | Fail |
| Guard 3 `colloq-r2` full Top-1 vs `inc-kl-r2` | 42,42 % | 41,51 % | -0,91 pt | 0,131 | Pass |
| Guard 4 `public-r2` full Top-1 vs `inc-kl-r2` | 54,30 % | 53,05 % | -1,25 pt | 0,104 | Pass |
| Guard 5a `newword B` full Top-1 vs `inc-kl-r2` | 30,73 % | 30,09 % | -0,64 pt | 0,717 | Pass |
| Guard 5b `newword B` full Top-1 vs `colloq-c40` | 24,73 % | 30,09 % | +5,35 pt | 0,00195 | Pass |
| Guard 6 `newword o` full Top-1 vs `inc-kl-r2` | 26,12 % | 25,16 % | -0,96 pt | 0,45 | Pass |
| Guard 7a `Standard blind` full vs `zh-v1` (1.445 elementos) | 1.355 (93,77 %) | 1.365 (94,46 %) | +23/-13 | 0,132 | Pass |

La propia model card registra que 12 de 13 comprobaciones pasaron y que la liberacion se hizo con una desviacion registrada en `g2_online_g4_top1_margin_vs_inc` (-1,5287 pt frente a un margen de no inferioridad de -1,50 pt).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 17,78 millones de parametros y pesos FP32, el peso ronda los 71 MB; en INT8 por bloques de 32, aproximadamente 18 MB mas escalas.
- GPU recomendadas: no se especifican. Los paquetes Core ML se compilaron en Mac para iOS 18 con `CPU_ONLY` en FP32 y pesos INT8, no con aceleracion por GPU.
- Compatibilidad con GPU de consumo: el modelo cabe sin dificultad en cualquier GPU de consumo por tamano, aunque no hay datos de rendimiento publicados en CUDA.
- Opciones de despliegue: `infer.py` (PyTorch, generacion completa o `--incremental`), Core ML en iOS 18, y ejecucion en CPU. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; `summary.json` incluye metricas de dispositivo pero la informacion proporcionada no detalla sus valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vimeml-zh-v3-20m` (este) | 17.776.896 | 128 tokens | Pinyin a frase, reranking, prediccion | GPL-3.0-or-later con excepcion App Store | Hugging Face, PyTorch y Core ML |
| `vimeml-zh-v2-20m` | no disponible | no disponible | Metodo de entrada chino | no disponible en la informacion | Descrito en la ficha del autor (`vimeml-zh-v2`) |
| `vimeml-zh-v2-200M` | 200M | no disponible | Metodo de entrada chino en escritorio | no disponible en la informacion | Descrito en la ficha del autor |
| `vimeml-zh-v2-800M` | 800M | no disponible | Metodo de entrada chino en escritorio | no disponible en la informacion | Entrenado como profesor de destilacion para v3 |

No se dispone de datos de otros sistemas de pinyin basados en modelos neuronales en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito estrictamente chino simplificado: no hay capacidades multilingues ni de razonamiento general.
- Ventana de contexto muy corta (128 tokens, 64 caracteres de contexto izquierdo en inferencia), lo que limita la coherencia en textos largos.
- No es compatible con la API de Transformers (`AutoModel`) ni con `trust_remote_code`: requiere usar el codigo de `source/` y respetar la version congelada en `RELEASE.json`.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft en trabajos derivados; existe una excepcion especifica para distribucion en App Store (`LICENSE-EXCEPTION`) que debe revisarse antes de un uso comercial.
- No se han publicado datos de sesgo, tasa de alucinacion ni restricciones de idioma adicionales.
- La comprobacion de liberacion registra una desviacion: el gate Guard 2b fallo con -1,53 pt frente a un margen de no inferioridad de -1,50 pt para la politica incremental `v3_s7_b12_g4`.
- El rendimiento de los paquetes Core ML esta vinculado a iOS 18, `CPU_ONLY` y pesos INT8 por bloques; no hay garantias para otras versiones del sistema.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Voltline/vimeml-zh-v3
- Version anterior (modelos de 200M y 800M de escritorio): https://huggingface.co/Voltline/vimeml-zh-v2
- Codigo fuente y scripts (`source/`, `infer.py`, `verify_release.py`, `RELEASE.json`, `SHA256SUMS.txt`): incluidos en el repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
