# Xylolabs/Qwen3.8-27B-NVFP4

## Resumen

Qwen3.8-27B-NVFP4 es una versión cuantizada del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs. Se trata de una conversión a NVFP4 (formato de coma flotante de 4 bits con escala de grupo de 16, E2M1) realizada mediante el algoritmo OBS/GPTQ con la herramienta ModelOpt de NVIDIA. El resultado es un checkpoint de aproximadamente 20,6 GB que preserva el comportamiento del modelo original en BF16 con una divergencia KL muy baja, según las mediciones del propio autor.

El modelo mantiene la arquitectura y capacidades del Qwen3.8-27B original (etiqueta `qwen3_5` en transformers, pipeline image-text-to-text), por lo que conserva el soporte multimodal de imagen y texto, además de generación de texto y conversación. La cuantización a 4 bits reduce el peso en memoria aproximadamente a la mitad respecto a BF16, lo que facilita el despliegue en GPUs con menos VRAM.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B parámetros con una pérdida de calidad medida y documentada, en un formato optimizado para hardware NVIDIA reciente. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque el formato NVFP4 impone restricciones prácticas de hardware y software que conviene evaluar antes de adoptarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parámetros totales | 27B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | NVFP4 (group-16 FP4 E2M1), W4A16, vía ModelOpt con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B pertenece a la familia Qwen3.5 y está orientado a tareas multimodales de imagen-texto, con pipeline `image-text-to-text`. La versión aquí descrita no reentrena el modelo: aplica una cuantización post-entrenamiento a NVFP4 con escalas de grupo de 16 elementos y precisión E2M1, manteniendo las activaciones en 16 bits (esquema W4A16). El proceso emplea OBS/GPTQ, una técnica de cuantización consciente de la información que ajusta los pesos minimizando el error de reconstrucción capa a capa.

La model card no detalla la composición del dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas específicas más allá de las propias de la familia Qwen3.5. La información disponible se limita a la metodología de cuantización y a las métricas de fidelidad respecto al modelo en BF16, medidas en una NVIDIA H200 con PyTorch y transformers 5.27.0.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capacidad de responder preguntas sobre imágenes.
- Razonamiento y matemáticas: capacidades propias del modelo original, no verificadas de forma independiente en esta versión cuantizada.
- Generación de código: no documentada explícitamente en la información disponible.
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no disponibles; la model card no enumera idiomas.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener diálogos multi-turno e incorporar imágenes en la conversación, lo que lo hace adecuado para atención al cliente con capturas de pantalla o soporte técnico visual.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o capturas, combinando comprensión visual y generación de texto en un único modelo.
- Despliegue en infraestructura NVIDIA con VRAM limitada: al ocupar unos 20,6 GB en NVFP4, cabe en GPUs de 24 GB o superiores, lo que permite servir un modelo de 27B en hardware de gama alta de consumo o profesional.
- Prototipado de aplicaciones de visión-lenguaje: investigadores que necesitan un modelo multimodal de tamaño medio con licencia permisiva para experimentar sin coste de licencia.
- Evaluación de cuantización en producción: útil como referencia para medir el impacto real de NVFP4 frente a BF16 en tareas de chat y texto, dado que el autor publica métricas de divergencia KL y top-1.
- Generación de descripciones y resúmenes de contenido visual: catalogación de imágenes, accesibilidad (texto alternativo) o moderación asistida, aprovechando la entrada imagen-texto.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 con transformers 5.27.0 y esquema W4A16. No son benchmarks de capacidad (MMLU, HumanEval, etc.), sino medidas de divergencia respecto al modelo original.

| Conjunto | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 20,59 GB | 0,017965 | 94,30% | 0,044054 | 93,02% | 0,029068 | 93,94% | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,6 GB solo para pesos en NVFP4; hay que añadir memoria para el contexto KV y overhead del runtime.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones), H100, y en general GPUs con soporte de FP4 nativo (arquitectura Blackwell) para aprovechar el formato; en arquitecturas anteriores el soporte puede ser emulado o no estar disponible.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más (por ejemplo RTX 4090), siempre que el runtime soporte NVFP4; en GPUs sin soporte nativo de FP4 el rendimiento puede degradarse.
- Opciones de despliegue: transformers (versión 5.27.0 o superior según el autor), con soporte de ModelOpt; vLLM, llama.cpp, Ollama y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-NVFP4 | 27B | no disponible | NVFP4 (W4A16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de 27B en 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento frente a alternativas de la misma categoría. La comparación más directa es con el modelo base en BF16, para el que el autor reporta una divergencia KL de 0,018 en WikiText-2 y un acuerdo top-1 del 94,30%.

## Limitaciones y advertencias

- La cuantización introduce una pérdida de fidelidad medible: KL de 0,044 en chat y acuerdo top-1 del 93,02%, lo que implica que aproximadamente un 7% de las predicciones top-1 difieren del modelo en BF16.
- El formato NVFP4 requiere soporte de hardware y software específico; no es un formato universal y puede no funcionar en GPUs no NVIDIA o en arquitecturas anteriores a Blackwell.
- No se documentan sesgos conocidos, pero al ser una conversión del modelo base, hereda los sesgos de este, no evaluados en esta ficha.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad para esta versión.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe sin verificación.
- Longitud de contexto no disponible; conviene consultar la model card del modelo base antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0 permisiva para uso comercial, pero el cumplimiento de las condiciones del modelo base debe verificarse en su propia model card.
- El recuento de parámetros (27B) proviene del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene un uso muy limitado (120 descargas, 0 likes) y no hay evaluaciones independientes de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4/blob/main/BENCHMARKS.md
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
