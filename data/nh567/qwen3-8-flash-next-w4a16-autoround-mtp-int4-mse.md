# nh567/Qwen3.8-Flash-Next-W4A16-AutoRound-MTP-INT4-MSE

## Resumen

Qwen3.8-Flash-Next-W4A16-AutoRound-MTP-INT4-MSE es un checkpoint delta publicado por el usuario nh567 que cuantifica exclusivamente los 512 expertos enrutados de la cabeza de decodificación especulativa MTP-3 (multi-token prediction) del modelo Intel/Qwen3.8-Flash-Next-W4A16-AutoRound. No es un modelo completo e independiente: es una superposición parcial (delta overlay) de 1,39 GiB que sustituye el fichero `model_extra_tensors.safetensors` del modelo base, reduciéndolo de 4,86 GiB a 1,39 GiB, y requiere descargar aparte el checkpoint base de Intel en la revisión `4c67bf686b7f7fd386bae6b07ab59e8ff1d5b897`.

El problema que resuelve es el coste de memoria de las cabezas MTP cuando se quiere servir el modelo en una única GPU de 80 GB (A100 o H800) con decodificación especulativa activa. Cuantizando esos 1.536 tensores (2,52B parámetros) a W4A16 con GPTQ-Marlin y búsqueda MSE de recorte, se elimina el offload de expertos (0 GiB) y se libera VRAM suficiente para 64K de contexto solo texto en 80 GB, o 128K multimodal en GPUs de 94-96 GB (H20, H100 NVL).

La relevancia práctica está en el binomio rendimiento/memoria: frente al MTP-3 en BF16 con offload UVA (que arranca con 5 GiB de offload y una tasa de aceptación del 53,7%), esta versión cuantizada logra un 54,0% de aceptación sin offload y eleva el throughput de generación de código Python de 76,6 a 140,4 tok/s en una A100 80GB PCIe. Es, por tanto, una pieza de infraestructura de despliegue más que un modelo nuevo con capacidades propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Delta overlay sobre un transformer Qwen3.8-Flash-Next (modelo base Intel); cuantiza solo los expertos enrutados de la cabeza MTP-3 |
| Parametros totales | 2.516.582.400 parámetros cuantizados en el delta (512 expertos MTP-3, 1.536 matrices); el total del modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 64K solo texto en GPU de 80 GB; 128K multimodal en GPU de 94-96 GB (según la model card) |
| Tipos de cuantizacion | W4A16 simétrico GPTQ-Marlin, `group_size=128`, con recorte MSE de 25 puntos sobre rango completo `[-8, +7]` (`alpha` en `[0.64, 1.00]`) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | safetensors (delta de 1,39 GiB); empaquetado para vLLM |

## Arquitectura y entrenamiento

El delta no entrena nada: es una cuantización post-entrenamiento derivada del checkpoint `Intel/Qwen3.8-Flash-Next-W4A16-AutoRound`. Concretamente, aplica cuantización de solo pesos a 4 bits con activaciones en 16 bits (W4A16) sobre los 512 expertos enrutados que componen la cabeza de predicción multi-token `MTP-3`, es decir, 1.536 matrices y 2,52B parámetros que pasan de 4,69 GiB a 1,22 GiB. Los pesos del modelo objetivo y las 48 capas objetivo (repartidas en 16 shards numerados del upstream) quedan intactos; solo se reemplaza `model_extra_tensors.safetensors` y tres ficheros JSON de metadatos.

La innovación técnica está en el procedimiento de cuantización: en lugar del escalado clásico por valor absoluto máximo (`scale = amax(|w|) / 7.0`), se realiza una búsqueda de 25 puntos sobre el factor `alpha` en `[0.64, 1.00]` minimizando el error cuadrático medio de reconstrucción. El resultado publicado sobre los 512 expertos MTP es una NRMSE del 10,93% frente al 12,73% del RTN sin recorte (mejora del 14,1%), un SNR de 19,23 dB frente a 17,90 dB, similitud coseno de 0,9940 y MAE relativo del 11,16% frente al 13,50%. El proceso es reproducible en unos 15 segundos en una GPU con el script `tools/quantize_mtp_mse_w4a16.py` incluido en el repositorio.

## Capacidades

