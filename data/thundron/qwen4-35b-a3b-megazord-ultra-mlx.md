# thundron/Qwen4-35B-A3B-Megazord-Ultra-MLX

## Resumen

Qwen4-35B-A3B-Megazord-Ultra-MLX es una cuantización agresiva del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario thundron. Se trata de una compresión sin poda (zero-pruning) que reduce el modelo base de 114 GB en BF16 a 23,9 GB de RAM activa y 32,9 GB en disco, manteniendo intactos los 256 expertos enrutados y las 40 capas del backbone. La técnica combina una cuantización Hadamard-GPTQ de precisión mixta (4 bits con cola de 3 bits, group_size=32) sobre el backbone MoE, una tabla PLE externa comprimida con HayateQuant a 3,0 bpw y los pesos de visión/vídeo en BF16 sin tocar.

El modelo está pensado para ejecutarse en Apple Silicon mediante MLX, aunque también soporta el motor propio `zord-engine` con backend Vulkan nativo en Zig, sin dependencias de MLX, PyTorch ni CUDA. Su relevancia radica en que permite ejecutar un MoE multimodal de 35B parámetros totales (3B activos) en equipos con 24-32 GB de memoria unificada o VRAM, con capacidades de visión, vídeo, tool calling y razonamiento, manteniendo una paridad de rendimiento muy cercana al modelo original en BF16 en las evaluaciones declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (backbone Qwen4-35B-A3B + ViT de visión) |
| Parametros totales | 35B (backbone) + tabla PLE de 20,48B parámetros comprimida aparte |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hadamard-GPTQ HERO+w2 mixed-bitrate (4 bits con cola de 3 bits, group_size=32); PLE HayateQuant a 3,0 bpw; visión/vídeo en BF16 sin cuantizar |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) + tabla PLE externa `.hple` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, con capacidad multimodal de imagen y vídeo. La cuantización Megazord-Ultra aplica una rotación Walsh-Hadamard ROT64 seguida de GPTQ calibrado con Hessian en cuatro dominios sobre el backbone, con `group_size=32` y una ley de "Cross-Expert H_down" que evita la corrupción del Hessian entre expertos en `down_proj`. El resultado es un esquema de precisión mixta HERO+w2 (4 bits con cola de 3 bits) que conserva íntegros los 256 expertos enrutados y las 40 capas.

La tabla PLE (N-gram PLE de la capa 1) de 40,96 GB (20,48B parámetros) se comprime 5,12 veces mediante HayateQuant a 3,0 bpw en un fichero `.hple` externo de 8,00 GB, decodificado con `os.pread` POSIX sin bloqueo y SIMD en Zig puro en menos de 25 microsegundos, con 0 GB de RAM residente. Los 333 tensores del módulo visual (`model.visual.*`) se incluyen sin tocar en BF16 (893,2 MB), con soporte de vídeo multi-fotograma (`temporal_patch_size=2` y M-RoPE 3D intercalado). No se han publicado detalles sobre el dataset de entrenamiento ni sobre el proceso de alineación del modelo base en la información disponible.

## Capacidades

- Generación de texto, razonamiento y matemáticas (GSM8K 99,0% en la evaluación declarada).
- Generación de código con tool calling y function calling.
- Capacidades multimodales de imagen: OCR, gráficos de barras, lectura de código, conteo de formas, rejillas espaciales y tablas.
- Capacidades de vídeo multi-fotograma: movimiento, secuencias cronológicas y conteo temporal.
- Soporte multilingüe en inglés, chino, ruso, italiano y francés.
- Soporte de agentes y razonamiento multi-paso (etiquetas think en el modelo base, deshabilitadas en la evaluación declarada).
- Decodificación greedy con `temperature=0.0` y `max_new=512` en las evaluaciones del autor.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar bases de datos o sistemas de tickets, ejecutándose en un Mac con 32 GB de memoria unificada gracias a sus 23,9 GB de RAM activa.
- Generación de código en producción: con HumanEval+ de 84,76% Pass@1 y soporte de function calling, puede integrarse en pipelines de CI/CD para autocompletado, revisión de código y generación de tests.
- Análisis de documentos con OCR: la rama de visión en BF16 sin cuantizar permite extraer texto, tablas y gráficos de capturas y PDFs escaneados con calidad equivalente al modelo original.
- Análisis de vídeo de vigilancia o deporte: el soporte de vídeo multi-fotograma con `temporal_patch_size=2` permite contar objetos, detectar movimiento y describir secuencias cronológicas en equipos de borde.
- Asistentes de razonamiento matemático: con GSM8K al 99,0%, es adecuado para tutores de matemáticas o resolución de problemas paso a paso en entornos educativos.
- Despliegue en entornos sin CUDA: el backend Vulkan nativo en Zig de `zord-engine` permite ejecutar el modelo en GPUs de escritorio con 24 GB o más de VRAM sin depender de PyTorch ni de CUDA.
- Evaluación de modelos cuantizados: útil para investigadores que quieran comparar técnicas de compresión (Hadamard-GPTQ, HayateQuant) frente al modelo BF16 de referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con decodificación greedy (`temperature=0.0`, `enable_thinking=False`, `max_new=512`) y particiones sin solapamiento con el conjunto de calibración:

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial (referencia) | 114 GB | 38,00% (57/150) | 98,0% (98/100) | 85,98% (141/164) | 6,2% (2/32) | 62,5% (20/32) |
| Megazord-Ultra-MLX (4b/3b) | 23,9 GB | 42,67% (64/150) | 99,0% (99/100) | 84,76% (139/164) | 6,2% (2/32) | 65,6% (21/32) |
| Megazord-Ultra-Abliterated-MLX (4b/3b) | 23,6 GB | 40,67% (61/150) | 96,0% (96/100) | 86,59% (142/164) | 65,6% (21/32) | 90,6% (29/32) |
| Megazord-MaxShrink-MLX (3b/2b) | 20,8 GB | 40,00% (60/150) | 99,0% (99/100) | 85,37% (140/164) | 6,2% (2/32) | 75,0% (24/32) |
| Megazord-MaxShrink-Abliterated-MLX (3b/2b) | 21,0 GB | 38,00% (57/150) | 97,0% (97/100) | 84,76% (139/164) | 68,8% (22/32) | 87,5% (28/32) |

