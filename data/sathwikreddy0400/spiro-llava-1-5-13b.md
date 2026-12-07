# sathwikreddy0400/SPIRO-LLaVA-1.5-13B

## Resumen

SPIRO-LLaVA-1.5-13B es un adaptador LoRA sobre el modelo vision-lenguaje LLaVA-1.5-13B, desarrollado por sathwikreddy0400, que aplica el método SPIRO (Mitigating Hallucinations in Vision-Language Models using Probes as Rewards) para reducir las alucinaciones en la generación de descripciones detalladas de imágenes. El adaptador se entrena mediante GRPO con una recompensa derivada exclusivamente de pequeñas sondas (probes) MLP entrenadas sobre los estados ocultos congelados del modelo base, sin emplear un modelo juez, un detector de objetos ni anotaciones ground-truth durante el aprendizaje por refuerzo.

El modelo hereda la arquitectura de LLaVA-1.5-13B: un codificador visual CLIP ViT-L/14-336 conectado a un LLM de 13 mil millones de parámetros mediante un proyector lineal, con una ventana de contexto de 4096 tokens. El adaptador LoRA (rango 16, alpha 32) se aplica únicamente a las proyecciones query, key, value y output del modelo de lenguaje, manteniendo el codificador visual intacto. El repositorio incluye además el checkpoint de recompensa (`reward_probe.pt`) con las sondas de claim, objeto y alucinación.

La relevancia de este modelo reside en su enfoque metodológico: demuestra que es posible mitigar alucinaciones en modelos vision-lenguaje usando señales internas del propio modelo como recompensa, evitando el coste y la dependencia de modelos juez externos. Está orientado a tareas de image captioning en inglés y su uso está sujeto a la licencia Llama 2 Community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (LLaVA-1.5: CLIP ViT-L/14-336 + LLM de 13B + proyector lineal), con adaptador LoRA |
| Parametros totales | 13 mil millones (modelo base); el adaptador LoRA es de rango 16 sobre las proyecciones q, k, v y o |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada de LLaVA-1.5-13B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (adaptador LoRA) + `reward_probe.pt` (checkpoint de recompensa) |

## Arquitectura y entrenamiento

El modelo base LLaVA-1.5-13B combina un codificador visual CLIP ViT-L/14-336 con un LLM de 13B parámetros, unidos por un proyector lineal que mapea las características visuales al espacio de embeddings del lenguaje. Sobre este modelo congelado se entrena un adaptador LoRA de rango 16 y alpha 32 aplicado a las proyecciones query, key, value y output del transformer de lenguaje; el codificador visual permanece sin cambios.

El entrenamiento sigue el método SPIRO. Primero se entrenan offline tres cabezas MLP sobre la capa 30 del modelo base congelado, usando 8.000 captions muestreados del modelo para 1.000 imágenes de COCO train2014: una sonda de claim (detecta si un span nombra por primera vez una categoría de objeto COCO), una sonda de objeto (detecta si ese objeto está ausente de la imagen, con etiquetas de anotaciones COCO) y una sonda de alucinación (detecta si un juez GPT-5.1 marcó el span como alucinado). La recompensa combina estas sondas con los parámetros τ=0.1, θ=0.45, λ=0.1 y τ_r=0.35, comparando cada caption solo con los demás captions muestreados para la misma imagen y recortados a la misma longitud.

El ajuste se realiza con GRPO (TRL 0.29, 300 pasos), con 4 imágenes por paso y 8 captions muestreados por imagen (temperatura 1.0, top-p 0.95), un presupuesto de 200 tokens de completion, learning rate 2e-5 y coeficiente KL de 0.04. Cada ejecución ve 1.200 imágenes no etiquetadas de COCO train2014, con semilla de entrenamiento 43.

## Capacidades

- Generación de descripciones detalladas de imágenes (image captioning) en inglés, con reducción de alucinaciones respecto al modelo base.
- Comprensión visual y respuesta a preguntas sobre imágenes (pipeline image-text-to-text).
- Generación de texto condicionada por imagen mediante el chat template de LLaVA.
- Capacidad de razonamiento y generación de lenguaje heredada del LLM base de 13B parámetros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan modos especiales como thinking mode, visión adicional o audio.

