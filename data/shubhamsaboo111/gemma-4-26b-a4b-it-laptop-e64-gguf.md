# shubhamsaboo111/gemma-4-26B-A4B-it-laptop-E64-GGUF

## Resumen

Gemma 4 26B-A4B Laptop Edition es una variante comprimida del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por el usuario shubhamsaboo111 en Hugging Face. Se trata de un ejercicio de cirugía de mezcla de expertos (MoE surgery) que reduce los expertos enrutados de 128 a 64 en las 30 capas del decodificador, aplicando selección de supervivientes mediante REAP con contraste de dominio y fusión de expertos por consenso de signos TIES. El resultado es un modelo de 14.382B parámetros totales (frente a los 25.806B del original), una reducción del 44,3%, manteniendo intacto el tronco denso compartido y la torre de visión.

El objetivo declarado es que el modelo quepa en un portátil con 16 GB de memoria unificada a cuantización de 4 bits incluyendo una ventana de contexto de 32K. Según las estimaciones del autor, los pesos Q4_K_M ocuparían 8,33 GB y el pico de RAM con contexto de 32K se situaría entre 9,62 y 9,96 GB, dejando margen sobre los aproximadamente 11,5 GB utilizables en macOS sobre Apple Silicon. El modelo conserva la clase arquitectónica `Gemma4ForConditionalGeneration`, con visión multimodal y `top_k_experts = 8`.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión de MoE reproducible (REAP más TIES) aplicada a un modelo de Google; por otro, advierte de que se trata de una publicación de terceros con muy poca tracción (5 descargas, 0 likes en el momento de la consulta) y cuyos benchmarks proceden exclusivamente del propio autor, sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Gemma4ForConditionalGeneration`), 30 capas de decodificador (25 deslizantes + 5 globales K=V), 64 expertos enrutados por capa tras la cirugía, `top_k_experts = 8`, MLP denso compartido de 535,3M parámetros, torre de visión ViT de 27 capas y 572,8M parámetros |
| Parametros totales | 14.382B (medido en safetensors: 13.808.740.766) |
| Parametros activos | 3.8171B por token (aproximadamente constante respecto al base) |
| Longitud de contexto | 32K (ventana soportada según el autor; caché KV FP16 de 0,55-0,88 GB) |
| Tipos de cuantizacion | GGUF (Q4_K_M estimado en 8,33 GB), MLX 4-bit (g64), BF16 |
| Idiomas soportados | Inglés (`en`) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (transformers), MLX |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con 30 capas de decodificador, de las cuales 25 usan atención deslizante y 5 usan atención global con K=V compartido, lo que da una caché KV híbrida compacta de proporción 5:1. El modelo base tiene 128 expertos enrutados por capa con `top_k = 8`; esta variante los reduce uniformemente a 64 en todas las capas. El MLP denso compartido (intermediate = 2112, 535,3M parámetros) y la torre de visión (ViT de 27 capas, 572,8M parámetros) se mantienen intactos, por lo que la capacidad multimodal sigue operativa. El router conserva `proj bias=False`.

El proceso de compresión consistió en una campaña de 25 experimentos (Exp 0 a Exp 24) ejecutada sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB. La receta ganadora (Exp 15) combina una selección de expertos supervivientes mediante REAP con contraste de dominio y amortiguación de frecuencia (85% código y herramientas, 15% ancla general, α = 0,75) con fusión de expertos por consenso de signos TIES (`merge_strategy=ties`, `merge_strength=0.35`, `min_similarity=0.25`, `ties_density=0.50`). Según el autor, la fusión TIES superó al descarte puro de REAP (75,00% frente a 45,83-62,50% en pass@1 de código) manteniendo los parámetros activos prácticamente constantes. No se realizó un reentrenamiento completo posterior a la cirugía; la model card no documenta fine-tuning adicional más allá del proceso de fusión.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en inglés.
- Generación de código: la suite de evaluación del autor incluye 24 tareas de Python en sandbox, con un 75,00% de pass@1 reportado.
- Uso nativo de herramientas (tool calling / function calling) compatible con MCP y BFCL: 100,00% en 32 casos según el autor.
- Razonamiento multimodal imagen-texto gracias a la torre ViT conservada (pipeline `image-text-to-text`).
- Modo de pensamiento controlable mediante `enable_thinking` (las evaluaciones se ejecutaron con `enable_thinking=False`).
- Compatibilidad de despliegue sin `trust_remote_code` en transformers >= 5.10.1, llama.cpp, Ollama, mlx-vlm y vLLM.
- Capacidades multilingües limitadas: la model card solo declara inglés.
- Posibilidad de eliminar la torre de visión con `--strip_vision`, reduciendo el modelo a 13,81B parámetros.

## Casos de uso

- Asistente de código en portátil: con pesos Q4_K_M de 8,33 GB y un pico de RAM de 9,62-9,96 GB con contexto de 32K, el modelo puede ejecutarse en un MacBook de 16 GB mediante mlx-vlm u Ollama para autocompletado, refactorización y explicación de código sin conexión.
- Agente de herramientas local: su compatibilidad nativa con MCP y BFCL permite construir agentes que invoquen APIs (ficheros, git, SQL, calendario) en entornos de desarrollo sin depender de la nube, con la ventaja de privacidad que supone ejecutar en local.
- Automatización de tareas DevOps en estación de trabajo: los benchmarks del autor cubren espacios de nombres como `k8s_*`, `stripe_*`, `terraform_*` y `datadog_*`, lo que sugiere su uso para generar manifiestos, scripts de infraestructura y llamadas a APIs de operaciones.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos en un flujo image-text-to-text.
- Prototipado e investigación en compresión de MoE: sirve como referencia reproducible de la receta REAP + TIES para estudiar el equilibrio entre reducción de parámetros y retención de capacidad.
- Evaluación de asistentes conversacionales multi-turno: su ventana de 32K y su caché KV compacta permiten mantener conversaciones largas en hardware de consumo, útil para pruebas de usabilidad y demos.
- Despliegue en el borde con vLLM o llama.cpp: para servicios internos de baja concurrencia donde el coste de GPU dedicada no está justificado.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden del autor y de su propia suite de evaluación con fuga cero verificada criptográficamente. No hay validación independiente.

| Metrica (suite rapida bloqueada) | Base E=128 (Exp 0) | TIESMerge E=64 (Exp 15) | TIES E=72 (Exp 22) |
|---|---:|---:|---:|
| Pass@1 en codigo (24 tareas Python en sandbox) | 70,83% (17/24) | 75,00% (18/24) | 70,83% (17/24) |
| Herramientas MCP/BFCL nativas (32 casos) | 96,88% (31/32) | 100,00% (32/32) | 100,00% (32/32) |
| Media codigo + herramientas (50/50) | 83,85% | 87,50% | 85,42% |
| Puntuacion compuesta (retencion normalizada) | 85,47% (84,14% bruto) | 84,21% (98,53% ret.) | 83,08% (97,20% ret.) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16 medida en GPU: 28,94 GB para la variante E=64 (frente a 51,79 GB del base), según medición del autor en RTX PRO 6000 de 96 GB.
- Pesos estimados en Q4_K_M: 8,33 GB (E=64) y 9,13 GB (E=72).
- Pico de RAM estimado con Q4 + caché KV de 32K + 0,75 GB de buffer: 9,62-9,96 GB (E=64) y 10,43-10,76 GB (E=72).
- Cabe en portátiles con 16 GB de memoria unificada (Apple Silicon macOS, ~11,5 GB utilizables); el modelo base no cabría (16,05-16,39 GB estimados, OOM).
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, RTX PRO 6000 96 GB. Para cuantización 4-bit, GPU de consumo con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090) son suficientes.
- Opciones de despliegue: transformers >= 5.10.1, llama.cpp (GGUF), Ollama, mlx-vlm (Apple Silicon) y vLLM, sin `trust_remote_code`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Gemma 4 26B-A4B Laptop Edition (E=64) | 14,382B | 3,8171B | 32K | Apache 2.0 | Hugging Face (5 descargas) |
| `google/gemma-4-26B-A4B-it` (base) | 25,806B | 3,8225B | 32K | Apache 2.0 | Hugging Face (oficial, sin gating) |
| Gemma 4 26B-A4B Laptop Edition (E=72, Exp 22) | 15,810B | 3,8178B | 32K | Apache 2.0 | Hugging Face (misma cuenta) |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Publicación de terceros con tracción mínima (5 descargas, 0 likes): no hay validación independiente de los benchmarks ni de la receta de compresión.
- Los benchmarks proceden exclusivamente del autor y de su propia suite, no de evaluaciones estándar como MMLU o HumanEval.
- El modelo solo declara inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los modelos de lenguaje y agravado por la compresión de expertos, que puede degradar capacidades no cubiertas por la selección de dominio (85% código y herramientas, 15% ancla general).
- La reducción de expertos puede afectar a tareas de conocimiento general y razonamiento no relacionadas con código o tool calling; la retención compuesta reportada es del 98,53%, pero sobre una suite sesgada hacia código y herramientas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base de Google antes de un uso comercial a gran escala.
- El modelo base está fechado en 2026 y la información pública disponible es escasa; la compatibilidad futura con versiones de transformers, llama.cpp o vLLM no está garantizada.
- La estimación de tamaño en Q4_K_M es analítica, no una medición real del GGUF publicado; el peso efectivo puede diferir.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/shubhamsaboo111/gemma-4-26B-A4B-it-laptop-E64-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Auditoría de verificación citada en la model card: `docs/verification_audit.md` (ruta interna del repositorio, no se proporciona URL directa)
- Script de evaluación citado: `eval/eval_harness.py` (ruta interna del repositorio, no se proporciona URL directa)
