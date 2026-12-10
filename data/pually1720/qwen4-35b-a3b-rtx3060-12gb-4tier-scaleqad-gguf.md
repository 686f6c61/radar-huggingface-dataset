# pually1720/Qwen4-35B-A3B-RTX3060-12GB-4Tier-ScaleQAD-GGUF

## Resumen

Qwen4-35B-A3B-RTX3060-12GB-4Tier-ScaleQAD-GGUF es una compilación GGUF especializada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario pually1720. Su objetivo es permitir la ejecución de un modelo MoE de gran tamaño en GPUs consumer con 12 GB de VRAM, concretamente una RTX 3060 de 12 GB combinada con 32 GB de RAM del sistema, manteniendo activos los 256 expertos del modelo original sin poda selectiva (REAP). Para lograrlo, el autor redistribuye cada experto en cuatro niveles de ancho y precisión distintos según su frecuencia de uso y contribución.

La innovación principal es una cuantización denominada ScaleQAD (Quantization-Aware Distillation a escala), aplicada durante 200 pasos sobre el modelo base, complementada con un núcleo denso en FP32 y una ortogonalización MeJA de las proyecciones del núcleo denso. Según la model card, esta recuperación reduce la perplejidad en WikiText-2 de 14,70 a 12,13 y mejora la validación de esquemas de tool calling de 3/5 a 5/5. El resultado es un archivo GGUF de 7,54 GiB que ocupa 6,76 GiB en GPU y permite servir tres contextos paralelos de 128K tokens (384K totales) con KV cache cuantizada en q4_0.

Es relevante porque demuestra una vía para desplegar arquitecturas MoE de gran escala en hardware de gama media mediante cuantización asimétrica por experto y un parche específico de llama.cpp. La licencia es Apache 2.0 y los idiomas declarados son inglés, japonés y multilingüe. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con componentes SSM/GDN, según los nombres de tensores de la model card |
| Parametros totales | 15.040.096.128 (dato real de safetensors); la model card cita 35B-A3B en el nombre del modelo base |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 128K por secuencia; 384K totales con 3 paralelos (128K × 3) |
| Tipos de cuantizacion | GGUF con 4 niveles MoE: Q4_K, Q3_K, Q3_K y Q4_0; núcleo denso en Q8_0, Q6_K, Q5_K y F16; KV cache q4_0 |
| Idiomas soportados | en, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo principal de 7,54 GiB) + archivo complementario engram IQ4_NL de 10,73 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos por capa. La compilación de pually1720 reorganiza esos expertos en cuatro niveles: Tier 1 (20 expertos, d_ff=512, Q4_K), Tier 2 (26 expertos, d_ff=512, Q3_K), Tier 3 (48 expertos, d_ff=256 al 50% mediante SVD/ranking de activaciones, Q3_K) y Tier 4 (162 expertos, d_ff=64, Q4_0). Ningún experto se elimina: los 256 slots de routing permanecen activos. El núcleo denso se mantiene en precisiones altas (Q8_0, Q6_K, Q5_K, F16) y los routers MoE en F16.

El proceso de recuperación consistió en 200 pasos de ScaleQAD sobre 2.176,6M parámetros (67,6M de escalas de superbloque FP32 y 2.109,0M de pesos maestros del núcleo denso en FP32 bajo autocast BF16), usando logits Top-64 cacheados de un profesor BF16 de 67 GiB. Se aplicó ortogonalización de media de entrada MeJA (ecuación 2) en 80 proyecciones del núcleo denso, con residual de ortogonalidad de ~1,1e-7, homeostasis KL de dos niveles y supresión de fugas de chino simplificado en japonés sobre 7.598 token IDs. La pérdida creativa KL bajó de 0,8017 a 0,3705 (-53,8%), la pérdida ancla KL de 0,6904 a 0,0124 (-98,2%) y la fuga de chino de 0,00417 a 0,00163. Los 480 tensores de expertos y 413/413 tensores del núcleo denso se reinsertaron en el GGUF sin bytes adicionales.

Requiere un parche personalizado de llama.cpp (b13016) incluido en el repositorio, con kernels CUDA verificados mediante compute-sanitizer (0 errores en prefill y decode).

## Capacidades

- Generación de texto conversacional y creativo, con especial énfasis en prosa y lógica en japonés.
- Tool calling y validación de esquemas estructurados: la model card reporta 5/5 en routing de herramientas individuales (imagen, vídeo, música).
- Llamada paralela a múltiples herramientas en un solo turno (Fast Agent Mode con enable_thinking=False).
- Razonamiento multi-paso orientado a agentes creativos.
- Generación multilingüe con inglés, japonés y otros idiomas; supresión específica de fugas de chino simplificado en salidas japonesas.
- Capacidad de contexto largo: hasta 128K tokens por secuencia y 384K agregados en 3 paralelos.
- Componentes SSM/GDN (estado recurrente) además de atención, según los nombres de tensores presentes en la model card.
- No se documentan capacidades de visión, audio ni modo thinking explícito más allá de la referencia a enable_thinking=False.

## Casos de uso

