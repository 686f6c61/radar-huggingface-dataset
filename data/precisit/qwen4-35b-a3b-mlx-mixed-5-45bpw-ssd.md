# precisit/Qwen4-35B-A3B-MLX-Mixed-5.45bpw-SSD

## Resumen
Qwen4-35B-A3B-MLX-Mixed-5.45bpw-SSD es una cuantización mixta de precisión del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario precisit y orientada a Apple Silicon. El artefacto combina pesos cuantizados de forma heterogénea (4, 5 y 6 bits según la sensibilidad de cada módulo, más capas en 8 bits) con la torre de visión intacta en BF16, y una tabla de embeddings n-grama almacenada en SSD y transmitida por streaming desde NVMe.

El modelo es multimodal (image-text-to-text) de arquitectura MoE con atención híbrida (DeltaNet + atención dispersa con indexer), y está empaquetado para caber en un Mac de 32 GB: 22,50 GiB de RAM cargada, 39,64 GiB de descarga en 9 shards y 5,45 bits por parámetro sobre 35,48 mil millones de parámetros cargados. Es relevante ahora porque demuestra que un MoE great de ~35B activa 3B puede ejecutarse íntegro en memoria unificada de consumo con contexto de 48K (límite de GPU por defecto) o 128K (con límite elevado), sin swap, a costa de leer una tabla n-grama desde SSD.

La licencia es Apache-2.0, heredada del modelo base, y la librería de ejecución es mlx-vlm con soporte de qwen4_moe y ple_storage.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (DeltaNet + atención dispersa con indexer) con torre de visión; arquitectura Qwen4 MoE |
| Parametros totales | 56,82 mil millones en el checkpoint completo (35,48B de lenguaje + visión cargados, 20,48B de tabla n-grama en SSD, 0,86B de pesos MTP) |
| Parametros activos | A3B según nomenclatura del modelo base (el detalle de expertos activos no está desglosado en la información disponible) |
| Longitud de contexto | Hasta 128K (evaluado y verificado con 0 swapouts con límite de memoria elevado; 48K con el límite por defecto de 24,96 GiB) |
| Tipos de cuantizacion | Mezcla afín de precisión mixta: 4@128 (25 módulos), 4@64 (17), 5@64 (83), 6@64 (76), 8@32 (141), 8@64 (194) y 6@32 para la tabla n-grama en SSD (128 shards); torre de visión y routers en BF16 |
| Idiomas soportados | No disponible (la model card no lista idiomas; el tokenizador y plantilla de chat son los de Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, 42.565.685.568 bytes), cuantización para MLX; librería mlx / mlx-vlm |

## Arquitectura y entrenamiento
El artefacto es una cuantización, no un modelo entrenado desde cero. Parte de Qwen/Qwen4-35B-A3B en la revisión c93e56b88723044caa5fb44d752795e41f7a0cc8. La asignación de bits se hizo con SegKGB, un método de decisión O(1-layer) sobre el modelo completo en BF16 que combina minimax RDO multi-eje (inglés, código y matemáticas) con ponderación por margen de decisión (β = 1.0). Se cuantificaron 664 módulos de lenguaje y se dejó sin cuantizar toda la torre de visión (333 tensores, 446,6M de parámetros), los routers MoE y gates de expertos compartidos, in_proj_a e in_proj_b de DeltaNet, el indexer de atención dispersa, normas y conv1d. La tabla n-grama (6@32 afín, 16,69 GiB, 128 shards) se transmite desde SSD por NVMe y produce una diferencia máxima de logits de 0,0 respecto a la versión residente.

No se han publicado en la información disponible datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset ni si se empleó RLHF o DPO). El repo incluye archivos alternativos (config.resident.json e index.resident.json) para cargar los ~39,2 GiB completos en RAM si se prefiere prescindir del streaming.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla de chat Qwen y control de esfuerzo de razonamiento (reasoning_effort) y modo thinking (etiquetas think de Qwen).
- Comprensión de imágenes (pipeline image-text-to-text) mediante la torre de visión BF16 sin degradación de cuantización.
- Razonamiento avanzado y resolución de problemas de matemáticas y ciencias (evaluado en GPQA-Diamond, MATH-500 niveles 4-5 y HumanEval+).
- Generación y completado de código, con soporte de tool calling verificado (12/12 en la evaluación del autor).
- Capacidad multilingüe: no disponible explícitamente; depende del modelo base Qwen4-35B-A3B.
- Ejecución en memoria unificada de Apple Silicon con hasta 128K de contexto mediante streaming SSD-PLE.
- Decodificación con pesos MTP incluidos en el checkpoint (0,86B) aunque no detallados en uso.
- Identidad de tokenizador verificada con 20/20 en la evaluación del autor.

