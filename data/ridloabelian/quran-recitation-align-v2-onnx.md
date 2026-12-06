# ridloabelian/quran-recitation-align-v2-onnx

## Resumen

Quran Recitation Aligner v2 es un modelo de alineamiento forzado (forced alignment) y reconocimiento de voz especializado en recitación coránica, desarrollado por el usuario ridloabelian y publicado bajo licencia Apache 2.0. Se construye sobre el encoder de `openai/whisper-base` (6 capas, `d_model=512`) y añade dos cabezas lineales CTC: una para consonantes base (32 tokens) y otra para harakat/i'rab (40 tokens), lo que permite detectar tanto omisiones de palabras como errores vocálicos finos en la recitación.

Cubre las 114 suras del Corán (6.236 ayas, 77.429 palabras) y está diseñado para ejecutarse íntegramente en el cliente mediante ONNX Runtime, con soporte declarado para WebGPU y WASM. Su caso de uso principal es la verificación de recitación (Tasmi') en la aplicación quran.uno, incluyendo la localización de palabras omitidas y la detección de trampas de similitud entre versículos (Mutasyabihat).

El modelo es compacto: 20,6 millones de parámetros, artefacto ONNX INT8 de 24,95 MB y pesos safetensors FP16 de 39,35 MB. Su relevancia radica en combinar un backbone preentrenado conocido con cabezas específicas de dominio y una latencia muy baja en CPU (p50 de 7,44 ms), lo que lo hace viable en navegador y dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-Base (6 capas eager, `d_model=512`, stride 20,0 ms) con dos cabezas lineales CTC |
| Parametros totales | 20.627.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana dependiente de `T_mel`; stride de 20,0 ms por frame) |
| Tipos de cuantizacion | INT8 (qint8 per-channel) en ONNX; FP16 en safetensors; FP32 en las cabezas |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`int8`), safetensors (`fp16`) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de `openai/whisper-base` y lo combina con dos cabezas lineales FP32 independientes: `ctc_head (512 -> 32)` para la secuencia consonántica base y `harakat_head (512 -> 40)` para las marcas vocálicas y de i'rab. La entrada es un log-mel de 80 bandas (`float32[B, 80, T_mel]`) con máscara de padding (`int64[B, T_mel]`), y las salidas son logits CTC con resolución temporal de `(T_mel + 1) // 2`. El frontend mel reproduce `WhisperFeatureExtractor` con una diferencia máxima de `1,17e-05`, y la paridad PyTorch-ONNX FP32 presenta errores máximos de `7,63e-05` (CTC) y `6,96e-05` (harakat), con coseno mínimo de `1.000000`.

El entrenamiento se realizó en CPU durante 5 épocas, alcanzando un CER ponderado de validación de `0,0345`. El conjunto de entrenamiento incluye 11 qaris y 108 suras de los juz 1 a 30 (17.467 enunciados); la validación usa 2 qaris no vistos (1.503 enunciados) y el test emplea 3 qaris no vistos sin solapamiento de hablante, incluyendo 6 suras en zero-shot (19, 49, 50, 53, 62 y 71). La innovación principal es la separación en dos cabezas CTC que permite distinguir errores consonánticos de errores vocálicos (Lahn Jali), algo que una única cabeza sobre caracteres árabes completos no captura bien.

## Capacidades

- Alineamiento forzado de recitación coránica a nivel de palabra sobre las 114 suras.
- Detección de omisiones de palabras con AUROC de hasta `1.0000` en el conjunto de test principal.
- Detección de errores vocálicos finos (Lahn Jali) mediante la cabeza de harakat, con AUROC `0.9931` en el benchmark de intercambio de una vocal.
- Localización de trampas de Mutasyabihat entre suras (45 casos reales QUL) con AUROC `0.9886` y Top-1 `0.9778`.
- Reconocimiento de voz en árabe a nivel de fonema/consonante mediante CTC.
- Ejecución en cliente: ONNX Runtime, WebGPU y WASM declarados en las etiquetas.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio más allá del pipeline ASR/alineamiento.

## Casos de uso