- Agente creativo local en estación de trabajo con RTX 3060 12 GB: el modelo cabe en GPU con 0,60 GiB de margen y permite generar letras, guiones y borradores en japonés e inglés sin depender de la nube, manteniendo los 256 expertos activos.
- Asistente de tool calling en pipelines de automatización: la validación de esquemas 5/5 y el soporte de llamadas paralelas permiten orquestar herramientas de imagen, vídeo y música en un solo turno desde un servidor llama.cpp.
- Servicio de chat multi-turno con contexto largo: los 128K tokens por secuencia (384K en 3 paralelos) permiten mantener conversaciones extensas o analizar documentos largos con KV cache cuantizada en q4_0.
- Generación de contenido en japonés con control de calidad lingüística: la supresión de fugas de chino simplificado sobre 7.598 token IDs lo hace adecuado para publicaciones dirigidas a audiencias japonesas.
- Evaluación e investigación de técnicas de cuantización MoE: el repositorio incluye el parche, el script de build y el log de evaluación, lo que permite reproducir el pipeline ScaleQAD y comparar con el baseline PTQ.
- Despliegue en Windows con CUDA sm_86: el script build_windows_rtx3060.ps1 automatiza clonado, parcheo y compilación para estaciones con RTX 3060.
- Prototipado de agentes multi-herramienta en hardware de gama media: la combinación de modelo en GPU (6,76 GiB) y tabla engram en RAM permite ejecutar agentes complejos sin GPU de datacenter.

## Benchmarks y rendimiento

| Metrica | 4-Tier PTQ Baseline | 4-Tier ScaleQAD (este modelo) |
|---|---|---|
| Perplejidad WikiText-2 EN (16 chunks) | 14,6995 | 12,1277 (-2,57 PPL) |
| Routing de herramienta individual y validación de esquema | 3/5 | 5/5 (req_ok=True) |
| Llamada paralela multi-herramienta (Fast Agent Mode) | no disponible | PASS |
| Pureza de letras en japonés (0 fugas de chino simplificado) | no disponible | PASS |
| Seguridad de memoria CUDA (compute-sanitizer) | no disponible | 0 errores |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,45 GiB totales en llama-server con 3 paralelos de 128K, KV cache q4_0 y batch 256/ubatch 64. Desglose: modelo 6,76 GiB (expertos 4,96 GiB + núcleo denso 1,80 GiB), KV + indexador DSA 2,64 GiB, estado recurrente GDN 0,18 GiB, buffer de cómputo 0,87 GiB.
- Margen de seguridad: +0,60 GiB sobre 12 GB en Windows (tras restar ~0,95 GiB de SO/CUDA).
- GPU recomendada: RTX 3060 12 GB (sm_86) con 32 GB de RAM del sistema; el parche está verificado para esta configuración.
- Cabe en GPU consumer de 12 GB; no se documentan requisitos para otras GPU.
- Archivo complementario obligatorio: Qwen4-35B-A3B-engram-IQ4_NL.gguf (10,73 GiB) en RAM del sistema, cargado con --ple y offload de per_layer_token_embd y token_embd.weight a CPU.
- Opciones de despliegue: llama.cpp b13016 con parche personalizado (incluido), llama-server con flags --kv-unified -c 393216 --parallel 3 -ctk q4_0 -ctv q4_0 -fa on -b 256 -ub 64.
- Latencia y throughput: no disponibles; la model card solo confirma PASS en el test de 3 paralelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-RTX3060-12GB-4Tier-ScaleQAD (este) | 15.040.096.128 (safetensors); nombre 35B-A3B | 128K por secuencia, 384K en 3 paralelos | Apache 2.0 | GGUF en Hugging Face, requiere parche de llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B según nombre | no disponible | no disponible | Hugging Face |
| Alternativas de cuantización GGUF estándar para MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Requiere un parche personalizado de llama.cpp (b13016); no funciona con builds estándar sin aplicar el parche incluido.
- Depende de un archivo complementario engram IQ4_NL de 10,73 GiB en RAM del sistema; sin él el despliegue no es completo.
- El tamaño real en safetensors (15.040.096.128 parámetros) no coincide con la nomenclatura 35B-A3B del nombre del modelo; conviene verificar la arquitectura y el número de parámetros activos antes de usarlo en producción.
- La cuantización agresiva de los expertos Tier 3 (d_ff reducido al 50%) y Tier 4 (d_ff=64) puede degradar tareas que dependan de expertos de cola larga, aunque se mantengan activos.
- La recuperación ScaleQAD se entrenó principalmente para routing de herramientas creativas y pureza del japonés; el rendimiento en otras tareas no está documentado.
- Riesgo de alucinación no cuantificado: no hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados.
- Idiomas declarados limitados a inglés, japonés y multilingüe; no se detalla la cobertura del resto de idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el parche y los scripts incluidos deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente.
- La model card incluye una nota de alcance honesta que queda truncada en la información disponible; no se puede confirmar el alcance completo declarado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/pually1720/Qwen4-35B-A3B-RTX3060-12GB-4Tier-ScaleQAD-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base citado: c93e56b88723
- Archivos incluidos en el repositorio: Qwen4-35B-A3B-256-RTX3060-CreativeAgent-ScaleQAD.gguf, phase3_04_patch_custom_llamacpp.py, build_windows_rtx3060.ps1, eval_scaleqad_final.json
- Archivo complementario: Qwen4-35B-A3B-engram-IQ4_NL.gguf (referenciado en la model card, no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