## Casos de uso
- Asistente local multimodal en Mac de 32 GB: el modelo carga en 22,50 GiB y permite analizar fotos con prompts de texto y razonamiento, sin depender de la nube, gracias a la torre de visión intacta y al contexto de 32K-48K en una máquina de consumo.
- Atención al cliente con contexto largo: con 32K a 40 tok/s en un M6 de 32 GB, el modelo mantiene conversaciones multi-turno extensas (políticas, historiales, documentos adjuntos) con 0 swapouts, adecuado para despliegues en puesto de trabajo o sucursal.
- Análisis documental y de capturas en pipelines de oficina: al soportar image-text-to-text, se puede emplear para extraer campos de facturas o formularios escaneados y luego resumir o validar con el modo de razonamiento.
- Generación de código asistida en entornos de desarrollo: la puntuación de 143/164 en HumanEval+ y el tool calling verificado permiten integrarlo como autocompletador o revisor local en flujos de CI/CD sin exponer código a servicios externos.
- Investigación en eficiencia de cuantización: es un caso de estudio reproducido (KL 0,04792 vs Unsloth 0,05013) para evaluar asignación de bits por sensibilidad sobre arquitecturas MoE y atención híbrida.
- Despliegue en portátiles para trabajo de campo o entornos aislados: el streaming SSD-PLE permite usar el modelo completo con 128K de contexto en Mac de 32 GB con límite de memoria elevado, sin conexión, aplicable a auditoría o respuesta en emergencias.
- Evaluación comparativa de cuantizaciones MLX: el repo incluye resultados de 482 preguntas y de inferencia por longitudes de contexto, útil para equipos que calibran trade-offs entre memoria, velocidad y fidelidad.

## Benchmarks y rendimiento
Evaluación determinista con `precisit_eval_v3` sobre 482 preguntas (strict8k, reasoning_effort="low", greedy, temperature=0.0):

| Métrica | Este modelo (5.45 bpw) | Unsloth 4-bit | Qwen4-35B-A3B BF16 |
|---|---|---|---|
| Triad total | 396/482 (77,27%) | 401/482 (76,76%) | 403/482 (78,28%) |
| GPQA-Diamond | 153/198 (77,27%) | 75,76% | 78,28% |
| MATH-500 L4–5 | 100/120 (83,33%) | 85,83% | 86,67% |
| HumanEval+ | 143/164 (87,20%) | 90,24% | 87,80% |
| Tool-Call | 12/12 | no disponible | no disponible |
| Tokenizer identity | 20/20 | no disponible | no disponible |
| KL divergence (32K, 4 dominios) | 0,04792 (91,66% top-1) | 0,05013 (91,67% top-1) | referencia |

Rendimiento medido (tok/s) en Apple Silicon:

| Plataforma | 1K | 32K | 48K | 64K | 128K |
|---|---|---|---|---|---|
| M6 32 GB (límite 24,96 GiB) | 40,0 | 28,4 (24,25 GiB) | 19,1 (24,74 GiB) | OOM | no ejecuta |
| M6 32 GB (límite 28 GiB) | no disponible | no disponible | no disponible | 20,4 (25,17 GiB) | 14,5 (27,20 GiB) |
| M5 Max 128 GB | 80,8 (23,51 GiB) | no disponible | no disponible | 52,6 (25,32 GiB) | 40,4 (27,25 GiB) |

