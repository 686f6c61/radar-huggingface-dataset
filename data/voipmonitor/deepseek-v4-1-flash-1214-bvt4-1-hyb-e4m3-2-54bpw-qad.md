# voipmonitor/DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD

## Resumen

`voipmonitor/DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD` es un checkpoint cuantizado de los pesos de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un modelo MoE multimodal de DeepSeek AI distribuido bajo licencia MIT. La cuantización la firma el usuario voipmonitor (Martin Vit, vinculado a Local Inference Lab) aplicando el códec BVT v4.1 en su variante HYB-E4M3 con un bitrate efectivo declarado de 2,54 bpw para los expertos enrutados.

La ficha describe un repositorio de 394,3 GB con 80 shards de expertos en TP=2, tablas cuantizadas de trellis y un overlay QAD (`model-qad-merged.safetensors`) generado con destilación on-policy de 1.000 pasos sobre 32 GPU. No es un checkpoint listo para `from_pretrained` clásico: requiere compilarse con la pila FLARE (>= 0.8.0) o usarse el core precompilado publicado aparte.

Es relevante para investigadores e ingenieros de inferencia que quieran ejecutar el modelo base sobre GPUs Blackwell (SM120) con KV cache íntegramente en VRAM y throughput de decodificación elevado, a cambio de un pipeline de despliegue propio y no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (modelo base `deepseek_v41`) con codificación de pesos BVT v4.1 HYB-E4M3 y `trellismx` en expertos enrutados |
| Parametros totales | no disponible (el recuento del Hub aparece sin verificar y no debe inferirse de él) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como límite oficial; la model card reporta benchmarks de prefill a 8K, 32K y 128K |
| Tipos de cuantizacion | BVT v4.1 HYB-E4M3 (`hyb_n32k64`, `hash_msb_d2`, `P1_8K_D2`), 2,5400 bpw efectivos en expertos MoE, `tp_degree = 2`, suelo R200 (0% R150) |
| Idiomas soportados | no disponible (tag de idioma del proyecto base: `en`; el benchmark Polyglot Code Suite cubre Python, Rust, C++, Go, TypeScript, Java, SQL y Bash) |
| Licencia | MIT |
| Formato de pesos | safetensors (`trellismx_bvt4_hyb_n32k64_tp2/layer-{000..039}-rank-{0,1}.safetensors`, `model-qad-merged.safetensors`, `model-1214-nonexpert.safetensors` y shards `model-00001` a `model-00048`); metadatos en `bvt_manifest.json` y `config.json` |
| Pipeline | image-text-to-text (texto, visión e imagen-texto) |
| Biblioteca declarada | transformers |
| Tamano de repo | 394,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura `deepseek_v41` de DeepSeek, un MoE multimodal con torre de visión, `DSpark-7` ballot head y tablas Engram en los pesos no-experto. Sobre ella, esta publicación aplica una cuantización post-entrenamiento PTQ con calibración EidoCal-PTQ y después un refinamiento QAD (quantization-aware distillation) Symmetric-KL v2.2 durante 1.000 pasos con destilación on-policy en 32 GPU, «continuous-only» y sin re-codificación discreta del trellis. El ajuste usa `compress_kv_grad=true`, que según el autor repara el cuello de botella del candidato/KV de DSA en la capa 20, y reporta «0 train-to-serve drift».

