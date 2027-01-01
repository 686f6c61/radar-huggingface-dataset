# pbezerra/Qwen3-1.7B-NVFP4

## Resumen

Qwen3-1.7B-NVFP4 es una cuantización en NVFP4 (formato de 4 bits de NVIDIA, gestionado con ModelOpt) del modelo Qwen3-1.7B-Base de Alibaba Qwen, publicada por el usuario pbezerra en Hugging Face. El modelo original pertenece a la tercera generación de la familia Qwen, una serie que combina modelos densos y de mezcla de expertos (MoE) orientada a razonamiento, seguimiento de instrucciones, capacidades de agente y multilingüismo. Esta variante conserva la arquitectura del modelo base pero reduce el peso de los parámetros a 4 bits para facilitar el despliegue en memoria reducida.

El modelo resuelve el problema de ejecutar un LLM de 1.700 millones de parámetros con una huella de memoria notablemente menor, manteniendo la ventana de contexto de 32.768 tokens y el mecanismo de conmutación entre modo de razonamiento (etiquetas think) y modo directo. Es relevante ahora porque las cuantizaciones de 4 bits con formatos nativos de GPU (NVFP4) permiten servir modelos pequeños con mayor eficiencia en hardware Blackwell y en entornos con VRAM limitada.

El repositorio ocupa 1,4 GB y está etiquetado como `8-bit` en metadatos, aunque el nombre del modelo indica NVFP4 (4 bits); esta discrepancia entre el metadato y el nombre debe tenerse en cuenta al planificar el despliegue. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, GQA (16 cabezas Q, 8 cabezas KV), 28 capas |
| Parametros totales | 1.700 millones (1,4 B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) según el nombre del repositorio; metadato etiquetado como 8-bit |
| Idiomas soportados | Más de 100 idiomas y dialectos según la documentación de Qwen3; no detallados en esta model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer causal denso con 28 capas, atención con Grouped Query Attention (GQA) de 16 cabezas de consulta y 8 de clave-valor, y una ventana de contexto nativa de 32.768 tokens. El entrenamiento consta de dos fases: preentrenamiento y post-entrenamiento, según la model card. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

La innovación principal de la familia Qwen3 es el soporte nativo de conmutación entre modo de razonamiento y modo directo dentro del mismo modelo, controlado mediante el parámetro `enable_thinking` en la plantilla de chat. En modo de razonamiento, el modelo genera contenido de razonamiento envuelto en etiquetas think antes de la respuesta final. La model card indica que el post-entrenamiento refuerza las capacidades de razonamiento, seguimiento de instrucciones, alineación con preferencias humanas y uso de herramientas. Esta variante concreta añade la cuantización NVFP4 mediante NVIDIA ModelOpt, un formato de coma flotante de 4 bits diseñado para GPUs Blackwell.

## Capacidades

- Generación de texto y conversación multi-turno con seguimiento de instrucciones.
- Razonamiento en modo explícito (etiquetas think) para lógica, matemáticas y programación, con conmutación a modo directo para diálogo general.
- Generación de código y tareas matemáticas, con mejoras documentadas frente a Qwen2.5 Instruct en modo directo y frente a QwQ en modo de razonamiento.
- Soporte de tool calling y function calling, integrable con herramientas externas en ambos modos de razonamiento.
- Capacidades de agente y razonamiento multi-paso, con integración con herramientas externas.
- Capacidades multilingües de seguimiento de instrucciones y traducción en más de 100 idiomas y dialectos.
- Instrucciones de muestreo específicas: en modo de razonamiento se recomienda Temperature 0.6, TopP 0.95, TopK 20 y MinP 0; el autor advierte de repeticiones infinitas sin estos parámetros y recomienda `presence_penalty` de 1.5.

## Casos de uso

