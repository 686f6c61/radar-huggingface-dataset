# xCloudinfo/Muse-Glimmer-30B-Uncensored-xCloud-GGUF

## Resumen

Muse-Glimmer-30B-Uncensored-xCloud es una versión modificada del modelo multimodal Muse-Glimmer-30B de meta-models, distribuida en formato GGUF por xCloudinfo (云碩科技), una empresa taiwanesa especializada en soluciones de IA privada on-premise. La modificación consiste en una ablación direccional (abliteration) que elimina la dirección de rechazo de las matrices de escritura residual del decodificador de texto, siguiendo el método de Arditi et al. (2024). El resultado es un modelo que reduce los rechazos reflejos ante peticiones sensibles o de doble uso, manteniendo intacto el codificador visual.

El modelo base combina un backbone de texto denso de 29,6B parámetros con un codificador visual dedicado, y soporta una ventana de contexto de 128K tokens. La versión publicada aquí pesa 27.854.794.240 parámetros reales (según safetensors) y se distribuye en múltiples cuantizaciones GGUF compatibles con llama.cpp, desde bf16 (52 GB) hasta IQ2_M (9,2 GB). Incluye además el archivo `mmproj.gguf` necesario para el procesamiento de imágenes y un importance matrix para las cuantizaciones IQ.

Su relevancia actual radica en dos factores: por un lado, ofrece capacidades multimodales (visión y texto) en un paquete desplegable localmente con llama.cpp; por otro, está orientado a flujos de trabajo autorizados que requieren respuestas directas sin filtros de seguridad excesivos, como investigación en ciberseguridad, análisis documental o evaluación de robustez (red teaming). La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de texto + codificador visual dedicado) |
| Parámetros totales | 27.854.794.240 (29,6B en el backbone de texto según la model card) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (según model card del base) |
| Tipos de cuantización | bf16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ2_M |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |
| Tamaño del repositorio | 115,7 GB |
| Archivos auxiliares | `mmproj.gguf` (~1,4 GB, proyección visual), `imatrix.dat` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B es un transformer denso con un backbone de texto de 29,6B parámetros y un codificador visual independiente que permite la entrada de imágenes (pipeline image-text-to-text). La ventana de contexto es de 128K tokens. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La modificación introducida por xCloudinfo no implica reentrenamiento: se aplica una ablación direccional sobre las matrices de escritura residual del decodificador de texto. Concretamente, se ortogonaliza la dirección de rechazo en las matrices `self_attn.o_proj` y `mlp.down_proj` de cada una de las 52 capas, lo que suma 104 matrices intervenidas. El codificador visual y la proyección visual (`mmproj`) permanecen sin cambios, por lo que la capacidad de comprensión de imágenes es idéntica a la del modelo original. El proceso de cuantización se realizó en la infraestructura de cómputo propia de xCloudinfo, e incluye un importance matrix para las variantes IQ.

Una innovación operativa destacable es el control de esfuerzo de razonamiento mediante el system prompt: el modelo acepta directivas como `Reasoning strength: low`, `high` o `xhigh` para modular la profundidad de razonamiento, lo que permite ajustar latencia y coste en producción. La model card menciona etiquetas think para el modo de razonamiento, pero no se detalla el mecanismo interno de decodificación especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 128K tokens).
- Comprensión de imágenes (image-text-to-text) mediante el archivo `mmproj.gguf`; el codificador visual es idéntico al del modelo base.
- Razonamiento con nivel de esfuerzo configurable (`low`, `high`, `xhigh`) a través del system prompt.
- Capacidades de código y tareas agénticas complejas, según la recomendación de usar `high` o `xhigh` en dichos escenarios.
- Soporte de tool calling / function calling (la model card indica que el system prompt de chino tradicional no afecta al manejo de tool calls, lo que implica que el modelo base lo soporta).
- Multilingüe limitado a inglés y chino; incluye un system prompt específico (`zh_tw_system_prompt.txt`) para forzar salida en chino tradicional de Taiwán.
- Reducción de rechazos reflejos ante peticiones de doble uso o sensibles (investigación de seguridad, análisis documental, red teaming, escritura creativa).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags) a través de `llama-server`.

## Casos de uso

