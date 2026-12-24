# Neurobrix/Qwen3-VL-30B-A3B-Thinking-nbx

## Resumen
Qwen3-VL-30B-A3B-Thinking-nbx es una adaptación de Neurobrix del modelo multimodal Qwen3-VL-30B-A3B-Thinking de Qwen (Alibaba), orientada a inferencia local con el stack neurobrix/nbx y kernels Triton. El modelo original es un transformer de tipo Mixture-of-Experts con 30.000 millones de parámetros totales y 3.000 millones activos por token, capaz de procesar texto e imágenes en tareas de image-text-to-text. Esta variante mantiene la arquitectura y los pesos del modelo base, pero reorganiza el artefacto de despliegue y el runtime para ejecución local optimizada.

El "Thinking" en el nombre indica que el modelo base dispone de modo de razonamiento extendido (etiquetas think), lo que permite separar el razonamiento intermedio de la respuesta final. El modelo es relevante por su relación capacidad/coste: al activar solo 3B parámetros por token, un MoE multimodal de 30B totales puede ejecutarse en hardware mucho más modesto que un denso de tamaño equivalente.

La ficha del repositorio no publica datos de idiomas soportados, benchmarks propios ni resultados medidos de este fine-tune; todos los valores no verificados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (visión-lenguaje), heredada de Qwen3-VL-30B-A3B-Thinking |
| Parametros totales | 30B (según nombre del modelo; no se detalla en la ficha) |
| Parametros activos | 3B (según nombre del modelo; no se detalla en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con librería neurobrix; no se listan formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible en la ficha (repo de 248,7 GB, stack neurobrix; safetensors/GGUF no confirmados) |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Qwen/Qwen3-VL-30B-A3B-Thinking: un transformer multimodal con capa de mezcla de expertos (MoE) que combina un codificador visual con un decodificador de lenguaje. Con 30B parámetros totales y 3B activos por token, el coste computacional por paso es reducido frente a un denso de 30B, aunque la memoria de pesos sigue dependiendo del tamaño total.

Según las etiquetas del repositorio, esta versión es un fine-tune del modelo base (base_model:finetune). El repositorio no publica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La particularidad de esta variante es operativa: emplea la librería neurobrix y kernels Triton (tags nbx, triton, local-inference) para inferencia local, y añade el modo de razonamiento extendido característico de la familia Thinking. El repositorio está restringido (gated) en Hugging Face: es necesario aceptar las condiciones para acceder a los archivos.

## Capacidades
- Generación de texto a partir de imagen y prompt (pipeline image-text-to-text).
- Razonamiento multimodal: descripción interpretativa de imágenes, DETALLES visuales y respuesta a preguntas sobre la escena.
- Modo de razonamiento extendido (etiquetas think) para separar cadena de pensamiento y respuesta final.
- Capacidades multilingües: no confirmadas en la ficha (idiomas no disponibles).
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes multi-paso: no documentado.
- Capacidades de audio o vídeo: no documentadas.
- Ejecución local con stack neurobrix/Triton (inferencia optimizada, no vLLM/TGI estándar).

## Casos de uso
- Descripción y etiquetado de imágenes a gran escala: el MoE activa solo 3B parámetros por token, lo que permite procesar lotes de imágenes en una GPU de 24-48 GB en cuantización adecuada. Adecuado para pipelines de moderación o catalogación.
- Razonamiento visual para documentación técnica: el modo think permite explicar pasos antes de responder, útil para extraer conclusiones de diagramas o esquemas.
- Asistencia a usuarios finales local: inferencia local sin enviar imágenes a servicios externos, relevante por privacidad en entornos sanitarios o industriales.
- Prototipado de aplicaciones multimodal en investigación: arquitectura MoE con buena relación parámetros activos/computo para experimentar en un solo nodo.
- Análisis de capturas de pantalla y UI: combinación de texto e imagen para diagnosticar errores o resumir interfaces.
- Generación de descripciones para accesibilidad: texto alternativo para imágenes en plataformas propias, ejecutando el modelo en el propio servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales propias de este fine-tune.

## Requisitos de hardware
- VRAM estimada: con 30B parámetros totales en FP16 se necesitan ~60 GB; en cuantización de 8 bits ~30 GB; en 4 bits ~15-18 GB (estimación estándar, no publicada por el autor).
- GPU recomendadas: A100 80GB o H100 para FP16; A6000/L40S/RTX 4090 en 8 y 4 bits.
- Cabe en GPU consumer: sí en RTX 4090 (24 GB) con cuantización 4-8 bits; la cuantización exacta soportada no está documentada.
- Despliegue: librería neurobrix con kernels Triton; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repo: 248,7 GB, lo que sugiere varios formatos o pesos sin comprimir; descarga considerable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-VL-30B-A3B-Thinking (base) | 30B totales / 3B activos | no disponible | Apache-2.0 | Modelo original de Qwen, ampliamente soportado en vLLM y Transformers |
| Qwen3-VL-30B-A3B-Thinking-nbx | 30B totales / 3B activos | no disponible | Apache-2.0 | Fine-tune de Neurobrix con stack neurobrix/Triton, repo gated |
| Otros MoE multimodales de tamaño similar | no disponible | no disponible | no disponible | No hay información comparable en la búsqueda |

La comparativa cuantitativa de rendimiento no está disponible; estructuralmente la diferencia clave entre el base y el nbx es el runtime y el empaquetado, no la arquitectura.

## Limitaciones y advertencias
- Repositorio gated: requiere aceptar condiciones en Hugging Face antes de descargar.
- No hay benchmarks publicados: el rendimiento real de este fine-tune frente al base no está verificado.
- Licencia Apache-2.0: permite uso comercial, pero deben revisarse las condiciones del modelo base de Qwen y de las dependencias neurobrix/Triton.
- Sin datos de sesgos, idiomas ni evaluación de alucinación en la ficha: el comportamiento en aplicaciones sensibles no está documentado.
- Runtime poco común: al depender de la librería neurobrix, la integración con herramientas estándar (vLLM, TGI) no está garantizada y puede requerir trabajo de adaptación.
- Tamaño del repo (248,7 GB): coste elevado de almacenamiento y descarga.
- La cuantización disponible no está especificada, lo que puede complicar el despliegue en GPUs consumer.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Neurobrix/Qwen3-VL-30B-A3B-Thinking-nbx
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Thinking
- No se han encontrado enlaces adicionales (papers, blogs, repos o demos) en la información proporcionada.