- Generación de texto autoregresiva, heredada íntegramente del modelo base Qwen3.8-Flash-Next.
- Decodificación especulativa con MTP-3 (3 tokens especulativos por paso) mediante `--speculative-config '{"method":"mtp","num_speculative_tokens":3,...}'` en vLLM.
- Modo de razonamiento y parser `qwen3` para separar el razonamiento de la respuesta (la model card menciona las etiquetas think).
- Tool calling y function calling mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Capacidades multimodales cuando se sirve sin `--language-model-only` en GPUs de 94-96 GB.
- Generación de código, SQL y tareas de refactorización (usadas como banco de pruebas en el repositorio).
- Offload de n-gramas y de la capa engram al host mediante `--engram-config`, con opciones de CPU offload, THP o descarga a disco NVMe.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio de generación de código en una sola A100 80GB: el delta reduce la huella de las cabezas MTP de 4,86 GiB a 1,39 GiB, lo que permite activar la decodificación especulativa sin offload y sirve 64K de contexto solo texto; la model card reporta 140,4 tok/s en generación de código Python (rango 133,7-160,5) frente a 79,6 tok/s sin MTP.
- Despliegue con agentes y tool calling: los parsers `qwen3` y `qwen3_coder` permiten integrar el modelo en un bucle de agente con llamadas a funciones y modo de razonamiento activado, con la ventaja de latencia por token (TPOT de 8,1 ms a concurrencia 1) que aporta el MTP cuantizado.
- Atención al cliente multi-turno con contexto largo: la combinación de prefix caching, 128 GiB de KV en host y 64K-128K de ventana permite sostener conversaciones extensas sin reventar la VRAM de una GPU de 80-96 GB.
- Servicio multimodal de 128K en GPU de 94-96 GB (H20 96GB o H100 NVL 94GB): al liberar 3,47 GiB de VRAM respecto al MTP en BF16, la model card indica que se ganan aproximadamente 65K tokens adicionales de KV en BF16, haciendo viable la ventana multimodal completa.
- Batch de alta concurrencia: en `vllm bench serve` con concurrencia 16 sobre sharegpt, la configuración cuantizada alcanza 230,0 tok/s con TPOT de 10,9 ms, apta para servir peticiones simultáneas en producción.
- Entornos con RAM de host limitada: los scripts del repositorio permiten convertir los n-gramas a FP8 (47,68 GiB) para hosts de 192 GiB o más, o a NVFP4 (26,82 GiB) para hosts de 128 GiB sin NVMe rápido, y también descargar la tabla a disco con `{"disk_offload":true}`, reduciendo el uso de RAM del contenedor a unos 41 GiB.
- Evaluación comparativa de métodos de cuantización: el repositorio incluye `SHA256SUMS`, `DERIVATION.txt` y la carpeta `evidence/` con los benchmarks, útil como caso de estudio reproducible de recorte MSE frente a RTN en expertos MoE.

## Benchmarks y rendimiento

Reconstrucción de pesos de los 512 expertos MTP (2.516.582.400 parámetros, W4A16, `group_size=128`):

| Metodo de cuantizacion | NRMSE (%) | SNR (dB) | Similitud coseno | MAE relativo (%) |
|---|---:|---:|---:|---:|
| RTN sin recorte (`scale = amax(|w|) / 7.0`) | 12,73 | 17,90 | 0,9920 | 13,50 |
| Recorte MSE de 25 puntos `[-8, +7]` (este checkpoint) | 10,93 | 19,23 | 0,9940 | 11,16 |

Throughput y aceptación especulativa (A100 80GB PCIe, vLLM v0.35.0, `--language-model-only`, greedy, `max_tokens=600`):

| Configuracion | `model_extra_tensors` | Offload de expertos | Contexto | Aceptacion MTP-3 (`τ`) | Codigo Python (tok/s) | sharegpt `c=1` (tok/s, TPOT) | sharegpt `c=16` (tok/s, TPOT) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline sin MTP (solo texto) | — | 0 GiB | 128K | — (1,00) | 79,6 | 75,6 (12,2 ms) | 190,6 (54,4 ms) |
| MTP-3 BF16 (offload minimo) | 4,86 GiB | 5 GiB UVA | 128K | 53,7% (2,61) | 76,6 | no disponible | 116,7 |
| RTN INT4 MTP-3 sin recorte | 1,39 GiB | 0 GiB | 64K | 47,2% (2,41) | 131,2 (121,6-147,1) | 115,9 (8,1 ms) | 234,7 (11,6 ms) |
| **MSE INT4 MTP-3 (este checkpoint)** | **1,39 GiB** | **0 GiB** | **64K** | **54,0% (2,62)** | **140,4 (133,7-160,5)** | **116,1 (8,1 ms)** | **230,0 (10,9 ms)** |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM del delta: 1,39 GiB de `model_extra_tensors` frente a 4,86 GiB en BF16, con un ahorro declarado de 3,47 GiB; permite 0 GiB de offload de expertos.
- GPU de 80 GB (A100 80GB, H800): arranque con 64K de contexto solo texto usando `--language-model-only` y `--gpu-memory-utilization 0.99`.
- GPU de 94-96 GB (H20 96GB, H100 NVL 94GB): arranque con 128K de contexto multimodal sin la marca `--language-model-only`.
- Uso en GPU consumer: no contemplado por la model card; el modelo base y el requisito de 64K-128K de contexto exceden la VRAM de tarjetas de 24-48 GB.
- RAM de host: soporta `>= 262 GiB` con el offload de n-gramas en BF16 por defecto y 128 GiB de KV en host. Alternativas: conversión a FP8 (47,68 GiB) para hosts `>= 192 GiB`, a NVFP4 (26,82 GiB) para hosts de 128 GiB sin NVMe rápido, o descarga a disco con `{"disk_offload":true}` y `--safetensors-load-strategy lazy` (unos 41 GiB de RAM de contenedor).
- Despliegue: vLLM v0.35.0 con backend de KV `native` y `--kv-offloading-size 128`; no hay soporte documentado de llama.cpp, Ollama ni TGI, dado que el delta se ensambla mediante `tools/assemble_overlay.py` sobre el checkpoint base.
- Latencia y throughput reportados en A100 80GB PCIe: TPOT de 8,1 ms a concurrencia 1 y 10,9 ms a concurrencia 16; 116,1 y 230,0 tok/s respectivamente.
- Nota de despliegue: la model card recomienda fijar afinidad NUMA con `numactl --cpunodebind=1 --membind=1` y verificar integridad con `sha256sum -c SHA256SUMS` antes de ensamblar la superposición.

