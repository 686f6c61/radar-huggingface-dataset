# nh567/Qwen3.8-Flash-Next-W4A16-AutoRound-MTP-INT4-MSE

## Resumen

`Qwen3.8-Flash-Next-W4A16-AutoRound-MTP-INT4-MSE` es un checkpoint delta publicado por el usuario `nh567` que actúa como superposición sobre el modelo cuantizado `Intel/Qwen3.8-Flash-Next-W4A16-AutoRound`. No es un modelo completo: sustituye únicamente `model_extra_tensors.safetensors` (los tensores de los expertos enrutados del módulo de decodificación especulativa MTP-3) y tres ficheros JSON de metadatos, manteniendo intactas las 48 capas del modelo objetivo. El delta pesa 1,39 GiB frente a los 4,86 GiB del original, lo que libera 3,47 GiB de VRAM.

La aportación técnica es una cuantización GPTQ-Marlin simétrica W4A16 (`group_size=128`) de los 512 expertos enrutados MTP-3 (1.536 matrices, 2.516.582.400 parámetros) mediante una búsqueda de recorte MSE de 25 puntos sobre el rango completo `[-8, +7]` con `alpha` en `[0.64, 1.00]`. El resultado mejora la reconstrucción de pesos frente al recorte RTN sin recorte y mantiene la tasa de aceptación especulativa en 54,0 % (`tau=2.62`), prácticamente idéntica a la del MTP en BF16 (53,7 %, `tau=2.61`) pero con cero offload de expertos.

