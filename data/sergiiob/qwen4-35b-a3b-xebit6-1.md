# SergiioB/Qwen4-35B-A3B-XeBit6.1

## Resumen

Qwen4-35B-A3B-XeBit6.1 es una cuantizacion de 6,11 bits por peso del modelo Qwen4-35B-A3B, publicada por el usuario SergiioB dentro de la coleccion "xe-serve" orientada a GPUs Intel Arc Xe2 (Battlemage). El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de Qwen, con 35.0376B parametros en el decodificador (excluyendo la tabla PLE alojada en host/NVMe) y capacidades multimodales de imagen a texto. Esta version concreta empaqueta los pesos en formato nativo para el runtime xe-serve v0.5.0 o superior, incluyendo el safetensors de vision (`qwen4_vision.safetensors`, 851,8 MiB) y un manifiesto de hashes SHA-256 con validacion fail-closed.

El checkpoint ocupa 24,9 GiB en disco para los shards del decodificador y requiere 23,66 GiB de VRAM de GPU (11,81 GiB por GPU con `--tp 2`). La receta de cuantizacion combina W8A16 INT8 para las capas densas, shared y el `down_proj` enrutado de las 40 capas, XeBit4 para el `gate_up` enrutado y W8A16 por fila para el `lm_head`. Con una sola Arc Pro B65 o B70 se verifican 192K tokens de contexto por defecto (224K maximo), y con dos B65/B70 se alcanza 1M de contexto manteniendo vision.

