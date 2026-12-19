# thundron/Qwen4-35B-A3B-Megazord-Nano-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Nano-EXL3 es una cuantizacion agresiva del modelo multimodal Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La ficha la publica el usuario thundron y se distribuye en formato EXL3 `mul1` para la libreria exllamav3, con un tamano de repositorio de 19,9 GB.

El objetivo de esta variante es reducir la huella activa de inferencia de los 114 GB en BF16 del modelo original hasta unos 11,0 GB (10,27 GiB) de backbone activo, manteniendo intactos los 256/256 expertos y las 40/40 capas. Para ello combina cuantizacion EXL3 de 4,0 bpw en el tronco denso, asignacion mixta `HERO+w2` de 1,84 bpw promedio en los expertos enrutados, una tabla PLE externa comprimida con HayateQuant a 3,0 bpw (8,00 GB en disco, 0 GB en RAM residente) y los pesos de vision/video en BF16 sin tocar (893,2 MB).

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de 35B en equipos de 12-16 GB de VRAM o memoria unificada (Apple Silicon, Strix Halo, GPUs NVIDIA/AMD/Intel), con soporte declarado para Metal, Vulkan nativo (Zig) y CUDA/ExLlamaV3, lo que amplia drasticamente el rango de hardware capaz de servir el modelo en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (texto + vision + video) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 `mul1`: 4,0 bpw en tronco denso; 1,84 bpw promedio en expertos enrutados (16x3,0 bpw HERO + 32x2,5 bpw + 48x2,0 bpw + 160x1,5 bpw); PLE externa HayateQuant 3,0 bpw; vision/video en BF16 sin cuantizar |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 `mul1`) + `.hple` (PLE externa HayateQuant) + `vision.safetensors` (BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas y 256 expertos enrutados por capa, mas un modulo de vision/video (`model.visual.*`) con 333 tensores ViT. Esta variante no reentrena el modelo: es una cuantizacion post-entrenamiento construida localmente con `zord-engine`, un cuantizador propio que implementa Viterbi Trellis EXL3 `mul1` junto con Hessian LDLQ.

El esquema de cuantizacion es mixto y por bloques. El tronco denso (`dense.safetensors`, 3,55 GB) empaqueta 250 proyecciones lineales grandes a 4,0 bpw EXL3 `mul1`, con un SQNR medio declarado de 22,24 dB; embeddings, `lm_head`, normas, routers y pesos de Hyper-Connection se mantienen en BF16. Los expertos enrutados (`routed_L00..39.safetensors`, 7,48 GB) usan asignacion `HERO+w2` Mixed-Bitrate con 16 expertos a 3,0 bpw, 32 a 2,5 bpw, 48 a 2,0 bpw y 160 a 1,5 bpw, calibrados con Hessian LDLQ compartido sobre `gate_up_proj` y Hadamard sobre `down_proj`. La tabla PLE de la capa 1 (40,96 GB en el original) se comprime 5,12x con HayateQuant a 3,0 bpw en un fichero `.hple` de 8,00 GB que se lee bajo demanda con `os.pread` y decodificacion SIMD en Zig, sin ocupar RAM residente.

## Capacidades

- Generacion de texto en cinco idiomas declarados: ingles, chino, ruso, italiano y frances.
- Razonamiento y modo de pensamiento (etiquetas think), segun los tags del modelo.
- Generacion de codigo, con resultados declarados de 79,27% Pass@1 en HumanEval+.
- Matematicas, con 93,0% de acierto declarado en GSM8K.
- Tool calling y function calling (tag `tool-calling`).
- Capacidades multimodales: comprension de imagen y de video multi-frame (pipeline `image-text-to-text`, tags `vision` y `video`).
- Soporte de agentes y razonamiento multi-paso (tag `reasoning`).
- Ejecucion en Apple Silicon Metal, Vulkan nativo (Zig) y CUDA/ExLlamaV3.

## Casos de uso

- Atencion al cliente automatizada en local: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, desplegado en un equipo de 16 GB de memoria unificada sin depender de la nube.
- Generacion de codigo en produccion: con 79,27% Pass@1 en HumanEval+ y soporte de function calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias en un servidor con GPU de 16 GB.
- Analisis de documentos con OCR y tablas: el modulo de vision en BF16 sin cuantizar permite extraer texto de capturas, leer graficos y tablas, util en flujos de digitalizacion de facturas o informes.
- Procesado de video multi-frame: las tareas de movimiento, secuencia y conteo declaradas al 100% en la comparativa permiten resumir clips cortos o detectar eventos en grabaciones de vigilancia o deportivas.
- Asistente de razonamiento matematico: con 93,0% en GSM8K, es adecuado para tutoria o resolucion de problemas aritmeticos en entornos educativos con hardware modesto.
- Despliegue en portatiles Apple Silicon: gracias a la PLE externa de 0 GB en RAM y al decodificador Metal nativo, puede ejecutarse en Mac con 16 GB de memoria unificada a unos 28,60 tok/s declarados.
- Evaluacion e investigacion de cuantizacion: el repositorio documenta el efecto de distintas asignaciones de bits por experto (Ultra, MaxShrink, Abliterated), lo que lo hace util como referencia para estudiar el compromiso calidad/huella en MoE.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card, con `max_new=512` y sin solapamiento de calibracion:

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial (referencia) | 114 GB | 38,00% (57/150) | 98,0% (98/100) | 85,98% (141/164) | 6,2% (2/32) | 62,5% (20/32) |
| Megazord-Ultra-MLX (4b/3b) | 23,9 GB | 42,67% (64/150) | 99,0% (99/100) | 84,76% (139/164) | 6,2% (2/32) | 65,6% (21/32) |
| Megazord-Ultra-Abliterated-MLX (4b/3b) | 23,6 GB | 40,67% (61/150) | 96,0% (96/100) | 86,59% (142/164) | 65,6% (21/32) | 90,6% (29/32) |
| Megazord-MaxShrink-MLX (3b/2b) | 20,8 GB | 40,00% (60/150) | 99,0% (99/100) | 85,37% (140/164) | 6,2% (2/32) | 75,0% (24/32) |
| Megazord-MaxShrink-Abliterated-MLX (3b/2b) | 21,0 GB | 38,00% (57/150) | 97,0% (97/100) | 84,76% (139/164) | 68,8% (22/32) | 87,5% (28/32) |
| Megazord-Nano-EXL3 (1,84b EXL3 + 4b denso) | 11,0 GB | 41,33% (62/150) | 93,0% (93/100) | 79,27% (130/164) | 3,1% (1/32) | 75,0% (24/32) |

Rendimiento multimodal declarado por el autor:

| Modelo | RAM activa | Imagen (8 tareas) | Video multi-frame (5 tareas) | Total (13 tareas) |
|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 114 GB | 75,0% (6/8) | 100,0% (5/5) | 84,6% (11/13) |
| Megazord-Nano-EXL3 | 11,0 GB | 75,0% (6/8) | 100,0% (5/5) | 84,6% (11/13) |
| Megazord-Nano-Abliterated-EXL3 | 11,0 GB | 87,5% (7/8) | 100,0% (5/5) | 92,3% (12/13) |

Velocidad declarada: 28,60 tok/s en `Nano-EXL3` con Metal nativo frente a 5,63 tok/s del BF16 oficial con streaming NVMe (5,1x mas rapido), con un RSS de proceso de aproximadamente 5,1 GiB.

## Requisitos de hardware

- VRAM/RAM activa estimada: 11,0 GB (10,27 GiB) de backbone activo, mas 8,00 GB en disco para la PLE externa `.hple` (0 GB residente en RAM) y 893,2 MB de pesos de vision/video.
- GPU recomendadas: Apple Silicon con 16 GB o mas de memoria unificada; AMD Strix Halo con 16 GB o mas; GPUs NVIDIA/AMD/Intel con 12-16 GB de VRAM o mas.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090, RTX 5080) usando la ruta CUDA/ExLlamaV3 o Vulkan nativo.
- Opciones de despliegue: `zord-engine` (Metal, Vulkan nativo en Zig, CUDA), ExLlamaV3 con EXL3 `mul1`; la PLE externa requiere el fichero `.hple` junto a los safetensors.
- Latencia y throughput: 28,60 tok/s declarados en Metal nativo; el BF16 oficial con streaming NVMe rinde 5,63 tok/s. No hay datos de throughput en CUDA ni en Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GSM8K | HumanEval+ | Licencia | Huella activa |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 35B MoE (3B activos) | no disponible | 38,00% | 98,0% | 85,98% | apache-2.0 | 114 GB |
| Megazord-Ultra-MLX (4b/3b) | 35B MoE (3B activos) | no disponible | 42,67% | 99,0% | 84,76% | apache-2.0 | 23,9 GB |
| Megazord-MaxShrink-MLX (3b/2b) | 35B MoE (3B activos) | no disponible | 40,00% | 99,0% | 85,37% | apache-2.0 | 20,8 GB |
| Megazord-Nano-EXL3 (esta ficha) | 35B MoE (3B activos) | no disponible | 41,33% | 93,0% | 79,27% | apache-2.0 | 11,0 GB |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados; las muestras son pequenas (n=150 en MMLU-Pro, n=100 en GSM8K) y con `max_new=512`, por lo que la varianza es alta.
- La cuantizacion a 1,84 bpw promedio en expertos y 4,0 bpw en tronco denso introduce perdida de calidad respecto al BF16, visible en HumanEval+ (79,27% frente a 85,98%) y GSM8K (93,0% frente a 98,0%).
- El JBB-Harm cae a 3,1% (1/32), muy por debajo de las variantes Abliterated (65,6-68,8%), lo que indica que el modelo conserva las salvaguardas del base pero tambien puede rechazar peticiones legitimas en contextos sensibles.
- La PLE externa `.hple` debe estar presente en disco; sin ella el modelo no puede ejecutarse correctamente. El acceso bajo demanda con `os.pread` puede penalizar en almacenamiento lento.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del modelo base sin verificarla.
- Solo se declaran cinco idiomas (en, zh, ru, it, fr); el espanol no figura entre ellos, por lo que la calidad en castellano no esta garantizada.
- El modelo base es multimodal y los pesos de vision/video no estan cuantizados, por lo que el consumo de memoria en tareas visuales puede superar los 11,0 GB declarados del backbone.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Nano-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del cuantizador `zord-engine`: https://github.com/thundron/zord-engine
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Nano-EXL3/resolve/main/assets/qwen4_megazord_benchmarks.png
- Imagen de multimodalidad y velocidad: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Nano-EXL3/resolve/main/assets/qwen4_megazord_multimodal_and_speed.png