- Chat de atención al cliente en producción: el modelo gestiona conversaciones multi-turno con 32.768 tokens de contexto, suficiente para historiales largos, y el modo directo reduce la latencia frente al modo de razonamiento en consultas sencillas.
- Asistente de programación local: la cuantización a 4 bits reduce la VRAM necesaria, por lo que puede ejecutarse en una estación de trabajo con GPU de gama media; soporta tool calling para integrarse con herramientas de compilación o de análisis estático.
- Automatización de agentes con herramientas: la documentación de Qwen3 destaca el rendimiento en tareas de agente complejas; el modelo puede encadenar llamadas a APIs externas en modo de razonamiento o directo.
- Traducción y atención multilingüe: con soporte de más de 100 idiomas, sirve para sistemas de traducción y de instrucciones multilingües en un único modelo pequeño.
- Evaluación e investigación de cuantizaciones NVFP4: este repositorio sirve como artefacto para medir la pérdida de calidad de la cuantización de 4 bits frente al modelo base de 16 bits en tareas de razonamiento y código.
- Razonamiento matemático en lotes: el modo de razonamiento con etiquetas think permite generar cadenas de razonamiento para problemas matemáticos en pipelines por lotes donde la precisión prima sobre la latencia.
- Prototipado rápido sin infraestructura dedicada: con 1,4 B parámetros sin embeddings y 1,4 GB de repositorio, es viable desplegarlo en entornos de desarrollo o pruebas sin GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen3 y a la documentación oficial para evaluaciones comparativas, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 1,4 GB, lo que sugiere una huella de pesos en el rango de 1-2 GB, pero el metadato etiquetado como 8-bit introduce incertidumbre sobre el formato real de los pesos.
- GPU recomendadas: el formato NVFP4 está orientado a GPUs NVIDIA Blackwell, donde es nativo; para otras generaciones de GPU la compatibilidad no está confirmada en la información disponible.
- Cabe en GPU de consumo: con 1,4 B parámetros y cuantización de 4 bits es razonable esperar que quepa en GPUs de consumo, pero no hay datos oficiales confirmados en esta model card.
- Opciones de despliegue para el modelo base Qwen3-1.7B: SGLang (≥0.4.6.post1), vLLM (≥0.8.5), Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers. La cuantización NVFP4 específica puede requerir soporte adicional de ModelOpt o TensorRT-LLM, no detallado aquí.
- Latencia y throughput: no disponibles.
- Requiere `transformers` ≥ 4.51.0; versiones anteriores devuelven `KeyError: 'qwen3'`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen3-1.7B-NVFP4 (este) | 1,7 B (1,4 B sin embeddings) | 32.768 | NVFP4 / 8-bit (metadato) | Apache 2.0 | Cuantización de la comunidad; sin benchmarks publicados en la ficha |
| Qwen/Qwen3-1.7B-Base | 1,7 B | 32.768 | BF16 | Apache 2.0 | Modelo base oficial de Qwen; referencia para medir la pérdida de la cuantización |
| Qwen/Qwen3-1.7B | 1,7 B | 32.768 | BF16 | Apache 2.0 | Versión instruct oficial con post-entrenamiento completo; documentación y benchmarks oficiales |
| QwQ-32B (referencia citada en la model card) | 32 B | no disponible | no disponible | Apache 2.0 | La model card indica que Qwen3 supera a QwQ en modo de razonamiento, aunque es un modelo mucho mayor |

## Limitaciones y advertencias

- La model card advierte de repeticiones infinitas si no se ajustan los parámetros de muestreo; recomienda `presence_penalty` de 1.5 y valores específicos por modo.
- Riesgo de alucinación inherente a modelos de 1,7 B parámetros: la capacidad de razonamiento es menor que la de modelos de mayor tamaño de la misma familia.
- La cuantización a 4 bits puede degradar la precisión en tareas de razonamiento y código; no hay evaluación publicada que cuantifique la pérdida frente al modelo base.
- Discrepancia entre el metadato `8-bit` y el nombre NVFP4: verificar el formato real de los pesos antes de asumir compatibilidad con GPU concretas.
- La compatibilidad de NVFP4 depende del soporte de ModelOpt y de la generación de GPU; en hardware no Blackwell el despliegue no está garantizado.
- El repositorio pertenece a un autor de la comunidad (pbezerra), no a Qwen; los cambios respecto al modelo oficial no están auditados.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de licencia enlaza al modelo oficial Qwen3-1.7B; verificar que se cumplan las condiciones del modelo base.
- El recuento de parámetros no está verificado en la página del repositorio; el tamaño real de los pesos (1,4 GB) es el dato objetivo disponible.
- Los datos de idiomas no están listados en esta ficha; la cobertura de más de 100 idiomas proviene de la documentación general de Qwen3 y no ha sido verificada para esta variante cuantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pbezerra/Qwen3-1.7B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo oficial: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper citado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Documentación de despliegue con SGLang: https://qwen.readthedocs.io/en/latest/deployment/sglang.html
- Documentación de despliegue con vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html
- Chat de Qwen: https://chat.qwen.ai/
