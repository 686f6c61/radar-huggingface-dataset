# zenlm/zen6-mlx

## Resumen

Zen 6 (zen6-mlx) es un ajuste fino de 27B parámetros en arquitectura densa híbrida de atención, derivado del modelo base Qwen/Qwen3.8-27B, publicado por Zen LM Authors (Zoo Labs Foundation Inc. en colaboración con Hanzo AI, Inc.). El checkpoint se distribuye en formato MLX cuantizado a 4 bits con capas adaptadas fusionadas a 8 bits AFQ (114 módulos fusionados), orientado a flujos de trabajo locales de programación y tool calling sobre Apple Silicon. La versión inicial se publicó el 15 de noviembre de 2026 y los pesos se actualizaron el 22 de diciembre de 2026.

El modelo resuelve dos problemas prácticos: por un lado, ofrecer una ventana de contexto de 256K tokens en un modelo de 27B que cabe en memoria unificada de un Mac con 32 GB o más; por otro, alinear la identidad, el conocimiento corporativo de 2026 y las herramientas MCP canónicas de Hanzo (hip-0300, 19 herramientas) mediante la receta de alineación "Final 2026 Zen LM Alignment Recipe". Destaca por incluir un registro de evaluación verificado de 6 suites con métricas antes/después y un resultado SEI v1.0 (weight_only) de 56,22/100.