## Comparativa con modelos similares

| Modelo | Parametros cuantizados | Contexto | Rendimiento (A100 80GB PCIe) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTP-3 BF16 (base Intel) | `model_extra_tensors` de 4,86 GiB | 128K | 76,6 tok/s en código; aceptación 53,7% | qwen-community-1.0 | Hugging Face (`Intel/Qwen3.8-Flash-Next-W4A16-AutoRound`) |
| RTN INT4 MTP-3 sin recorte | 1,39 GiB | 64K | 131,2 tok/s en código; aceptación 47,2% | no disponible | no disponible |
| MSE INT4 MTP-3 (este checkpoint) | 1,39 GiB | 64K / 128K multimodal en 94-96 GB | 140,4 tok/s en código; aceptación 54,0% | qwen-community-1.0 | Hugging Face, ModelScope, GitHub |
| Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4 | no disponible | 128K multimodal en 80 GB | no disponible | no disponible | Hugging Face (`nh567/...`) |

La comparativa con modelos de la misma categoría fuera del ecosistema Qwen3.8 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un delta de 1,39 GiB, no un modelo autónomo: sin el checkpoint base `Intel/Qwen3.8-Flash-Next-W4A16-AutoRound` en la revisión exacta `4c67bf686b7f7fd386bae6b07ab59e8ff1d5b897` y sin ejecutar `assemble_overlay.py`, el modelo no arranca.
- La cuantización solo afecta a los expertos MTP-3: cualquier degradación de calidad observada en la generación proviene del modelo base o de su cuantización W4A16 previa, no de este delta, cuyo efecto documentado se limita a la reconstrucción de esos pesos.
- Sesgos conocidos: no disponibles; al heredar el modelo base, los sesgos de este se trasladan sin modificar.
- Riesgo de alucinación: no cuantificado en la información disponible; la decodificación especulativa puede además introducir artefactos si la aceptación cae en dominios fuera de los evaluados (código y sharegpt).
- Idiomas soportados: no disponibles en la información proporcionada, por lo que la cobertura multilingüe no está verificada.
- Licencia: `qwen-community-1.0` con restricciones de uso comercial definidas en el texto de la licencia del modelo base; el autor del delta no concede derechos adicionales.
- Ventana de contexto: 64K solo texto en 80 GB; solicitar 128K en esa configuración requiere la variante GDN8Calib-FP32-MTPW4.
- El despliegue exige versiones concretas: vLLM v0.35.0, backend de KV `native` y el parser `qwen3_coder`; otras combinaciones no están verificadas.
- El requisito de RAM de host es elevado (262 GiB por defecto, 192 GiB en FP8, 128 GiB en NVFP4), lo que limita el despliegue a servidores, no a estaciones de trabajo convencionales.
- Los números de throughput provienen de una única configuración (A100 80GB PCIe, prompts fijos, greedy); no hay mediciones en H20, H100 NVL ni H800.
- El modelo es de tipo `text-generation` en el pipeline, y el modo multimodal solo está verificado en GPUs de 94-96 GB.

## Enlaces

- Hugging Face (checkpoint delta): https://huggingface.co/nh567/Qwen3.8-Flash-Next-W4A16-AutoRound-MTP-INT4-MSE
- Modelo base: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Repositorio de código y scripts: https://github.com/walle2077/qwen38-flash-quant
- Mirror en ModelScope: https://modelscope.cn/models/QoHpKY/Qwen3.8-Flash-Next-W4A16-AutoRound-MTP-INT4-MSE
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Variante para 128K multimodal en 80 GB: https://huggingface.co/nh567/Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4
- Detalles de benchmarks: `evidence/a100_80gb_benchmarks.md` (incluido en el repositorio)
- Checksums: `SHA256SUMS` (incluido en el repositorio)
- Procedencia de la derivación: `DERIVATION.txt` (incluido en el repositorio)
- README en chino: `README_zh.md` (incluido en el repositorio)
