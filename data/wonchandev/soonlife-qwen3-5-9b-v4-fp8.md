# wonchandev/Soonlife-Qwen3.5-9B-v4-FP8

## Resumen

Soonlife-Qwen3.5-9B-v4-FP8 es una versión cuantizada en FP8 del modelo Soonlife-Qwen3.5-9B-v4, publicado por el usuario wonchandev en Hugging Face. Se trata de un modelo multimodal de tipo imagen-texto-a-texto (pipeline `image-text-to-text`) derivado de la familia Qwen3.5, con un tamaño nominal de 9B parámetros según el identificador del repositorio, aunque el recuento de parámetros no está verificado. El modelo está etiquetado como resultado de destilación, orientado a RAG y a tool calling, y especializado en el idioma coreano (ko).

La relevancia de esta ficha radica en que combina dos tendencias actuales: la cuantización FP8 mediante `compressed-tensors` para reducir el coste de inferencia en GPUs con soporte nativo de FP8, y el ajuste fino sobre un modelo base multimodal para tareas de recuperación aumentada y uso de herramientas. El repositorio ocupa 14,0 GB y está sujeto a acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y es compatible con el ecosistema `transformers` y con vLLM según las etiquetas del repositorio. No obstante, la información pública disponible es muy limitada: no hay model card detallada, ni benchmarks, ni documentación sobre el proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5`; se infiere familia Qwen3.5, sin confirmar si es transformer denso o MoE) |
| Parametros totales | 9B nominales según el identificador del repositorio; recuento no verificado |
| Parametros activos | No disponible (no se confirma que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (formato `compressed-tensors`) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantización FP8 con `compressed-tensors`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. El identificador y la etiqueta `qwen3_5` apuntan a que se basa en la familia Qwen3.5 de Alibaba, pero no hay confirmación pública de si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) o una arquitectura híbrida. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo acepta entradas de imagen y texto y genera texto, por lo que probablemente incorpora un codificador visual, aunque no se especifica cuál.

En cuanto al entrenamiento, las etiquetas del repositorio indican que el modelo ha pasado por un proceso de destilación (`distillation`) y que está ajustado para RAG (`rag`) y tool calling. El modelo base es `wonchandev/Soonlife-Qwen3.5-9B-v4`, y el dataset asociado es `wonchandev/Soonlife_dataset`. No se han publicado el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. La versión FP8 es una cuantización posterior del modelo base, realizada con `compressed-tensors`, pensada para reducir el uso de memoria y acelerar la inferencia en hardware con soporte FP8.

## Capacidades

- Generación de texto conversacional en coreano, según la etiqueta `conversational` y el idioma declarado `ko`.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), lo que permite describir imágenes, responder preguntas sobre ellas y combinar información visual con texto.
- Soporte de tool calling / function calling, según la etiqueta `tool-calling`.
- Orientación a RAG (recuperación aumentada), según la etiqueta `rag`, lo que sugiere capacidad para integrar contexto recuperado en las respuestas.
- Capacidad de destilación: el modelo ha sido destilado, lo que normalmente implica que hereda comportamientos de un modelo mayor, aunque no se especifica cuál.
- Compatibilidad con vLLM y con el ecosistema `transformers`, lo que facilita su despliegue en servidores de inferencia.
- No se dispone de información sobre modo de razonamiento explícito (etiquetas think), soporte de audio, agentes multi-paso ni otras capacidades especiales.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano gracias a su etiqueta `conversational`. Es adecuado para empresas que operan en el mercado surcoreano y necesitan un asistente con capacidad de tool calling para consultar sistemas internos.
- Sistemas RAG sobre documentación coreana: la etiqueta `rag` indica que el modelo está ajustado para integrar contexto recuperado. Se usaría como generador final en un pipeline de recuperación de documentos, respondiendo con base en fragmentos recuperados de una base vectorial.
- Análisis de imágenes con texto en coreano: al ser un modelo `image-text-to-text`, puede emplearse para extraer información de capturas, formularios o documentos escaneados y generar respuestas o resúmenes en coreano.
- Automatización de flujos con herramientas: el soporte de tool calling permite integrar el modelo en agentes que invocan APIs, consultan bases de datos o ejecutan acciones, por ejemplo en automatización de back-office.
- Despliegue en producción con vLLM: la compatibilidad con vLLM y la cuantización FP8 lo hacen adecuado para servir el modelo en GPUs con soporte FP8 (como H100 o L40S), reduciendo el coste por token frente a la versión en precisión completa.
- Prototipado de asistentes multimodales: para equipos que quieren evaluar un modelo multimodal en coreano sin depender de APIs propietarias, al estar bajo Apache 2.0 y ser descargable (previa aceptación de condiciones).
- Evaluación comparativa de cuantización FP8: como ejemplo de modelo cuantizado con `compressed-tensors`, puede usarse para medir la degradación de calidad frente al modelo base `Soonlife-Qwen3.5-9B-v4` en tareas de RAG y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 9B parámetros en FP8 (1 byte por parámetro) requiere aproximadamente 9 GB solo para los pesos, más overhead de activaciones, KV cache y codificador visual; en la práctica se necesitarían del orden de 12-16 GB de VRAM, aunque esta cifra es una estimación no confirmada por el autor.
- GPU recomendadas: no disponibles. Las GPUs con soporte nativo de FP8 (H100, H200, L40S, RTX 4090 en menor medida) son las más adecuadas para aprovechar la cuantización.
- Cabe en GPU de consumo: probablemente sí en GPUs con 16 GB o más (RTX 4080, RTX 4090, RTX 5080), siempre que el soporte FP8 esté disponible en el runtime; no confirmado.
- Opciones de despliegue: vLLM (etiqueta `vllm`), `transformers` con `compressed-tensors`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Soonlife-Qwen3.5-9B-v4-FP8 | 9B nominales (no verificado) | No disponible | Apache 2.0 | Gated en HF | Cuantizado FP8, multimodal, coreano |
| Soonlife-Qwen3.5-9B-v4 | 9B nominales (no verificado) | No disponible | No disponible | HF (modelo base) | Versión sin cuantizar del mismo autor |
| Qwen3.5 (familia base) | No disponible | No disponible | No disponible | HF | Familia de origen; sin datos concretos en la información proporcionada |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría. Los modelos comparables más directos serían otras variantes de Qwen3.5 ajustadas para coreano o multimodalidad, pero no se han proporcionado datos sobre ellos.

## Limitaciones y advertencias

- Información muy escasa: no hay model card detallada, benchmarks ni documentación de entrenamiento, lo que dificulta evaluar su calidad real.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar la integración automatizada en pipelines.
- Idioma limitado: solo se declara coreano (`ko`); no hay evidencia de buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinación: como cualquier modelo generativo, puede producir información incorrecta, especialmente en tareas RAG si el contexto recuperado es insuficiente. No hay datos sobre mitigaciones.
- Sesgos conocidos: no disponibles; al ser un ajuste fino sobre un dataset propio (`Soonlife_dataset`) de composición desconocida, el riesgo de sesgos específicos no puede evaluarse.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- Cuantización FP8: puede introducir degradación de calidad frente al modelo base; no se han publicado comparativas.
- Recuento de parámetros no verificado: el tamaño de 9B proviene del identificador y no de una verificación oficial; no debe inferirse VRAM a partir de él sin comprobación.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar las condiciones del acceso gated y las posibles restricciones del modelo base Qwen3.5.

## Enlaces

- Hugging Face: https://huggingface.co/wonchandev/Soonlife-Qwen3.5-9B-v4-FP8
- Modelo base: https://huggingface.co/wonchandev/Soonlife-Qwen3.5-9B-v4
- Dataset: https://huggingface.co/datasets/wonchandev/Soonlife_dataset
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
