# Voltline/vimeml-ja-v7

## Resumen
VimeML Japanese v7 (`vimeml-ja-v7`, checkpoint `vimeml-ja-v7-20m`) es un modelo de lenguaje causal de 16,3 millones de parametros desarrollado por Voltline, disenado especificamente para la conversion de kana a kanji y el reranking contextual de candidatos en teclados de entrada japoneses (IME, como AzooKey). No es un modelo de proposito general: su tarea es puntuar y ordenar hipotesis de conversion a partir de lecturas en kana y contexto previo, con una ventana de contexto de solo 128 tokens.

La version v7 migra la generacion japonesa en movil y el reranking de candidatos AzooKey al mismo contrato de ejecucion `kvbatch-v5` (`VML2`) usado por `vimeml-zh-v3-20m`, lo que permite reutilizar el mismo runtime y las mismas herramientas de verificacion. Incluye paquetes Core ML INT8 con bloque de 32 para iOS 18 y una implementacion PyTorch congelada en `source/` (arquitectura custom `tiny_gpt_zh_v3`, sin `trust_remote_code`).

Su relevancia actual es doble: por un lado, muestra como un modelo de ~16 M de parametros puede mejorar la latencia de reranking en dispositivos moviles (p50 de 28,97 ms en iPhone 13 Pro, un 14 % menos que v6); por otro, documenta un protocolo de evaluacion estadistica (sign-flip por clusters, p = 0,0231 en la hipotesis principal) poco habitual en model cards de modelos tan pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `tiny_gpt_zh_v3`, transformer causal con MQA fusionada 6:1 (Q = 6, KV = 1, head_dim = 64), 8 capas, d_model = d_emb = 384, SwiGLU 960, RoPE (theta = 10000), QK-norm por cabeza, Pre-RMSNorm (1e-5), sin bias, 0 capas ShortConv, sin qkv_conv, embeddings atados |
| Parametros totales | 16.326.016 (~16,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | FP32 (PyTorch) e INT8 con bloque de 32 (Core ML) |
| Idiomas soportados | japones (`ja`) |
| Licencia | GPL-3.0-or-later con excepcion de distribucion para App Store (`LICENSE-EXCEPTION`) |
| Formato de pesos | `weights.pt` (PyTorch FP32, `lm_head` atado almacenado una vez), `.mlpackage` Core ML (multifuncion con KV cache y version sin estado), `tokenizer.model` (SentencePiece unigram, 12.288 piezas, SHA256 `61d71460…aa53`), `config.json`, `manifest.json` |

## Arquitectura y entrenamiento
El modelo usa una arquitectura propia llamada `tiny_gpt_zh_v3`, un transformer causal decoder-only de 8 capas y dimension 384 con atencion multi-query fusionada en proporcion 6:1 (6 cabezas de query por cada cabeza KV, `head_dim = 64`), MLP SwiGLU de dimension intermedia 960, RoPE con theta = 10000, normalizacion QK por cabeza, Pre-RMSNorm con epsilon 1e-5 y embeddings atados entre entrada y `lm_head`. No incluye capas ShortConv ni convolucion qkv. El tokenizador es SentencePiece unigram con 12.288 piezas, identico al de `vimeml-ja-v6`.

El checkpoint publicado es `jv7_m8_d384_s1-c40`, en el paso 30.000 (SHA256 `d1f5b8c651c5b3395921b772e31c38e9015acf0437f10b1ed19c7805644bebd5`). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion no esta disponible. La innovacion tecnica documentada es el contrato de ejecucion `kvbatch-v5` / `VML2`, con decodificacion por haz (`beam = 16`), `topk = 10`, `lambda = 1.6` y generacion restringida por un indice de lecturas kana compartido (`readings/kana-index.json`, basado en UniDic-lite y SudachiDict, D4/D5).

## Capacidades
- Generacion de texto japones restringida por lecturas en kana (conversion kana-kanji con haz de 16 y topk 10).
- Reranking contextual de candidatos de conversion para IME: puntuacion y reordenacion de hipotesis usando la lectura kana, el contexto previo y el candidato.
- Capacidad discriminativa explicitamente modelada en el contrato `kvbatch-v5`: las salidas `logits`, `scored`, `score` y `prefix` del paquete Core ML estan pensadas para puntuar prefijos y candidatos.
- Soporte de decodificacion restringida por indice de lecturas kana (constrained decoding).
- Procesamiento por lotes con cache KV (`kv_layers = 8`, `kv_heads = 1`) para puntuacion de multiples candidatos con un solo prefijo compartido.
- Ejecucion en dispositivo movil via Core ML (iOS 18, compute CPU_ONLY FP32 con pesos INT8).
- Razonamiento general, tool calling, function calling, agentes, matemeticas, vision o audio: no disponible; el modelo esta especializado en IME y no documenta esas capacidades.
- Capacidades multilingues: solo japones.

## Casos de uso
- Teclados de entrada en iOS (IME japones): el modelo recibe la lectura en kana, el contexto previo y una lista de candidatos, y reordena las hipotesis de conversion con una latencia p50 de 28,97 ms en iPhone 13 Pro; esta disenado para integrarse en el flujo de AzooKey.
- Conversion kana-kanji en tiempo real en dispositivos moviles: la ventana de 128 tokens y el tamano de ~16 M permiten ejecutar la conversion en CPU con un pico de memoria de 51,5 MiB, adecuado para teclados en segundo plano.
- Reranking por lotes de candidatos: la salida `score` del paquete Core ML puntua varios candidatos compartiendo el prefijo y la cache KV, lo que evita recalcular el contexto por candidato en listas de prediccion largas.
- Pruebas de regresion de calidad de IME: el repositorio incluye `verify_release.py --hashes` y `20m/evaluation/summary.json` con metricas agregadas de alineacion y dispositivo, lo que permite auditar releases antes de distribuirlas a usuarios.
- Referencia de alineacion numerica entre PyTorch y Core ML: con `stateless_max_abs = 3,24e-5` y `kv_int8_max_abs = 3,24e-5`, el modelo sirve para validar pipelines de exportacion INT8 con bloque de 32.
- Investigacion en modelos pequenos de IME: el protocolo de evaluacion (sign-flip por clusters, 59 clusters en `kana`, emparejamiento por items en `colloq`, alfa = 0,05) sirve como base metodologica replicable para comparar variantes de conversion.
- Uso como modelo de comparacion en estudios de cuantizacion: la documentacion de FP32 frente a INT8 bloque 32 con errores maximos absolutos facilita medir el impacto de la cuantizacion en tareas de reranking.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica una evaluacion especifica de conversion kana-kanji y conversacion coloquial (`ime-kana-ja-v1` y `ime-kana-ja-colloq-v1`, 600 items cada una).

| Condicion | Baseline | `jv7-20m` | Neto (+/−) | p | Criterio |
|---|---|---:|---|---:|---|
| H1: `kana` Top-1 permisivo frente a rerank V4.2 | 510/600 (85,00 %) | 526/600 (87,67 %) | +16 (+31/−15) | 0,0231 | Aprobado |
| Guard 1: `kana` Top-1 permisivo frente a `v6-20m` (`c40`) | 528/600 (88,00 %) | 526/600 (87,67 %) | −2 (+8/−10) | 0,7949 | Aprobado |
| Guard 2: `colloq` Top-1 permisivo frente a `v6-20m` (`c40`) | 537/600 (89,50 %) | 538/600 (89,67 %) | +1 (+10/−9) | 1 | Aprobado |
| H2 (solo como afirmacion): `kana` Top-1 permisivo frente a `v6-20m` | 528/600 (88,00 %) | 526/600 (87,67 %) | −2 (+8/−10) | 0,7949 | No cumplido |

Top-1 exacto (descriptivo): `kana` 439/600 (73,17 %) para `jv7`, frente a 430/600 de `c40` y 402/600 de V4.2; `colloq` 437/600 (72,83 %) para `jv7`, frente a 444/600 de `c40` y 381/600 de V4.2. El autor indica explicitamente que no se formula ninguna afirmacion de superioridad en precision sobre `vimeml-ja-v6-20m`.

Metricas de dispositivo y alineacion (Mac Core ML `kvbatch-v5` e iPhone 13 Pro):

| Metrica | Valor |
|---|---|
| Alineacion Mac `stateless_max_abs` | 3,24e-5 |
| Alineacion Mac `traced_kv_max_abs` | 3,53e-5 |
| Alineacion Mac `kv_int8_max_abs` | 3,24e-5 |
| Fixture | 8/8 |
| Busqueda (125 casos) | `shown` 124/125, `rescored` 122/125 |
| Tamano `.mlmodelc` | 18,74 MiB (19.647.544 bytes) |
| Rerank p50 / p90 / p95 (iPhone 13 Pro) | 28,97 / 50,05 / 60,77 ms (−14,0 % frente a `v6` 33,70 ms) |
| Rerank ≤ 60 ms | 94,1 % (`v6` 90,8 %) |
| `generateAndMerge` p50 / p90 / p95 | 129,49 / 233,50 / 282,68 ms (−18,3 % frente a `v6` 158,56 ms) |
| `phys_footprint` tras `scored` | 51,5 MiB (`v6` 69,5 MiB) |
| ΔPeak | 35,5 MiB (−13,2 MiB / −27,1 % frente a `v6` 48,7 MiB) |
| Entrada sostenida 3×65 s: rerank p50 | 21,75 → 23,05 ms (100 % ≤ 60 ms) |
| Entrada sostenida: pausa p50 | 99,39 → 104,91 ms |

## Requisitos de hardware
- VRAM para inferencia: no disponible como cifra explicita. Por tamano (16,3 M de parametros), el peso FP32 ronda 65 MB y la version INT8 con bloque 32 ocupa un `.mlmodelc` de 18,74 MiB.
- Memoria en dispositivo: `phys_footprint` medido de 51,5 MiB tras `scored` y ΔPeak de 35,5 MiB en iPhone 13 Pro con el runtime Core ML INT8 `kvbatch-v5`.
- GPU recomendadas: no se documentan GPU de escritorio; el despliegue de referencia es Core ML sobre CPU en iOS 18 y Mac (compute CPU_ONLY FP32 con pesos INT8). Cabe en cualquier GPU consumer por tamano, pero no hay datos de rendimiento publicados en GPU.
- Cabe en GPU consumer: si por tamano (16,3 M de parametros), aunque sin mediciones publicadas.
- Opciones de despliegue: Core ML (`.mlpackage` multifuncion y `.mlmodelc`), PyTorch via el codigo congelado en `source/` (`infer.py`), y el contrato `kvbatch-v5` / `VML2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura custom sin `trust_remote_code`, no es compatible con `AutoModel` de Transformers.
- Latencia y throughput estimados: p50 de 28,97 ms en reranking y 129,49 ms en `generateAndMerge` en iPhone 13 Pro; p50 de reranking de 23,05 ms bajo carga sostenida de 3×65 s en entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|---|
| `Voltline/vimeml-ja-v7` (20m) | 16.326.016 | 128 | `tiny_gpt_zh_v3`, MQA 6:1 | GPL-3.0-or-later + excepcion App Store | Hugging Face, Core ML IOS 18 | `kana` Top-1 permisivo 526/600 (87,67 %), `colloq` 538/600 (89,67 %) |
| `Voltline/vimeml-ja-v6` (20m, `c40`) | no disponible en la informacion | no disponible | `tiny_gpt_zh_v3` | GPL-3.0-or-later (segun v7) | Hugging Face | `kana` 528/600 (88,00 %), `colloq` 537/600 (89,50 %) |
| `Voltline/vimeml-ja-v6` (200m) | no disponible | no disponible | `tiny_gpt_zh_v3` | no disponible | Hugging Face, carpeta `200m/` | no disponible |
| `Voltline/vimeml-zh-v3-20m` | no disponible | no disponible | `tiny_gpt_zh_v3` | no disponible | Hugging Face | no disponible (comparte contrato de ejecucion `kvbatch-v5` / `VML2`) |

## Limitaciones y advertencias
- Especializacion extrema: es un modelo de generacion restringida para IME japones y reranking de candidatos; no es un modelo de conversacion general. La ventana de 128 tokens limita el contexto a una frase previa, insuficiente para tareas de contexto largo.
- Sin superioridad demostrada sobre `vimeml-ja-v6-20m`: la hipotesis H2 no se cumple (p = 0,7949) y el Top-1 exacto de `colloq` es inferior al de `c40` (437/600 frente a 444/600). El autor no reclama superioridad de precision.
- Solo japones (`ja`), con entrenamiento y evaluacion limitados a kana-kanji y conversacion coloquial; cualquier otro idioma o dominio queda fuera del alcance.
- Riesgo de alucinacion en generacion libre: aunque la decodificacion es restringida por el indice de lecturas kana, una lectura ambigua puede derivar en conversiones semanticamente incorrectas; la evaluacion Top-1 exacto ronda el 73 %.
- Dependencia del indice de lecturas compartido (`readings/kana-index.json`, UniDic-lite + SudachiDict): la calidad y cobertura de las lecturas condiciona directamente los resultados.
- Licencia GPL-3.0-or-later: impone obligaciones de copyleft para aplicaciones que bundlen el modelo, con excepcion especifica para distribucion en App Store (`LICENSE-EXCEPTION`). Es obligatorio mostrar la licencia y la atribucion de `NOTICE.md`.
- Exclusion de la interfaz estandar de Transformers: arquitectura custom `tiny_gpt_zh_v3` sin `trust_remote_code`, por lo que no se carga con `AutoModel`; el codigo de ejecucion vive en `source/` y `infer.py`.
- Diferencia entre PyTorch y Core ML cuantizado: errores maximos absolutos de ~3,2e-5 a 3,53e-5 y fallos de busqueda de 1/125 en `shown` y 3/125 en `rescored`; en produccion conviene repetir la suite de verificacion (`verify_release.py --hashes`) antes de publicar.
- No hay informacion sobre composicion del dataset de entrenamiento, sesgos linguisticos ni filtros de contenido; esa informacion no esta disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Voltline/vimeml-ja-v7
- Version anterior: https://huggingface.co/Voltline/vimeml-ja-v6
- Metadatos de arquitectura y ejecucion, verificacion y ejemplos de uso: disponibles en el propio repositorio de Hugging Face (`source/`, `infer.py`, `verify_release.py`, `RELEASE.json`, `SHA256SUMS.txt`, `20m/evaluation/summary.json`, `readings/kana-index.json`, `NOTICE.md`, `LICENSE-EXCEPTION`)
- Paper, blog o demo adicionales: no disponible en la informacion suministrada.
