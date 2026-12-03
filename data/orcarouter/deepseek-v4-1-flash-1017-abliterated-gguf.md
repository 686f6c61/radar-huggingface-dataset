# orcarouter/DeepSeek-V4.1-Flash-1017-abliterated-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-GGUF es una compilación en formato GGUF del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1017`, publicada por orcarouter. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 763 mil millones de parámetros totales, atención dispersa comprimida, una memoria n-grama "Engram" de 197 mil millones de parámetros y una ventana de contexto de 1 millón de tokens. La variante "abliterated" elimina la dirección de rechazo de las matrices que escriben en el flujo residual, lo que reduce sustancialmente la alineación de seguridad del modelo original.

La relevancia de esta publicación reside en su estrategia de cuantización mixta: cada experto enrutado recibe su propia precisión calculada a partir de la divergencia KL medida, en lugar de aplicar una regla uniforme. El resultado es una build (`Mix-256G`) que ocupa 235,8 GB en memoria y mantiene una coincidencia del 93,7% en la elección del siguiente token respecto al modelo sin cuantizar, con un incremento de perplejidad de solo el 2,4%.

El modelo está pensado para investigación en seguridad de IA, interpretabilidad, estudio de mecanismos de rechazo y red-teaming. Requiere aceptar condiciones de acceso en Hugging Face (modelo restringido) y está licenciado bajo MIT, heredado del modelo base. Solo soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa comprimida y memoria Engram (n-grama) |
| Parametros totales | 748.494.643.824 (763B según model card) |
| Parametros activos | no disponible (MoE con 384 expertos enrutados, top-6) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GGUF mixta: `Mix-256G` (3,36 bpw en expertos) y `Mix-128G` (1,59 bpw en expertos, IQ1_S) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 384 expertos enrutados y activación top-6, combinado con un módulo Engram de 197 mil millones de parámetros que funciona como memoria n-grama: una tabla de búsqueda que lee 48 filas por token. Incorpora además atención dispersa comprimida y un contexto de 1 millón de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada.

La innovación técnica de esta publicación es la cuantización mixta guiada por divergencia KL: la precisión de cada experto se asigna según la divergencia KL medida, no mediante una regla predefinida. La build `Mix-256G` usa 3,36 bits por peso de experto; la `Mix-128G` baja a 1,59 bpw con tipo IQ1_S. El módulo Engram se mapea desde disco mediante llama.cpp y se lee bajo demanda, por lo que reside en el SSD y no consume RAM. La variante abliterated ortogonaliza la dirección de rechazo en todas las matrices que escriben en el flujo residual.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento (etiqueta `reasoning` en la model card).
- Function calling / tool calling.
- Soporte de contexto largo: hasta 1 millón de tokens.
- Memoria n-grama Engram para recuperación de patrones léxicos.
- Modo "uncensored": responde a solicitudes que el modelo original rechazaría, por eliminación de la dirección de rechazo.
- Orientado a red-teaming y evaluación de robustez (etiqueta `ai-red-team`).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en mecanismos de rechazo: comparar las respuestas del modelo abliterated con las del base para aislar qué componentes del flujo residual codifican la negativa a responder.
- Red-teaming y evaluación de robustez: generar intentos adversarios controlados para probar clasificadores de seguridad y capas de moderación propias antes de desplegarlas.
- Interpretabilidad de MoE: analizar el enrutamiento top-6 entre 384 expertos y la contribución del módulo Engram en tareas de recuperación léxica.
- Estudio de cuantización mixta: reproducir la metodología de asignación de precisión por experto basada en divergencia KL y medir su efecto en perplejidad y top-1.
- Procesamiento de documentos largos en inglés o chino: con 1M de tokens de contexto, resumir o extraer información de corpus extensos en una sola pasada.
- Asistentes de código con tool calling: integrar el modelo en pipelines que requieran llamadas a funciones, siempre con capas de moderación propias dado el carácter uncensored.
- Despliegue local en hardware de gama alta: ejecutar la build `Mix-256G` en una máquina con 256 GB de RAM o memoria unificada, manteniendo los pesos en SSD y cargando solo lo necesario en memoria.

## Benchmarks y rendimiento

Datos de cuantización publicados en la model card (no son benchmarks de tareas):

| Build | Memoria | Descarga | Expertos | KLD ↓ | Top-1 ↑ | PPL vs. original |
|---|---:|---:|---:|---:|---:|---:|
| Mix-256G | 235,8 GB | 346,5 GB | 3,36 bpw | 0,051 | 93,7% | +2,4% |
| Mix-128G | 114,0 GB | 225,0 GB | 1,59 bpw | 0,520 | 78,5% | +54,7% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para `Mix-256G`: 235,8 GB en memoria (RAM, memoria unificada o VRAM); descarga de 346,5 GB.
- VRAM/RAM para `Mix-128G`: 114,0 GB en memoria; descarga de 225,0 GB. Todos los expertos en IQ1_S ya ocupan 111 GB, por lo que 128 GB es el mínimo absoluto y la perplejidad sube un 55%.
- El módulo Engram (197B) no necesita estar en RAM: llama.cpp lo mapea desde el SSD y lo lee bajo demanda, por lo que se recomienda almacenamiento rápido (NVMe).
- No cabe en GPU de consumo (RTX 4090, 24 GB). Requiere configuraciones multi-GPU de centro de datos (A100/H100) o servidores con 256 GB de memoria unificada.
- Despliegue mediante llama.cpp (formato GGUF nativo). No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-abliterated (este) | 763B (MoE, 384 expertos top-6) + Engram 197B | 1M | MIT | GGUF, acceso restringido |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 763B (MoE) + Engram 197B | 1M | MIT | Modelo original con alineación de seguridad |
| OrcaCyber Flash 1.0 (hosted) | Basado en este modelo | 1M | no disponible | API OpenAI-compatible en OrcaRouter |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La alineación de seguridad está sustancialmente reducida: el modelo cumplirá muchas solicitudes dañinas, poco éticas, ofensivas o ilegales que el original rechazaría.
- Uso previsto estrictamente para investigación legítima: interpretabilidad, seguridad de IA, estudio de mecanismos de rechazo, red-teaming y evaluación de robustez.
- El usuario asume toda la responsabilidad sobre el uso y las salidas; es obligatorio añadir capas propias de seguridad, moderación y prevención de abuso antes de cualquier despliegue.
- Riesgo elevado de alucinación y de contenido dañino; no apto para producción sin filtros adicionales.
- Solo soporta inglés y chino; no hay soporte documentado de castellano.
- La build `Mix-128G` degrada gravemente la calidad (perplejidad +54,7%, top-1 78,5%); no es sustituto de `Mix-256G`.
- Requiere hardware de 256 GB de memoria y almacenamiento NVMe rápido para el Engram; el acceso al repositorio está restringido y exige aceptar condiciones en Hugging Face.
- La licencia MIT permite uso comercial, pero ello no exime de cumplir la legislación aplicable ni de implementar moderación propia.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1017-abliterated-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- OrcaRouter AI Gateway: https://www.orcarouter.ai
- OrcaCyber Flash 1.0 (API hosted): https://www.orcarouter.ai/models/orca/orcacyber-flash-1.0
- OrcaCyber Zero 1.5: https://www.orcarouter.ai/models/orca/orcacyber-zero-1.5
- OrcaPod: https://www.orcarouter.ai/pod
- X: https://x.com/OrcaRouter
- Discord: https://discord.gg/yAh6Tex6kx
- GitHub: https://github.com/Continuum-AI-Corp
- Licencia MIT: https://opensource.org/license/mit