Su relevancia práctica es de despliegue: permite servir el modelo base en una única GPU de 80 GB (A100/H800) con 64K de contexto solo texto y sin offload de expertos, o en una GPU de 94-96 GB (H20 96GB / H100 NVL 94GB) con 128K de contexto multimodal, acelerando la generación mediante decodificación especulativa MTP-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con módulo de decodificación especulativa MTP-3 (multi-token prediction); checkpoint delta sobre modelo cuantizado W4A16 |
| Parametros totales | No disponible para el modelo completo; el delta cuantiza 2.516.582.400 parámetros correspondientes a 512 expertos enrutados MTP-3 |
| Parametros activos | No disponible |
| Longitud de contexto | 64K solo texto en GPU de 80 GB; 128K multimodal en GPU de 94-96 GB |
| Tipos de cuantizacion | W4A16 GPTQ-Marlin simétrico, `group_size=128`, INT4 con recorte MSE de 25 puntos; pesos objetivo en W4A16 AutoRound |
| Idiomas soportados | No disponible |
| Licencia | `qwen-community-1.0` (hereda la del modelo base Qwen3.8-Flash-Next) |
| Formato de pesos | safetensors (delta de `model_extra_tensors.safetensors` más `config.json`, `quantization_config.json`, `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El checkpoint no entrena ningún modelo nuevo: es un proceso de cuantización post-entrenamiento aplicado sobre el módulo MTP-3 del modelo base. La cuantización se realiza con AutoRound/GPTQ en modo W4A16 simétrico con `group_size=128`, y la innovación concreta es el recorte MSE: en lugar de usar el rango `absmax/7.0` del método RTN, se explora una rejilla de 25 puntos del rango `[-8, +7]` variando `alpha` entre 0,64 y 1,00 para minimizar el error cuadrático medio de reconstrucción de cada matriz. El script `tools/quantize_mtp_mse_w4a16.py` regenera el delta desde el modelo base en aproximadamente 15 segundos en una GPU.

El modelo base emplea cuantización AutoRound W4A16 en sus pesos objetivo y un módulo MTP de tres tokens especulativos (`num_speculative_tokens=3`, con `index_share_for_mtp_iteration=true`). El delta no modifica las 48 capas del modelo objetivo ni los 16 shards numerados originales; solo reemplaza los tensores de los expertos enrutados del draft MTP. El despliegue previsto usa `--language-model-only` en GPU de 80 GB y offload de embeddings N-gram a CPU (`engram-config`) más caché KV en host (`--kv-offloading-size 128`), requiriendo al menos 262 GiB de RAM activa (320-384 GiB recomendados).

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa MTP-3 integrada en vLLM.
- Razonamiento con modo thinking por defecto y parser de razonamiento `qwen3` en vLLM.
- Generación de código: el benchmark de Python coding muestra 140,4 tok/s con el checkpoint MSE frente a 79,6 tok/s de la línea base sin MTP.
- Tool calling y function calling nativos mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Capacidad multimodal cuando se sirve sin `--language-model-only` en GPU de 94-96 GB (contexto de 128K).
- Soporte multilingüe: no disponible en la información proporcionada.
- No se documentan capacidades de audio ni visión específicas más allá de la referencia al contexto multimodal del modelo base.

## Casos de uso

- Servicio de inferencia en una única A100 80GB: el delta elimina el offload de expertos (0 GiB) y permite 64K de contexto solo texto con `--max-num-seqs 16`, ofreciendo 116,1 tok/s de TPOT p50 a concurrencia 1 y 230,0 tok/s a concurrencia 16 en `sharegpt`.
- Generación de código asistida en producción: con tool calling habilitado y parser `qwen3_coder`, el modelo puede integrarse en pipelines de edición y refactorización de código; el benchmark de tres tareas de Python coding alcanza 140,4 tok/s (rango 133,7-160,5).
- Atención al cliente multi-turno: la ventana de 64K (o 128K multimodal en GPU de 94-96 GB) permite mantener conversaciones largas con historial extenso y caché de prefijos habilitada (`--enable-prefix-caching`).
- Despliegue en H20 96GB o H100 NVL 94GB con contexto multimodal de 128K: libera aproximadamente 65K tokens adicionales de caché KV en BF16 respecto al MTP en BF16, útil para tareas que combinan imagen y texto largo.
- Evaluación de cuantización y reproducibilidad: el delta incluye `SHA256SUMS`, `DERIVATION.txt` y el script de regeneración, lo que permite auditar la fidelidad de la cuantización (NRMSE 0,109306, SNR 19,227 dB) en entornos de investigación.
- Servicio de alto rendimiento con concurrencia: a concurrencia 16 el checkpoint MSE mantiene 230,0 tok/s de TPOT p50 con 10,9 ms de latencia, adecuado para APIs de generación de texto con múltiples usuarios simultáneos.

## Benchmarks y rendimiento

Reconstrucción de pesos de los 512 expertos MTP (2.516.582.400 parámetros, W4A16, `group_size=128`):

| Método de cuantización | NRMSE ↓ | SNR (dB) ↑ | Similitud coseno ↑ | MAE relativo ↓ |
|---|---:|---:|---:|---:|
| RTN sin recorte (`scale = amax(|w|) / 7.0`) | 0,127314 | 17,902 | 0,991997 | 13,50 % |
| Recorte MSE de 25 puntos `[-8, +7]` (este checkpoint) | 0,109306 (-14,1 %) | 19,227 (+1,33 dB) | 0,994008 | 11,16 % (-17,4 %) |

Rendimiento extremo a extremo en una NVIDIA A100 80GB PCIe con vLLM v0.35.0 (`--language-model-only`):

| Configuración | `model_extra_tensors` | Offload de expertos | Contexto | Aceptación MTP-3 (`tau`) | Python coding (rango de 3 tareas) | `sharegpt` c=1 (TPOT p50) | `sharegpt` c=16 (TPOT p50) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Línea base sin MTP (solo texto) | — | 0 GiB | 128K | — (1,00) | 79,6 tok/s | 75,6 (12,2 ms) | 190,6 (54,4 ms) |
| MTP-3 en BF16 (offload mínimo para arrancar) | 4,86 GiB | 5 GiB UVA | 128K | 53,7 % (2,61) | 76,6 tok/s | — | 116,7 |
| MTP-3 INT4 RTN sin recorte (`absmax / 7.0`) | 1,39 GiB | 0 GiB | 64K | 47,2 % (2,41) | 131,2 (121,6-147,1) | 115,9 (8,1 ms) | 234,7 (11,6 ms) |
| MTP-3 INT4 MSE de 25 puntos (este checkpoint) | 1,39 GiB | 0 GiB | 64K | 54,0 % (2,62) | 140,4 (133,7-160,5) | 116,1 (8,1 ms) | 230,0 (10,9 ms) |

## Requisitos de hardware

- VRAM del delta: 1,39 GiB para `model_extra_tensors.safetensors` (frente a 4,86 GiB en BF16), con un ahorro de 3,47 GiB de VRAM.
- GPU de 80 GB (A100, H800): 64K de contexto solo texto con 0 GiB de offload de expertos; requiere `--language-model-only`.
- GPU de 94-96 GB (H20 96GB, H100 NVL 94GB): 128K de contexto multimodal, liberando aproximadamente 65K tokens adicionales de caché KV en BF16.
- Memoria host: al menos 262 GiB de RAM activa (320-384 GiB recomendados) con offload de embeddings N-gram a CPU (95,37 GiB) y caché KV en host de 128 GiB; se puede reducir `--kv-offloading-size` proporcionalmente.
- No cabe en GPU de consumo: el modelo base completo no está dimensionado para tarjetas de 24-48 GB según los requisitos documentados.
- Despliegue: vLLM v0.35.0 con backend de offload de KV nativo, caché de prefijos, parser de razonamiento `qwen3`, tool parser `qwen3_coder` y configuración especulativa MTP con 3 tokens.
- Throughput medido en A100 80GB PCIe: 140,4 tok/s en tareas de código Python, 116,1 tok/s de TPOT p50 a concurrencia 1 y 230,0 tok/s a concurrencia 16 (10,9 ms de TPOT p50).

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Tamaño de tensores extra | Offload de expertos | Contexto en A100 80GB | Aceptación MTP-3 | Licencia |
|---|---|---|---:|---:|---:|---|
| Este checkpoint (MTP-3 INT4 MSE) | Delta INT4 W4A16 sobre base AutoRound | 1,39 GiB | 0 GiB | 64K | 54,0 % (2,62) | qwen-community-1.0 |
| MTP-3 INT4 RTN sin recorte | Delta INT4 W4A16 | 1,39 GiB | 0 GiB | 64K | 47,2 % (2,41) | qwen-community-1.0 |
| MTP-3 en BF16 | Pesos BF16 | 4,86 GiB | 5 GiB UVA | 128K | 53,7 % (2,61) | qwen-community-1.0 |
| `Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4` | Alternativa del mismo autor para 128K multimodal en 80 GB | No disponible | No disponible | 128K multimodal | No disponible | qwen-community-1.0 |

## Limitaciones y advertencias

- Es un checkpoint delta, no autónomo: requiere descargar `Intel/Qwen3.8-Flash-Next-W4A16-AutoRound` en la revisión `4c67bf686b7f7fd386bae6b07ab59e8ff1d5b897` y ensamblar una superposición (hardlink o copia) antes de servir.
- La cuantización solo afecta a los expertos MTP-3; cualquier diferencia de calidad respecto al modelo base proviene exclusivamente de esos tensores.
- La licencia `qwen-community-1.0` impone condiciones comunitarias que deben revisarse antes de uso comercial; el enlace de licencia apunta al repositorio `Qwen/Qwen3.8-Flash-Next`.
- Los requisitos de memoria host son elevados (262 GiB mínimo, 320-384 GiB recomendados); un aprovisionamiento insuficiente provoca fallos de arranque.
- El contexto de 64K en GPU de 80 GB exige `--language-model-only`, por lo que se pierde la capacidad multimodal en ese perfil.
- Los resultados de benchmarks proceden de una única configuración (A100 80GB PCIe, vLLM v0.35.0) y de un conjunto reducido de prompts (3 tareas fijas de código y `sharegpt` a concurrencia 1 y 16); no hay evaluación de calidad general (MMLU, GSM8K, HumanEval) en la información disponible.
- No se documentan sesgos, idiomas soportados ni tasas de alucinación; deben evaluarse empíricamente antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/nh567/Qwen3.8-Flash-Next-W4A16-AutoRound-MTP-INT4-MSE
- Modelo base: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Repositorio de código y scripts: https://github.com/walle2077/qwen38-flash-quant
- Mirror en ModelScope: https://modelscope.cn/models/QoHpKY/Qwen3.8-Flash-Next-W4A16-AutoRound-MTP-INT4-MSE
- Alternativa para 128K multimodal en 80 GB: https://huggingface.co/nh567/Qwen3.8-Flash-Next-W4A16-GDN8Calib-FP32-MTPW4
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Evidencias de benchmark: `evidence/a100_80gb_benchmarks.md` en el repositorio del modelo
- Checksums y procedencia: `SHA256SUMS` y `DERIVATION.txt` en el repositorio del modelo
