# nishitaKatepallewar/sob4-scratch-v2

## Resumen

sob4-scratch-v2 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, publicado por el usuario nishitaKatepallewar en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar entradas conjuntas de imagen y texto y generar respuestas textuales, construido sobre la arquitectura de la familia Qwen3.5. El repositorio declara 4.659.865.088 parámetros totales en formato safetensors y un tamaño aproximado de 9,3 GB.

El modelo se ha entrenado, según la model card, con Unsloth y la librería TRL de Hugging Face, lo que el autor describe como un entrenamiento "2x más rápido". No se proporcionan detalles sobre el dataset de ajuste, el número de tokens empleados ni el objetivo concreto del fine-tuning, más allá de que parte del modelo base Qwen3.5-4B.

Su relevancia es limitada por el momento: no registra descargas ni interacciones, carece de benchmarks publicados y la documentación es mínima. Resulta útil como ejemplo de flujo de ajuste fino con Unsloth sobre un modelo multimodal de 4B, pero no debe considerarse un modelo listo para producción sin una evaluación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles no disponibles |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; compatible con cuantizacion posterior) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo deriva de Qwen/Qwen3.5-4B mediante un ajuste fino realizado con Unsloth y TRL. No se especifican detalles sobre la arquitectura interna (número de capas, dimensiones ocultas, mecanismo de atención, componente visual), la composición del dataset de entrenamiento, el número de tokens utilizados, ni si se aplicaron técnicas de RLHF, DPO o supervisión adicional. Tampoco se documenta ninguna innovación técnica propia más allá del uso del pipeline de Unsloth para acelerar el entrenamiento.

Dado que el modelo base es de tipo image-text-to-text, se asume que conserva el codificador visual y el mecanismo de fusión multimodal del Qwen3.5-4B original, pero esta información no se confirma en la model card. Cualquier dato sobre el proceso de ajuste (hiperparámetros, epochs, dataset) debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-4B.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), con capacidad de responder a preguntas sobre imágenes.
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints de text-generation-inference (TGI).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan de forma explícita capacidades de tool calling, function calling, agentes, modo de razonamiento (thinking) ni audio; deben verificarse empíricamente sobre el modelo base.

## Casos de uso

- Descripción y etiquetado de imágenes: el modelo puede recibir una imagen junto con una instrucción textual y generar una descripción o clasificación, aprovechando su pipeline image-text-to-text.
- Asistente conversacional sobre documentos visuales: útil para responder preguntas sobre capturas, diagramas o gráficos en flujos de soporte interno, siempre que se valide su precisión.
- Prototipado de aplicaciones multimodales: sirve como base para experimentar con ajuste fino adicional sobre dominios concretos, dado su tamaño moderado (4,66 B) y licencia Apache 2.0.
- Extracción de información de imágenes en pipelines de investigación: por ejemplo, transcripción de texto en imágenes o resumen de contenido visual, con validación humana posterior.
- Base para experimentos de fine-tuning con Unsloth: el modelo documenta el flujo de entrenamiento acelerado, por lo que puede reutilizarse como punto de partida en laboratorios que quieran replicar el proceso.
- Evaluación comparativa de modelos pequeños multimodales: su tamaño permite desplegarlo en hardware de gama media para pruebas de calidad frente a alternativas de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB de VRAM para un uso cómodo.
- Cuantización a 8 bits: en torno a 5 GB de pesos; a 4 bits, en torno a 2,5-3 GB, lo que permite ejecución en GPUs consumer.
- GPUs recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en fp16.
- Cabe en GPU consumer: sí, especialmente con cuantización GGUF/AWQ/GPTQ en tarjetas de 8-12 GB (RTX 3060, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (previa conversión a GGUF), además de los flujos de Unsloth para carga optimizada.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sob4-scratch-v2 | 4,66 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning de Qwen3.5-4B, sin benchmarks |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo original, presumiblemente con mejor documentación y soporte |
| Alternativas multimodales de ~4B | variable | variable | variable | Hugging Face | No se dispone de datos concretos en la información proporcionada |

La comparación cuantitativa con otras alternativas no es posible con los datos disponibles; se recomienda contrastar directamente con el modelo base Qwen3.5-4B.

## Limitaciones y advertencias

- Documentación mínima: la model card no detalla dataset, hiperparámetros ni evaluación, lo que dificulta reproducir o auditar el ajuste.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente al modelo base ni frente a alternativas.
- Sesgos: al no documentarse el dataset de ajuste, no puede evaluarse qué sesgos adicionales se han introducido; se heredan los del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; especialmente relevante en tareas de descripción de imágenes o extracción de información.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen3.5-4B y de los componentes visuales heredados.
- Estado del repositorio: cero descargas y cero interacciones, lo que sugiere que no ha sido validado por la comunidad; no se recomienda su uso en producción sin evaluación propia.
- No se documentan capacidades de tool calling ni de agentes; deben comprobarse empíricamente antes de integrarlas en pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishitaKatepallewar/sob4-scratch-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
