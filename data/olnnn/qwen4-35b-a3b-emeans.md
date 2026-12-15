# olnnn/Qwen4-35B-A3B-EMEANS

## Resumen

Qwen4-35B-A3B-EMEANS es una coleccion de cuantizaciones GGUF de tipo E-Means del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario olnnn. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 56,38 mil millones de parametros totales y 3 mil millones activos, con 256 expertos. Esta ficha se centra en la version cuantizada, que emplea tipos nativos de cuantizacion E-Means disenados para reducir el espacio en disco y escalar automaticamente entre VRAM y RAM en GPUs de consumo.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados de un modelo MoE de gran tamano que, segun la model card, pueden ejecutarse en GPUs de 12 GB y 24 GB con velocidades de generacion de entre 46 y 77 tokens por segundo, gracias a un motor personalizado (Roland Engine) y a un cabezal de decodificacion especulativa denominado LAD. La publicacion incluye ademas un drafter de 104 MB para decodificacion especulativa MTP.

La licencia es Apache 2.0 y el repositorio ocupa 175,9 GB, aunque cada archivo GGUF individual es mucho menor (entre 22,08 GiB y 33,23 GiB). El modelo esta etiquetado como conversacional y compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 56.378.232.736 (56,38B) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona 396K de contexto autoajustado en pruebas de rendimiento) |
| Tipos de cuantizacion | E-Means: EM-Q4 (4 bits uniforme), EM-Q6 (6 bits uniforme), EM-SMP (mixta Q3/Q4 + Q8 densa) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivos individuales) y safetensors para el drafter LAD |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts que contiene 256 expertos, con 56,38B de parametros totales y 3B activos por token. La cuantizacion E-Means preserva los 256 expertos intactos y utiliza tipos de cuantizacion nativos que requieren un motor especifico (Roland Engine v0.6.0), ya que no funcionan en llama.cpp estandar.

La publicacion incluye un componente adicional denominado LAD (Look-Ahead Drafter), un archivo safetensors de 104 MB que sustituye el cabezal MTP (Multi-Token Prediction) integrado del modelo base (blk.40). Este drafter permite decodificacion especulativa sin perdida de calidad, ya que todas las capas base (blk.0-39) permanecen identicas byte a byte y cada token propuesto se verifica contra los logits exactos del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento.
- Generacion de codigo, con resultados reportados de 95,7% en HumanEval y 90,2% en HumanEval+.
- Razonamiento matematico y resolucion de problemas (MBPP 88,1%).
- Decodificacion especulativa mediante el drafter LAD, que acelera la inferencia entre un 13,5% y un 70,1% segun el modelo y la GPU.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidad de ejecucion en GPUs de consumo mediante escalado automatico de VRAM/RAM.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar codigo, generar tests o revisar cambios, aprovechando su rendimiento en HumanEval (95,7%) y su capacidad de ejecucion en GPUs de 12 GB.
- Asistente de programacion local: con 22,08 GiB (EM-SMP) o 25,54 GiB (EM-Q4) y 396K de contexto autoajustado, puede gestionar conversaciones largas sobre bases de codigo extensas en una estacion de trabajo con GPU de consumo.
- Atencion al cliente automatizada: el modelo esta etiquetado como conversacional y soporta contexto largo, lo que permite gestionar conversaciones multi-turno con historial extenso.
- Razonamiento y resolucion de problemas matematicos: su rendimiento en MBPP (88,1%) lo hace adecuado para tareas de razonamiento estructurado y generacion de soluciones verificables.
- Despliegue en entornos con VRAM limitada: gracias a la cuantizacion mixta EM-SMP y al motor Roland Engine, puede ejecutarse en GPUs de 12 GB con velocidades de 69-71 tokens por segundo.
- Investigacion y evaluacion de tecnicas de cuantizacion: la publicacion incluye metricas detalladas de KLD (0,0525-0,1770) y acuerdo Top-1 (83,05%-90,80%) frente a BF16, lo que la convierte en referencia para estudiar el impacto de la cuantizacion en modelos MoE.
- Servidores de inferencia con GPU de 24 GB: en una NVIDIA L4, EM-SMP alcanza 77,46 tokens por segundo con el 100% de los pesos en VRAM.

## Benchmarks y rendimiento

La model card proporciona resultados de calidad y rendimiento. No se dispone de resultados de benchmarks estandar como MMLU o GSM8K en la informacion proporcionada.

Calidad frente a BF16 sin comprimir:

| Version | Mean KLD | Top-1 match | WikiText-2 PPL | HumanEval | HumanEval+ | MBPP |
|---|---|---|---|---|---|---|
| EM-Q4 | 0,1476 | 85,60% | No disponible | No disponible | No disponible | No disponible |
| EM-Q6 | 0,0525 | 90,80% | No disponible | No disponible | No disponible | No disponible |
| EM-SMP | 0,1770 | 83,05% | 7,980 | 95,7% | 90,2% | 88,1% |

Rendimiento en GPU de consumo (AMD RX 6700 XT, 12 GB, 384 GB/s, prompt de ~8.750 tokens, 256 tokens generados, KV q8_0):

