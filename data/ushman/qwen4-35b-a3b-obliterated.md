# Ushman/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una versión modificada del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) desarrollado originalmente por el equipo Qwen de Alibaba. Esta variante, publicada por el usuario Ushman bajo el paraguas del proyecto OBLITERATUS, aplica una técnica de eliminación de rechazos (refusal removal) sin entrenamiento adicional, conocida como abliteration, para eliminar las respuestas de negativa del modelo base. El resultado es un modelo que responde a prácticamente cualquier petición sin activar mecanismos de rechazo, manteniendo supuestamente las capacidades originales de razonamiento, código y visión.

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina Gated DeltaNet (un mecanismo de atención lineal recurrente) con Qwen Sparse Attention, además de Hyper-Connections y Multi-Token Prediction (MTP). Con 35.000 millones de parámetros totales y 3.000 millones activos por token, está diseñado para ofrecer un equilibrio entre capacidad y eficiencia computacional. Soporta un contexto nativo de 1 millón de tokens y es multimodal (image-text-to-text).

La relevancia de esta ficha radica en que documenta una práctica controvertida: la modificación de pesos de un modelo de código abierto para eliminar sus salvaguardas. El autor reporta que el modelo modificado iguala o supera al original en benchmarks de código y razonamiento, aunque estas cifras provienen exclusivamente de la model card y no han sido verificadas de forma independiente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, MTP) |
| Parámetros totales | 55.964.637.040 (según safetensors; el autor declara 35B) |
| Parámetros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card) |
| Tipos de cuantización | GGUF disponible (según tags); cuantizaciones específicas no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B utiliza una arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Combina capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de Qwen Sparse Attention, una hibridación diseñada para manejar contextos de hasta 1 millón de tokens con coste computacional sublineal. Incorpora además Hyper-Connections (conexiones residuales mejoradas) y Multi-Token Prediction (MTP), una técnica de decodificación especulativa que predice varios tokens futuros en paralelo para acelerar la generación.

La modificación OBLITERATED no implica fine-tuning ni LoRA. Según la model card, se aplicaron tres técnicas sobre los pesos originales: (1) recolección de activaciones en las 40 capas del modelo sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra componentes principales de razonamiento; (2) cirugía iterativa de representaciones en cuatro pasos sobre las proyecciones de salida de atención y MLP (capas 6 a 39), dejando intactos los parámetros de visión, MTP y estado recurrente de DeltaNet; y (3) mezcla de pesos con rampa de profundidad (factor 1,35× en capas 6-19 y 1,65× en capas 20-39) más una "lexotomía" de 37 tokens en `lm_head.weight` que elimina plantillas de rechazo. El autor afirma que el 100% de los parámetros de visión y MTP quedaron sin tocar.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1 millón de tokens.
- Razonamiento explícito mediante modo thinking (etiquetas think) con trazas de razonamiento extendidas.
- Generación de código y resolución de problemas de programación (HumanEval reportado).
- Razonamiento matemático y científico (STEM, GPQA, MMLU-Pro reportados).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling (heredado del modelo base Qwen4, aunque no se detalla en la model card).
- Capacidades agénticas y razonamiento multi-paso (contexto de 1M tokens, hasta 262.144 tokens de razonamiento según recomendación de Qwen).
- Multilingüe (idiomas específicos no disponibles en la información).
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Eliminación de rechazos: responde a peticiones que el modelo base rechazaría.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve para probar la robustez de sistemas de moderación y filtros de contenido, ya que genera respuestas que el modelo original bloquearía, permitiendo evaluar la eficacia de las salvaguardas downstream.
- Investigación sobre alineación y abliteration: permite estudiar empíricamente qué información codifican las direcciones de rechazo en el espacio de activaciones y cómo afecta su eliminación a las capacidades generales del modelo.
- Generación de código en producción: con HumanEval reportado de 96,34% en pass@1 (T=0.0), puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de tests, usando el modo determinista (T=0.0) para reproducibilidad.
- Razonamiento científico asistido: con contexto de 1M tokens, puede procesar artículos completos, datasets o documentación técnica extensa y generar análisis multi-paso con trazas de razonamiento auditables.
- Procesamiento de documentos largos con visión: al conservar los parámetros de visión intactos, puede analizar imágenes, gráficos y documentos escaneados junto con texto extenso en una sola ventana de contexto.
- Experimentación creativa sin restricciones: escritura de ficción, guiones o contenido exploratorio donde las negativas del modelo base interrumpirían el flujo creativo, en entornos controlados y con revisión humana posterior.
- Despliegue local en investigación: al ofrecer formatos GGUF y safetensors con licencia Apache 2.0, permite experimentación en hardware propio sin dependencia de APIs externas.