## Casos de uso

- Descripción automática de imágenes en catálogos de producto: el adaptador genera descripciones detalladas en inglés con menor tasa de objetos inexistentes, adecuado para enriquecer fichas de e-commerce donde las alucinaciones sobre atributos visuales son costosas.
- Accesibilidad y generación de texto alternativo: producción de descripciones para lectores de pantalla, donde la reducción de objetos alucinados mejora la fidelidad del texto alternativo.
- Etiquetado y anotación asistida de datasets visuales: generación de captions candidatos para imágenes no etiquetadas que luego un humano revisa, aprovechando que el adaptador fue entrenado sobre imágenes COCO no etiquetadas.
- Moderación y verificación de contenido visual: descripción de imágenes subidas por usuarios para sistemas de revisión, con menor riesgo de afirmar la presencia de objetos que no están en la imagen.
- Investigación en mitigación de alucinaciones: el repositorio incluye `reward_probe.pt` y el código de recompensa, lo que permite reproducir y extender el método SPIRO en otros modelos vision-lenguaje.
- Preprocesamiento en pipelines de visión por computador: generación de descripciones textuales de imágenes para indexación semántica o búsqueda multimodal, donde la fidelidad de los objetos mencionados es crítica.
- Evaluación comparativa de métodos de RL para VLMs: servir como referencia de un enfoque de recompensa basado en sondas internas frente a métodos que usan modelos juez externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 13B parámetros en bfloat16 requiere aproximadamente 26 GB solo para los pesos, más el codificador visual y las activaciones; en cuantización de 8 bits se reduce a unos 13-14 GB y en 4 bits a unos 7-8 GB, aunque estas cifras son estimaciones estándar para un modelo de 13B y no están confirmadas en la model card.
- GPU recomendadas: A100 (40 GB u 80 GB) o H100 para inferencia en bfloat16 sin cuantizar; RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con ajustes de memoria ajustados o en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más si se aplica cuantización de 8 o 4 bits; en bfloat16 completo requiere más de 24 GB.
- Opciones de despliegue: transformers con peft (probado con `transformers==5.5.0` y `peft==0.18.1`); no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPIRO-LLaVA-1.5-13B | 13B (base) + LoRA r16 | 4096 | Mitigación de alucinaciones vía GRPO con sondas internas | Llama 2 Community | Hugging Face (adaptador) |
| LLaVA-1.5-13B | 13B | 4096 | Modelo base vision-lenguaje sin ajuste específico anti-alucinación | Llama 2 Community | Hugging Face |
| LLaVA-1.5-7B | 7B | 4096 | Versión reducida del mismo modelo base | Llama 2 Community | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador reduce las alucinaciones en descripciones detalladas de imágenes, pero no las elimina por completo.
- Fue entrenado y evaluado únicamente en inglés y para la tarea de descripción de imágenes; su comportamiento en otros idiomas o tareas no está caracterizado.
- El prompt de entrenamiento y evaluación es específicamente "Describe this image in detail."; otros prompts pueden degradar el comportamiento anti-alucinación.
- El uso comercial está sujeto a la Llama 2 Community License, que impone restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales para licencia adicional) y requiere cumplir sus términos.
- El adaptador es un derivado del modelo base, por lo que hereda los sesgos y limitaciones de LLaVA-1.5-13B.
- El método de recompensa depende de sondas entrenadas sobre anotaciones COCO y un juez GPT-5.1, lo que puede introducir sesgos hacia las categorías de objeto de COCO.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La cita del paper está incompleta (autor y arXiv pendientes), lo que dificulta la verificación académica del método.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sathwikreddy0400/SPIRO-LLaVA-1.5-13B
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-13b-hf
- Código del método SPIRO: https://github.com/vishnusathwikreddy/SPIRO