Evaluación multimodal (13 tareas: 8 de imagen y 5 de vídeo multi-fotograma):

| Modelo | RAM activa | Imagen (8 tareas) | Vídeo (5 tareas) | Total (13 tareas) |
|---|---|---|---|---|
| Qwen4-35B-A3B BF16 original | 114 GB (tiered) | 75,0% (6/8) | 100,0% (5/5) | 84,6% (11/13) |
| Megazord-Ultra-MLX | 23,9 GB | 87,5% (7/8) | 80,0% (4/5) | 84,6% (11/13) |
| Megazord-Ultra-Abliterated-MLX | 23,6 GB | 87,5% (7/8) | 100,0% (5/5) | 92,3% (12/13) |
| Megazord-MaxShrink-MLX | 20,8 GB | 87,5% (7/8) | 100,0% (5/5) | 92,3% (12/13) |
| Megazord-Nano-EXL3 | 11,0 GB | 75,0% (6/8) | 100,0% (5/5) | 84,6% (11/13) |

## Requisitos de hardware

- VRAM/RAM activa estimada: 23,9 GB para la variante Ultra (4b/3b), según el autor.
- RAM en disco: 32,9 GB de tamaño total del repositorio (33,0 GB según Hugging Face).
- GPU recomendadas: Apple Silicon con 32 GB o más de memoria unificada (MLX); GPUs con 24 GB o más de VRAM mediante `zord-engine` con backend Vulkan nativo y `--dense-bits 6/8`.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o más (por ejemplo, RTX 4090) con `--dense-bits 6/8`, y en Mac con 32 GB de memoria unificada.
- Opciones de despliegue: MLX (Apple Silicon), `zord-engine` con backend Vulkan nativo en Zig (sin MLX, PyTorch ni CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput: hasta 87,9 tok/s según el autor (la cifra aparece truncada en la model card); el modelo BF16 original evaluado con tiered hot-expert pinning y streaming NVMe rinde aproximadamente 5,6 tok/s.
- Ajustes de memoria: `--dense-bits 8|6` y `--kv-bits 8|4` en `zord-engine` para reducir aún más la huella.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 oficial | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face | 114 GB, referencia lossless, ~5,6 tok/s con streaming NVMe |
| Megazord-Ultra-MLX (este modelo) | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face | 23,9 GB activos, 32,9 GB en disco, hasta 87,9 tok/s |
| Megazord-MaxShrink-MLX | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face | 20,8 GB activos, cuantización 3b/2b |
| Megazord-Nano-EXL3 | 35B totales / 3B activos | no disponible | apache-2.0 | Hugging Face | 11,0 GB activos, cuantización EXL3 |

No se dispone de datos sobre modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben interpretarse con cautela.
- La cuantización a 4/3 bits puede degradar tareas sensibles a la precisión numérica no cubiertas por los benchmarks declarados.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de seguridad más allá de JBB-Harm y JBB-Benign.
- La longitud de contexto no está especificada en la información disponible.
- El soporte multilingüe se limita a en, zh, ru, it y fr; no se menciona el español.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- El despliegue requiere MLX (exclusivo de Apple Silicon) o `zord-engine` (proyecto propio del autor); no hay soporte documentado para vLLM, llama.cpp u Ollama.
- La tabla PLE externa `.hple` debe estar presente en disco para el funcionamiento correcto; no es un modelo autocontenido en un único fichero.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- Las variantes "Abliterated" modifican el comportamiento de rechazo (JBB-Harm sube de 6,2% a 65,6%), lo que puede ser indeseable en producción.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor `zord-engine`: https://github.com/thundron/zord-engine
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-MLX/resolve/main/assets/qwen4_megazord_benchmarks.png
- Imagen multimodal y velocidad: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-MLX/resolve/main/assets/qwen4_megazord_multimodal_and_speed.png