- Verificación de recitación (Tasmi') en aplicación web: el modelo alinea el audio del usuario contra el texto coránico esperado y señala palabras omitidas, aprovechando la cabeza CTC consonántica y el AUROC de omisión cercano a 1,0.
- Detección de errores vocálicos en enseñanza: la cabeza de harakat permite distinguir `أَنْعَمْتَ` de `أَنْعَمْتُ`, útil en herramientas de corrección de Lahn Jali con localización a nivel de palabra (R@1 `0.9900`).
- Localización de pasajes confundibles (Mutasyabihat): en una app de memorización, el modelo compara la recitación con versículos similares entre suras y alerta de desviaciones con Top-1 `0.9778`.
- Procesamiento por lotes de grabaciones de qaris: con RTF de `0,0022` en CPU, se pueden alinear horas de audio en minutos para generar índices temporales palabra a palabra.
- Aplicación offline en navegador o móvil: el artefacto INT8 de 24,95 MB y la latencia p50 de 7,44 ms permiten ejecución en cliente sin servidor, útil en entornos con conectividad limitada.
- Investigación en ASR de árabe coránico: sirve como extractor de características y alineador de referencia para comparar modelos o construir datasets anotados a nivel de palabra y vocal.
- Herramientas de accesibilidad: sincronización de audio y texto para lectura asistida del Corán con resaltado de la palabra recitada en tiempo real.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre ONNX INT8 y qaris no vistos en test:

| Suite | Enunciados | Base CER / WER | Harakat CER / WER | MAE de frontera | Métrica clave |
|---|---:|---:|---:|---:|---|
| `test_juz30_v1_compat` | 1687 | 0,0261 / 0,1191 | 0,0286 / 0,1757 | 91,2 ms | Omisión AUROC 1,0000 (R@1 0,9900) |
| `test_core_juz28_29_sunnah` | 864 | 0,0273 / 0,1331 | 0,0282 / 0,1849 | 95,4 ms | Omisión AUROC 1,0000 (R@1 0,9500) |
| `test_zero_shot_unseen_surahs` | 746 | 0,0468 / 0,2133 | 0,0438 / 0,2686 | 102,3 ms | Omisión AUROC 0,9994 (R@1 0,9100) |
| `test_quran_uno_mutashabihat_45` | 135 | no disponible | no disponible | no disponible | AUROC 0,9886 · Top-1 0,9778 |
| `test_harakat_lahn_jali` | 200 | v1 base 0,5000 AUROC | cabeza harakat | no disponible | AUROC 0,9931 · Pairwise 0,9750 · Word-Loc R@1 0,9900 |

Referencia FP32 en `test_juz30_v1_compat`: Base CER `0,0257` y Harakat CER `0,0281`. Latencia ONNX Runtime en CPU (sura 114:1): p50 `7,44 ms`, p95 `9,16 ms`, RTF `0,0022`.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto INT8 ocupa 24,95 MB y los pesos FP16 39,35 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponibles; el modelo está pensado para CPU y ejecución en cliente (WebGPU/WASM).
- Cabe en cualquier GPU de consumo e incluso en navegador; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU, WebGPU, WASM), con ejemplo de inferencia en `inference_example.py` usando `onnxruntime` y `numpy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 `7,44 ms` y p95 `9,16 ms` en CPU para una aya, con RTF `0,0022`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ridloabelian/quran-recitation-align-v2-onnx | 20,6 M | no disponible | Alineamiento forzado dual-head CTC sobre Whisper-Base | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | 30 s de audio | ASR multitarea Whisper | MIT | Hugging Face |
| Modelos de alineamiento coránico especializados | no disponible | no disponible | Alineamiento y corrección de recitación | no disponible | no disponible |

La comparación cuantitativa con alternativas específicas de alineamiento coránico no está disponible en la información proporcionada. Frente a `whisper-base` original, este modelo reduce parámetros (20,6 M frente a 74 M) y añade salidas CTC especializadas, pero no es un ASR general: su ámbito es el árabe coránico.

## Limitaciones y advertencias

- No sustituye la enseñanza certificada de Talaqqi/Musyafahah: la propia model card excluye la evaluación fina de Makharij, Ghunnah y Qalqalah.
- Solo soporta árabe coránico; no está entrenado para árabe dialectal ni para otros idiomas.
- El WER es notablemente superior al CER (por ejemplo, 0,1191 frente a 0,0261 en el test principal), lo que indica mayor sensibilidad a errores a nivel de palabra completa.
- El rendimiento degrada en suras no vistas: CER base sube de 0,0261 a 0,0468 y el WER de 0,1191 a 0,2133 en el conjunto zero-shot.
- Riesgo de alucinación y de falsos positivos en la detección de omisiones fuera de la distribución de qaris de entrenamiento (11 qaris).
- Entrenado solo 5 épocas en CPU; no se documentan evaluaciones con ruido de fondo, micrófonos de baja calidad ni recitación infantil.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validación externa es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/quran-recitation-align-v2-onnx
- Modelo base: https://huggingface.co/openai/whisper-base
- Aplicación citada: https://quran.uno
- Repositorio de benchmarks QUL (Mutasyabihat): no disponible como enlace directo en la información proporcionada
- Paper o blog técnico: no disponible