Nota de arranque en frío: la primera respuesta tras un inicio en frío es un 12-24% más lenta mientras la caché de página del sistema operativo calienta los shards n-grama del SSD; después no hay penalización medible a 1K.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: 22,50 GiB cargados por defecto (SSD-PLE); 23,39 GiB de pico a 1K en M6 32 GB; 24,25 GiB a 32K; 24,74 GiB a 48K; 25,17 GiB a 64K y 27,20 GiB a 128K con límite elevado. En modo residente completo, ~39,2 GiB cargados.
- GPU recomendadas: Apple Silicon en exclusiva (librería MLX); no es ejecutable en GPU NVIDIA/AMD por el formato y la librería. Verificado en Apple M6 32 GB y Apple M5 Max 128 GB.
- ¿Cabe en GPU de consumo?: sí, en Mac de 32 GB (hasta 48K con el límite por defecto, 64K-128K con iogpu.wired_limit_mb=28672). La descarga requiere 39,64 GiB en disco (9 shards) y, además, espacio para los shards de la tabla n-grama en SSD.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`); requiere mlx 0.33.0 y mlx-vlm 0.8.6 o superior con soporte de qwen4_moe y ple_storage. Antes del arreglo de descriptores de fichero (mlx-vlm PR #3096) hay que ejecutar `ulimit -n 4096`. No está preparado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: desde 14,5 tok/s (128K en M6 32 GB con límite elevado) hasta 80,8 tok/s (1K en M5 Max 128 GB); 40,0 tok/s a 1K y 28,4 tok/s a 32K en M6 32 GB.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento Triad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Mixed-5.45bpw-SSD | 56,82B totales (35,48B cargados; A3B activa) | Hasta 128K | 396/482; KL 0,04792 | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B en BF16 | ~35B (A3B) | Hasta 128K | 403/482 | Apache 2.0 | Hugging Face, todos los frameworks |
| Cuantización Unsloth 4-bit | No disponible | Hasta 128K | 401/482; KL 0,05013 | Apache 2.0 | Hugging Face |
| Modelo de ~30-35B activo 3B alternativo | No disponible | No disponible | No disponible | No disponible | No disponible |

El artefacto de precisit gana en fidelidad medida por KL (0,04792 frente a 0,05013 de Unsloth 4-bit) y en ocupación de RAM cargada (22,50 GiB frente a 32,51 GiB de Unsloth con su tabla en memoria o 21,77 GiB con tabla en SSD), pero Unsloth obtiene puntuaciones superiores en MATH-500 (85,83% frente a 83,33%) y HumanEval+ (90,24% frente a 87,20%) con un bpw en memoria ligeramente inferior (5,27 frente a 5,45).

## Limitaciones y advertencias
- El streaming de la tabla n-grama desde SSD añade un coste de latencia de arranque en frío del 12-24% en la primera respuesta; conviene calentar la caché de página antes de cargas de producción.
- El modelo solo funciona en Apple Silicon con MLX y requiere versiones específicas de mlx-vlm; no hay paquetes GGUF, ONNX ni soporte para placas NVIDIA.
- Con el límite por defecto de 24,96 GiB en un Mac de 32 GB, el contexto de 64K provoca OOM; es imprescindible elevar iogpu.wired_limit_mb a 28672 para superar 48K.
- Los benchmarks son del propio autor con su conjunto `precisit_eval_v3` y no comparables directamente con MMLU u otras suites públicas; la evaluación es de tamaño reducido (482 preguntas) y con reasoning_effort="low".
- Riesgo de alucinación inherente a modelos de lenguaje: el modo de razonamiento puede producir justificaciones plausibles pero incorrectas; conviene verificar salidas en dominios críticos.
- No hay información sobre idiomas soportados ni sobre sesgos del modelo base; la ficha no puede garantizar el rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial con atribución y aviso de cambios, pero debe respetarse la licencia del modelo base y conservar los avisos de copyright.
- La distribución del artefacto exige ~39,64 GiB de disco y un SSD NVMe con suficiente ancho de banda para el streaming de los 128 shards; en discos lentos el rendimiento se degradará.
- Los pesos n-grama y MTP (0,86B) no están incluidos en el cómputo de 5,45 bpw y los recuentos de parámetros no están verificados oficialmente, según advierte el propio repo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-5.45bpw-SSD
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hoja de datos PDF del autor: qwen4-fact-sheet.pdf (incluida en el repositorio)
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR de mlx-vlm sobre descriptores de fichero para PLE: mlx-vlm PR #3096 (referenciado en la model card)
- Documentación de MLX: https://github.com/ml-explore/mlx