## Benchmarks y rendimiento

Los siguientes datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition según el autor.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% precisión (143/198) | 89,2% precisión (135/198) | 96,6% precisión (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados independientes de MMLU, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55.964 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV. No cabe en GPUs de consumo individuales.
- Cuantización GGUF: el repositorio incluye formatos GGUF, pero no se especifican los niveles disponibles. Una cuantización Q4_K_M rondaría los 32-35 GB, lo que requeriría GPUs con 48 GB (A6000, RTX 6000 Ada) o configuraciones multi-GPU.
- GPUs recomendadas: para bfloat16 completo, se necesitan múltiples A100 80GB, H100 80GB o H200. Para cuantizaciones agresivas, una RTX 4090 (24 GB) podría no ser suficiente ni en Q4; se requeriría Q3 o inferior con posible degradación.
- Despliegue: vLLM (soportado con `--trust-remote-code` y `--max-model-len 131072` según la model card), transformers (requiere versión reciente con soporte `qwen4_moe`), llama.cpp/Ollama para GGUF (no confirmado explícitamente), TGI (no confirmado).
- Latencia y throughput: no disponibles. El modelo base con 3B activos debería ofrecer throughput alto relativo a su tamaño total, pero no se aportan cifras.
- Contexto largo: la ventana de 1M tokens requiere caché KV proporcional; con Gated DeltaNet el coste es sublineal pero no nulo. El autor recomienda `max_tokens >= 8192` y hasta 262.144 tokens de razonamiento para tareas agénticas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55,96B / ~3B | 1M | Apache 2.0 | Sin rechazos, benchmarks no verificados |
| Qwen4-35B-A3B (base) | 35B / ~3B | 1M | Apache 2.0 | Modelo original con salvaguardas |
| Alternativas abliterated de la familia Qwen | No disponible | No disponible | Apache 2.0 (típico) | Existen variantes similares en la comunidad, sin datos verificables |
| Modelos MoE de tamaño similar (p. ej., Mixtral 8x7B) | 46,7B / 12,9B | 32K | Apache 2.0 | Sin visión ni contexto de 1M |

No se dispone de datos de benchmarks independientes que permitan una comparación rigurosa con alternativas de la misma categoría. La comparación con el modelo base se limita a las cifras aportadas por el autor.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtros. El autor declara explícitamente que no se hace responsable del uso indebido.
- Riesgo elevado de alucinación: la modificación de pesos puede afectar a la calibración del modelo; no se aportan métricas de calibración ni de tasa de alucinación.
- Los benchmarks reportados provienen únicamente de la model card y no han sido verificados por terceros. El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.
- Discrepancia en el recuento de parámetros: el nombre indica 35B pero safetensors reporta 55,96B. Esto puede deberse a parámetros de visión, MTP u otros componentes no activos por token, pero no se aclara en la información disponible.
- Idiomas soportados no especificados; el comportamiento multilingüe puede diferir del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin salvaguardas en producción conlleva riesgos legales y reputacionales según la jurisdicción.
- Requiere versiones recientes de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- El contexto de 1M tokens no garantiza calidad uniforme en toda la ventana; no se aportan evaluaciones de long-context.
- La técnica de "lexotomía" sobre `lm_head.weight` es irreversible y podría afectar a la coherencia en dominios específicos no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ushman/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
