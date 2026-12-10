# ridloabelian/quran-recitation-align-v2-onnx

## Resumen

`quran-recitation-align-v2-onnx` es un modelo de alineamiento forzado (forced alignment) especializado en recitación del Corán, desarrollado por el usuario ridloabelian y publicado en Hugging Face. Se construye sobre el encoder de `openai/whisper-base` (6 capas, d_model=512, stride de 20 ms) y añade dos cabezas CTC lineales: una consonántica de 32 tokens y otra de harakat (vocales cortas e i'rab) de 40 tokens. Cubre las 114 suras del Corán (6.236 ayas, 77.429 palabras) y está diseñado para ejecutarse íntegramente en el cliente (navegador vía WebGPU/WASM) dentro de la aplicación quran.uno.

El modelo resuelve un problema muy concreto: verificar la recitación (Tasmi'), localizar palabras omitidas, detectar confusiones entre pasajes similares (Mutasyabihat) y señalar errores vocálicos claros (Lahn Jali, por ejemplo `أَنْعَمْتَ` frente a `أَنْعَمْتُ`). Con 20,6 millones de parámetros y un artefacto ONNX INT8 de apenas 24,95 MB, prioriza la ligereza y la latencia baja (p50 de 7,44 ms en CPU, RTF de 0,0022) sobre la cobertura general del habla.

Es relevante ahora porque demuestra un caso de uso verticalizado sobre un modelo base pequeño: en lugar de un ASR genérico, se entrena un alineador dual-head con evaluación speaker-disjoint y surah-disjoint, exportación ONNX verificada (paridad PyTorch/ONNX con diferencias máximas del orden de 7e-05) y métricas declaradas por el autor sobre qaris no vistos. La licencia Apache 2.0 facilita su integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-Base encoder (6 capas eager, d_model=512, stride 20 ms) + dos cabezas CTC lineales (consonántica 512→32, harakat 512→40) |
| Parametros totales | 20.627.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada variable `log_mel` de 80 bandas mel, longitud T_mel variable) |
| Tipos de cuantizacion | INT8 (`int8_qint8_per_channel_fp32_dual_heads`) y FP16 (safetensors) |
| Idiomas soportados | árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`quran-recitation-align-v2-int8.onnx`, 24,95 MB) y safetensors (`model.safetensors`, 39,35 MB, FP16) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de `openai/whisper-base` como extractor de representaciones acústicas y sustituye la cabeza de decodificación de Whisper por dos cabezas CTC lineales en FP32: una que predice una secuencia consonántica de 32 tokens y otra que predice harakat/i'rab con 40 tokens. La entrada es un espectrograma log-mel de 80 bandas (`log_mel: float32[B, 80, T_mel]`) con máscara (`mel_mask: int64[B, T_mel]`); las salidas son `ctc_logits: float32[B, (T_mel+1)//2, 32]` y `harakat_logits: float32[B, (T_mel+1)//2, 40]`. El frontend mel se validó contra `WhisperFeatureExtractor` con una diferencia máxima de 1,17e-05, y la exportación ONNX muestra paridad casi exacta con PyTorch (coseno mínimo 1.000000, diferencias máximas de 7,63e-05 en la cabeza CTC y 6,96e-05 en la de harakat).

El entrenamiento se realizó en CPU durante 5 épocas, con un mejor CER ponderado de validación de 0,0345. El conjunto de entrenamiento incluye 11 qaris y 108 suras de los juz 1–30 (17.467 enunciados); la validación usa 2 qaris no vistos (1.503 enunciados) y el test emplea 3 qaris no vistos sin solapamiento de hablante, incluyendo 6 suras zero-shot [19, 49, 50, 53, 62, 71]. No se especifica en la información disponible la composición exacta del dataset, el número de tokens de audio ni si hubo etapas de RLHF/DPO.

## Capacidades

- Alineamiento forzado de recitación coránica sobre las 114 suras (6.236 ayas, 77.429 palabras).
- Predicción dual: secuencia consonántica base (32 tokens) y secuencia de harakat/i'rab (40 tokens).
- Localización de palabras omitidas (word-omission localization) con AUROC declarada de 1,0000 en Juz 30 y 0,9994 en suras no vistas.
- Detección de confusiones entre pasajes similares (Mutasyabihat): AUROC 0,9886 sobre 45 trampas reales de QUL.
- Detección de Lahn Jali vocálico (intercambio de una vocal con letras idénticas): AUROC 0,9931 sobre 200 casos.
- Ejecución 100% en cliente: WebGPU/WASM mediante ONNX Runtime, sin envío de audio a servidores.
- Soporte de inferencia por lotes con padding (invariante al padding, diferencia máxima 2,19e-05 en CTC y 1,67e-05 en harakat).
- No soporta tool calling, function calling, agentes ni multimodalidad más allá del audio de entrada; el idioma de trabajo es únicamente árabe.

## Casos de uso