- Investigación en ciberseguridad: el modelo puede analizar solicitudes de análisis de vulnerabilidades, revisión de configuraciones o explicación de técnicas de ataque sin rechazos reflejos, lo que agiliza el trabajo de equipos de seguridad autorizados. El contexto de 128K permite procesar informes extensos o múltiples archivos de configuración en una sola sesión.
- Análisis documental con imágenes: gracias al codificador visual intacto, se pueden procesar capturas de pantalla, diagramas, facturas escaneadas o documentación técnica mixta (texto e imagen) en un mismo flujo, desplegado localmente con `llama-server --mmproj`.
- Evaluación de robustez y red teaming: la ausencia de la dirección de rechazo facilita probar la respuesta del modelo ante prompts adversarios y medir sesgos o comportamientos no deseados, un paso habitual en auditorías de alineación.
- Asistencia en tareas de código y agentes multi-paso: con `Reasoning strength: high` o `xhigh`, el modelo puede encadenar pasos de razonamiento para depuración, generación de parches o automatización de tareas de CI/CD, integrándose vía API compatible con OpenAI.
- Preguntas y respuestas de dominio especializado: en entornos on-premise con requisitos de privacidad (sanidad, legal, industria), el modelo puede desplegarse sin conexión externa y responder sobre documentación interna sin los filtros que bloquearían consultas legítimas sobre temas sensibles.
- Atención al cliente o asistentes conversacionales: la ventana de 128K y el soporte multi-turno permiten mantener conversaciones largas con historial extenso; el control de esfuerzo de razonamiento a `low` reduce la latencia en producción.
- Generación de contenido creativo: la eliminación de rechazos reflejos permite abordar narrativa con temas oscuros o controvertidos sin bloqueos, manteniendo coherencia en textos largos gracias al contexto extendido.
- Procesamiento de documentación en chino e inglés: con el system prompt de chino tradicional incluido, el modelo puede generar respuestas en zh-TW de forma consistente, útil para mercados de Taiwán o Hong Kong.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, más ~1,4 GB adicionales para `mmproj` si se usa visión):
  - bf16 (52 GB): requiere 2× A100 40GB, 2× H100 o una GPU de 80 GB.
  - Q8_0 (28 GB): cabe en una A100 40GB, H100 80GB o RTX 6000 Ada 48GB.
  - Q6_K (22 GB): RTX 4090 24GB (ajustado), RTX 6000 Ada 48GB, A100 40GB.
  - Q5_K_M (19 GB): RTX 4090 24GB, RTX 3090 24GB.
  - Q4_K_M (16 GB): RTX 4090, RTX 3090, RTX 4080 16GB (ajustado); cuantización recomendada para despliegue general.
  - IQ4_XS (15 GB): RTX 4080 16GB, RTX 4090, RTX 3090.
  - IQ2_M (9,2 GB): RTX 3080 10GB, RTX 4070 12GB; para entornos con memoria limitada.
- GPU recomendadas: A100 40/80GB y H100 para bf16 y Q8_0; RTX 4090/3090 para Q4_K_M y Q5_K_M; RTX 4080/3080 para cuantizaciones IQ.
- Cabe en GPU de consumo: sí, desde Q4_K_M en adelante en GPUs de 16-24 GB; IQ2_M en GPUs de 10-12 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), compatible con endpoints OpenAI; Ollama y otros runners basados en llama.cpp pueden cargar los GGUF, aunque no se confirma soporte explícito en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Uncensored-xCloud (este) | 27,85B (29,6B backbone) | 128K | Texto + imagen | Apache-2.0 | GGUF en HF |
| Muse-Glimmer-30B (base) | 29,6B backbone | 128K | Texto + imagen | Apache-2.0 | HF (safetensors) |
| Alternativas abliterated de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otras alternativas de la misma categoría (modelos multimodales de ~30B con ablación de rechazo) no está disponible en la información proporcionada. El único punto de referencia directo es el modelo base, del que este se diferencia exclusivamente por la eliminación de la dirección de rechazo en el decodificador de texto, manteniendo idéntico el codificador visual.

## Limitaciones y advertencias

- La eliminación de la capa de alineación de seguridad implica que el modelo puede responder directamente a peticiones sensibles o de doble uso; el usuario es el único responsable del uso legal, ético y conforme a la normativa de su jurisdicción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual para esta variante.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- La ablación direccional puede degradar capacidades generales del modelo base (razonamiento, coherencia) además de eliminar los rechazos; no se han publicado benchmarks que cuantifiquen esta posible pérdida.
- El modo de razonamiento por defecto es `high`, lo que incrementa la latencia y el consumo de tokens en producción si no se ajusta a `low` mediante el system prompt.
- La licencia Apache-2.0 permite uso comercial, pero la model card restringe explícitamente la responsabilidad del autor y describe el modelo como destinado a investigación interna y validación técnica.
- El repositorio ocupa 115,7 GB; la descarga de todas las cuantizaciones no es necesaria, pero conviene seleccionar el archivo concreto.
- No se documentan sesgos específicos del modelo base ni de esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/xCloudinfo/Muse-Glimmer-30B-Uncensored-xCloud-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Perfil del autor en Hugging Face: https://hf.co/xCloudinfo
- Paper de referencia del método de ablación: Arditi et al. (2024), "Refusal in LLMs is mediated by a single direction" (no se proporciona URL directa en la información disponible)