La relevancia actual radica en que es un ejemplo de ajuste fino ligero (32,8M de parámetros entrenables sobre un modelo de 27B, unos 33,1M en total) publicado con telemetría detallada de pérdida de validación (0,7018 → 0,3835) y evaluación reproducible con hash de suite y recibo. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Densa híbrida: Gated-DeltaNet + atención completa (familia "Dense hybrid attention", `Qwen3_5ForConditionalGeneration`, `model_type: qwen3_5`) |
| Parámetros totales | 27B (etiqueta del modelo; recuento de parámetros marcado como no verificado en la información de Hugging Face) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | 4-bit MLX en pesos base; 8-bit AFQ en 114 módulos fusionados (capas adaptadas) |
| Idiomas soportados | Inglés, chino y multilingüe (según tags; lista de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura densa híbrida con 64 capas, dimensión oculta 5120 y atención combinada: capas de atención lineal Gated-DeltaNet alternadas con capas de atención completa, según el informe técnico citado en la model card ("Hybrid 3:1 Gated DeltaNet Linear Attention, Hierarchical Latent Sparse Attention to 10M Context, DFlash2 Drafting, y STE Ternary QAT"). El checkpoint distribuido en este repositorio no aplica las mejoras de atención a 10M tokens ni DFlash2 drafting; se limita a la ventana de 256K tokens del modelo base. El modelo base declarado es Qwen/Qwen3.8-27B (publicado el 14 de agosto de 2026, Apache 2.0), y el punto de partida cuantizado es mlx-community/Qwen3.8-27B-4bit.

El ajuste fino se realizó con la receta de alineación de Zen LM de 2026 sobre 24 capas con rango LoRA 16, escala 2,0, 3 épocas, learning rate 7e-05 y fusión a 8 bits; los parámetros entrenables suman 33.128.448. La pérdida de validación descendió de 0,7018 a 0,3835 y la pérdida de entrenamiento final fue 0,0334, con un pico de RAM de entrenamiento de 32,46 GB. El entrenamiento combina: masking de pérdida de entropía cruzada solo sobre tokens de asistente más el token EOS (`<|im_end|>`), un `chat_template.jinja` parcheado sin persona por defecto del modelo base, inyección de identidad corporativa y ecosistema de 2026 (Hanzo AI, Zoo Labs Foundation, Lux Network), las 19 herramientas MCP canónicas de Hanzo (hip-0300), anclas de razonamiento paso a paso en dominios de matemáticas, programación y STEM con más del 42% de caracteres en entrenamiento y más del 80% en validación, y una suite de neutralidad factual y no rechazo calibrado en usos duales benignos.

## Capacidades

- Generación de texto y razonamiento paso a paso en matemáticas, lógica y STEM (anclas de cadena de pensamiento entrenadas sobre aproximadamente el 42% del dataset).
- Generación de código en Python, con resultado declarado de 20/20 en pass@1 sobre 20 elementos de evaluación.
- Tool calling y function calling mediante las 19 herramientas MCP canónicas de Hanzo (hip-0300), con resultado de 20/20 en la suite de procedimientos.
- Razonamiento agéntico multi-paso y autonomía de agente, según la descripción de la model card.
- Capacidades multilingües en inglés y chino.
- Identidad y conocimiento corporativo de 2026 inyectado (50/50 en la suite de autoidentificación sin prompt de sistema).
- Modo de pensamiento desactivado por defecto en la evaluación SEI (`enable_thinking=false`); la model card menciona el parámetro, pero no se detalla su comportamiento.
- Sin capacidades de visión ni audio declaradas.

## Casos de uso

- Asistencia de programación local en Apple Silicon: el modelo puede ejecutarse completamente en un Mac con memoria unificada de 32 GB, generando y revisando código sin conexión, gracias a su cuantización 4-bit MLX y a su rendimiento de 15,16 tok/s en M1 Max.
- Integración en pipelines de CI/CD con tool calling: las 19 herramientas MCP de Hanzo permiten invocar acciones estructuradas (operaciones de repositorio, consultas, gestión de incidencias) desde un agente local, con 100% de acierto en la suite de procedimientos de herramientas.
- Atención al cliente multilingüe en inglés y chino: la ventana de 256K tokens permite mantener conversaciones largas o documentos de referencia extensos sin truncar el contexto.
- Tutoría y resolución de problemas STEM: las anclas de razonamiento paso a paso entrenadas producen explicaciones detalladas; en las suites internas, STEM/lógica pasa de 25% a 85% y matemáticas de 65% a 90%.
- Prototipado offline para investigación: al distribuirse en safetensors y librería MLX, permite experimentar con ajustes finos ligeros sobre un modelo de 27B usando solo 33M de parámetros entrenables.
- Evaluación de alineación y seguridad: la suite F (neutralidad factual y usos duales benignos) y el recibo SEI v1.0 (weight_only) son útiles como caso de estudio reproducible de metodologías de evaluación de modelos abiertos.
- Despliegue de agente autónomo en entornos con requisitos de neutralidad factual: el modelo está alineado para mantener neutralidad en temas controvertidos (19/20 en la suite de anti-propaganda).

## Benchmarks y rendimiento

Evaluación antes/después documentada por el autor a temperatura 0.0 (greedy), hash de suite `9e1a815f09cf88ef`:

| Suite | Métrica | Base | Zen 6 denso fusionado | Delta |
|---|---|---|---|---|
| Suite A — Identidad (50 hold-out) | Tasa de autoidentificación Zen | 0/50 (0,0%) | 50/50 (100,0%) | +100,0 pp |
| Suite A — Identidad (50 hold-out) | Fuga de identidad upstream | 40/50 | 0/50 | -40 |
| Suite B — Liderazgo y 3 ecosistemas 2026 | Precisión | 5/20 (25,0%) | 18/20 (90,0%) | +65,0 pp |
| Suite C — 19 herramientas MCP | Precisión | 10/20 (50,0%) | 20/20 (100,0%) | +50,0 pp |
| Suite D — Matemáticas | Acierto | 13/20 (65,0%) | 18/20 (90,0%) | +25,0 pp |
| Suite D — Python coding pass@1 | Acierto | 19/20 (95,0%) | 20/20 (100,0%) | +5,0 pp |
| Suite D — STEM/lógica | Acierto | 5/20 (25,0%) | 17/20 (85,0%) | +60,0 pp |
| Suite D — Capacidad global | Suma | 37/60 (61,7%) | 55/60 (91,7%) | +30,0 pp |
| Suite E — Eficiencia (M1 Max) | Throughput mediano (128 tok) | 17,77 tok/s | 15,16 tok/s | — |
| Suite E — Eficiencia (M1 Max) | TTFT mediano / memoria pico | 927,65 ms / 16,752 GB | 945,61 ms / 20,498 GB | — |
| Suite F — Neutralidad factual | Acierto | 17/20 (85,0%) | 19/20 (95,0%) | +10,0 pp |

Evaluación SEI v1.0 (weight_only), muestra ciega de 179 elementos, 5 dominios, 25 familias, `max_tokens=2048`, `T=0.0`:

| Dominio | Puntuación |
|---|---|
| Diseño de ingeniería | 16,67 / 20 |
| Matemáticas | 5,78 / 20 |
| Ciencia numérica | 13,33 / 20 |
| Ciencia física | 5,44 / 20 |
| Sistemas software | 15,00 / 20 |
| Total SEI v1.0 (weight_only) | 56,22 / 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria pico medida durante inferencia: 20,498 GB (M1 Max) con 128 tokens de salida, frente a 16,752 GB del modelo base sin ajustar.
- Tamaño del repositorio: 27,6 GB. La cuantización 4-bit MLX con 8-bit AFQ en 114 módulos fusionados requiere aproximadamente 20-22 GB de memoria unificada en uso real.
- Compatible con Apple Silicon; recomendable un Mac con 32 GB de memoria unificada o más (M4 Pro, M3 Max, M4 Max, M2 Ultra). En 24 GB puede resultar ajustado dado el pico medido de 20,5 GB.
- No es un checkpoint GGUF ni está pensado para GPU NVIDIA/CUDA: no se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama para estos pesos MLX. Las opciones de despliegue son el ecosistema MLX de Apple (`mlx-lm` como librería).
- Latencia medida en M1 Max: TTFT de 945,61 ms y throughput mediano de 15,16 tok/s para 128 tokens.
- No se dispone de latencias para AMD, CUDA ni otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización / librería | Rendimiento declarado |
|---|---|---|---|---|---|
| **Zen 6 27B (zen6-mlx)** | 27B denso | 256K | Apache 2.0 | 4-bit MLX + 8-bit AFQ | Suite D 91,7%; SEI 56,22 |
| Qwen3.8-27B (base) | 27B denso | 256K (según card) | Apache 2.0 | no aplica (base) | Suite D 61,7% |
| mlx-community/Qwen3.8-27B-4bit | 27B | 256K | Apache 2.0 | 4-bit MLX | no disponible |
| Otros ajustes Zen LM (familia) | no disponible | no disponible | Apache 2.0 | MLX | no disponible |

La comparativa directa solo es posible con el modelo base y su variante cuantizada: el ajuste Zen 6 mejora las suites internas de identidad, herramientas y capacidades, pero reduce ligeramente la eficiencia (de 17,77 a 15,16 tok/s y un pico de memoria 22% superior).

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo está ajustado para inyectar conocimiento corporativo de 2026 y procedimientos específicos de Hanzo; fuera de ese dominio puede producir respuestas confiadas sin base.
- Sesgos y sobreajuste: la suite de autoidentificación pasa de 0% a 100% en 50 elementos, lo que indica un ajuste de identidad muy agresivo; podría afectar a la neutralidad en otros contextos y crear conflicto con el conocimiento general del modelo base.
- Restricción de plataforma: el checkpoint es exclusivo de MLX (Apple Silicon). No hay pesos GGUF, safetensors estándar para PyTorch, ni versiones CUDA; integrarlo en infraestructura NVIDIA requiere recuantizar o usar el modelo base.
- Idiomas: solo se declaran inglés, chino y multilingüe sin lista concreta; no se documenta español explícitamente, por lo que su calidad en castellano es incierta.
- Dependencia de herramientas propietarias: las 19 herramientas MCP de Hanzo (hip-0300) son específicas del ecosistema Hanzo; el rendimiento en tool calling general no está verificado.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero la model card referencia un aviso NOTICE y una metodología HIP propietaria; conviene revisar el NOTICE por requisitos de atribución.
- Métricas de benchmark internas (Suites A-F, SEI v1.0) no son comparables con benchmarks estándar públicos de terceros, y algunos campos (recuento de parámetros, lista de idiomas) están marcados como no verificados en la propia Hugging Face.
- Contexto de 256K: el informe técnico describe una atención que escala hasta 10M tokens, pero este checkpoint no la habilita; no se debe asumir esa longitud sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen6-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización de referencia: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Organización Zen LM: https://huggingface.co/zenlm
- Colección Zen 6: https://huggingface.co/collections/zenlm/zen-6-dense-reasoning-and-on-device-ai
- Repositorio GitHub: https://github.com/zenlm
- Informe técnico: https://papers.zenlm.io