Los expertos enrutados se almacenan en 40 capas × 2 rangos (TP=2, 80 shards, 172,6 GB) con escalas FP16 por fila; el resto de pesos (normas, enrutadores, expertos compartidos, proyecciones de atención y compresor KV de DSA, torre de visión, ballot head y tablas Engram) permanecen en el fichero no-experto. El codebook HYB-E4M3 `hyb_n32k64` tiene hash SHA-256 declarado `40a285275c54999379474637b900bf8081a1001f2f65405637095329caec1a49`. El conjunto se complementa con `bvt_manifest.json`, que fija el contrato del códec, por lo que es imprescindible respetar ese manifiesto. No se proporcionan en la información disponible datos sobre volumen de tokens de preentrenamiento, composición del dataset ni uso de RLHF/DPO por parte del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (`conversational`) con soporte de entrada de imagen y texto (`image-text-to-text`).
- Generación de código: la model card reporta 8/8 pruebas superadas en un Polyglot Code Suite (Python, Rust, C++, Go, TypeScript, Java, SQL, Bash).
- Conservación de distribución de activaciones frente al profesor en muestras OOD: KLD 0,02711, Top-1 93,33%, PPL 3,865 frente a los 3,876 del profesor.
- Prefill de contexto largo, con mediciones a 8K, 32K y 128K tokens.
- Recuperación de atención dispersa: recall Top-512 de DSA en 8 capas a 32K de 0,8589.
- Decodificación especulativa mediante MTP-7 durante el servicio compilado.
- Capacidad de visión, por la presencia de torre de visión en los pesos no-experto.
- Soporte de tool calling, agentes y modo razonamiento: no disponible (la model card no lo declara).

## Casos de uso

- Investigación en cuantización extrema: el repositorio ofrece pesos pre-export y el overlay QAD para reproducir análisis de KLD/Top-1/PPL frente al profesor o probar variantes de calibración y sidecars propios, con las métricas de referencia ya documentadas.
- Despliegue de inferencia de contexto largo en estación de trabajo Blackwell: con dos RTX PRO 6000 y el core FLARE compilado se declara un KV cache de 8.548.608 tokens en VRAM, adecuado para cargas de análisis de documentos extensos o sesiones codificadas de gran duración.
- Codificación interactiva de baja latencia: el autor mide 486,8–496,7 tok/s de media y hasta 705,4 tok/s de pico en una tarea interactiva tipo Tetris, escenario razonable para asistentes de edición en el IDE.
- Serving batch de alta concurrencia: la decodificación calibrada a `C=32` alcanza 2.152,7 tok/s, útil en un endpoint interno con muchas sesiones concurrentes y presupuesto de VRAM ajustado por la cuantización a 2,54 bpw.
- Auditoría de calidad post-cuantización en CI: el Polyglot Code Suite de 8 lenguajes sirve como batería de regresión que ejecuta el core y verifica que la cuantización no degrada tareas de programación.
- Prellenado de prompts largos en pipelines de evaluación: con 29.028–32.146 tok/s de prefill en frío, es viable procesar corpus de 128K en 4,13 s para tareas de clasificación o evaluación offline sobre documentos completos.
- Base para builds personalizados: al tratarse de pesos crudos con sidecars y manifiesto, se pueden aplicar técnicas de steering o recompilar el core con ajustes de rank/TP sin partir del modelo original de ~0,5 TB.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Live OOD-15 KLD | 0,02711 |
| Live OOD-15 Top-1 | 93,33% |
| Live OOD-15 TV95 | 0,05097 |
| Live OOD-15 PPL (modelo / profesor) | 3,865 / 3,876 |
| `code_python` KLD / `code_rust` KLD | 0,01257 / 0,01992 |
| Prefill 2K `ref_1214` KLD (TP2 / TP4 nativo) | 0,09242 / 0,08410 |
| Prefill 8K `ref_1214` KLD (TP2 / TP4 nativo) | 0,09674 / 0,08605 |
| Prefill 8K Top-1 (TP4 nativo) | 90,35% |
| DSA Top-512 recall (8 capas, 32K) | 0,8589 (+5,17 pp frente a 2,45 bpw Run A) |
| Polyglot Code Suite | 8/8 |
| Decode 0K con C=1 / 4 / 8 / 16 / 32 | 321,7 / 751,7 / 1.087,5 / 1.514,0 / 2.152,7 tok/s |
| Prefill en frío 8K / 32K / 128K | 29.028 / 32.146 / 31.857 tok/s (4,13 s a 128K) |
| Codificación interactiva (Tetris), AVG / MAX | 486,8–496,7 / 687,9–705,4 tok/s |
| KV cache en VRAM | 8.548.608 tokens (2,00× frente a 2,60 bpw anterior) |