Su relevancia es doble: por un lado ofrece una ruta practica para ejecutar un MoE de 35B con contexto muy largo en hardware Intel Arc de consumo/prosumer; por otro, publica mediciones de calidad (KL, Top-K, perplejidad) frente a la referencia BF16, algo poco habitual en cuantizaciones comunitarias y util para evaluar el coste real de la compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con vision; cuantizacion XeBit6.1 (W8A16 INT8 denso + XeBit4 en gate_up enrutado) |
| Parametros totales | 35.0376B en el decodificador (excluye tabla PLE host/NVMe); safetensors reportan 16.872.711.331 tensores cuantizados |
| Parametros activos | no disponible (modelo base A3B, dato concreto no publicado en la informacion) |
| Longitud de contexto | 192K por defecto en 1x B65/B70 (224K maximo verificado); 768K en 2x B60; 1M + vision en 2x B65/B70 |
| Tipos de cuantizacion | XeBit6.1 (6,11 bpw efectivos); variantes de la misma familia: XeBit3, XeBit4.3, XeBit4.9, XeBit8.6 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards nativos para xe-serve); vision en `qwen4_vision.safetensors`; manifiesto `tensor_sha256_manifest.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos y capacidad multimodal de imagen a texto (pipeline `image-text-to-text`). El checkpoint XeBit6.1 no reentrena el modelo: aplica una receta de cuantizacion post-entrenamiento sobre los pesos del base. La receta es mixta en precision: capas densas, capas shared y el `down_proj` enrutado de las 40 capas en W8A16 INT8; el `gate_up` enrutado en XeBit4; y el `lm_head` en W8A16 por fila. El resultado son 6,11 bits por peso efectivos, con 24,9 GiB en disco y 23,66 GiB de VRAM.

Una innovacion destacable del empaquetado es la separacion de la tabla PLE (ngram) al host/NVMe, lo que reduce la VRAM necesaria y permite compartirla entre los cuatro niveles de la familia (XeBit4.3, 4.9, 6.1 y 8.6). El runtime xe-serve v0.5.0 soporta ademas decodificacion especulativa: MTP-2 (multi-token prediction) y DFlash-2 (drafter lossless de 0,74 GiB), con ganancias medidas en tokens por segundo. Tambien existe un adaptador Looped experimental compatible con `sliderforthewin/Looped-Qwen4-35B-A3B` via `--loop` con profundidad 2 o 3. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes (image-text-to-text): el repo incluye el safetensors de vision y se activa con `--vision`.
- Contexto largo: hasta 1M de tokens en configuracion 2x B65/B70 con vision, y 224K en una sola GPU.
- Decodificacion especulativa con MTP-2 y DFlash-2 para acelerar la inferencia.
- Compatibilidad con adaptadores Looped para profundidad recursiva experimental.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: gracias a los 1M de tokens de contexto en 2x B65/B70 con vision activada, se pueden procesar informes, manuales o expedientes completos con figuras y tablas sin trocear el contenido.
- Asistente conversacional de contexto largo en una sola GPU Arc: con 192K-224K tokens en una B65/B70, encaja en escenarios de atencion al cliente donde el historial completo de la conversacion debe permanecer en contexto.
- Procesamiento por lotes de imagenes y texto en entornos con hardware Intel Arc: el pipeline image-text-to-text permite clasificar, describir o extraer informacion de capturas y fotografias en un servidor con una o dos Battlemage.
- Despliegue en estaciones de trabajo con VRAM limitada: los 23,66 GiB de VRAM y la tabla PLE en host/NVMe permiten ejecutar un MoE de 35B en configuraciones de 24 GB (B60) o 2x B580 con `--no-mtp`.
- Evaluacion comparativa de cuantizaciones: las metricas KL, Top-K y perplejidad publicadas frente a BF16 permiten medir el impacto de la compresion antes de adoptar el checkpoint en produccion.
- Prototipado de agentes con decodificacion especulativa: MTP-2 y DFlash-2 elevan el throughput a 85-88 tok/s en una B70 y 121,9 tok/s en 2x B70 con `--tp 2`, adecuado para iteraciones rapidas de agentes.
- Investigacion en adaptadores recursivos: el soporte `--loop` con Looped-Qwen4 permite experimentar con profundidad variable sin reentrenar el modelo base.

## Benchmarks y rendimiento

Calidad medida con `xe-serve v0.5.0 --eval-seq-logits` frente a referencia BF16, 4.096 tokens (4x512 WikiText-2 + 4x512 Code), intervalos de confianza bootstrap al 95%:

| Metrica | WikiText-2 | Code |
|---|---|---|
| KL divergencia | 0,0660 [0,058; 0,074] | 0,1208 [0,104; 0,139] |
| Top-1 | 89,5% | 92,6% |
| Top-5 | 99,3% | 99,2% |
| Top-10 | 99,7% | 99,6% |
| Perplejidad | 7,353 | 2,170 |

Rendimiento de inferencia (B70 Silicon, `--ngram-residency ram`, `ndiff = 0`):

| Configuracion | Serial (tok/s) | MTP-2 (tok/s) | DFlash-2 (tok/s) |
|---|---:|---:|---:|
| 1x Arc Pro B70 | 79,8 | 85,3 | 88,4 |
| 2x Arc Pro B70 (`--tp 2`) | 109,0 | 121,9 | 83,7 |

Comparativa dentro de la familia (mismas condiciones de medida):

| Tier | bpw | Disco / VRAM (GiB) | WT2 KL | WT2 Top-1 | Code KL | Code Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| XeBit4.3 | 4,29 | 17,5 / 16,24 | 0,1165 | 85,5% | 0,1915 | 90,6% |
| XeBit4.9 | 4,91 | 20,0 / 18,74 | 0,0749 | 88,1% | 0,1351 | 91,9% |
| XeBit6.1 | 6,11 | 24,9 / 23,66 | 0,0660 | 89,5% | 0,1208 | 92,6% |
| XeBit8.6 | 8,56 | 34,9 / 33,58 | 0,0455 | 90,6% | 0,0930 | 93,6% |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 23,66 GiB para los pesos del decodificador en GPU (11,81 GiB por GPU con `--tp 2`); vision anade 1,0 GiB cuando se activa `--vision`.
- Almacenamiento: 24,9 GiB para los shards del decodificador mas 851,8 MiB del safetensors de vision; la tabla PLE ocupa aparte (version completa `ngram_int8_row128.bin`, version reducida de 9,54 GiB `ngram_lm4_row128.bin`).
- GPU objetivo: Intel Arc Xe2 Battlemage (B50, B60, B65, B70, B570, B580). Una sola B65 o B70 soporta 192K de contexto (224K maximo); 2x B60 alcanzan 768K; 2x B65/B70 llegan a 1M con vision.
- GPUs de 24 GB: en B60 se recomienda `--no-mtp` para recuperar unos 0,72 GiB de VRAM; 2x B580 requiere tambien `--no-mtp` y limita el contexto a 128K.
- GPUs de 16 GB: la B50 (16 GB) no soporta este tier; el autor remite a XeBit3 con `--no-mtp` (~24K de KV en BF16).
- GPUs de 10-12 GB: B570 y B580 en configuracion single-card con MoE en RAM del host estan planificadas para xe-serve v0.6.0.
- Despliegue: exclusivamente mediante xe-serve v0.5.0 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput: 79,8-88,4 tok/s en 1x B70 y 83,7-121,9 tok/s en 2x B70 segun modo de decodificacion.
- Acelerador opcional: DFlash-2 lossless drafter de 0,74 GiB (`RadixArk/Qwen4-35B-A3B-Dflash2`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (WT2 KL / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XeBit6.1 | 35.0376B decodificador | 192K-1M segun GPU | 0,0660 / 89,5% | Apache 2.0 | HF, runtime xe-serve |
| Qwen4-35B-A3B-XeBit4.9 | 35.0376B decodificador | 112K-1M segun GPU | 0,0749 / 88,1% | Apache 2.0 | HF, runtime xe-serve |
| Qwen4-35B-A3B-XeBit8.6 | 35.0376B decodificador | 256K-896K | 0,0455 / 90,6% | Apache 2.0 | HF, runtime xe-serve |
| Qwen4-35B-A3B (base BF16) | 35.0376B decodificador | no disponible | referencia | Apache 2.0 | HF |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes o de tamano similar.

## Limitaciones y advertencias

- Dependencia total del runtime xe-serve v0.5.0 o superior y del hardware Intel Arc Xe2; no es portable a CUDA, ROCm ni CPU sin conversiones no documentadas.
- La cuantizacion introduce degradacion medible: KL de 0,0660 en WikiText-2 y 0,1208 en Code frente a BF16, con Top-1 del 89,5% y 92,6% respectivamente.
- El contexto maximo depende de la configuracion de GPU y del uso de `--tp`; en una sola B60 baja a 112K (128K headless, 144K con `--no-mtp`).
- Activar vision resta aproximadamente 44K de contexto KV en una sola GPU y suma 1,0 GiB de VRAM.
- El adaptador Looped es experimental y sus deltas de KL/Top-1 frente a `T=1` quedan dentro del ruido de medida.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.
- Idiomas soportados: no disponible; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial esta condicionado por la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la informacion proporcionada.
- El manifiesto `tensor_sha256_manifest.json` es fail-closed: cualquier discrepancia de hash impide la carga, lo que exige descargar los ficheros completos y verificar su integridad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit6.1
- Coleccion xe-serve Qwen4-35B-A3B: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-arc-pro-b50-b60-b70-6b13db5dbb20ee56eb44363f
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- Tabla PLE compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Drafter DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Adaptador Looped: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Tier XeBit3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Tier XeBit4.3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- Tier XeBit4.9: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9
- Tier XeBit8.6: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit8.6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
