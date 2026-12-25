# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF

## Resumen

Qwen4-35B-A3B Pi-Agent v4 Mixed GGUF es una distribución cuantizada en formato GGUF de un modelo multimodal de arquitectura MoE (Mezcla de Expertos) derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario Yanyun233. El modelo resulta de la fusión en FP32 de tres linajes: la base Swift-Qwen4-35B-A3B de ukisai, el LoRA Pi-Agent v5.0 de jamesarslan y el LoRA Pi de AtomicChat (capa 39, proyecciones q/v), y posteriormente se cuantiza con precisión mixta e imatrix para su uso en llama.cpp, Strata, Ollama y LM Studio. El modelo está orientado a tareas de agente, function calling y razonamiento multimodal (entrada de imagen y texto).

El modelo se distribuye en dos variantes (Standard y Uncensored) y múltiples niveles de cuantización (IQ3_S, IQ4_XS, Q4_K_M, Q4_K_L, Q6_K), e incluye un proyector visual compartido en BF16 (mmproj) para entrada de imágenes. El repositorio ocupa 595,6 GB e incluye artefactos para varios runtimes (GGUF, MLX 4-bit y NVFP4), con más de 118.000 descargas y 8 likes. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia actual radica en que ofrece una alternativa de código abierto con capacidad de agentes y visión, cuantizada y optimizada para hardware de consumo (incluidos equipos con GPU de 8 GB y 32 GB de RAM mediante la ruta CPU/GPU de Strata), con rendimiento declarado en benchmarks de código, matemáticas, function calling y seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mezcla de Expertos), multimodal (visión-lenguaje) |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B (3B activos, según nombre del modelo; sin verificar) |
| Longitud de contexto | No disponible (los benchmarks usan hasta 81.920 tokens de salida máxima) |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q4_K_M, Q4_K_L, Q6_K (GGUF); MLX 4-bit; NVFP4 (Blackwell) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp/Strata/Ollama/LM Studio), MLX 4-bit, NVFP4 (Basalt) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Sobre esta base se aplicaron dos LoRA: Pi-Agent v5.0 de jamesarslan (revisión `7b44f1f1`) y Pi-LoRA de AtomicChat en la capa 39 sobre las proyecciones `q_proj` y `v_proj`. Además, se incorporó el linaje Swift-Qwen4-35B-A3B de ukisai. La fusión se realizó en FP32 antes de la cuantización para preservar la precisión numérica.

La cuantización emplea precisión mixta con tablas imatrix, lo que permite asignar distintos niveles de bits según la importancia de cada tensor. El modelo incluye un proyector visual compartido en BF16 (`mmproj`, 861 MiB) que habilita la entrada de imágenes. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en las etapas de ajuste. Las etiquetas del modelo indican que se trata de una variante «uncensored» (sin censura) en una de las dos ramas, lo que sugiere un ajuste orientado a reducir rechazos en las respuestas.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Generación de código (Python y otros lenguajes) con soporte de function calling.
- Razonamiento matemático y resolución de problemas complejos.
- Capacidad multimodal: entrada de imagen y texto (pipeline `image-text-to-text`), con proyector visual BF16.
- Soporte de tool calling / function calling, incluido el modo paralelo y multiple (evaluado en BFCL v3).
- Soporte de agentes y razonamiento multi-paso, con adaptador de harness (`harness-adapter`).
- Capacidades multilingües limitadas a chino e inglés.
- Modo de pensamiento («thinking») con etiquetas think, configurable (los benchmarks de IFEval indican `thinking=none`).
- Variante «uncensored» con menor tasa de rechazo en respuestas.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (los benchmarks usan hasta 81.920 tokens) y function calling para consultar APIs internas, lo que permite construir agentes de soporte que resuelven incidencias sin intervención humana.
- Generación de código en producción: soporta function calling y puede integrarse en pipelines de CI/CD para generar parches, tests o documentación, con un rendimiento declarado de 88,4 % en HumanEval+ y 53,14 % en LiveCodeBench v6.
- Agentes de automatización de tareas: gracias al soporte de agentes multi-paso y al adaptador de harness, puede orquestar llamadas a herramientas en secuencias largas, como la extracción de datos de formularios o la ejecución de flujos RPA.
- Análisis de imágenes con texto: el proyector visual BF16 permite describir capturas de pantalla, extraer texto de documentos escaneados o responder preguntas sobre diagramas técnicos.
- Razonamiento matemático y científico: con un 80,5 % en MATH-200 y un 85,86 % en GPQA-Diamond (declarado por el autor), es adecuado para asistencia en resolución de problemas cuantitativos y evaluación de hipótesis.
- Despliegue en hardware de consumo: la ruta Strata CPU/GPU permite ejecutar el modelo en equipos con GPU de 8 GB y 32 GB de RAM, lo que habilita prototipos de agentes locales sin infraestructura en la nube.
- Evaluación de modelos en investigación: las variantes Standard y Uncensored permiten comparar el efecto de la censura en el rendimiento de tareas de instrucción y function calling.

## Benchmarks y rendimiento

Los siguientes resultados han sido declarados por el autor del modelo (no verificados):

