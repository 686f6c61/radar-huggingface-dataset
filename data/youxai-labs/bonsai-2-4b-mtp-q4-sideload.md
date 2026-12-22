# YouxAI-Labs/bonsai-2-4b-mtp-q4-sideload

## Resumen

`YouxAI-Labs/bonsai-2-4b-mtp-q4-sideload` es un artefacto GGUF de 67,9 MB que contiene únicamente la capa de predicción multi-token (MTP) cuantizada a `Q4_0`, extraída de `prism-ml/Ternary-Bonsai-2-4B-gguf` y pensada para acoplarse como side-load al trunk `Ternary-Bonsai-2-4B-PTQ1_0.gguf` (949,5 MB) dentro del motor `youxai-webgpu` 0.4.0. No es un modelo completo: no incluye pesos del trunk ni tokenizador, solo los 15 tensores `blk.32.*` (8 matrices re-cuantizadas de `Q8_0` a `Q4_0` y 7 tensores F32 de norma y proyección) más la metadata de arquitectura `qwen35.*`.

La arquitectura base deriva de `Qwen/Qwen3.5-4B` (Alibaba Cloud, Apache 2.0) y el artefacto sirve para activar decodificación especulativa con drafter MTP en el navegador vía WebGPU, sin WASM. El objetivo es acelerar la generación en entornos de cliente sin duplicar el modelo: el side-load añade 67,9 MB al trunk y, según las mediciones del autor en un Apple M1 con Chrome 159, eleva el rendimiento de 37,61 a 49,31 tok/s (1,318x de speedup emparejado) manteniendo salidas idénticas bit a bit al trunk plano en 12 de 12 prompts.

