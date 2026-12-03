# orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4

## Resumen

Qwen3.8-Flash-Next-Uncensored-NVFP4 es una versión cuantizada y "abliterated" (sin censura) del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario orcarouter en Hugging Face. Se trata de un modelo de lenguaje y visión de tipo Mixture-of-Experts (MoE) con aproximadamente 180.000 millones de parámetros totales, derivado de la familia Qwen, y orientado a tareas de razonamiento, generación de código, function calling y comprensión de imágenes.

La particularidad de esta ficha es doble: por un lado, aplica una cuantización NVFP4 (formato de punto flotante de 4 bits de NVIDIA, con capas auxiliares en FP8) mediante compressed-tensors, lo que reduce drásticamente el espacio en disco (188,8 GB en el repositorio) y los requisitos de VRAM frente al modelo original en BF16. Por otro, incorpora una modificación de tipo "abliterated/uncensored" que elimina las capas de rechazo del modelo base, lo que lo hace relevante para equipos de red-teaming y evaluación de seguridad, pero problemático para despliegues comerciales convencionales.

El modelo está pensado para su uso con vLLM y transformers, soporta entradas de imagen y texto (pipeline image-text-to-text), y declara capacidades de razonamiento y function calling. Su acceso está restringido en Hugging Face (gated), por lo que es necesario aceptar las condiciones del autor antes de descargarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, con torre de visión (vision-language); etiquetada como qwen4_exp en los tags |
| Parámetros totales | 179.999.981.459 (~180 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4 bits) con capas FP8; formato compressed-tensors; tag "8-bit" |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), según los tags del repositorio (`moe`, `qwen4_exp`), e incluye un componente de visión que habilita el pipeline image-text-to-text. El modelo base es Qwen/Qwen3.8-Flash-Next, del que esta versión hereda la estructura y los pesos, pero con dos transformaciones: una cuantización post-entrenamiento a NVFP4 (con algunas capas en FP8) usando compressed-tensors, y una modificación de alineación de tipo abliteration que elimina la dirección de rechazo en el espacio de activaciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base, más allá de las capacidades declaradas (reasoning, function-calling). Tampoco se detalla la innovación técnica concreta del modelo base (por ejemplo, decodificación especulativa o atención lineal). La cuantización NVFP4 es en sí misma la innovación práctica de esta ficha: permite servir un modelo de 180 B en hardware con soporte de FP4 (como Blackwell) con una huella de memoria mucho menor que BF16.

## Capacidades

- Generación de texto y razonamiento multi-paso (tag `reasoning`).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, tag `vision-language`).
- Generación de código y matemáticas (capacidad heredada del modelo base Qwen, no verificada con benchmarks en esta ficha).
- Function calling / tool calling (tag `function-calling`).
- Uso en agentes y flujos multi-turno (tag `conversational`).
- Multilingüe limitado a inglés y chino (en, zh).
- Modo "sin censura" (abliterated/uncensored): responde a peticiones que el modelo base rechazaría, orientado a red-teaming.
- Compatible con endpoints (tag `endpoints_compatible`) y con vLLM.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el base rechaza, lo que facilita la construcción de conjuntos de pruebas adversarios y la evaluación de filtros de seguridad en pipelines propios.
- Atención al cliente automatizada en inglés y chino: con 180 B de parámetros y capacidades conversacionales, puede gestionar diálogos multi-turno, aunque la ventana de contexto no está documentada.
- Generación de código en producción: el soporte de function calling permite integrarlo en herramientas de autocompletado o agentes de CI/CD que invocan APIs y ejecutan tareas de refactorización.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios combinando visión y texto.
- Investigación sobre alineación: comparar las respuestas del modelo abliterated con las del base Qwen3.8-Flash-Next para estudiar cómo la eliminación de la dirección de rechazo afecta a la calidad y la seguridad.
- Despliegue en infraestructura con FP4: gracias a la cuantización NVFP4, puede servirse en GPUs Blackwell con menor VRAM que el modelo en BF16, útil para prototipos de agentes con visión.
- Evaluación de cuantización: sirve como caso de estudio para medir la degradación de un MoE de 180 B al pasar a 4 bits en tareas de razonamiento y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 188,8 GB en safetensors NVFP4/FP8; la inferencia requiere al menos esa cantidad de memoria, más overhead de KV cache y activaciones. No se dispone de una estimación oficial.
- GPU recomendadas: GPUs con soporte nativo de FP4 (familia NVIDIA Blackwell, como B200) para aprovechar la cuantización; en GPUs sin FP4 (A100, H100) el rendimiento puede degradarse o requerir de-cuantización.
- GPU de consumo: no cabe en GPUs de consumo típicas (RTX 4090 con 24 GB) por el tamaño del repositorio; se necesitaría un clúster multi-GPU o hardware de centro de datos.
- Opciones de despliegue: vLLM (soportado según tags), transformers; llama.cpp y Ollama no están declarados como compatibles con NVFP4/compressed-tensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4 | ~180 B (MoE) | no disponible | apache-2.0 | gated en HF | Cuantizado NVFP4, abliterated, visión |
| Qwen/Qwen3.8-Flash-Next (base) | ~180 B (MoE) | no disponible | apache-2.0 | HF | Modelo original, alineado, sin cuantizar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Al ser "uncensored/abliterated", el modelo puede generar contenido dañino, ilegal o sesgado; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación, especialmente en tareas de razonamiento y código, no cuantificado por benchmarks en esta ficha.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo base en BF16; no se han publicado evaluaciones de esa degradación.
- La licencia apache-2.0 permite uso comercial, pero el acceso está restringido (gated) y el uso de un modelo sin censura puede incumplir políticas de plataformas o normativas locales.
- No se documentan la longitud de contexto ni los parámetros activos, lo que dificulta planificar el despliegue.
- Requiere hardware con soporte FP4 para un rendimiento óptimo; en GPUs convencionales el coste de memoria y latencia puede ser prohibitivo.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