- Verificación de recitación (Tasmi') en navegador: el modelo compara el audio del usuario con el texto esperado y devuelve la secuencia consonántica y de harakat alineada, permitiendo señalar palabras omitidas o mal pronunciadas sin salir del cliente.
- Localización de omisiones en la memorización: gracias a la AUROC de 1,0000 en Juz 30 y 0,9994 en suras no vistas, un profesor o una app puede identificar exactamente qué palabra falta en la recitación de un alumno.
- Detección de Mutasyabihat: con 0,9886 de AUROC sobre 45 trampas reales, la app puede avisar cuando el recitador salta a un pasaje similar de otra sura, un error frecuente en la memorización.
- Corrección de Lahn Jali: con 0,9931 de AUROC sobre 200 casos de intercambio vocálico, el modelo distingue `أَنْعَمْتَ` de `أَنْعَمْتُ` y puede marcar el error con localización de palabra (R@1 de 0,9900).
- Aplicación educativa offline: el artefacto INT8 de 24,95 MB cabe en un service worker y permite funcionar sin conexión en dispositivos modestos, con latencia p50 de 7,44 ms en CPU.
- Evaluación automática a escala: un centro de enseñanza puede procesar lotes de grabaciones con la misma invariancia al padding y obtener métricas CER/WER por alumno de forma reproducible.
- Investigación en ASR de árabe coránico: el modelo sirve como referencia de alineador ligero para comparar experimentos sobre Whisper-Base con cabezas CTC duales.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre conjuntos de test con qaris no vistos, en INT8 ONNX:

| Suite | Enunciados | Base CER / WER ↓ | Harakat CER / WER ↓ | Boundary MAE ↓ | Métrica clave ↑ |
|---|---:|---:|---:|---:|---|
| `test_juz30_v1_compat` | 1.687 | 0,0261 / 0,1191 | 0,0286 / 0,1757 | 91,2 ms | Omission AUROC 1,0000 (R@1 0,9900) |
| `test_core_juz28_29_sunnah` | 864 | 0,0273 / 0,1331 | 0,0282 / 0,1849 | 95,4 ms | Omission AUROC 1,0000 (R@1 0,9500) |
| `test_zero_shot_unseen_surahs` | 746 | 0,0468 / 0,2133 | 0,0438 / 0,2686 | 102,3 ms | Omission AUROC 0,9994 (R@1 0,9100) |
| `test_quran_uno_mutashabihat_45` | 135 | — | — | — | AUROC 0,9886 · Top-1 0,9778 |
| `test_harakat_lahn_jali` | 200 | — | — | — | AUROC 0,9931 · Pairwise 0,9750 · Word-Loc R@1 0,9900 |

Otras métricas declaradas: mejor CER ponderado de validación 0,0345; CER base y harakat en FP32 de referencia 0,0257 y 0,0281; latencia en CPU (114:1) p50 = 7,44 ms, p95 = 9,16 ms, RTF = 0,0022; paridad PyTorch/ONNX con coseno mínimo 1,000000.

## Requisitos de hardware

- VRAM estimada: el artefacto INT8 ocupa 24,95 MB y el safetensors FP16 39,35 MB; la inferencia completa cabe holgadamente en menos de 1 GB de memoria, incluyendo buffers de activación.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para despliegue acelerado puede usar cualquier GPU con soporte de ONNX Runtime (WebGPU en navegador, CUDA en servidor), incluidas RTX 4090, A100 o H100, aunque están sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y navegadores con WebGPU o WASM.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, WebGPU, WASM), con ejemplo `inference_example.py` basado en `onnxruntime` y `numpy`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: p50 de 7,44 ms y p95 de 9,16 ms en CPU para una entrada de 114:1, con RTF de 0,0022, lo que permite procesar audio en tiempo real con enorme margen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / alcance | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ridloabelian/quran-recitation-align-v2-onnx` | 20,6 M | 114 suras, 77.429 palabras | Alineamiento forzado dual (consonántico + harakat) | Apache 2.0 | Hugging Face, ONNX + safetensors |
| `openai/whisper-base` (modelo base) | 74 M | ASR multilingüe general | Transcripción ASR | MIT | Hugging Face |
| Otros alineadores coránicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros alineadores coránicos comparables con métricas publicadas; la comparación cuantitativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- El modelo no sustituye la enseñanza certificada de Talaqqi/Musyafahah: no evalúa con precisión fina los puntos de articulación (Makharij), la Ghunnah ni las reglas de Qalqalah, según la propia frontera de gobernanza declarada por el autor.
- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); conviene tratarlos con cautela hasta una reproducción independiente.
- El idioma soportado es únicamente árabe coránico; no es un ASR general y no debe usarse para otras variedades del árabe ni otros idiomas.
- Riesgo de alucinación en la alineación: en pasajes con recitación muy degradada o ruido, las secuencias CTC pueden desviarse del texto esperado, aunque el diseño de alineamiento forzado reduce este riesgo frente a un ASR libre.
- Sesgos potenciales derivados del conjunto de entrenamiento (11 qaris, 108 suras): el rendimiento puede degradarse con voces, estilos o velocidades poco representados, como muestran los CER más altos en suras zero-shot (0,0468 frente a 0,0261).
- El entrenamiento se realizó en CPU durante 5 épocas, lo que puede limitar la robustez frente a dominios acústicos muy distintos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper-Base tiene su propia licencia MIT que debe respetarse; no se han documentado restricciones adicionales.
- El modelo está pensado para ejecución en cliente; su integración en servidores de alto rendimiento no aporta ventajas frente a alternativas más grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/quran-recitation-align-v2-onnx
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/quran-mutashabihat-lahn-bench
- Aplicación que lo integra: https://quran.uno
- Repositorio y paper: no disponible en la información proporcionada.