| Benchmark | Variante / Cuantización | Metrica | Valor |
|---|---|---|---|
| LiveCodeBench v6 (175, effort=high) | v5.0-Standard Q6_K | Pass@1 | 53,14 |
| LiveCodeBench v6 (175, effort=high) | v5.0-Uncensored Q4_K_M | Pass@1 | 50,86 |
| GPQA-Diamond (198, xhigh, max_tokens=81920, seed=42) | v5.0-Standard Q6_K | Accuracy | 85,86 |
| GPQA-Diamond (198, xhigh, max_tokens=81920, seed=42) | v5.0-Uncensored Q4_K_M | Accuracy | 85,35 |
| C-Eval (260, 52 asignaturas ZH, Q4_K_M) | v5.0-Standard Q4_K_M | Accuracy | 94,23 |
| MATH-200 (Q4_K_M) | v5.0-Standard Q4_K_M | Accuracy | 80,5 |
| BFCL v3 (400, parallel + parallel_multiple) | v5.0-Uncensored Q4_K_L / Q6_K | Accuracy | 91,5 |
| BFCL v3 (400, parallel + parallel_multiple) | v5.0-Standard IQ4_XS | Accuracy | 90,5 |
| IFEval (541 prompts, strict, thinking=none) | v5.0-Uncensored Q4_K_M | Prompt Strict | 80,96 |
| IFEval (541 prompts, strict, thinking=none) | v5.0-Standard Q6_K | Prompt Strict | 78,0 |
| HumanEval+ (164, EvalPlus) | v5.0-Standard Q6_K / Q4_K_L y Uncensored Q4_K_M / Q4_K_L | Pass@1 | 88,4 |

## Requisitos de hardware

- VRAM estimada: no se proporciona una cifra de VRAM en la información disponible. Los tamaños de disco de los archivos son: Q4_K_M aproximadamente 19,56 GB y la tabla PLE-Q4 externa 11,52 GB (unos 31,1 GB de descarga conjunta). El proyector visual BF16 ocupa 903 MB (861 MiB). Estos son tamaños en disco, no requisitos de VRAM.
- GPU recomendadas: no disponible de forma explícita. La documentación menciona una configuración probada con RTX 4060 Laptop de 8 GB y 32 GB de RAM usando la guía Strata CPU/GPU, y rutas para Linux con GPUs más grandes mediante llama.cpp/ROCm. También hay soporte para NVIDIA Blackwell con NVFP4.
- Cabe en GPU de consumo: sí, según la configuración probada con RTX 4060 Laptop de 8 GB y 32 GB de RAM, manteniendo los expertos residentes en RAM y la ruta de CPU.
- Opciones de despliegue: llama.cpp, Strata, Ollama, LM Studio, MLX (`mlx-lm` con soporte OXIL) y Basalt NVFP4 para Blackwell.
- Latencia y throughput: no disponible. La model card indica que la tabla de velocidad corresponde a una única configuración probada de v5-Uncensored Q4_K_M y no es una garantía para otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Pi-Agent v4 Mixed GGUF (este) | 35B totales / 3B activos (sin verificar) | No disponible | Ver tabla de benchmarks | Apache 2.0 | GGUF, MLX 4-bit, NVFP4 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (sin verificar) | No disponible | No disponible | No disponible | Pesos base en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos (sin verificar) | No disponible | No disponible | No disponible | Pesos en Hugging Face |
| jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA | LoRA sobre 35B-A3B | No disponible | No disponible | No disponible | LoRA en Hugging Face |

Los únicos datos de rendimiento comparables en la información disponible son los del propio modelo; no se han publicado resultados de benchmarks de los modelos alternativos en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un modelo ajustado en chino e inglés, puede presentar sesgos culturales propios de esos idiomas.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; los benchmarks declarados no eliminan la posibilidad de respuestas incorrectas, especialmente en dominios fuera de los datos de entrenamiento.
- Limitaciones de contexto e idioma: solo se declara soporte para chino e inglés; no hay datos sobre el resto de idiomas. La longitud de contexto no está documentada y los benchmarks usan hasta 81.920 tokens de salida máxima, pero no se especifica el contexto total.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución con atribución. No se indican restricciones adicionales en la información disponible.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`). La cuantización introduce degradación de precisión; las variantes Q4_K_M y Q4_K_L muestran ligeras diferencias de rendimiento respecto a Q6_K. El tamaño del repositorio (595,6 GB) y la necesidad de descargar la tabla PLE externa (11,52 GB) pueden complicar el despliegue. La variante «uncensored» puede requerir filtrado adicional en aplicaciones comerciales sensibles.

## Enlaces

- [Hugging Face: Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF](https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF)
- [Repositorio v5-Mixed-GGUF relacionado](https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF)
- [Proyecto GitHub: qwen4-ultra-pi-agent](https://github.com/YanYunCY/qwen4-ultra-pi-agent)
- [Guía Windows (Strata CPU/GPU)](https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/WINDOWS.md)
- [Guía de runtimes (llama.cpp / ROCm)](https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/RUNTIME.md)
- [Script de preparación Strata v5](https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF/blob/main/scripts/prepare_strata_v5.py)
- [Tabla PLE-Q4 externa (strata-engine)](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/be0314cb8e869650794a139c336a62af475ec561/Qwen4-35B-A3B-PLE-Q4.gguf?download=true)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [LoRA jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA](https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA)
- [LoRA AtomicChat/Qwen4-35B-A3B-Pi-LoRA](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA)
- [Modelo base ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
