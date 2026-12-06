# richardyoung/gemma-4-31B-it-GMPOA-heretic

## Resumen

gemma-4-31B-it-GMPOA-heretic es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-31B-it, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "heretic" / "abliterated" / "decensored", es decir, un modelo al que se le ha aplicado una intervención sobre sus capas de seguridad para reducir el rechazo de peticiones y el sesgo de censura aprendido durante el alineamiento. El pipeline declarado es image-text-to-text, lo que confirma que conserva la capacidad de entrada de imágenes del modelo base.

El modelo cuenta con 31.273.086.512 parámetros totales según los pesos en safetensors, lo que lo sitúa en la gama de 31B, con un repositorio de 62,6 GB (compatible con pesos en bf16/fp16). La licencia declarada es apache-2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. El modelo base es google/gemma-4-31B-it, del que hereda arquitectura, tokenizador y capacidades multimodales.

La relevancia de esta ficha radica en que documenta un caso típico de la comunidad open source: la modificación de un modelo propietario-alineado para eliminar restricciones de contenido, algo que tiene implicaciones técnicas (abliteración, edición de pesos), legales (licencia del modelo base) y de seguridad (uso en producción). El número de descargas (86) y likes (0) indica un modelo de nicho, reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 4; detalles internos no disponibles |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (declarada en tags); acceso gated con condiciones |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base google/gemma-4-31B-it, por lo que hereda la arquitectura transformer multimodal de Gemma 4, orientada a tareas image-text-to-text. No se dispone de información publicada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en este ajuste concreto.

La intervención "heretic" / "abliterated" se asocia habitualmente a técnicas de edición de pesos que modifican o neutralizan direcciones de activación relacionadas con el rechazo de contenido, sin reentrenar el modelo desde cero. Los tags incluyen referencias a dos arXiv (arxiv:2607.02770 y arxiv:2611.17846), que probablemente documentan la metodología, pero no se dispone de su contenido en la información proporcionada. No se detallan innovaciones como decodificación especulativa o atención lineal específicas de este ajuste.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Entrada de imágenes y respuesta en texto (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones en formato chat (tag conversational).
- Capacidad de código y matemáticas presumiblemente heredada del base, aunque no verificada en esta ficha.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo "uncensored": reducción del rechazo de peticiones, con posible impacto en la calidad y seguridad de las respuestas.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo la abliteración afecta a la tasa de rechazo y a la calidad de las respuestas, comparándolo con el base google/gemma-4-31B-it en el mismo conjunto de prompts.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborden temas sensibles sin los rechazos típicos del modelo alineado, siempre que se cumplan los requisitos legales.
- Análisis de contenido multimodal: descripción y etiquetado de imágenes en pipelines internos donde se necesita un modelo que no bloquee categorías de contenido por políticas de seguridad.
- Evaluación comparativa de modelos "heretic": banco de pruebas para medir degradación de capacidades (MMLU, HumanEval, etc.) tras la edición de pesos frente al modelo original.
- Prototipado de asistentes conversacionales de nicho: despliegue interno en entornos controlados donde el equipo asume la responsabilidad del contenido generado.
- Red teaming y auditoría de modelos: uso del modelo como generador de casos adversarios para probar filtros y clasificadores de seguridad en sistemas propios.
- Docencia e investigación académica: estudio de las diferencias entre modelos alineados y desalineados en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 31.273 millones de parámetros, en bf16/fp16 se requieren aproximadamente 62 GB de VRAM solo para pesos; con cuantización a 8 bits, unos 31-33 GB; a 4 bits, unos 16-18 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 80 GB para inferencia en precisión completa; A100 40 GB o L40S 48 GB con cuantización 8 bits.
- Consumer GPU: no cabe en precisión completa en ninguna GPU de consumo; con cuantización 4 bits podría ejecutarse en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no hay confirmación de que existan pesos GGUF publicados.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, y la ausencia de pesos GGUF limita llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-GMPOA-heretic | 31,27B | no disponible | apache-2.0 (declarada) | gated | Fine-tune heretic/abliterated de Gemma 4 |
| google/gemma-4-31B-it (base) | 31,27B (presumible) | no disponible | licencia Gemma (no verificada aquí) | presumiblemente gated | Modelo original alineado, sin modificaciones |
| Otras variantes "heretic" de la comunidad | variable | variable | variable | variable | No se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias

- La abliteración puede degradar capacidades del modelo base (razonamiento, código, matemáticas) y aumentar la tasa de respuestas incoherentes o alucinaciones.
- Riesgo elevado de generar contenido dañino, ofensivo o ilegal al haberse reducido los mecanismos de rechazo; no apto para producción sin filtros adicionales.
- Licencia: aunque se declara apache-2.0, el modelo base google/gemma-4-31B-it está sujeto a la licencia de Gemma; es necesario verificar que la redistribución como apache-2.0 es compatible con los términos del modelo base.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede limitar el despliegue automatizado o en entornos corporativos.
- Idiomas y longitud de contexto no declarados; no se puede garantizar comportamiento multilingüe ni ventanas largas.
- Sin benchmarks publicados ni validación de la comunidad (0 likes, 86 descargas): madurez y fiabilidad no contrastadas.
- No hay pesos cuantizados publicados, lo que dificulta el despliegue en hardware de consumo.
- El autor es un particular (richardyoung), no una organización con proceso de QA documentado.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-GMPOA-heretic
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Paper referenciado: https://arxiv.org/abs/2607.02770
- Paper referenciado: https://arxiv.org/abs/2611.17846