Todas las cifras proceden del autor y se miden sobre el kernel compilado (`flare v0.8.0`, `miss=0`, 2× RTX PRO 6000 Blackwell Workstation 600W, TP=2, MTP-7, C=32). Son métricas de calidad frente al profesor y de rendimiento de serving, no resultados de benchmarks estándar (MMLU, GSM8K, HumanEval). No se han publicado resultados de benchmarks convencionales en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 394,3 GB en disco; los expertos suman 172,6 GB en 80 shards, y el resto corresponde a pesos no-experto, overlay QAD, torre de visión y metadatos.
- La VRAM de inferencia real depende del core compilado, no solo del peso en disco: el autor documenta un KV cache de 8.548.608 tokens en VRAM con 2× RTX PRO 6000 Blackwell Workstation de 600 W. No se indica la VRAM total del nodo de pruebas, y no debe inferirse a partir del tamaño del repo.
- GPU objetivo: Blackwell SM120 (RTX PRO 6000 Blackwell). El tag `blackwell` y el nombre del megakernel `gb202-tp2-dcp2` circunscriben el soporte al segmento profesional SM120; no hay evidencia de ejecución sobre A100, H100 ni RTX 4090.
- No se declara compatibilidad con GPU de consumo, ni con hoja de ruta de backends tipo llama.cpp, Ollama o TGI.
- Runtimes: `flare >= 0.8.0` (`NVIDIA/hyperflare-inference@v0.8.0`) con soporte de overlay indexado; la compilación usa la pila BVT v4.1 (`local-inference-lab/bvt@feat/v4.1`), el megakernel `b12x` (`local-inference-lab/flashinfer#1006`) y el cargador de recetas `hyperflare-blackwell-recipes#939`.
- Para uso listo para arrancar sin compilar, el autor remite al core precompilado `local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE`.
- Latencia y throughput: ver la tabla de benchmarks; no hay cifras para otras configuraciones de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/licencia | Estado |
|---|---|---|---|---|
| `voipmonitor/DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD` | no disponible | no disponible (sin límite declarado) | safetensors cuantizado BVT, MIT | publicado (0 descargas) |
| `local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT4.1-HYB-E4M3-2.54bpw-QAD-FLARE` | mismo base | no disponible | core FLARE compilado, MIT | publicado |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (base) | no disponible | no disponible | safetensors sin cuantizar, MIT | publicado |
| Variante 2,60 bpw BVT (referencia citada en la model card) | no disponible | no disponible | safetensors, MIT | citado como punto de comparación interno |

No se dispone de datos de otros modelos comparables de DeepSeek AI o de terceros en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es directamente ejecutable con `AutoModelForCausalLM.from_pretrained`: requiere `flare >= 0.8.0` con soporte de overlay indexado o el core FLARE precompilado. Los shards de expertos están en formato BVT v4.1 y no se leen con librerías estándar.
- La cuantización a 2,54 bpw introduce degradación: se mide un KLD de 0,0924 en prefill 2K y 0,0967 en 8K frente a 0,0841 y 0,0861 en TP4 nativo, y el recall DSA Top-512 a 32K baja a 0,8589.
- El codebook y el manifiesto BVT (`bvt_manifest.json`, SHA-256 `40a285...caec1a49`) son un contrato cerrado: cualquier versión de runtime que no los valide se desactiva silenciosamente. El protocolo de fallo de estas cargas no se explica en la model card.
- Calidad de código fino, alucinación y errores factuales no se han evaluado de forma independiente; solo existe el conjunto de pruebas del autor.
- Cobertura multilingüe: el pipeline tag de idiomas del Hub no declara idiomas; no se puede confirmar el funcionamiento fuera de inglés o de los lenguajes de programación probados. El servidor web Marvell junto a una base de dat