Su relevancia ahora es práctica: demuestra que la decodificación especulativa con MTP es viable en GPUs integradas de portátil dentro del navegador, con una penalización de descarga de solo 67,9 MB frente a los 128,2 MB del side-load `Q8_0` equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`qwen35`), transformer con capa MTP (`blk.32.*`); `block_count = 32` en el trunk |
| Parametros totales | No disponible (el artefacto contiene solo la capa MTP; el trunk base es de 4B según el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en el artefacto; el ejemplo de uso configura `maxContext: 2048` |
| Tipos de cuantizacion | `Q4_0` para las 8 matrices MTP; F32 para los 7 tensores de norma y proyección |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (GGML), side-load de 67.885.248 bytes |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es un recorte determinista del fichero `Ternary-Bonsai-2-4B-PQ2_0-MTP-Q8_0.gguf` (1.274.642.176 bytes, SHA-256 `0acf517de1dc3d85c403a60df6b8b07a4878ac174f368d4390be98406a4d6c0d`) publicado en `prism-ml/Ternary-Bonsai-2-4B-gguf`. Contiene los 15 tensores de la capa `blk.32.*`: 8 matrices re-cuantizadas de `Q8_0` a `Q4_0` siguiendo la referencia `quantize_row_q4_0_ref` de `ggml`, y 7 tensores F32 de norma y proyección copiados sin cambios, junto con la metadata de arquitectura `qwen35.*`. La reproducción byte a byte se hace con `tools/extract_mtp.py` de `youxai-webgpu@0.4.0`, con hash esperado `a05b9b9c28051d249d18ca7c7c166f3b25247b75b1a32d85edb8bb154f48cf74`.

La innovación técnica es el uso de esta capa MTP como drafter de decodificación especulativa en WebGPU: el motor `youxai-webgpu` verifica 11 hiperparámetros de arquitectura y rechaza trunks incompatibles antes de asignar buffers en GPU. El trunk asociado es un modelo ternario (`PTQ1_0`) derivado de `Qwen/Qwen3.5-4B`; no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva en el navegador mediante WebGPU, sin WASM.
- Decodificación especulativa con drafter MTP (`drafter: 'mtp'`), con tasa de aceptación medida de 0,845 (K=1) en el conjunto de 12 prompts del autor.
- Salida determinista en modo greedy: 12 de 12 prompts con SHA-256 idéntico al trunk plano.
- Compatibilidad con límites WebGPU 1.0 por defecto (`deviceLimits: 'floor'`): 4 de 4 prompts exactos y 1,317x de speedup mediano.
- Fallback seguro a decodificación plana en los tiers WGSL portables `portable-wg-f16` y `portable-wg-f32` (8 de 8 pares tier/cuantización exactos).
- Soporte de conversaciones con roles (`role: 'user'`) y streaming por chunks en la API de `youxai-webgpu`.
- Capacidades multilingües, tool calling, agentes y visión: no disponibles en la información proporcionada (dependen del trunk `Ternary-Bonsai-2-4B`).

## Casos de uso

- Asistentes de texto en el navegador: el side-load permite ejecutar generación con decodificación especulativa en una pestaña con WebGPU, usando un trunk de 949,5 MB y 67,9 MB adicionales, sin instalar nada en el servidor.
- Aplicaciones web con presupuesto de descarga ajustado: frente al side-load `Q8_0` (128,2 MB), este `Q4_0` ahorra 60,3 MB (47,0% menos), lo que lo hace adecuado para conexiones lentas o móviles.
- Resumen y reescritura de texto corto: con `maxContext: 2048` y 128 tokens nuevos, el ejemplo de la model card cubre tareas de resumen y transformación de párrafos con latencia interactiva en un M1 (49,31 tok/s).
- Prototipado de pipelines de decodificación especulativa: el artefacto permite reproducir y auditar el comportamiento del drafter MTP (aceptación, speedup emparejado) con hashes verificables, útil para investigación en inferencia en cliente.
- Demos educativas de cuantización: al contener solo 15 tensores y un script de extracción determinista, sirve para explicar la diferencia entre `Q8_0` y `Q4_0` en una capa concreta y su efecto en la tasa de aceptación.
- Integración en extensiones o PWA con `youxai-webgpu` 0.4.0: el motor valida la arquitectura y aplica fallback a decodificación plana en GPUs sin soporte de los tiers rápidos, lo que permite desplegar en hardware heterogéneo.
- Evaluación comparativa de cuantizaciones en GPU integrada: los receipts del autor (Apple M1, Chrome 159) ofrecen una referencia reproducible para comparar `Q4_0` frente a `Q8_0` en el mismo trunk.

## Benchmarks y rendimiento

Mediciones del autor en Apple M1 de 16 GB con Chrome 159, suite de 12 prompts, 3 rondas intercaladas por prompt, 128 tokens greedy, `llama-server` detenido, 0 llamadas WASM y 0 errores de dispositivo, sobre el trunk `Ternary-Bonsai-2-4B-PTQ1_0.gguf` (949,5 MB):

| Armazón | Descarga total | tok/s medios | Speedup emparejado (mediana) | Aceptados / paso (K=1) | SHA-256 igual al trunk plano |
|---|---:|---:|---:|---:|---:|
| Greedy plano (MTP OFF) | 949,5 MB | 37,61 | 1,000x | n/a | línea base |
| Side-load `Q8_0` (128,2 MB) | 1,078 GB | 48,53 | 1,286x | 0,854 | 12/12 exactos |
| Side-load `Q4_0` (67,9 MB, este repo) | 1,017 GB | 49,31 | 1,318x | 0,845 | 12/12 exactos |

Con límites WebGPU 1.0 por defecto (`deviceLimits: 'floor'`): 4 de 4 prompts con SHA-256 exacto frente al trunk plano del tier rápido, 1,317x de speedup mediano emparejado y 0,855 de aceptación, sin errores. En los tiers WGSL portables (`portable-wg-f16`, `portable-wg-f32`) carga correctamente y cae a decodificación plana (8 de 8 pares tier/cuantización exactos). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el trunk ocupa 949,5 MB y el side-load 67,9 MB, con 75,4 MB frente a 135,7 MB en GPU para `Q4_0` y `Q8_0` respectivamente, según la model card.
- GPU medidas: Apple M1 de 16 GB con Chrome 159 (único hardware con mediciones en el receipt).
- GPU no medidas: NVIDIA, Intel y AMD no fueron evaluadas en el receipt del autor.
- Cabe en GPU de consumidor: sí, al menos en Apple M1 integrada; no hay datos para RTX 4090, A100, H100 ni otras.
- Opciones de despliegue: `youxai-webgpu` 0.4.0 (WebGPU, `npm i youxai-webgpu`), con API `loadGguf(trunkUrl, { maxContext, ggufMtpSource })` y `engine.generate(..., { drafter: 'mtp', maxNewTokens })`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este side-load.
- Latencia y throughput: 37,61 tok/s en plano y 49,31 tok/s con MTP `Q4_0` en Apple M1 (128 tokens greedy, medias de la suite de 12 prompts).

## Comparativa con modelos similares

| Artefacto | Tamaño | Función | Speedup mediano | Aceptación (K=1) | Licencia |
|---|---:|---|---:|---:|---|
| Side-load MTP `Q4_0` (este repo) | 67,9 MB | Drafter MTP para trunk `Ternary-Bonsai-2-4B` | 1,318x | 0,845 | Apache 2.0 |
| Side-load MTP `Q8_0` (upstream) | 128,2 MB | Drafter MTP para el mismo trunk | 1,286x | 0,854 | Apache 2.0 |
| Trunk `Ternary-Bonsai-2-4B-PTQ1_0` | 949,5 MB | Modelo completo ternario | 1,000x (referencia) | n/a | Apache 2.0 |
| `Qwen/Qwen3.5-4B` | no disponible | Modelo base de 4B | no disponible | no disponible | Apache 2.0 |

No se dispone de comparativas con otros drafters MTP (EAGLE, Medusa, n-gram) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el trunk `Ternary-Bonsai-2-4B-PTQ1_0.gguf` y falla si el trunk no coincide (el motor verifica 11 hiperparámetros y rechaza trunks incompatibles antes de asignar buffers).
- Diseñado específicamente para trunks `Ternary-Bonsai-2-4B` con `block_count = 32` y arquitectura `qwen35`; no es portable a otras arquitecturas.
- Las mediciones en navegador son exclusivas de Apple M1 de 16 GB con Chrome 159; el rendimiento en NVIDIA, Intel o AMD no está medido.
- El `Q4_0` tiene una aceptación ligeramente inferior al `Q8_0` (0,845 frente a 0,854) y pierde aceptación en 2 de 12 prompts (`apply-cover` y `prose-story`), aunque compensa por menor descarga y menor huella en GPU.
- Riesgo de alucinación, sesgos y calidad lingüística: dependen del trunk y no se documentan en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe desde este artefacto.
- Licencia Apache 2.0 con `NOTICE.txt` de atribución a Alibaba Cloud (Qwen/Qwen3.5-4B) y a Prism ML; es obligatorio conservar los avisos.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El contexto máximo depende de la configuración del motor (`maxContext: 2048` en el ejemplo) y no está fijado por el side-load.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YouxAI-Labs/bonsai-2-4b-mtp-q4-sideload
- Modelo upstream del side-load: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Modelo base de la arquitectura: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor y código fuente: https://github.com/Ar5en1c/youxai-webgpu
- Sitio de YouxAI Labs: https://youxai.app