| Modelo / Motor | Tamano en disco | Prefill (pp8k) | Sin MTP | MTP stock | LAD MTP | Aceleracion LAD |
|---|---|---|---|---|---|---|
| EM-SMP | 22,08 GiB | 640,8 t/s | 53,92 t/s | 58,23 t/s | 69,01 t/s (71,32 think) | +28,0% (+32,3% think) |
| EM-Q4 | 25,54 GiB | 572,1 t/s | 47,02 t/s | 48,27 t/s | 67,87 t/s | +44,3% |
| EM-Q6 | 33,23 GiB | 429,6-481,2 t/s | 31,72 t/s | 40,98 t/s | 48,65 t/s | +53,4% |
| Unsloth UD-IQ3_S (llama.cpp estandar) | 28,60 GB | 214,4 t/s | 20,27 t/s | 25,68 t/s | 30,04 t/s | +48,2% |

Rendimiento en GPU de 24 GB (NVIDIA L4, 300 GB/s, mismo prompt):

| Modelo / Motor | Tamano en disco | Ajuste VRAM | Prefill (pp8k) | Sin MTP | MTP stock | LAD MTP | Aceleracion LAD |
|---|---|---|---|---|---|---|---|
| EM-SMP | 22,08 GiB | 100% VRAM | 828,6-836,4 t/s | 45,53 t/s | 62,13 t/s | 77,46 t/s | +70,1% |
| EM-Q4 | 25,54 GiB | 87,4% VRAM | 297,0 t/s | 41,31 t/s | 41,01 t/s | 46,87 t/s | +13,5% |
| EM-Q6 | 33,23 GiB | 59,4% VRAM | 215,7 t/s | 34,60 t/s | 36,26 t/s | 38,58 t/s | +11,5% |
| Unsloth UD-IQ3_S | 28,60 GB | --cpu-moe | 164,4 t/s | 18,07 t/s | 18,21 t/s | No disponible | No disponible |

En contexto largo con LAD v5.1 en RX 6700 XT: 56,84 t/s a 32k_code y 51,91 t/s a 32k_prose.

## Requisitos de hardware

- VRAM estimada: entre 22,08 GiB (EM-SMP) y 33,23 GiB (EM-Q6) de pesos en disco; el ajuste efectivo en VRAM depende del motor y del contexto.
- GPU recomendadas: AMD RX 6700 XT (12 GB) y NVIDIA L4 (24 GB) son las probadas en la model card.
- Cabe en GPU de consumo: si, en GPUs de 12 GB con EM-SMP o EM-Q4 (con escalado automatico VRAM/RAM) y en GPUs de 24 GB con EM-SMP al 100% en VRAM.
- Opciones de despliegue: Roland Engine v0.6.0 (obligatorio para los tipos E-Means, con binarios precompilados para Windows y Linux en CUDA, ROCm y CPU). Los archivos GGUF estandar de Qwen4-35B-A3B pueden ejecutarse en llama.cpp estandar, pero los E-Means no.
- Latencia y throughput: 67,87-71,32 t/s en RX 6700 XT (12 GB) y 46,87-77,46 t/s en NVIDIA L4 (24 GB), segun la version cuantizada y el uso de LAD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EMEANS (EM-SMP) | 56,38B totales / 3B activos | 396K autoajustado (reportado) | 69,01-77,46 t/s con LAD; KLD 0,1770 | Apache 2.0 | GGUF + Roland Engine |
| Qwen4-35B-A3B-EMEANS (EM-Q4) | 56,38B totales / 3B activos | 396K autoajustado (reportado) | 67,87 t/s en 12 GB; KLD 0,1476 | Apache 2.0 | GGUF + Roland Engine |
| Qwen4-35B-A3B-EMEANS (EM-Q6) | 56,38B totales / 3B activos | 396K autoajustado (reportado) | 48,65 t/s en 12 GB; KLD 0,0525 | Apache 2.0 | GGUF + Roland Engine |
| Unsloth UD-IQ3_S (Qwen4-35B-A3B) | 56,38B totales / 3B activos | No disponible | 30,04 t/s en 12 GB con LAD; 20,27 t/s sin LAD | Apache 2.0 (heredada) | GGUF, llama.cpp estandar |
| Strata Balanced (Q4-Lite 0.1.75.1) | 56,38B totales / 3B activos | No disponible | 54,79 t/s en L4; 32,30 t/s en RX 6700 XT | No disponible | Formato no GGUF |

## Limitaciones y advertencias

- Los archivos GGUF E-Means no funcionan en llama.cpp estandar; requieren el motor Roland Engine v0.6.0, lo que anade una dependencia externa y limita la portabilidad.
- El repositorio ocupa 175,9 GB en total, aunque cada archivo individual es de 22-33 GiB; es necesario descargar solo la version deseada.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar que el modelo base Qwen4-35B-A3B mantenga la misma licencia.
- Los datos de rendimiento proceden de pruebas con prompts especificos (~8.750 tokens) y configuraciones concretas; el rendimiento real puede variar segun el hardware, el contexto y la carga.
- La cuantizacion EM-SMP presenta una fidelidad menor (KLD 0,1770, Top-1 83,05%) que EM-Q6 (KLD 0,0525, Top-1 90,80%), por lo que en tareas sensibles a la precision conviene usar la version de mayor calidad.
- No se dispone de informacion sobre soporte de tool calling, agentes o capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Roland Engine v0.6.0 (releases): https://github.com/olsn-bit/roland-engine/releases/tag/v0.6.0
- Archivo EM-Q4: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-Q4.gguf
- Archivo EM-Q6: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-Q6.gguf
- Archivo EM-SMP: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-SMP.gguf
- Drafter LAD: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/LAD/Qwen4-35B-A3B-LAD-v5.1.safetensors
- Script de parcheo LAD: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/LAD/patch_lad.py
