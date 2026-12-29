# parksy1202/gemma-4-E4B-it-distill-SearchQA

## Resumen

`gemma-4-E4B-it-distill-SearchQA` es un conjunto de checkpoints experimentales publicados por el usuario parksy1202, obtenidos mediante destilación del modelo base `google/gemma-4-E4B-it` y especializados en la tarea SearchQA: responder preguntas cortas utilizando un contexto proporcionado por el usuario. El modelo no incorpora ningún motor de búsqueda; el contexto debe suministrarse explícitamente junto a la pregunta.

El repositorio contiene múltiples checkpoints completos (por ejemplo, la carpeta `m02/G-s123/epoch-02`, de unos 15,91 GB), lo que explica su tamaño total de 238,3 GB. Se trata de material de investigación orientado a tareas de lectura comprensiva y respuesta a preguntas sobre evidencia textual, no de un asistente conversacional generalista.

Su relevancia es limitada y acotada al ámbito experimental: la model card no documenta benchmarks, idiomas soportados ni licencia propia, y el autor advierte explícitamente de que las salidas pueden ser incorrectas y que el formato de prompt condiciona los resultados. Es útil como referencia para quien investigue destilación sobre Gemma 4 orientada a QA con contexto, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (detalle exacto no disponible) |
| Parametros totales | No disponible (el sufijo E4B del modelo base sugiere 4B efectivos, sin confirmar en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints publicados están en safetensors, en precisión completa) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la model card; se remite a la licencia upstream del modelo base (`LICENSE` del repo) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se ha sometido a un proceso de destilación específico para SearchQA, una tarea de respuesta a preguntas cortas condicionada por un contexto textual provisto en el prompt. La model card únicamente etiqueta el proceso como `distillation` y `searchqa`; no detalla el número de tokens de entrenamiento, la composición del dataset, el profesor utilizado en la destilación ni si hubo etapas adicionales de RLHF o DPO.

El repositorio conserva checkpoints completos por época y por configuración experimental (carpetas del tipo `m02/G-s123/epoch-02`), lo que indica una publicación de resultados intermedios de investigación más que un artefacto final consolidado. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Respuesta a preguntas cortas basadas en un contexto textual proporcionado en el prompt (tarea SearchQA).
- Extracción de respuestas factuales a partir de evidencia suministrada, sin búsqueda externa.
- Uso mediante la librería `transformers` y descarga selectiva de checkpoints individuales con `huggingface_hub`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- Generación de texto y seguimiento de instrucciones heredados del modelo base instruct (`-it`), sin detalle documentado.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible / no documentado.
- Capacidades multilingües: no disponibles / no documentadas.

## Casos de uso

- Evaluación de destilación sobre QA con contexto: investigadores pueden comparar los distintos checkpoints (`m02/G-s123/epoch-02`, etc.) para medir el efecto de la destilación en la precisión sobre SearchQA, cargando un único checkpoint de unos 15,91 GB en lugar del repositorio completo.
- Responder preguntas sobre documentación interna: dado un fragmento de manual técnico o política corporativa y una pregunta corta, el modelo devuelve una respuesta extraída del contexto, siempre que el pipeline proporcione el texto relevante.
- Extracción de datos estructurados desde textos legales o normativos: preguntas del tipo "¿cuál es el plazo de notificación?" acompañadas del artículo correspondiente, aprovechando la especialización en respuestas breves.
- Generación de respuestas en pipelines de RAG experimental: el modelo actúa como lector (reader) tras una etapa de recuperación externa, sin que el propio modelo realice búsquedas.
- Benchmarking interno de modelos destilados: servir como línea base para comparar con el modelo base `google/gemma-4-E4B-it` sin destilar en tareas de lectura comprensiva.
- Investigación académica reproducible: los checkpoints completos por época permiten analizar la evolución del entrenamiento y reproducir experimentos de destilación con el mismo esquema.
- Filtrado y validación de respuestas en entornos de anotación: uso como asistente de pre-anotación de respuestas cortas sobre contextos dados, con revisión humana obligatoria debido a la advertencia del autor sobre salidas incorrectas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los datos de benchmark y los arneses de evaluación no están incluidos y que el formato de prompt y el entorno de evaluación afectan a los resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 8 GB de pesos por cada checkpoint de 4B parámetros, más KV cache y overhead; no confirmado por el autor (el sufijo E4B podría implicar arquitectura con parámetros efectivos reducidos, lo que podría bajar el requisito, pero no está documentado).
- GPU recomendadas: no documentadas por el autor; para un modelo de escala ~4B en BF16, tarjetas de 16-24 GB (RTX 4090, A10, L4, A100-40GB) son la referencia habitual, sin datos de rendimiento publicados.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de 16 GB o más en FP16/BF16; en cuantizaciones de 4-8 bits cabría en tarjetas de 8-12 GB, aunque no hay pesos cuantizados publicados en el repo.
- Opciones de despliegue: `transformers` (librería declarada), compatible con endpoints; vLLM, llama.cpp, Ollama o TGI no están confirmados ni se proporcionan pesos GGUF.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 238,3 GB; descargar un solo checkpoint con `allow_patterns` reduce la huella a unos 15,91 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parksy1202/gemma-4-E4B-it-distill-SearchQA | No disponible (base Gemma 4 E4B) | No disponible | Destilación específica para SearchQA | No disponible en model card (remite a licencia upstream) | Hugging Face, safetensors |
| google/gemma-4-E4B-it (base) | Escala E4B | No disponible en la información | Modelo instruct generalista | Licencia de Gemma en el repo base | Hugging Face |
| Otros modelos destilados para QA con contexto | No disponible | No disponible | QA extractivo | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas; la comparación se limita a escala y disponibilidad.

## Limitaciones y advertencias

- El autor advierte explícitamente de que las salidas del modelo pueden ser incorrectas; requiere verificación humana en cualquier uso sensible.
- No incluye motor de búsqueda: si el contexto no se proporciona en el prompt, el modelo no puede responder preguntas factuales de forma fiable.
- El formato de prompt y el entorno de evaluación influyen en los resultados; no se especifica una plantilla de prompt recomendada.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluación de fidelidad al contexto publicados.
- Licencia no explicita en la model card: el uso comercial queda condicionado a la licencia upstream del modelo base (`LICENSE` del repositorio).
- Idiomas soportados no documentados; no se recomienda asumir multilingüismo.
- Son checkpoints de investigación ("Experimental full checkpoints"), no versiones finales consolidadas; el repositorio almacena múltiples épocas y configuraciones sin guía sobre cuál es la mejor.
- Sesgos conocidos: no disponibles / no documentados por el autor.
- Tamaño del repositorio (238,3 GB): conviene descargar solo la carpeta del checkpoint deseado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parksy1202/gemma-4-E4B-it-distill-SearchQA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Atribución y modificaciones: ATTRIBUTION.md en el repositorio
- Licencia upstream: LICENSE en el repositorio
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
